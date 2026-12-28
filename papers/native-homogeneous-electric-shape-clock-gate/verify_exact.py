"""Exact symbolic controls for QG-H184's fixed-electric-flux sector."""

import sympy as sp


pa, pb = sp.symbols("p_alpha p_beta", real=True)
kappa, e2, hbar = sp.symbols("kappa e2 hbar", positive=True)
alpha, beta = sp.symbols("alpha beta", real=True)
u = 2 * (alpha + beta) / 3
v = (2 * alpha - beta) / 3
assert sp.simplify(u / 2 + v - alpha) == 0
assert sp.simplify(u - v - beta) == 0
pu = pa / 2 + pb
pv = pa - pb
shape_kin = sp.symbols("shape_kin")
kin = sp.Rational(1, 2) * pu**2 - pu * pv + shape_kin
assert sp.expand(kin + 3 * pa**2 / 8 - 3 * pb**2 / 2 - shape_kin) == 0
print("Canonical volume/anisotropy change and H170 kinetic factors: passed")

x = sp.symbols("x", real=True)
y = sp.symbols("y", positive=True)
p1, p2 = sp.symbols("p1 p2", real=True)
S = sp.Matrix([[1, x], [x, x**2 + y**2]]) / y
pi = sp.Matrix([p1, p2])
assert sp.simplify(S.det() - 1) == 0
quad = sp.expand((pi.T * S * pi)[0])
positive_sum = ((p1 + x * p2) ** 2 + y**2 * p2**2) / y
assert sp.simplify(quad - positive_sum) == 0
rho = sp.exp(v)
source_h = e2 * rho * quad / 4 / kappa
source_c = sp.simplify(sp.Rational(8, 3) * source_h)
expected = 2 * e2 * sp.exp((2 * alpha - beta) / 3) * quad / (3 * kappa)
assert sp.simplify(source_c - expected) == 0
W = 2 * e2 * sp.exp(-beta / 3) * quad / (3 * kappa * hbar**2)
assert sp.simplify(sp.diff(sp.exp(2 * alpha / 3) * W, alpha)
                   - sp.Rational(2, 3) * sp.exp(2 * alpha / 3) * W) == 0
assert sp.simplify(source_c / hbar**2 - sp.exp(2 * alpha / 3) * W) == 0
print("Positive electric shape potential and clock form derivative: passed")

R = sp.Matrix([[1, 1], [0, 1]])
pi_new = R.inv() * pi
S_new = R.T * S * R
assert sp.simplify((pi_new.T * S_new * pi_new)[0] - quad) == 0
assert pi_new != pi
assert R.det() == 1
assert (R.inv() * sp.Matrix([0, 1])) == sp.Matrix([-1, 1])
print("Joint modular metric/flux covariance and fixed-flux obstruction: passed")

alpha0 = sp.symbols("alpha0", real=True)
residual = sp.exp(2 * alpha / 3) - sp.exp(2 * alpha0 / 3)
assert sp.simplify(residual.subs(alpha, alpha0)) == 0
assert sp.simplify(sp.diff(residual, alpha) - 2 * sp.exp(2 * alpha / 3) / 3) == 0
print("Stationary-generator residual coefficient: passed")
