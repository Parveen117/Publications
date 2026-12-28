"""Exact controls for H218's signed block, budgets and finite support."""

from fractions import Fraction as F
from math import ceil, floor

import sympy as sp

from signed_block import I16, product, signed_block


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.expand(entry) == 0 for entry in entries), value


check_zero(signed_block(1, 1) - I16)
# cos(q)=24/25, sin(q)=7/25 gives a nontrivial rational phase and q<1/2.
phase = (24 + 7*sp.I)/25
Z = signed_block(phase, 1)
ell = 1 - sp.Rational(24, 25)
check_zero(product(Z.conjugate().T, Z) - I16)
check_zero(Z + Z.conjugate().T - (2-ell)*I16)
# Trace uses both rank-eight phase branches. This tests the actual
# signed block at nonzero phase for 3 steps, not a continuum operator.
expected_trace = 16 * sp.chebyshevt(3, 1-ell/2)
check_zero(sp.trace(product(Z, Z, Z)) - expected_trace)
# Rational comparison: cos(1/2) <= 1-1/8+1/384 < 24/25,
# so arccos(24/25)<1/2, inside R35.12's small-phase region.
assert 1 - F(1, 8) + F(1, 384) < F(24, 25)

# Polarization reconstruction, exact squared-norm identity and support.
z, w = sp.symbols("z w")
a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)
dplus, dminus = sp.Matrix([a1, a2]), sp.Matrix([b1, b2])
D = sp.Matrix.hstack(dplus, dminus)
N = 4
B = N + 2
for n in range(1, B+1):
    for m in range(1, B+1):
        lifts = []
        for sign in (-1, 1):
            ratio = sp.sqrt(sp.Rational(n, m))
            lifts.append(sp.Matrix.hstack(dplus + sign*ratio*dminus,
                                          dminus + sign*dplus/ratio)/2)
        check_zero(lifts[0] + lifts[1] - D)
        squared = 2 * sum(sp.trace(mat.T*mat) for mat in lifts)
        check_zero(squared - (1+sp.Rational(m, n))*dplus.dot(dplus)
                   - (1+sp.Rational(n, m))*dminus.dot(dminus))
        assert abs(m-n) + 2*sp.sqrt(m*n) <= 3*B
for i in range(N+1):
    for j in range(N+1):
        poly = sp.Poly(z*w*(z-1)**(i+1)*(w-1)**(j+1), z, w)
        assert sum(abs(c) for c in poly.coeffs()) == 2**(i+j+2)
        assert all(1 <= n <= B and 1 <= m <= B for n, m in poly.monoms())

# Rational upper rounding of A_N gives an admissible spacing. The
# exact number of sites need not be allocated to verify the count.
R, theta, M, T, X = F(1, 2), F(1, 3), F(1, 2), F(2, 3), F(1, 8)
kappa = 3*B
sN = sum((2/R)**i for i in range(N+1))
amp = 5 + 8*M*ceil(sp.sqrt(1+B))*sN**2  # H199 |a|,|b|<1/2
coefficient = 89*T*kappa**2 + F(3, 2)*kappa
eps = min(F(1, 2*kappa), theta**(N+1)/((1+amp)*(1+coefficient)))
assert eps*kappa <= F(1, 2)
assert eps*amp*coefficient < theta**(N+1)
J, L = floor(T/eps), ceil(X/eps)
sites = (2*(L+J)+1)*(2*J+1)
mesh = theta**(N+1)/(2*ceil(sp.sqrt(sites)))
assert 4*mesh**2*sites <= theta**(2*(N+1))
assert floor(T/eps)*eps <= T < (floor(T/eps)+1)*eps

# Exhaust the unwrapped one-block stencil backwards for a small family
# of outputs. Its closure equals the stated rectangle at maximum time.
small_L, small_J = 2, 3
ancestors = {(x, 0) for x in range(-small_L, small_L+1)}
for _ in range(small_J):
    ancestors = {(x+dx, y+dy) for x, y in ancestors
                 for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
rectangle = {(x, y) for x in range(-small_L-small_J, small_L+small_J+1)
             for y in range(-small_J, small_J+1)}
assert ancestors == rectangle

print("H218 exact: nonzero-phase signed block and 3-step trace, amplitudes,")
print("rounding budget and finite backward support controls pass.")
