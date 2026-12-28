"""RC-2. Exact memory requirements of an unresolved EMK return."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from restoration import R, I, strength


def shift_gram(blocks):
    """C[0] is identity and negative lags use transpose."""
    return s.Matrix(s.BlockMatrix(
        [[blocks[j-i] if j >= i else blocks[i-j].T for j in range(len(blocks))]
         for i in range(len(blocks))]))


def kernel(rho, N):
    return s.Matrix(N+1, N+1, lambda i, j: rho**abs(i-j))


def boundary(rho, radii):
    """T - e*S*B*S. First positive determinant root is the sharp threshold."""
    rho = s.sympify(rho)
    if rho.is_Rational is not True or not 0 <= rho < 1:
        raise ValueError("Use an exact rational 0 <= rho < 1")
    weights = [s.S.Zero]+[s.sympify(x) for x in radii]
    if any(x.is_Rational is not True or x < 0 for x in weights) or not any(weights):
        raise ValueError("Need nonnegative rational weights, at least one positive")
    n = len(weights)
    S = s.diag(*[(-1)**j for j in range(n)])
    B = s.Matrix(n, n, lambda i, j: weights[abs(i-j)])
    e = s.Symbol("epsilon")
    return kernel(rho, n-1)-e*S*B*S, e


def threshold_polynomial(rho, radii):
    mat, e = boundary(rho, radii)
    poly = s.Poly(mat.det(method="domain-ge"), e, domain=s.QQ)
    return poly.clear_denoms(convert=True)[1].primitive()[1]


def run():
    counts = Counter()

    def check(label, ok):
        if not ok:
            raise ArithmeticError((label, counts[label]))
        counts[label] += 1

    def equal(label, X, Y):
        test = X-Y
        if isinstance(test, s.MatrixBase):
            check(label, all(s.cancel(v) == 0 for v in test))
        else:
            check(label, s.cancel(test) == 0)

    q = s.Rational
    rho = q(3, 5)
    Q = (3*I+4*R)/5
    W = Q**2
    M, Z = (I+W)/2, (I-W)/2
    equal("return", M, rho*Q)
    equal("return", Z.T*Z, strength(W)/4)
    H = s.Matrix(s.BlockMatrix([[M, Z], [Z, M]]))
    equal("return", H.T*H, s.eye(4))
    equal("return", (H**2)[:2, :2]-M**2, Z**2)
    equal("return", (Z**2).T*Z**2, (1-rho**2)**2*I)
    for j in range(1, 8):
        equal("return", (H**j)[:2, :2], (I+W**j)/2)
    # Shift old records through a finite register. The first hidden slot
    # receives a new discrepancy. The last slot returns at N+1.
    for N in range(1, 6):
        n = N+1
        dim = 2*n
        U = s.zeros(dim)
        U[:4, :2] = H[:, :2]
        U[:4, -2:] = H[:, 2:]
        if N > 1:
            U[4:, 2:-2] = s.eye(dim-4)
        equal("register", U.T*U, s.eye(dim))
        for j in range(1, n):
            equal("register", (U**j)[:2, :2], M**j)
        equal("register", (U**n)[:2, :2]-M**n, Z**2)
        gram = shift_gram([M**j for j in range(n)])
        P = s.diag(*[Q.T**j for j in range(n)])
        equal("Gram", P.T*gram*P, s.kronecker_product(kernel(rho, N), I))
        equal("Gram", gram.det(method="domain-ge"), (1-rho**2)**(2*N))
        check("Gram", gram.to_DM().rank() == dim)
    # An unequal history: a silent fixed component plus a moving plane.
    A = s.diag(1, M)
    check("fixed", shift_gram([A**k for k in range(5)]).to_DM().rank() == 11)
    check("fixed", shift_gram([I]*5).to_DM().rank() == 2)

    # Symbolic banded inverse and spectral tests for several lags.
    x = s.Symbol("x", real=True)
    table = {}
    for N in range(1, 9):
        n = N+1
        T = kernel(x, N)
        band = s.diag(1, *([1+x*x]*(N-1)), 1)
        for i in range(N):
            band[i, i+1] = band[i+1, i] = -x
        equal("inverse", T*band, (1-x*x)*s.eye(n))
        S = s.diag(*[(-1)**i for i in range(n)])
        Tr = T.subs(x, rho)
        equal("checkerboard", S*Tr.inv()*S, Tr.inv().applyfunc(abs))
        B = s.ones(n)-s.eye(n)
        P = S*Tr.inv()*S*B
        mat, e = boundary(rho, [1]*N)
        equal("spectral", mat.det(method="domain-ge"),
              Tr.det()*(s.eye(n)-e*P).det(method="domain-ge"))
        equal("uniform", mat, Tr+e*s.eye(n)-e*S*s.ones(n)*S)
        poly = threshold_polynomial(rho, [1]*N)
        check("root", poly.count_roots(0, s.oo) == 1)
        lo, hi = q(1, 4*N), q(1, N)
        check("root", poly.eval(lo) > 0 and poly.eval(hi) < 0)
        for j in range(18):
            mid = (lo+hi)/2
            if poly.eval(mid) > 0:
                lo = mid
            else:
                hi = mid
        check("root", poly.count_roots(lo, hi) == 1)
        table[str(N)] = {"min_total_real_dimension": 2*n,
                         "threshold_interval": [str(lo), str(hi)]}

    # Exact two-lag optimal smaller realization. Observed shifts need not commute,
    # but this commuting witness already attains the unrestricted bound.
    for weights, eps in [([1, 1], (s.sqrt(417)-17)/20), ([0, 1], 1-rho**2)]:
        mat, e = boundary(rho, weights)
        equal("optimal", s.expand(mat.det().subs(e, eps)), 0)
        r = rho+eps*weights[0]
        check("optimal", 0 < r < 1)
        a = s.sqrt(1-r*r)
        turn = s.Matrix([[r, -a], [a, r]])
        U = s.kronecker_product(turn, Q)
        equal("optimal", U.T*U, s.eye(4))
        equal("optimal", U[:2, :2]-M, eps*weights[0]*Q)
        equal("optimal", (U**2)[:2, :2]-M**2, -eps*weights[1]*Q**2)
        gram = shift_gram([(U**j)[:2, :2] for j in range(3)])
        P = s.diag(I, Q.T, Q.T**2)
        equal("optimal", P.T*gram*P, s.kronecker_product(mat.subs(e, eps), I))
        check("optimal", gram.applyfunc(s.simplify).rank() == 4)

    # Fully hidden first return (W=-I) has sharp threshold 1/N.
    for N in (1, 2, 3, 5):
        mat, e = boundary(0, [1]*N)
        check("antipode", mat.subs(e, q(1, N)).rank() == N)
        check("antipode", mat.subs(e, q(1, N+1)).is_positive_definite)
    for bad in [(1, [1]), (-1, [1]), (rho, [0]), (rho, [-1]), (rho, []), (rho, [0.5])]:
        try:
            boundary(*bad)
        except ValueError:
            check("domain", True)
        else:
            raise ArithmeticError(bad)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "two_lags": {"both_noisy": "(sqrt(417)-17)/20", "first_exact": "16/25"},
            "uniform_rho_3_5": table}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
