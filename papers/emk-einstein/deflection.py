"""IF-4. Exact balanced paths, primitive cone, and inverse reference controls."""
from collections import Counter
from itertools import product
import sympy as sp


I, Z = sp.eye(2), sp.zeros(2)
K = sp.diag(1, -1)
X = sp.Matrix([[0, 1], [1, 0]])
R = X*K
J = Z.row_join(I).col_join((-I).row_join(Z))
Q = sp.Rational


def transfer(h, S):
    return (I+h*S).row_join(h*I).col_join(S.row_join(I))


def laplacian(size, edges):
    """Build the full cost from the individual transported differences."""
    L = sp.zeros(2*size)
    for i, j, w, T in edges:
        if not (0 <= i < size and 0 <= j < size and i != j and w > 0 and T.T*T == I):
            raise ValueError("bad comparison")
        D = sp.zeros(2, 2*size)
        D[:, 2*i:2*i+2], D[:, 2*j:2*j+2] = -T, I
        L += w * D.T*D
    return L


def reduce_triangles(spec):
    if not spec:
        return Z
    edges = []
    for index, (word, weight) in enumerate(spec):
        i = 1+2*index
        edges.extend([(0, i, weight, I), (i, i+1, weight, I), (i+1, 0, weight, word)])
    L = laplacian(1+2*len(spec), edges)
    return L[:2, :2] - L[:2, 2:]*L[2:, 2:].inv()*L[2:, :2]


def coefficients(S):
    return tuple(sp.trace(A*S)/2 for A in (I, K, X))


def realizable(s, b, d, eps=0):
    if eps < 0:
        raise ValueError("negative error")
    return s+eps >= max(0, abs(b)-eps)+max(0, abs(d)-eps)


def synthesize(s, b, d):
    if not realizable(s, b, d):
        raise ValueError("outside the primitive cone")
    return [(W, 3*c*Q(1, 2)) for W, c in
            [(-sp.sign(b)*K, abs(b)), (-sp.sign(d)*X, abs(d)), (R, s-abs(b)-abs(d))]
            if c > 0]


def psd(B):
    return B == B.T and min(B[0, 0], B[1, 1], B.det()) >= 0


