"""H251. Exact differential coefficients, ladder products and reflection."""

import math
import sys

import sympy as s


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")


def ladder(n):
    D = s.zeros(n+1)
    for j in range(n):
        D[j, j+1] = D[j+1, j] = s.sqrt((j+1)*(n-j))
    return D


def derivative():
    # Act with actual differential expressions on a generic radial test.
    r, alpha, beta = s.symbols("r alpha beta", real=True)
    x = s.sinh(r)
    f = s.Function("f")(r)
    n = 4
    D = ladder(n)
    m = s.sqrt(n)*beta
    V = [s.Function(f"V{j}")(r) for j in range(n+1)]
    P = s.diag(1, *([0]*n))

    def A(F):
        return (F.applyfunc(lambda h: -alpha*(h.diff(r, 2)+s.coth(r)*h.diff(r)))
                + s.diag(*V)*F+beta*x*D*F)

    def d1(F):
        return s.I*(A(P*F)-P*A(F))

    def d2(F):
        # Only the turning part of the clock derivative fails to commute.
        return (s.I*beta*x*(D*P-P*D)*F
                + s.I*(A(d1(F))-d1(A(F))))

    F = P[:, 0]*f
    assert (P*d1(d1(F))-m**2*x**2*F).applyfunc(s.expand) == s.zeros(n+1, 1)
    expected = (s.I*m*x*f + alpha*m*(2*x.diff(r)*f.diff(r)
                + (x.diff(r, 2)+s.coth(r)*x.diff(r))*f)
                - m*x*(V[1]-V[0])*f)
    assert s.expand(d2(F)[1]-expected) == 0
    C = (P*d1(d2(F)))[0]
    c = -2*s.I*alpha*m**2*x*x.diff(r)
    assert s.expand(C-(-s.I*m*x)*expected) == 0
    assert s.expand(C).coeff(f.diff(r)) == c
    b = s.Function("b")(r)
    defect = (P*d1(d2(b*F)))[0]-b*C
    assert s.expand(defect-c*b.diff(r)*f) == 0


def paths():
    # Include noncommuting diagonal terms and a time-dependent generator.
    for n in (2, 4, 6, 8):
        D = ladder(n)
        P = s.diag(1, *([0]*n))
        V = s.diag(*[(n-2*j)**2 for j in range(n+1)])
        U = [s.eye(n+1)]
        for j in range(n):
            # Derivatives of U for A(t)=V+exp(t)*D, with beta*x=1.
            rhs = V*U[j]+sum((math.comb(j, a)*D*U[j-a]
                              for a in range(j+1)), s.zeros(n+1))
            U.append((-s.I*rhs).applyfunc(s.expand))
        for j in range(n+1):
            row = sum((math.comb(j, a)*U[a].H*P*U[j-a]
                       for a in range(j+1)), s.zeros(n+1))[0, :]
            assert all(row[l] == 0 for l in range(j+1, n+1))
            top = (-s.I)**j*s.sqrt(math.factorial(j)*math.perm(n, j))
            assert s.simplify(row[j]-top) == 0


def symmetry():
    for n in (2, 4, 6, 8):
        S = s.eye(n+1)[:, ::-1]
        L = s.diag(*[n-2*j for j in range(n+1)])
        D = ladder(n)
        P = s.diag(1, *([0]*n))
        even = P+S*P*S
        assert S*L*S == -L and S*D*S == D
        assert S*even*S == even and S*P*S != P


if __name__ == "__main__":
    for test in (derivative, paths, symmetry):
        test()
        print("PASS H251", test.__name__)
