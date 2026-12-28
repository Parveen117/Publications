"""Exact controls for H187's spin/shape hyperbolic area identity."""

import sympy as sp


chi = sp.symbols("chi", real=True)
v = sp.symbols("v", positive=True)
a, b = sp.symbols("a b", real=True)
S = sp.Matrix([[1, chi], [chi, chi**2 + v**2]]) / v
I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])

assert sp.simplify(S.det() - 1) == 0
Wchi = sp.simplify(S.inv() * S.diff(chi))
Wv = sp.simplify(S.inv() * S.diff(v))
metric = sp.Matrix(
    [
        [sp.trace(Wchi * Wchi) / 2, sp.trace(Wchi * Wv) / 2],
        [sp.trace(Wv * Wchi) / 2, sp.trace(Wv * Wv) / 2],
    ]
)
assert sp.simplify(metric - I / v**2) == sp.zeros(2)
assert sp.simplify(sp.sqrt(metric.det()) - 1 / v**2) == 0

JS = sp.simplify(S.inv() * J)
assert sp.simplify(JS * JS + I) == sp.zeros(2)
F = sp.simplify(-(Wchi * Wv - Wv * Wchi) / 4)
assert sp.simplify(F - JS / (2 * v**2)) == sp.zeros(2)
f = sp.simplify(-sp.trace(JS * F) / 2)
assert sp.simplify(f - 1 / (2 * v**2)) == 0
assert sp.simplify(F.subs({chi: sp.Rational(2, 3), v: sp.Rational(5, 4)})
                   - (JS / (2 * v**2)).subs(
                       {chi: sp.Rational(2, 3), v: sp.Rational(5, 4)}
                   )) == sp.zeros(2)
print("Hyperbolic metric, orientation, nonidentity SO(2) curvature: passed")

# Positive transverse conformal scale rho=e^(a chi+b v) changes only
# the scalar parts of the two logarithmic rates.
rho = sp.exp(a * chi + b * v)
G = sp.simplify(rho * S)
Gchi = sp.simplify(G.inv() * G.diff(chi))
Gv = sp.simplify(G.inv() * G.diff(v))
assert sp.simplify(Gchi - Wchi - a * I) == sp.zeros(2)
assert sp.simplify(Gv - Wv - b * I) == sp.zeros(2)
assert sp.simplify(-(Gchi * Gv - Gv * Gchi) / 4 - F) == sp.zeros(2)
assert sp.simplify(rho * G.inv() * J - JS) == sp.zeros(2)
print("Conformal area-rate cancellation with two independent gradients: passed")

# Finite positive rectangle in the upper half-plane.
x0, x1 = sp.symbols("x0 x1", real=True)
v0, v1 = sp.symbols("v0 v1", positive=True)
area = sp.integrate(1 / v**2, (v, v0, v1)) * (x1 - x0)
angle = sp.simplify(-area / 2)
assert sp.simplify(
    angle + (x1 - x0) * (1 / v0 - 1 / v1) / 2
) == 0
assert angle.subs(
    {x0: -sp.Rational(1, 3), x1: sp.Rational(2, 3), v0: 1, v1: 2}
) == -sp.Rational(1, 4)
primitive = sp.diff(1 / v, v)
assert sp.simplify(-primitive - 1 / v**2) == 0
print("Finite rectangle angle, Stokes primitive and orientation: passed")

# Exactly constrained H170 opposite-spin initial shape jets at x=0.
beta = eta = sp.Rational(1, 4)
for sign in (-1, 1):
    Wn, Ws = sign * 4 * beta * K, eta * L
    signed_area = sign * 4 * beta * eta
    assert sp.simplify(
        -sp.trace(J * (-(Wn * Ws - Ws * Wn) / 4)) / 2
        - signed_area / 2
    ) == 0
    assert signed_area == sign * sp.Rational(1, 4)
print("H170 opposite signed shape-area rates and spin ±1/8: passed")
