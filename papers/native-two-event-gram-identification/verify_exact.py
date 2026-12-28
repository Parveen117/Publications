"""Exact mixed jets, stencil, and analytic bounds for H214."""

from fractions import Fraction as F

import sympy as sp

from baseline_ledger import verify_baseline


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(item) == 0 for item in entries), value


P, z, Q, p, q, t, h, k = sp.symbols("P z Q p q t h k")
eye = sp.eye(2)
J = sp.Matrix([[P, z], [z, Q]])
s = sp.Matrix([p, q])
check_zero(J.subs({P: p**2, z: p * q, Q: q**2}) - s * s.T)


def mixed(g, u, v, a, b):
    inv = g.inv()
    lx, ly = sp.trace(inv * u) / 2, sp.trace(inv * v) / 2
    maxwell = -a * J * b.T - b * J * a.T + sp.trace(J * a.T * inv * b) * g
    w = maxwell - (lx * v + ly * u) / 2 + (u * inv * v + v * inv * u) / 2
    field = -((lx * eye - u * inv) * b + (ly * eye - v * inv) * a) / 2
    return w, field


cut_x = sp.diag(1, 0)
cut_y = sp.Matrix([[0, 1], [0, 1]])
u, v = cut_x + cut_x.T, cut_y + cut_y.T
a, b = sp.diag(1, 0), sp.diag(0, 1)
u_x, v_y = 2 * cut_x.T * cut_x, 2 * cut_y.T * cut_y
w, field = mixed(eye, u, v, a, b)
check_zero(w[0, 0] + 1)
check_zero(w[0, 1] - sp.Rational(1, 2) + z)
# Differentiate the extended system once in each axis direction,
# keeping its three parameters independent.
wx, _ = mixed(eye + t * u, u + t * u_x, v + t * w,
              a + t * a, b + t * field)
wy, _ = mixed(eye + t * v, u + t * w, v + t * v_y,
              a + t * field, b + t * b)
g_xxy = sp.factor(wx[0, 0].diff(t).subs(t, 0))
g_xyy = sp.factor(wy[0, 0].diff(t).subs(t, 0))
check_zero(g_xxy - (P - 3) / 2)
check_zero(g_xyy + (3 * z + Q) / 2)

x = sp.symbols("x")
gy_axis = (eye + x * cut_y).T * (eye + x * cut_y)
gx_axis = (eye + x * cut_x).T * (eye + x * cut_x)
check_zero(gy_axis[0, 0] - 1)
check_zero(gy_axis[0, 1] - x)
check_zero(gx_axis[0, 0] - (1 + x)**2)
check_zero(gx_axis[0, 1])
leading_w = 1 + w[0, 0] + h * (g_xxy + k * g_xyy) / 2
w1, w2 = leading_w.subs(k, 1), leading_w.subs(k, 2)
z_h = sp.Rational(1, 2) - w[0, 1]
check_zero(z_h - z)
check_zero(3 + 4 * (2 * w1 - w2) / h - P)
check_zero(4 * (w1 - w2) / h - 3 * z_h - Q)

# Weighted Picard ball: a unit perturbation has dG<=R and dA,dB<=1/2.
R = F(1, 64)
g, inv, d, field_cap, j = F(9, 8), F(8, 7), 4, F(3, 2), 4
trace = 2 * j * field_cap**2 * inv
w_cap = 2 * j * field_cap**2 + trace * g + 2 * inv * d**2
h_cap = 2 * inv * d * field_cap
assert w_cap < 78 and h_cap < 14
assert F(9, 2) * R + 3 * R**2 + 78 * R**2 < F(1, 8)
assert F(5, 2) + 4 * R + 78 * R < 4
assert 1 + R + h_cap * R < F(3, 2)
d_inv = inv**2 * R
d_ell = d_inv * d + inv
d_trace = 2 * j * (field_cap * inv + field_cap**2 * d_inv)
d_matter = 2 * j * field_cap + d_trace * g + trace * R
d_log = d_ell * d + inv * d
d_product = 2 * inv * d + d_inv * d**2
d_maxwell = (d_ell + inv + d * d_inv) * field_cap + inv * d
assert d_inv == F(1, 49) and d_ell == F(60, 49)
assert d_matter < 29 and d_log < F(19, 2) and d_product < F(19, 2)
assert d_matter + d_log + d_product < 48 and d_maxwell < 9
assert max(48 * R, 2 * 9 * R) == F(3, 4)
assert 4 * (2 + F(1, 2)) == 10
assert 4 * (1 + F(1, 2)) + 3 <= 10
assert 10 / (1 - F(1, 8)) == F(80, 7)
# One-event complex-square leading map, quotient endpoints and noise budget.
trace_xy = sp.trace(w)
trace_xxy = sp.trace(wx.diff(t).subs(t, 0))
trace_xyy = sp.trace(wy.diff(t).subs(t, 0))
check_zero(trace_xy + 2)
check_zero(trace_xxy)
check_zero(trace_xyy + 4 * z + 2)
density_jet = trace_xy + h * (trace_xxy + trace_xyy) / 2
current_z = -(1 + (density_jet + 2) / h) / 2
check_zero(4 * w1 / h + 3 + 3 * current_z - (P - Q))
check_zero(2 * current_z - 2 * z)
check_zero((p**2 - q**2)**2 + 4 * p**2 * q**2 - (p**2 + q**2)**2)
for pv, qv in [(0, 0), (1, 0), (0, -1), (1, -1), (-1, -1)]:
    s1, s2 = pv**2 - qv**2, 2 * pv * qv
    radius = sp.sqrt(s1**2 + s2**2)
    assert ((radius + s1) / 2, sp.Rational(s2, 2), (radius - s1) / 2) == (pv**2, pv*qv, qv**2)
assert F(5, 4) / 15 == F(1, 12)
delta_n, delta_j = sp.symbols("delta_n delta_j")
delta_u = 2 * (delta_n + sp.sqrt(2) * delta_j) - 3 * delta_n / 2
check_zero(delta_u - (delta_n / 2 + 2 * sp.sqrt(2) * delta_j))
assert F(5, 4) * F(12, 11) * (F(1, 2) + 2 * F(3, 2)) < 5
verify_baseline()
print("H214 exact: one-event native quotient inverse, calibration jets, degree-12")
print("ledger, uniform analytic, inverse and noise bounds at h <= 1/1000 pass.")
