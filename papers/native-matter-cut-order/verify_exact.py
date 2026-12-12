"""H250. Exact channel, recoil and short-clock coefficient checks."""

import sys

import sympy as s


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")

I = s.I
d, a, t, x, b = s.symbols("delta a theta x beta", real=True)
J = s.Matrix([[0, -1], [1, 0]])
Z = s.diag(1, -1)
X = s.Matrix([[0, 1], [1, 0]])
D = s.sqrt(2)*s.Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
L = s.diag(2, 0, -2)
flip = s.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])


def check(expr):
    for v in (list(expr) if isinstance(expr, s.MatrixBase) else [expr]):
        assert s.trigsimp(s.simplify(v), method="fu") == 0, v


def H(u):
    return s.cos(u)*Z + s.sin(u)*X


def R(u):
    return s.cos(u)*s.eye(2) + s.sin(u)*J


def state(sign):
    return s.Matrix([s.exp(-2*I*sign*d)/2, 1/s.sqrt(2), s.exp(2*I*sign*d)/2])


def writing():
    check(R(t)*H(a)*R(-t)-H(a+2*t))
    check(H(a+d)*H(a)-R(d))
    check(H(a)*H(a+d)-R(-d))
    check(Z*X+J)
    circular = s.Matrix([[1, 1], [I, -I]])/s.sqrt(2)
    check(circular.H*(I*J)*circular-s.diag(1, -1))
    check(circular.H*Z*circular-X)
    for sign in (-1, 1):
        v, w = circular.H*R(sign*d)[:, 0]
        pair = s.Matrix([v*v, s.sqrt(2)*v*w, w*w])
        check((pair-state(sign)).applyfunc(s.expand_complex))
    check(s.expand_complex((state(-1).H*state(1))[0])-s.cos(2*d)**2)


def marginals():
    # Angular modes label the shape rows. Columns label helicities.
    # The shared radial envelope factors out.
    for sign in (-1, 1):
        coefficients = s.diag(*state(sign))
        check(coefficients*coefficients.H-s.diag(1, 2, 1)/4)
        check(coefficients.H*coefficients-s.diag(1, 2, 1)/4)
        check(flip*state(sign)-state(-sign))
    rho = [state(k)*state(k).H for k in (-1, 1)]
    diff = (rho[1]-rho[0]).subs(d, s.pi/4)
    mid = s.diag(0, 1, 0)
    rest = s.eye(3)-mid
    assert diff != s.zeros(3)
    check(mid*diff*mid+rest*diff*rest)
    check((rho[1]-rho[0]).diagonal())
    check(flip*L*flip+L)
    check(flip*D*flip-D)
    check(flip*L**2*flip-L**2)
    assert flip*s.diag(1, 0, 0)*flip == s.diag(0, 0, 1)


def slopes():
    v0, v1, eta = s.symbols("v0 v1 eta", real=True)
    A = s.diag(v0, v1, v0)+b*x*D
    for sign in (-1, 1):
        f = state(sign)
        rho_dot = -I*(A*f*f.H-f*f.H*A)
        slope = sign*b*x*s.sin(2*d)
        check((rho_dot.diagonal()-s.Matrix([[slope, 0, -slope]])).applyfunc(s.expand_complex))
        check(s.expand_complex(s.trace(-eta*L*rho_dot/2))+2*eta*slope)
    # Symmetric x packet about 1, beta=1/2, delta=pi/4.
    u = s.Symbol("u", real=True)
    slope = b*x*s.sin(2*d)
    example = slope.subs({x: 1+u, d: s.pi/4, b: s.Rational(1, 2)})
    check((example+example.subs(u, -u))/2-s.Rational(1, 2))
    check(state(1).subs(d, s.pi/2)-state(-1).subs(d, s.pi/2))
    for angle, ratio in [(0, 0), (s.pi/6, s.sqrt(3)/2), (s.pi/4, 1),
                         (s.pi/2, 0), (5*s.pi/6, -s.sqrt(3)/2)]:
        check(s.sin(2*angle)-ratio)


def drift():
    r, alpha, m, k, p, v0, v1 = s.symbols("r alpha m k p v0 v1", real=True)
    g = s.Function("g", real=True)(r)
    theta = s.Function("theta", real=True)(r)
    # Strip off exp(i theta) from K(exp(i theta) f) exactly.
    q = theta.diff(r)
    y = s.sinh(r)
    z = y**2

    def kinetic(f):
        return -alpha*(f.diff(r, 2)+2*I*q*f.diff(r)+(I*q.diff(r)-q**2)*f
                       + s.coth(r)*(f.diff(r)+I*q*f))

    a1 = -I*m*y*g
    a2 = -(kinetic(m*y*g)+v1*m*y*g+m*y*(kinetic(g)+v0*g)+I*m*y*g)/2
    real_jets = {f.diff(r, j): s.Symbol(f"jet{i}_{j}", real=True)
                 for i, f in enumerate((g, theta)) for j in (1, 2)}
    product = (s.conjugate(a1)*a2).xreplace(real_jets)
    cubic = s.expand(2*s.re(product)).xreplace({v: k for k, v in real_jets.items()})
    check(s.conjugate(a1)*a1-m**2*z*g**2)
    # Compare densities before integration. The difference is an exact derivative.
    j = 2*alpha*g**2*q
    target = m**2*(z*g**2+z.diff(r)*j/2)
    residual = y*(cubic-target)+m**2*(y*z*j).diff(r)
    check(s.expand(residual.subs(s.coth(r), s.cosh(r)/y)))
    check(target.subs(q, p)-target.subs(q, -p)-4*m**2*alpha*p*y*s.cosh(r)*g**2)
    spin = -2*s.pi*k*(s.cosh(r)-1)
    check(z.diff(r)/2+s.cosh(r)*spin.diff(r)/(2*s.pi*k))


if __name__ == "__main__":
    for test in (writing, marginals, slopes, drift):
        test()
        print("PASS H250", test.__name__)