def run():
    groups = Counter()

    def check(key, cond):
        if not cond:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    # Symbolic variation in independent frames with directed link reversals.
    s, b, d, c, h = sp.symbols("s b d c h", real=True)
    S = s*I+b*K+d*X
    left, x, right = [sp.Matrix(sp.symbols(name+"0:2")) for name in ("l", "x", "r")]
    a, t = sp.symbols("a t", positive=True)
    f = x-R*left
    g = right-K*x
    cost = (a*f.T*f + t*g.T*g + x.T*S*x)[0]
    half_gradient = sp.Matrix([sp.diff(cost, y)/2 for y in x])
    pin = a*f
    pout = t*(K.T*right-x)
    check("sign", (half_gradient-(pin-pout+S*x)).expand() == Z[:, 0])
    next_x = K*(x+(pin+S*x)/t)
    check("sign", half_gradient.subs(dict(zip(right, next_x))).expand() == Z[:, 0])
    A = transfer(h, S)
    ref = transfer(h, c*I)
    reverse = I.row_join(Z).col_join((-S).row_join(I))*I.row_join(-h*I).col_join(Z.row_join(I))
    check("reversal", (reverse*A).expand() == sp.eye(4))
    check("reversal", (A.T*J*A).expand() == J)
    check("reference", (transfer(h, Z)*ref.inv()*A-transfer(h, S-c*I)).expand() == sp.zeros(4))
    check("cone", coefficients(S) == (s, b, d))

    # Independent Dirichlet solve on a chain with two different loop products.
    # One can recover exactly the same solution using forward balance alone.
    edges = [(0, 1, 2, R), (1, 2, 3, K), (2, 3, 1, X),
             (1, 4, 1, I), (4, 5, 1, I), (5, 1, 1, K),
             (2, 6, 2, I), (6, 7, 2, I), (7, 2, 2, -X)]
    L = laplacian(8, edges)
    exposed = [0, 1, 6, 7]
    inside = [i for i in range(16) if i not in exposed]
    sol = sp.zeros(16, 4)
    sol[0:2, :], sol[6:8, :] = I.row_join(Z), Z.row_join(I)
    hidden = -L.extract(inside, inside).inv()*L.extract(inside, exposed)
    for k, row in enumerate(inside):
        sol[row, :] = hidden[k, :]
    check("boundary", (L*sol).extract(inside, range(4)) == sp.zeros(12, 4))
    prev, now = sol[:2, :], sol[2:4, :]
    for j, B in [(1, 2*(I-K)/3), (2, 4*(I+X)/3)]:
        _, _, wa, F = edges[j-1]
        _, _, wb, G = edges[j]
        inc = wa*(now-F*prev)
        pred = G*(now+(inc+B*now)/wb)
        check("boundary", pred == sol[2*j+2:2*j+4, :])
        check("boundary", wb*(G.T*pred-now)-inc == B*now)
        prev, now = now, pred

    words = [sign*V for V in (I, R, K, X) for sign in (1, -1)]
    for W in words:
        D = (I-W).T*(I-W)
        check("words", all(W*V in words for V in words) and realizable(*coefficients(D)))
        check("triangle", reduce_triangles([(W, 3)]) == D)
    check("turn", R**4 == I and reduce_triangles([(R**4, 3)]) == Z)
    for i, j, extra in product((-1, 0, 1), (-1, 0, 1), (0, Q(1, 3))):
        u, v = Q(3*i, 5), Q(4*j, 5)
        scale = abs(u)+abs(v)+extra
        target = scale*I + u*K + v*X
        check("construction", reduce_triangles(synthesize(scale, u, v)) == target)
    H = (3*K+4*X)/5
    check("obstruction", H**2 == I and psd(I+H) and not realizable(*coefficients(I+H)))
    try:
        synthesize(*coefficients(I+H))
    except ValueError:
        check("obstruction", True)
    else:
        raise ArithmeticError("accepted excluded target")
    check("noise", realizable(1, Q(3, 5), Q(4, 5), Q(2, 15)))
    check("noise", not realizable(1, Q(3, 5), Q(4, 5), Q(2, 15)-Q(1, 10000)))
    active = reduce_triangles([(-K, Q(9, 10)), (-X, Q(6, 5))])
    baseline = reduce_triangles([(R, Q(21, 10))])
    check("reference", baseline == 7*I/5 and active-baseline == H)
    signed = transfer(1, Z)*transfer(1, baseline).inv()*transfer(1, active)
    check("reference", signed == transfer(1, H))
    for v, slope, factors in [(sp.Matrix([1, -2]), -1, [1, 0]),
                               (sp.Matrix([2, 1]), 1, [3, 8])]:
        check("direction", H*v == slope*v)
        pair = v.col_join(v)
        for factor in factors:
            pair = signed*pair
            check("direction", pair[:2, :] == factor*v)
        check("direction", pair[2:, :] != sp.zeros(2, 1))

    # General all-input separation estimate checked by exact matrix inequalities.
    # A fixed initial increment shared by the kernel of every attachment
    # attains the bound even in an otherwise nontrivial chain.
    for blocks in [[Z]*4, [I-K]*4, [I-K, I+X, active, baseline]]:
        pair = I.col_join(I)
        length = sp.S.One
        for B, step in zip(blocks, [Q(1, 3), 2, Q(3, 2), Q(1, 2)]):
            pair = transfer(step, B)*pair
            length += step
            D = pair[:2, :]
            gap = D.T*D-length**2*I
            check("separation", psd(gap))
            if blocks[0] == Z:
                check("free", gap == Z)
            elif blocks[1] == I-K:
                check("kernel", gap[0, 0] == 0 and gap[1, 1] > 0)
        if blocks[1] == I+X:
            check("strict", gap.det() > 0)

    return {"checks": sum(groups.values()), "groups": dict(groups),
            "primitive_budget": str(baseline[0, 0]), "excluded_target_box_distance": "2/15",
            "signed_eigendirection_factors": [[0, 1, 1, 0], [0, 1, 3, 8]]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
