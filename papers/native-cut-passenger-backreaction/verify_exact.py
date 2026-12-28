"""H249. Terminal binary response and the energy of a coherent passenger."""

import sys

import sympy as sp


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")

d, f, nu = sp.symbols("delta other_delta visibility", real=True)
eta, kappa = sp.symbols("eta kappa", positive=True)
c, w = sp.cos(d), sp.sin(d)
phi = sp.Matrix([c, w])
X = sp.Matrix([[0, 1], [1, 0]])
yes = (sp.eye(2)+X)/2


def check(x):
    for v in (list(x) if isinstance(x, sp.MatrixBase) else [x]):
        y = sp.trigsimp(sp.simplify(v), method="fu")
        assert y == 0, (v, y)


def mean(x):
    return sp.integrate(x, (d, 0, 2*sp.pi))/(2*sp.pi)


def terminal_response():
    check(phi.dot(phi)-1)
    probe = (phi.T*yes*phi)[0]
    check(probe-(1+sp.sin(2*d))/2)
    check(sp.diff(4*kappa*w**2, d)-4*kappa*(2*probe-1))
    for sign in (1, -1):
        psi = (sp.exp(-sp.I*d)-sign*sp.I*sp.exp(sp.I*d))/sp.sqrt(2)
        check(sp.expand_complex(psi)-(1-sp.I*sign)*(c+sign*w)/sp.sqrt(2))
        rho = (c+sign*w)**2
        check(mean(rho)-1)
        check(mean(rho*probe)-sp.Rational(2+sign, 4))
        check(mean(rho*w**2)-sp.Rational(1, 2))
        check(mean(rho*sp.diff(4*kappa*w**2, d))-2*sign*kappa)
        check(mean(rho*(1+nu*sp.sin(2*d))/2)-sp.Rational(1,2)-sign*nu/4)
    print("PASS H249 terminal response, both phase preparations and transfer signs")


def backreaction():
    check(phi.dot(phi.subs(d, f))-sp.cos(d-f))
    check(phi.dot(phi.diff(d)))
    check(phi.diff(d).dot(phi.diff(d))-1)
    # Multiplication by exp(i*j*(b-a)) shifts both labels oppositely.
    n, m, j = sp.symbols("n m j", integer=True)
    check((n-j)+(m+j)-(n+m))
    a, b = eta*n, eta*m
    for axis, step in [(a, -eta), (b, eta)]:
        check(((axis+step)+(axis-step))/2-axis)
        check(((axis+step)**2+(axis-step)**2)/2-axis**2-eta**2)
    check(((a-eta)*(b+eta)+(a+eta)*(b-eta))/2-a*b+eta**2)
    for sign in (1,-1):
        u = c+sign*w
        out = (phi*u).diff(d)
        check(2*eta**2*mean(out.dot(out)-sp.diff(u,d)**2)-2*eta**2)
    print("PASS H249 shift mixture, total momentum and kinetic energy increment")


def visibility_cost():
    # Compare the two-branch square-root passenger with the derivative bound.
    p, dp = sp.symbols("p dp", positive=True)
    meter = sp.Matrix([sp.sqrt(p), sp.sqrt(1-p)])
    slope = meter.diff(p)*dp
    check(meter.dot(slope))
    check(slope.dot(slope)-dp**2/(4*p*(1-p)))
    prob = (1+nu*sp.sin(2*d))/2
    g = nu**2*sp.cos(2*d)**2/(1-nu**2*sp.sin(2*d)**2)
    check(sp.diff(prob,d)**2-4*prob*(1-prob)*g)
    check(g-1+(1-nu**2)/(1-nu**2*sp.sin(2*d)**2))
    check(g.subs(d,d+sp.pi/2)-g)
    check(sp.sin(2*(d+sp.pi/2))+sp.sin(2*d))
    # The quadrant integral uses t=tan(2*delta) and r=sqrt(1-nu^2)>0.
    t, r = sp.symbols("t r", positive=True)
    integrand = 1/((1+t**2)*(1-(1-r**2)*t**2/(1+t**2)))
    primitive = sp.atan(r*t)/r
    check(integrand-sp.diff(primitive,t))
    normal_mean = 2*sp.limit(primitive,t,sp.oo)/sp.pi
    check(1-r**2*normal_mean-(1-r))
    check(2*eta**2*(1-r).subs(r, sp.Rational(4,5))-2*eta**2/5)
    check(2*eta**2*(1-r).subs(r, 1))
    check(2*eta**2*(1-r).subs(r, 0)-2*eta**2)
    print("PASS H249 visibility bound, attaining derivative and sharp mean formula")


def sequential_control():
    r = sp.symbols("r", real=True)
    alpha, beta = sp.symbols("alpha beta", positive=True)
    observer = sp.zeros(4)
    for i, j in [(0, 2), (1, 3)]:
        observer[i, j] = observer[j, i] = 1
    effect = (sp.eye(4)+observer)/2
    check(effect**2-effect)
    source = sp.Matrix([alpha, beta*sp.cos(2*d), beta*sp.sin(2*d), 0])
    check(source.dot(source)-alpha**2-beta**2)
    check(source.dot(observer*source)-2*alpha*beta*sp.sin(2*d))
    check(source.diff(d).dot(source.diff(d))-4*beta**2)
    check(4*((1+r)/2)*((1-r)/2)-(1-r**2))
    lower = eta**2*(1-r**2+1-r)
    upper = 8*eta**2*(1-r)/2
    check(lower-2*eta**2*(1-r)-eta**2*r*(1-r))
    check(lower.subs(r, sp.Rational(4,5))-14*eta**2/25)
    check(upper.subs(r, sp.Rational(4,5))-4*eta**2/5)
    check(lower.subs(r,0)-2*eta**2)
    check(lower.subs(r,1))
    print("PASS H249 sequential penalty, doubled angles and attainable upper bound")


if __name__ == "__main__":
    terminal_response()
    backreaction()
    visibility_cost()
    sequential_control()
