"""EFE-13. Algebraic response cone, finite tests and a curved coframe."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from algebra import GAMMA, R, eta


def packet(x):
    t, a, b, c = x
    return s.Matrix([[t+a, b+s.I*c], [b-s.I*c, t-a]])/2


def read(Q):
    return s.Matrix([s.trace(Q), Q[0, 0]-Q[1, 1], Q[0, 1]+Q[1, 0],
                     (Q[0, 1]-Q[1, 0])/s.I])


def run():
    counts = Counter()

    def check(key, value):
        if not value:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    def zero(key, value):
        check(key, s.factor(value) == 0)

    n = s.Symbol("n", integer=True, positive=True)
    m = (n-1)**2
    eps = (m-1)/(m+1)
    scale = 2*n*(n-1)/(1+m)
    p = s.Symbol("p")
    candidate = -1+scale*(p-1/n)
    zero("sharp", candidate.subs(p, 1)-eps)
    zero("sharp", candidate.subs(p, 1/(n-1))+eps)
    zero("sharp", candidate.subs(p, 1/n)+1)
    zero("sharp", eps.subs(n, n+1)-eps-2*(2*n-1)/((1+m)*(1+n**2)))
    zero("sharp", eps.subs(n, 3)-s.Rational(3, 5))
    # Independent checks of the complement identity for arbitrary diagonal blocks.
    for size in (2, 3, 4, 7):
        basis = s.eye(size)
        o = s.ones(size, 1)/size
        S = s.Matrix(size, size, lambda i, j: s.Symbol(f"a_{min(i,j)}_{max(i,j)}"))
        def q(v):
            return (v.T*S*v)[0]
        pure = sum(q(v) for v in basis.columnspace())/size
        co = sum(q((size*o-v)/(size-1)) for v in basis.columnspace())/size
        zero("complement", (size-1)**2*(co-q(o))-(pure-q(o)))

    Z = s.diag(R, R)
    Y = s.Matrix(4, 2, s.symbols("u:8", real=True))
    a, b = Y[:, 0], Y[:, 1]
    check("quarter_turn", Z*Z == -s.eye(4) and Z.T == -Z)
    G = Y.T*Y
    A = -Y.T*Z*Y
    Q = G+s.I*A
    Yc = s.Matrix([[1, s.I, 0, 0], [0, 0, 1, s.I]])*Y
    check("quarter_turn", (Yc.H*Yc-Q).applyfunc(s.expand) == s.zeros(2))
    norm = lambda z: z.dot(z)
    values = s.Matrix([norm(a)+norm(b), norm(a)-norm(b),
                       (norm(a+b)-norm(a-b))/2, (norm(a-Z*b)-norm(a+Z*b))/2])
    check("meter", (read(Q)-values).applyfunc(s.expand) == s.zeros(4, 1))
    zero("meter", Q.det()-G.det()+A.det())
    zero("meter", (values.T*eta*values)[0]+4*Q.det())
    X = s.Matrix(s.symbols("t x y z", real=True))
    M = packet(X)
    check("inverse", (read(M)-X).applyfunc(s.expand) == s.zeros(4, 1))
    check("inverse", (packet(read(Q))-Q).applyfunc(s.expand) == s.zeros(2))
    zero("inverse", 2*(s.trace(M*M)-s.trace(M)**2)+4*M.det())
    E = sum((GAMMA[i]*x for i, x in enumerate(X)), s.zeros(4))
    check("NP1", (E*E+4*M.det()*s.eye(4)).applyfunc(s.expand) == s.zeros(4))
    check("NP1", s.Matrix([eta[i, i]*s.trace(g*E)/4 for i, g in enumerate(GAMMA)]) == X)
    for sign in (1, -1):
        Q0 = packet([1, 0, 0, sign])
        check("lost_phase", Q0.det() == 0 and Q0.applyfunc(s.re) == s.eye(2)/2)
        zero("lost_phase", read(Q0)[3]-sign)

    axes = [s.eye(3)[:, i] for i in range(3)]
    pairs = list(combinations(range(3), 2))
    directions = [sign*v for v in axes for sign in (1, -1)]
    directions += [(3*axes[i]+4*axes[j])/5 for i, j in pairs]
    for v in directions:
        proj = packet([1, *v])
        check("boundary", proj.H == proj and (proj*proj-proj).applyfunc(s.expand) == s.zeros(2) and s.trace(proj) == 1)
    D = s.Matrix([[*v, *(z*z for z in v), *(2*v[i]*v[j] for i, j in pairs)]
                  for v in directions])
    check("finite", D.rank() == 9)
    inv = D.inv()
    check("finite", D*inv == s.eye(9))
    radii = [sum(map(abs, inv.row(i))) for i in range(9)]
    check("finite", radii == [1]*6+[s.Rational(5, 2)]*3)
    for i in range(9):
        witness = inv.row(i).T.applyfunc(s.sign)
        zero("sharp_box", (inv*witness)[i]-radii[i])
        missing = D.copy()
        missing.row_del(i)
        check("omission", missing*inv[:, i] == s.zeros(8, 1))

    # Anchored increments admit every Hermitian-valued one-form.
    h = s.Symbol("h", real=True)
    Yloc = s.eye(2)+h*M/2
    check("coframe", (Yloc.H*Yloc).diff(h).subs(h, 0) == M)
    # Two-dimensional expanding factor times a flat plane.
    t, x, y, z = X
    k = s.Symbol("k", positive=True)
    e = s.diag(1, s.exp(k*t), 1, 1)
    metric = e.T*eta*e
    gi = metric.inv()
    def connection(i):
        return s.Matrix(4, 4, lambda a, b: sum(gi[a, c]*(
            s.diff(metric[c, b], X[i])+s.diff(metric[i, c], X[b])
            -s.diff(metric[i, b], X[c])) for c in range(4))/2)
    gamma = [connection(i) for i in range(4)]
    for i, j in combinations(range(4), 2):
        curvature = gamma[j].diff(X[i])-gamma[i].diff(X[j])+gamma[i]*gamma[j]-gamma[j]*gamma[i]
        raw = (metric*curvature)[i, j]/(e[i, i]*e[j, j])**2
        zero("curved", raw-(-k**2 if (i, j) == (0, 1) else 0))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "three_label_barrier": str(eps.subs(n, 3)),
            "boundary_matrix_determinant": str(D.det()),
            "unit_radii": list(map(str, radii))}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
