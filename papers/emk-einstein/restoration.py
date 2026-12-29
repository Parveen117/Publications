"""RC-1. Finite native EMK order, return and two different senses of restoration."""
from collections import Counter
from itertools import product
import sympy as s

I = s.eye(2)
K = s.diag(1, -1)
R = s.Matrix([[0, -1], [1, 0]])
X = R*K
basis = (I, K, R, X)


def strength(W):
    i = s.eye(W.rows)
    return (i-W).T*(i-W)


def gap_matrix(W):
    rev = W.inv()
    L = 2*s.eye(W.rows)-W-rev
    return strength(W)+strength(rev)-L-L.T


def run():
    counts = Counter()

    def check(label, flag):
        if not flag:
            raise ArithmeticError((label, counts[label]))
        counts[label] += 1

    def equal(label, a, b):
        d = a-b
        if isinstance(d, s.MatrixBase):
            check(label, all(s.cancel(z) == 0 for z in d))
        else:
            check(label, s.cancel(d) == 0)

    check("primitive", K*K == I and R*R == -I and R*K == -K*R)
    check("primitive", X*X == I and X.T == X and R.T == -R)
    group = [sign*t for t in basis for sign in (1, -1)]
    native_D = (X*K-K*X).T*(X*K-K*X)
    for g in group:
        check("adaptive_obstruction", g.T*native_D*g == native_D == 4*I)
        check("native_words", g.T*g == I and all(g*h in group for h in group))
    a, b, c, d = s.symbols("a b c d", real=True)
    B = s.Matrix([[a, b], [b, c]])
    equal("role_pairing", K.T*B*K-B, s.Matrix([[0, -2*b], [-2*b, 0]]))
    equal("role_pairing", R.T*B*R-B, s.Matrix([[c-a, -2*b], [-2*b, a-c]]))
    # Independent left and right invariance on the 4D algebra.
    def coeff(t):
        return s.Matrix([s.trace(v.T*t)/2 for v in basis])
    params = s.symbols("g0:10")
    H = s.zeros(4)
    for val, (i, j) in zip(params, ((i, j) for i in range(4) for j in range(i, 4))):
        H[i, j] = H[j, i] = val
    equations = []
    for g in (K, R):
        for side in (0, 1):
            action = s.Matrix.hstack(*(coeff(g*t if side == 0 else t*g) for t in basis))
            equations.extend(list(action.T*H*action-H))
    mat = s.linear_eq_to_matrix(equations, params)[0]
    check("algebra_pairing", mat.rank() == 9)
    check("algebra_pairing", H.subs(dict(zip(params, mat.nullspace()[0]))) == s.eye(4))

    W = a*I+b*K+c*R+d*X
    Q, P = a*a+c*c, b*b+d*d
    det = Q-P
    equal("determinant", W.det(), det)
    gap = gap_matrix(W).trace()
    equal("reciprocity", gap, 2*((Q+P)*(1+det**(-2))-2))
    defect = W-W.inv().T
    equal("reciprocity", gap, s.trace(defect.T*defect))
    y = s.symbols("y", positive=True)
    for large, small in [(Q, P), (P, Q)]:
        equal("reciprocity", 2*((y+2*small)*(1+y**(-2))-2),
              2*((y-1)**2/y+2*small*(1+y**(-2))))
        equal("reciprocity", 2*((large+small)*2-2)-8*small, 4*(large-small-1))

    # A continuum of movable comparisons with no trig and no approximation.
    t, u = s.symbols("t u", real=True)
    C = (1-t*t)/(1+t*t)
    S = 2*t/(1+t*t)
    A = C*K+S*X
    equal("order", A*A, I)
    equal("order", A.T, A)
    U, V = A*K, K*A
    W = V.T*U
    D = strength(W)
    equal("order", U-V, 2*S*R)
    equal("order", W, (C*C-S*S)*I+2*C*S*R)
    equal("order", D, (U-V).T*(U-V))
    equal("order", D, 4*S*S*I)
    equal("hidden", ((U-V)+K*(U-V)*K)/2, s.zeros(2))
    equal("hidden", (D+K*D*K)/2, D)
    equal("hidden", (V.T*U).subs(t, 1), -I)
    equal("hidden", (U-V).subs(t, 0), s.zeros(2))
    M = (I+W)/2
    equal("reset", I-M.T*M, D/4)
    equal("reset", M.T*D*M, D-D*D/4)
    alt = M+u*D
    equal("symmetry_control", alt.T*alt, I-D/4+u*(2*I-D/2)*D+u*u*D*D)
    equal("polarization", (W-W.T).T*(W-W.T)/4, D*(I-D/4))
    equal("recurrence", W+W.T-2*I, -D)
    equal("recurrence", W.T*D*W, D)
    # Changing the roles at the common target and source independently.
    U0, V0, W0, D0, M0 = [z.subs(t, s.Rational(1, 2)) for z in (U, V, W, D, M)]
    for F, G in product(group, repeat=2):
        m = G.T*U0*F
        n = G.T*V0*F
        check("frame", n.T*m == F.T*W0*F and (m-n).T*(m-n) == F.T*D0*F)
    check("example", W0 == (-7*I+24*R)/25 and D0 == 64*I/25)
    check("example", M0.T*M0 == 9*I/25 and W0.T*D0*W0 == D0)
    check("example", (I+W0.T)/2 == M0.T)
    check("example", (M0+D0).T*(M0+D0) == (9*I/25+D0*(2*I+D0/2)))
    check("example", strength(-I) == 4*I and strength((-I)**2) == s.zeros(2))
    # A nonconstant protocol cannot borrow the identical-return recurrence.
    check("changed_word", W0.T*W0 == I and W0.T*W0-2*W0+I != -D0*W0)
    for j in range(1, 7):
        check("order_census", (M0**j).T*M0**j == s.Rational(9, 25)**j*I)
        check("retained", W0**(j+1)-2*W0**j+W0**(j-1) == -D0*W0**j)
    # Bare algebra permits hidden drift and the opposite sign.
    N = (R+K)/2
    shear = I+N
    check("shear", N*N == s.zeros(2) and strength(shear) != s.zeros(2))
    for j in range(1, 6):
        check("shear", shear**j == I+j*N and shear**j+shear**(-j) == 2*I)
    stretch = s.diag(2, s.Rational(1, 2))
    raw = stretch*X*stretch.inv()*X
    check("stretch", raw.det() == 1 and 2*I-raw-raw.inv() == -9*I/4)
    tilted = s.Matrix([[0, 2], [s.Rational(1, 2), 0]])
    check("aggregate_only", gap_matrix(tilted) == s.diag(-s.Rational(3, 2), 6))
    half = (I+R)/2
    check("one_orientation", strength(half) == (4*I-half-half.T-half.inv()-half.inv().T)/2
          and gap_matrix(half).trace() == 1)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "fixture": {"D": str(D0[0, 0]), "visible_squared_ratio": str((M0.T*M0)[0, 0]),
                        "opposite_sign_stiffness": "-9/4", "signed_even_order_reading": "0"}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
