"""Exact symbolic checks for the finite-native source-degree obstruction."""

import sympy as sp

a, b, p, q, u, v = sp.symbols("a b p q u v", real=True)
I = sp.eye(2)
L = sp.Matrix([[0, 1], [1, 0]])
A = sp.diag(1, 0)
B = sp.Matrix([[0, 1], [0, 1]])
Fuv = sp.Matrix(sp.symbols("f00 f01 f10 f11")).reshape(2, 2)
Huv = sp.Matrix(sp.symbols("h00 h01 h10 h11")).reshape(2, 2)
Kuv = sp.Matrix(sp.symbols("k00 k01 k10 k11")).reshape(2, 2)

# General affine continuation up to second order at the corner. The free
# mixed coordinate jets have no restrictions beyond affine source degree.
C = I + a * A * u + b * B * v + (Kuv + a * Fuv + b * Huv) * u * v
rho_uv = sp.expand(C.det()).diff(u, v).subs({u: 0, v: 0})
expected = a*b + sp.trace(Kuv) + a*sp.trace(Fuv) + b*sp.trace(Huv)
assert sp.expand(rho_uv - expected) == 0
contrast = sp.expand(rho_uv - rho_uv.subs(b, 0) - rho_uv.subs(a, 0)
                     + rho_uv.subs({a: 0, b: 0}))
assert contrast == a*b
a0, a1, b0, b1 = sp.symbols("a0 a1 b0 b1", nonzero=True, real=True)
rect = sp.expand(rho_uv.subs({a: a1, b: b1})
                 - rho_uv.subs({a: a1, b: b0})
                 - rho_uv.subs({a: a0, b: b1})
                 + rho_uv.subs({a: a0, b: b0}))
assert sp.factor(rect - (a1-a0)*(b1-b0)) == 0
J = sp.Matrix([[0, -1], [1, 0]])
Gu, Gv = 2*a*A, b*(B+B.T)
assert sp.expand(-(Gu*Gv-Gv*Gu)/4 - a*b*J/2) == sp.zeros(2)

X = -a*b*(I + (sp.Rational(1, 2) + p*q)*L)/2
assert sp.expand(sp.trace(X) + a*b) == 0
assert X.subs({p: 1, q: -sp.Rational(1, 2)}) == -a*b*I/2
assert sp.expand(sp.diff(X, a, b) + (I + (sp.Rational(1, 2) + p*q)*L)/2) == sp.zeros(2)
rect_X = (X.subs({a: a1, b: b1}) - X.subs({a: a1, b: b0})
          - X.subs({a: a0, b: b1}) + X.subs({a: a0, b: b0}))
assert sp.simplify(rect_X + (a1-a0)*(b1-b0)*(I + (sp.Rational(1, 2) + p*q)*L)/2) == sp.zeros(2)

r = (1-sp.cos(u))/2
s = (1-sp.cos(v))/2
cost = 2*(r+s)-r*s
assert sp.diff(cost, u, v).subs({u: 0, v: 0}) == 0
assert sp.diff(cost, u, u, v, v).subs({u: 0, v: 0}) == -sp.Rational(1, 4)
assert sp.expand(sp.series(sp.series(cost, u, 0, 3).removeO(), v, 0, 3).removeO()).coeff(u, 2).coeff(v, 2) == -sp.Rational(1, 16)
print("H200 source-degree and native mixed-phase identities: PASS")
