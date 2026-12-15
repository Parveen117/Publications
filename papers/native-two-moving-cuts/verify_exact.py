"""H246. Exact checks for two moving R36 cuts with Python 3.12 and SymPy."""

from collections import defaultdict

import sympy as s

if not __debug__:
    raise RuntimeError("Run with assertions enabled, without python -O.")

I = s.eye(2)
Z = s.diag(1, -1)
X = s.Matrix([[0, 1], [1, 0]])
J = Z * X
a, b = s.symbols("a b", real=True)
eta = s.symbols("eta", positive=True)
delta = b - a
c, w = s.cos(delta), s.sin(delta)


def zero(expr):
    values = list(expr) if isinstance(expr, s.MatrixBase) else [expr]
    for entry in values:
        assert s.trigsimp(s.expand_trig(entry), method="fu") == 0, entry


def cut(t):
    return (I + s.cos(t) * Z + s.sin(t) * X) / 2


def comm(A, B):
    return A * B - B * A


def response(t):
    return (2 * cut(t) - I) / s.sqrt(2)


def norm_sq(A):
    return s.trace(A.H * A)


def verify_response():
    P, Q = cut(a), cut(b)
    zero(P * P - P)
    zero(2 * response(a).H * response(b) - c * I - w * J)
    F = comm(response(a), response(b))
    zero(F - w * J)
    zero(F - 2 * comm(P, Q))
    zero(F.H * F - w**2 * I)
    zero(norm_sq(P.diff(a)) - s.Rational(1, 2))
    zero(P.diff(a) + comm(J, P) / 2)
    zero(comm(P.diff(a), P) + J/2)
    zero(2*s.trace(P*Q) - 1 - c)
    print("PASS R36 product, native curvature, cut inertia and angle generator")


def verify_cost():
    # Work in the moving reference's instantaneous frame. Only its relative
    # coordinate enters the potential. Differentiate both moving angles below.
    u = s.symbols("u", real=True)
    P = cut(u)
    controls = [X * Z, s.I * X, -s.I * Z]
    slopes = [comm(B, P) for B in controls]
    info = sum(weight * norm_sq(T) for weight, T in zip([1, 1, 2], slopes))
    curv = sum(weight * norm_sq(P * comm(slopes[i], slopes[j]) * P)
               for i, j, weight in [(0, 1, 1), (0, 2, 2), (1, 2, 2)]) / 2
    zero(info - (6 - 2*s.cos(u)**2))
    zero(curv - (4 - 2*s.cos(u)**2))
    V = 6 + 4*w**2
    zero((info+curv).subs(u,delta) - V)
    acc_a, acc_b = -2*V.diff(a), -2*V.diff(b)
    zero(acc_a - 16*c*w)
    zero(acc_b + acc_a)
    zero(-acc_a*J/2 + 8*c*comm(response(a), response(b)))
    ua, ub = s.symbols("ua ub", real=True)
    zero((ua*acc_a+ub*acc_b)/2 + ua*V.diff(a) + ub*V.diff(b))
    assert s.simplify(acc_a.subs({a:0,b:s.pi/4})) == 8
    assert s.simplify(acc_a.subs({a:0,b:s.pi/2})) == 0
    zero(acc_a.subs({a:0,b:s.pi/6}) - acc_a.subs({a:0,b:s.pi/3}))
    for angle,sign in [(s.pi/6,1),(5*s.pi/6,-1)]:
        zero(w.subs({a:0,b:angle})-s.Rational(1,2))
        zero(acc_a.subs({a:0,b:angle})-sign*4*s.sqrt(3))
    quartic = -2*(6+4*w**4).diff(a)
    zero(quartic.subs({a:0,b:s.pi/3})-3*quartic.subs({a:0,b:s.pi/6}))
    print("PASS information and induced costs, reciprocal forces, energy, 45-degree maximum and 90-degree null")
    lam = s.symbols("lam",real=True)
    T = (ua**2+ub**2+2*lam*ua*ub)/4
    inertia = s.hessian(T,(ua,ub))
    assert inertia.det() == (1-lam**2)/4
    zero(inertia*s.Matrix([acc_a,-acc_a])/(1-lam)+s.Matrix([V.diff(a),V.diff(b)]))
    zero(acc_a * T.subs(ub,0).diff(ua,2) + V.diff(a))
    print("PASS equal curvature with opposite acceleration, quartic alternative and free/held inertia test")


def inner(x, y):
    return s.simplify(sum(s.conjugate(v)*y.get(i,0) for i,v in x.items()))


def H(state):
    # No Fourier cut-off. On finitely supported inputs each H application
    # fills only the diagonal and the two exact neighbouring harmonics.
    out = defaultdict(lambda:s.Integer(0))
    for (n,m),v in state.items():
        out[n,m] += (eta**2*(n*n+m*m)+8)*v
        out[n-2,m+2] -= v
        out[n+2,m-2] -= v
    return dict(out)


def momentum(state, arm):
    return {i:eta*i[arm]*v for i,v in state.items()}


def shift(state, k):
    return {(n-k,m+k):v for (n,m),v in state.items()}


def verify_quantum():
    for sign in [1,-1]:
        psi = {(1,-1):1/s.sqrt(2),(-1,1):-sign*s.I/s.sqrt(2)}
        # Swapping the two cuts reverses the phase label up to a scalar.
        opposite = {(1,-1):1/s.sqrt(2),(-1,1):sign*s.I/s.sqrt(2)}
        swap = lambda state: {(m,n):v for (n,m),v in state.items()}
        assert swap(psi) == {i:-sign*s.I*v for i,v in opposite.items()}
        hp = H(psi)
        assert swap(hp) == H(swap(psi))
        mu = inner(psi,hp)
        assert mu == 2*eta**2+8
        assert s.simplify(inner(hp,hp)-mu**2)==2
        assert inner(psi,shift(psi,1))==0
        assert inner(psi,shift(psi,2))==sign*s.I/2
        assert all(n+m==0 for n,m in hp)
        for arm in (0,1):
            assert inner(psi,momentum(psi,arm))==0
            rate = s.I*(inner(hp,momentum(psi,arm))-inner(momentum(psi,arm),hp))/eta
            assert s.simplify(rate - (1-2*arm)*2*sign)==0
    assert s.simplify(2/s.Integer(8)-4*s.sqrt(2)/64)==(4-s.sqrt(2))/16
    print("PASS two quantum phases, equal first harmonic, exact energy variance and opposite transfer slopes")


if __name__ == "__main__":
    verify_response()
    verify_cost()
    verify_quantum()
