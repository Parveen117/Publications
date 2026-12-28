"""H267. Symbolic components and finite counterexamples for AB to BC."""
import sympy as s
from certificate import replay, zero, require, rejects

I = s.eye(2)
eta = s.diag(-1, 1, 1)
x, y, z, w, c, e = s.symbols("x y z w c e", real=True)
h, k, r = s.symbols("h k r", positive=True)


def H(a, b):
    return s.Matrix([[a, b], [b, -a]])


def inner(a, b):
    return (a.T*eta*b)[0]


def lift():
    U = s.Matrix([[x, y], [z, w]])
    G = U.T*U
    p, q = s.symbols("p q")
    dU = H(p, q)*U/2
    N = [U.T*H(1, 0)*U, U.T*H(0, 1)*U]
    zero(dU.T*U+U.T*dU-p*N[0]-q*N[1], "shape derivative")
    for S, coeff in ((H(1, 0), p), (H(0, 1), q)):
        zero(dU.T*S*U+U.T*S*dU-coeff*G, "parallel frame")
    zero(s.trace(H(p, q)**2)/2-p*p-q*q, "speed")
    Q = x*I+H(y, z)
    P = w*I+H(c, e)
    zero(Q.adjugate().multiply(P).trace()/2-x*w+y*c+z*e, "Lorentz trace")


def field_balance():
    A, u, v, f, g, nu = s.symbols("A u v f g nu", real=True)
    B = u*u+v*v
    D = r*A+B
    flow = (1, (u*f+v*g)/r, -f/2, -g/2, u*A/r-2*nu*g, v*A/r+2*nu*f)
    def dr(expr):
        return sum(s.diff(expr, a)*b for a, b in zip(
            (r, A, u, v, f, g), flow, strict=True))
    zero(dr(A*A-f*f-g*g), "gap")
    zero(dr(D)-A, "response")
    zero(dr(D/r)+B/r**2, "AB forecast")
    zero(4*(A+(B-1)/r)*r/4+1-D, "log mass slope")


def separation():
    # Rational parametrization D=cosh(rho), S=sinh(rho).
    t = s.Symbol("t", positive=True)
    D, S = (t+1/t)/2, (t-1/t)/2
    b, d, a = s.symbols("b d a")
    P, Q = s.Matrix([1, 0, 0]), s.Matrix([D, S, 0])
    V, W = s.Matrix([0, b, c]), s.Matrix([d*S, d*D, e])
    dP = inner(V, V)*P+s.Matrix([0, a, w])
    dQ = inner(W, W)*Q
    zero(-inner(V, Q)-inner(P, W)-S*(d-b), "first distance variation")
    second = -inner(dP, Q)-2*inner(V, W)-inner(P, dQ)-D*(d-b)**2
    zero(second-((c-e)**2+(D-1)*(c*c+e*e)-a*S), "second variation")
    zero(D-1-(t-1)**2/(2*t), "nonnegative term")


def green():
    u, t = s.symbols("u t")
    before, after = u*(h-t)/h, t*(h-u)/h
    zero(before.subs(u, t)-after.subs(u, t), "contact")
    zero(before.subs(u, 0)+after.subs(u, h), "zero boundary")
    zero(s.diff(before-after, u)-1, "unit derivative drop")
    zero(s.diff(before, u)-(1-t/h), "left weight")
    zero(-s.diff(after, u)-t/h, "right weight")
    # Exact unequal-step integration for each polynomial in a basis.
    for n in range(6):
        f = u**n
        diff = (f.subs(u, k)-f.subs(u, 0))/k-(f.subs(u, 0)-f.subs(u, -h))/h
        value = s.integrate((1+u/h)*s.diff(f, u, 2), (u, -h, 0))
        value += s.integrate((1-u/k)*s.diff(f, u, 2), (u, 0, k))
        zero(value-diff, "tent weights")


def cone_and_chords():
    # For positive weights the pairwise Cauchy deficit has this square.
    zero((x*x+y*y)*(z*z+w*w)-(x*z+y*w)**2-(x*w-y*z)**2, "weighted cone")
    # B is the identity. A,C are rational hyperboloid points.
    a = s.Matrix([s.Rational(5, 4), s.Rational(3, 4), 0])
    b = s.Matrix([1, 0, 0])
    d = s.Matrix([s.Rational(13, 5), s.Rational(12, 5)*3/5, s.Rational(12, 5)*4/5])
    for point in (a, b, d):
        zero(inner(point, point)+1, "hyperboloid")
    X, Y, Z = -inner(a, b), -inner(b, d), -inner(a, d)
    W = x*(a-X*b)/h+y*(d-Y*b)/k
    zero(inner(W, W)-(X*X-1)*x*x/h**2-(Y*Y-1)*y*y/k**2
         -2*(X*Y-Z)*x*y/(h*k), "three traces")


def continuation():
    A, B = s.diag(2, s.Rational(1, 2)), I
    C = B*A.inv()*B
    for i in range(-4, 5):
        for j in range(-3, 4):
            U = s.Matrix([[1, i], [j, 1+i*j]])
            P, Q, R = [U.T*X*U for X in (A, B, C)]
            zero(Q*P.inv()*Q-R, "congruence")
            zero((P.inv()*Q).trace()-(Q.inv()*R).trace(), "equal steps")
    require(C != A, "continued versus returned")
    zero((B.inv()*C).trace()-(B.inv()*A).trace(), "same scalar length")


def controls():
    def reject(expr, name):
        return rejects(lambda: zero(expr, name), ArithmeticError, name)
    def check(F, turn, gap, width):
        require(F >= 0 and F**2 >= 4*turn**2+gap**2*width**2, "response")
    return [
        rejects(lambda: check(-1, 0, 0, 1), ArithmeticError, "squaring loses sign"),
        rejects(lambda: check(1, 1, 0, 1), ArithmeticError, "turn exceeds response"),
        rejects(lambda: check(2, 1, 1, 1), ArithmeticError, "gap omitted"),
        reject(s.diag(2, s.Rational(1, 2))**2-I, "return equals continuation"),
        reject(2*s.Rational(1, 4)-1, "wrong sharp turn coefficient"),
        reject((1/r-1/(2*r)), "absolute scale fixed by ratios"),
    ]


def samples():
    # A nontrivial vacuum with r ratios 2, speed 2, a proportional to r^(3/4).
    area = [1, 2, 4]
    readings = [r**2 for r in area]
    mass4 = [s.Rational(1, r**3) for r in area]
    zero(readings[2]*readings[0]-readings[1]**2, 'vacuum turn')
    zero(mass4[2]*mass4[0]-mass4[1]**2, 'vacuum response')
    return {"r": area, "Q11": readings, "m4_over_m1_fourth_power": str(mass4[2]),
            "vacuum_turn": "0", "vacuum_response": "0",
            "congruences_checked": 63}


if __name__ == "__main__":
    replay("H267", ("H266.md", "winding.tex", "H267.md", "verify_relation.py"),
           (lift, field_balance, separation, green, cone_and_chords, continuation),
           controls, samples)
