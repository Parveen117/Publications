"""Exact R35 dispersion and closed-form controls for H221."""

import sympy as sp


x, y, t = sp.symbols("x y t", positive=True)
ell = 2 * (x + y) - x * y
assert sp.expand(4 - ell - (2-x) * (2-y)) == 0
vx2 = (2-y)**2 * x * (1-x) / (ell * (4-ell))
vy2 = (2-x)**2 * y * (1-y) / (ell * (4-ell))
assert sp.factor(vx2 - x*(1-x)*(2-y)/((2-x)*ell)) == 0
assert sp.factor(vx2.subs(y, 0) - (1-x)/(2-x)) == 0
# R35.11 decomposes the strict cone margin before division by ell(4-ell).
margin = (sp.Rational(1, 2) - vx2 - vy2) * ell * (4-ell)
expected = (2*x**2*(1-y) + 2*y**2*(1-x)
            + x*y*(2-x-y) + sp.Rational(3, 2)*x**2*y**2)
assert sp.factor(margin - expected) == 0

# At (pi,pi) both sine factors vanish. The derivative of the sine alone
# survives on the corresponding diagonal of the velocity Jacobian.
dx = -(2-y)/(2*sp.sqrt(ell*(4-ell)))
dy = -(2-x)/(2*sp.sqrt(ell*(4-ell)))
jac = sp.diag(dx, dy).subs({x: 1, y: 1})
assert jac == -sp.eye(2)/(2*sp.sqrt(3))
assert jac.det() == sp.Rational(1, 12)

# Conditional arcsine average in the second phase variable.
den = 2*x + (2-x)*y
assert sp.factor((2-y)/den + 1/(2-x) - 4/((2-x)*den)) == 0
a, b = sp.symbols("a b", positive=True)
# y=t²/(1+t²) sends its probability density to 2 dt/(pi*(1+t²)).
transformed = 2/(sp.pi*(1+t**2)) / (a+b*t**2/(1+t**2))
primitive = 2*sp.atan(t*sp.sqrt((a+b)/a))/(sp.pi*sp.sqrt(a*(a+b)))
assert sp.simplify(sp.diff(primitive, t) - transformed) == 0
assert sp.simplify(sp.limit(primitive, t, sp.oo) - 1/sp.sqrt(a*(a+b))) == 0

# E[1/(u-x)] and its u-derivative at u=2.
u = sp.symbols("u", positive=True)
resolvent = 1/sp.sqrt(u*(u-1))
one = resolvent.subs(u, 2)
two = -resolvent.diff(u).subs(u, 2)
second = -1 + 3*one - 2*two
assert sp.simplify(second - (-1+3/(2*sp.sqrt(2)) )) == 0
assert sp.factor(x*(1-x)/(2-x)**2 + 1 - 3/(2-x) + 2/(2-x)**2) == 0

# For t=sqrt((1-x)/(2+x)) the first integral becomes rational.
x_of_t = (1-2*t**2)/(1+t**2)
assert sp.factor((1-x_of_t)/(2+x_of_t) - t**2) == 0
assert sp.factor(-sp.diff(x_of_t, t)*t/(2-x_of_t)**2
                 - 6*t**2/(1+4*t**2)**2) == 0
J = (sp.atan(2*t) - 2*t/(1+4*t**2))/16
assert sp.simplify(J.diff(t) - t**2/(1+4*t**2)**2) == 0
first = 24 * (J.subs(t,1/sp.sqrt(2)) - J.subs(t,0)) / (sp.pi*sp.sqrt(2))
radial = 2 - 3/sp.sqrt(2) - 1/sp.pi + 3*sp.atan(sp.sqrt(2))/(sp.sqrt(2)*sp.pi)
assert sp.simplify(2*(first-second) - radial) == 0

print("H221 exact band, disk Jacobian, arcsine integrals and packet moment pass.")
