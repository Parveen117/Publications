"""Exact rational controls for H204's explicit Picard/spin enclosure."""

from fractions import Fraction as F

import sympy as sp


d, radius = F(1, 100000), F(1, 100)
M, K = 100, 12000
eta = d * K
assert eta == F(3, 25)
assert M * d + eta * radius < radius

# Conservative norm/differential ledger. The theorem proves each operator
# inequality; these exact arithmetic identities audit the propagated budget.
rho_u = 2 * 4
d_rho_u = 8 * 4 + 2 * 12
ginv_u = 2 * 4 * 2
d_ginv_u = 16 * 4 * 2 + 2 * 6 * 2 + 2 * 4 * 16
s_u = rho_u * 2 + 2 * ginv_u
d_s_u = d_rho_u * 2 + rho_u * 16 + 8 * ginv_u + 2 * d_ginv_u
assert (rho_u, d_rho_u, ginv_u, d_ginv_u, s_u, d_s_u) == (
    8, 56, 16, 280, 48, 928
)
d_maxwell = 4 + (20 * 2 + 2 * 4)
d_log = (12 * 4 + 4 * 6)
d_gram = 6 * 2 * 4 + 4 * 16 * 4 + 4 * 2 * 6
assert (d_maxwell, d_log, d_gram) == (52, 72, 352)
w, d_w = 6 + 16 + 32, d_maxwell + d_log + d_gram
cut, d_cut = w + 2, d_w + 4
phi_c, d_phi_c = cut, F(4 * cut + 2 * d_cut, 2)
phi_beta = F(2 * (2 * s_u), 2)
d_phi_beta = F(192 * (2 * s_u) + 2 * (2 * (d_s_u + s_u)), 2)
assert (w, d_w, cut, d_cut, phi_c, d_phi_c, phi_beta, d_phi_beta) == (
    54, 476, 56, 480, 56, 592, 96, 11168
)
assert max(phi_c, phi_beta) <= M
assert max(d_phi_c, d_phi_beta) <= K
assert M * d / (1 - eta) == F(1, 880)

# Exact corner spin for the selected a=b=1/4 source. J has 2-norm one.
a = b = sp.Rational(1, 4)
A = sp.diag(a, 0)
B = sp.Matrix([[0, b], [0, b]])
U, V = A + A.T, B + B.T
J = sp.Matrix([[0, -1], [1, 0]])
assert -(U * V - V * U) / 4 == J / 32

# H204.9 follows from the 76E bound on each G^-1 G_i and the 8
# uniform symbol bound. H204.10 is strict with a four-step Picard tail.
assert F(76 * 8 + 8 * 76, 2) == 608
E4 = F(1, 880) * eta**4
lower = F(1, 32) - 581 * d - 608 * E4
assert lower == F(1086969, 42968750)
assert lower > F(1, 40)
assert F(1, 32) - 581 * d - 608 * F(1, 880) * eta**3 < F(1, 40)

print("H204 rational Picard domain, derivative ledger and four-step spin margin: PASS")
