"""H256. Exact axis reduction, curve test and finite feature controls."""

import math
import sys

import sympy as s


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")


def check(value):
    for x in (list(value) if isinstance(value, s.MatrixBase) else [value]):
        assert s.simplify(x) == 0, x


t, z = s.symbols("t z", positive=True)
p, q = s.symbols("p q", real=True)


def axis():
    a, b, d, k1, k = s.symbols("a b d k1 k")
    G = s.diag(t**2, 1)
    U = G.diff(t)
    V = s.Matrix([[a, b], [b, d]])
    f = s.Matrix([p*t, 0])
    field = s.Matrix([k1, k])
    inv = G.inv()
    stress = f*field.T+field*f.T-(f.T*inv*field)[0]*G
    mixed = (U*inv*V+V*inv*U)/2-(U+V)/(2*t)-stress
    S = t*inv
    Sy = inv-t*inv*V*inv
    change = -S.inv()*(S.diff(t)*field+Sy*f)/2
    check(mixed[0, 1]-b/(2*t)+p*t*k)
    check(change[1]-(p*b-k)/(2*t))
    pair = s.Matrix([b/s.sqrt(t), s.sqrt(2*t)*k])
    slope = pair.diff(t)+pair.diff(b)*mixed[0, 1]+pair.diff(k)*change[1]
    check(slope-p/s.sqrt(2)*s.Matrix([[0, -1], [1, 0]])*pair)


def response():
    phase = p*(t-1)/s.sqrt(2)
    B = s.sqrt(t)*(s.cos(phase)-s.sqrt(2)*q*s.sin(phase))
    check(B.subs(t, 1)-1)
    check(B.diff(t).subs(t, 1)-(s.S.Half-p*q))
    check(B.diff(t, 2).subs(t, 1)-(-p*p/2-p*q-s.Rational(1, 4)))
    F = B.subs(t, s.sqrt(z))
    check(F.diff(z, 2)+(3/(16*z*z)+p*p/(8*z))*F)
    check(F.diff(z, 2).subs(z, 1)+(3+2*p*p)/16)
    check(F.diff(z).subs(z, 1)-(s.Rational(1, 4)-p*q/2))


def histories():
    h, y = s.symbols("h y")
    inputs = s.Matrix([[1, 1+j*h, 0] for j in range(3)])
    A = s.Matrix(3, 3, s.symbols("a:9"))
    check((s.diag(*s.symbols("w:3"))*inputs*A).det())
    # The derivative in y kills every unknown U_y contribution to this order.
    u0, u1, u2, f0, f1, f2, f3 = s.symbols("u0 u1 u2 f0 f1 f2 f3")
    rows = []
    for j, u in enumerate((u0, u1, u2)):
        r = j*h
        rows.append([1, 1+r+y*u, y*(f0+r*f1+r**2*f2/2+r**3*f3/6)])
    det = s.Matrix(rows).det()
    check(det.diff(y).subs(y, 0)-h**3*(f2+h*f3))
    check(det.subs(y, 0))


def feature_counts():
    # Exact dimensions at finite degrees. The proof uses growth for all m.
    for n in range(1, 9):
        d = n+1
        m = (n+1)**(n+2)
        assert math.comb(m+n+1, n+1) > math.comb((n+1)*m+d-1, d-1)
    # Distinct positive sign counts give distinct formal leading Laurent terms.
    a, b = s.symbols("a b")
    c, d = 1+s.I*s.sqrt(2)*q, 1-s.I*s.sqrt(2)*q
    for j in range(5):
        ex = s.expand((c*a+d/a)**j*(c*b+d/b)**(4-j))
        leading = ex.coeff(a, j).coeff(b, 4-j)
        check(leading-c**4)


if __name__ == "__main__":
    for test in (axis, response, histories, feature_counts):
        test()
        print("PASS H256", test.__name__)
