"""Exact symbolic axis reductions and controls for H210."""

from fractions import Fraction

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(entry) == 0 for entry in entries), value


def mixed_equations(gram, gx, gy, f, k):
    """H199 expressed in the Gram and normalized Maxwell variables."""
    inv = gram.inv()
    lx = sp.trace(inv * gx) / 2
    ly = sp.trace(inv * gy) / 2
    gxy = (
        -f * k.T - k * f.T + (f.T * inv * k)[0] * gram
        - (lx * gy + ly * gx) / 2
        + (gx * inv * gy + gy * inv * gx) / 2
    )
    potxy = -((lx * sp.eye(2) - gx * inv) * k
              + (ly * sp.eye(2) - gy * inv) * f) / 2
    return gxy, potxy


r = sp.symbols("r", positive=True)
p, q, H, B, k1, k2 = sp.symbols("p q H B k1 k2", real=True)
eye = sp.eye(2)
gram = sp.diag(r**2, 1)
# trace(Gram^{-1} V)=2/r fixes V22.
v = sp.Matrix([[r * (H + 1), B], [B, (1 - H) / r]])
f = sp.Matrix([p * r, 0])
k = sp.Matrix([k1, k2])
v_prime, k_prime = mixed_equations(gram, gram.diff(r), v, f, k)
h_prime = v_prime[0, 0] / r - v[0, 0] / r**2
b_prime = v_prime[0, 1]
check_zero(h_prime - (H - 1) / (2 * r) + p * k1)
check_zero(k_prime[0] - k1 / (2 * r) - p * H / 2)
check_zero(b_prime - B / (2 * r) + p * r * k2)
check_zero(k_prime[1] + k2 / (2 * r) - p * B / (2 * r))
check_zero(v_prime[1, 1] + h_prime / r + (1 - H) / r**2)

nu = p / sp.sqrt(2)
w = (H + sp.I * sp.sqrt(2) * k1) / sp.sqrt(r)
w_prime = w.diff(r) + w.diff(H) * h_prime + w.diff(k1) * k_prime[0]
check_zero(w_prime - sp.I * nu * w + 1 / (2 * r**sp.Rational(3, 2)))
w_vac = -2 + 1 / sp.sqrt(r)
check_zero(w_vac.subs(r, 1) + 1)
check_zero(w_vac.diff(r) + 1 / (2 * r**sp.Rational(3, 2)))
baseline = r * (1 + sp.sqrt(r) * w_vac)
check_zero(baseline - 2 * r * (1 - sp.sqrt(r)))
pair = (B / sp.sqrt(r), sp.sqrt(2 * r) * k2)
pair_prime = [b.diff(r) + b.diff(B) * b_prime + b.diff(k2) * k_prime[1]
              for b in pair]
check_zero(pair_prime[0] + nu * pair[1])
check_zero(pair_prime[1] - nu * pair[0])
x = sp.symbols("x", real=True)
rotation = sp.cos(nu * x) - sp.sqrt(2) * q * sp.sin(nu * x)
check_zero(rotation.subs(x, 0) - 1)
check_zero(rotation.diff(x).subs(x, 0) + p * q)
check_zero(rotation.diff(x, 2) + nu**2 * rotation)
check_zero(rotation.subs(p, 0) - 1)
check_zero(rotation.subs({p: -p, q: -q}, simultaneous=True) - rotation)

# The second incoming matrix is triangular. Differentiate both changes
# to its Euclidean frame, retaining their connection terms.
c = sp.Matrix([[1, r - 1], [0, r]])
gram = c.T * c
d1, d2, f1, f2 = sp.symbols("d1 d2 f1 f2", real=True)
shape = sp.Matrix([[d1, d2], [d2, -d1]])
e = eye / r + shape
u = c.T * e * c
incident_k = c.T * sp.Matrix([0, q])
far_f = sp.Matrix([f1, f2])
u_prime, f_prime = mixed_equations(gram, u, gram.diff(r), c.T * far_f, incident_k)
transport = c.diff(r) * c.inv()
e_prime = c.inv().T * u_prime * c.inv() - transport.T * e - e * transport
far_f_prime = c.inv().T * f_prime - transport.T * far_f
shape_prime = e_prime + eye / r**2
z_field = d1 + sp.I * d2
l_field = q * (f1 + sp.I * f2)
Q, z = sp.symbols("Q z", real=True)
matrix = sp.Matrix([[(-sp.Rational(1, 2) - sp.I) / r, -sp.I],
                    [-sp.I * Q / 2, -(1 + sp.I) / (2 * r)]])
source = sp.Matrix([(1 - sp.I) / (2 * r**2), 0])
rhs = matrix.subs(Q, q**2) * sp.Matrix([z_field, l_field]) + source
check_zero(shape_prime[0, 0] + sp.I * shape_prime[0, 1] - rhs[0])
check_zero(q * (far_f_prime[0] + sp.I * far_f_prime[1]) - rhs[1])
check_zero(u[0, 0] - (1 / r + d1))
check_zero(e_prime.trace() + 2 / r**2)

# Y(0), Y'(0), Y''(0) independently recover the corner test
# and give the leading slope in Q of the displaced second-axis datum.
origin = {r: 1}
y0 = sp.Matrix([1, z])
y1 = matrix.subs(origin) * y0 + source.subs(origin)
y2 = matrix.diff(r).subs(origin) * y0 + matrix.subs(origin) * y1 + source.diff(r).subs(origin)
d0 = (1 / r).subs(origin) + sp.re(y0[0])
d1_origin = (1 / r).diff(r).subs(origin) + sp.re(y1[0])
d2_origin = (1 / r).diff(r, 2).subs(origin) + sp.re(y2[0])
check_zero(d0 - 2)
check_zero(d1_origin + 1)
check_zero(d2_origin + (3 * z + Q) / 2)
check_zero(d2_origin.diff(Q) + sp.Rational(1, 2))

# Rational upper bounds for the induced max norm. e^t <= 1/(1-t).
dmax = Fraction(1, 1000)
exp_cap = 1 / (1 - 3 * dmax)
assert exp_cap * (1 + dmax) < 2 and exp_cap * dmax < 1
a_cap, a1_cap, a2_cap = 3, 2, 3
j_cap = Fraction(1, 2)
y_cap = 2
y1_cap = a_cap * y_cap + 1
y2_cap = a1_cap * y_cap + a_cap * y1_cap + 2
t_cap = 1
t1_cap = a_cap * t_cap + j_cap * y_cap
t2_cap = a1_cap * t_cap + a_cap * t1_cap + j_cap * y1_cap
t3_cap = a2_cap * t_cap + 2 * a1_cap * t1_cap + a_cap * 18 + j_cap * y2_cap
assert (y1_cap, y2_cap, t1_cap) == (7, 27, 4)
assert t2_cap <= 18 and t3_cap < 87
assert Fraction(1, 4) - 87 * dmax / 6 >= Fraction(1, 5)

print("H210 exact: first-axis rotation and vacuum baseline, second-axis frame")
print("system, sensitivity jets and uniform displaced-response bounds pass.")
