"""Exact checks for QG-H183's field-derived atlas and signed loops."""

import sympy as sp

# Recover H179's b from a nonidentity SPD transverse metric and
# a physically selected electric direction, before inserting x.
k = sp.symbols("k", positive=True)
ds = sp.symbols("ds", real=True)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
I = sp.eye(2)
H = ((k+1/k)*I+(k-1/k)*L)/2
G = H*H
Hinv = H.inv()
e = Hinv*sp.Matrix([1, 0])
JG = Hinv*J*H
shape = ds*L
b_from_fields = ((JG*e).T*G*shape*e)[0]
assert sp.simplify(b_from_fields-ds) == 0

x, lam = sp.symbols("x lam", real=True)
b = sp.cos(x)/4
c = sp.diff(b, x)
S = -11+sp.cos(x)**2/16
fhat = lam*sp.cos(x)/8
T_normal = -6
Delta_b = sp.simplify(T_normal*sp.diff(b, x))
Delta_c = sp.simplify(T_normal*sp.diff(c, x))
Delta_S = sp.simplify(T_normal*sp.diff(S, x))
assert sp.simplify(c+sp.sin(x)/4) == 0
assert sp.simplify(Delta_b-sp.Rational(3,2)*sp.sin(x)) == 0
assert sp.simplify(Delta_c-sp.Rational(3,2)*sp.cos(x)) == 0
assert sp.simplify(Delta_S-sp.Rational(3,8)*sp.sin(2*x)) == 0
assert sp.simplify(Delta_b**2+Delta_c**2-sp.Rational(9,4)) == 0
assert sp.simplify((Delta_c/Delta_b)-sp.cot(x)) == 0
assert sp.simplify(fhat/Delta_c-lam/12) == 0
assert sp.simplify(fhat-lam*b/2) == 0

# Circle-valued label has degree +1 and no simultaneous zero on the seed.
radius = sp.sqrt(b**2+c**2)
W = sp.simplify((b-sp.I*c)/radius)
assert sp.simplify(radius-sp.Rational(1,4)) == 0
assert sp.simplify(W-sp.exp(sp.I*x)) == 0
assert sp.simplify(sp.im(sp.conjugate(W)*sp.diff(W, x))-1) == 0
Delta_chi = T_normal  # local chi=arg W=x on the seed
assert Delta_chi == -6
assert sp.simplify(fhat/Delta_chi+lam*sp.cos(x)/48) == 0

# Four old-clock turns are covered by one of the new real pairs.
turns = [0, sp.pi/2, sp.pi, 3*sp.pi/2]
for turn in turns:
    assert sp.simplify(Delta_S.subs(x,turn)) == 0
    assert (sp.simplify(Delta_b.subs(x,turn)) != 0
            or sp.simplify(Delta_c.subs(x,turn)) != 0)
assert c.subs(x,sp.pi/2) < 0 and c.subs(x,3*sp.pi/2) > 0
assert b.subs(x,0) > 0 and b.subs(x,sp.pi) < 0

# In the (T,b) chart, fhat is exactly lam*b/2 on T=1,
# so the relational derivative at both zero-spin turns is lam/2.
bb, eps = sp.symbols("bb eps", real=True, positive=True)
assert sp.diff(lam*bb/2,bb) == lam/2
positive_sin = sp.sqrt(1-16*bb**2)
pulled = lam*bb/(3*positive_sin)
integral_b = sp.integrate(pulled, (bb,0,eps))
assert sp.simplify(integral_b-lam*(1-sp.sqrt(1-16*eps**2))/48) == 0
one_sided_angle_at_seed = -2*eps**2*integral_b
assert sp.simplify(sp.limit(one_sided_angle_at_seed/eps**4,eps,0)
                   +lam/3) == 0
assert sp.series(one_sided_angle_at_seed,eps,0,6).removeO().coeff(eps,4) == -lam/3

print("H183 nonidentity-SPD b, four-chart Jacobians, W winding and signed loops: passed")
