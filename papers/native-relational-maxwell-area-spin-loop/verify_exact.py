"""Exact checks for H179's Maxwell-area event and relational spin loop."""

import sympy as sp


def matrix_is_zero(matrix):
    return all(sp.factor(entry) == 0 for entry in matrix)


# Derive F^2 from the spacetime metric with arbitrary longitudinal shift.
A, N, coupling = sp.symbols("A N coupling", positive=True)  # coupling = e^2
shift = sp.symbols("shift", real=True)
g11, g12, g22 = sp.symbols("g11 g12 g22", real=True)
G = sp.Matrix([[g11, g12], [g12, g22]])
Ginv = G.inv()
rho = sp.sqrt(G.det())
base = sp.Matrix([[-N**2 + A * shift**2, A * shift], [A * shift, A]])
base_inv = base.inv()
w = sp.Matrix(sp.symbols("w1 w2", real=True))
pi = sp.Matrix(sp.symbols("pi1 pi2", real=True))
U = coupling * G * pi / (sp.sqrt(A) * rho)
V = rho * Ginv * w / (coupling * sp.sqrt(A))
# Rows are F_{ta}, F_{xa}; contractions with antisymmetric partners give 2.
field = (N * U + shift * w).T.col_join(w.T)
contracted = 2 * sp.trace(base_inv * field * Ginv * field.T)
magnetic_sq = (w.T * Ginv * w)[0] / A
electric_sq = coupling**2 * (pi.T * G * pi)[0] / (A * rho**2)
assert sp.factor(contracted - 2 * (magnetic_sq - electric_sq)) == 0

# Independent off-seed differentiation for the two N' contributions.
magnetic_gradient = sum(sp.diff(magnetic_sq, wi) * ui for wi, ui in zip(w, U))
electric_gradient = sum(sp.diff(electric_sq, pj) * vj for pj, vj in zip(pi, V))
common = 2 * coupling * pi.dot(w) / (A**sp.Rational(3, 2) * rho)
assert sp.factor(magnetic_gradient - common) == 0
assert sp.factor(electric_gradient - common) == 0
print("General shifted-metric Maxwell contraction and lapse-gradient cancellation passed")

# k = exp(sigma/2) keeps the independent nonidentity-SPD controls rational.
k = sp.symbols("k", positive=True)
sigma_prime = sp.symbols("sigma_prime", real=True)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
I = sp.eye(2)
H = ((k + 1 / k) * I + (k - 1 / k) * L) / 2
G = H * H
Hinv = H.inv()
Ginv = G.inv()
Gprime = G.diff(k) * k * sigma_prime / 2
spatial = Ginv * Gprime
assert matrix_is_zero(spatial - sigma_prime * L)

seed_energy = sp.Rational(11, 4) - sigma_prime**2 / 4
direction = Hinv * sp.Matrix([1, 0])
pi_seed = sp.sqrt(2 * seed_energy) * direction
norm_squared = (pi_seed.T * G * pi_seed)[0]
assert sp.factor(norm_squared - 2 * seed_energy) == 0
quarter_turn = Hinv * J * H
branch_scalar = ((quarter_turn * direction).T * G * spatial * direction)[0]
assert sp.factor(branch_scalar - sigma_prime) == 0

x = sp.symbols("x", real=True)
S = -2 * norm_squared
S_x = sp.factor(S).subs(sigma_prime, sp.cos(x) / 4)
S_star = -sp.Rational(351, 32)
ref = sp.pi / 4
assert sp.simplify(S_x - (-11 + sp.cos(x)**2 / 16)) == 0
assert sp.simplify(sp.diff(S_x, x) + sp.sin(2 * x) / 16) == 0
roots = [q * sp.pi / 4 for q in (1, 3, 5, 7)]
assert all(sp.simplify(S_x.subs(x, root) - S_star) == 0 for root in roots)
selected = [
    root for root in roots
    if (sp.cos(root) / 4 > 0) and (sp.diff(S_x, x).subs(x, root) < 0)
]
assert selected == [ref]
print("The two intrinsic sheet conditions select one of four exact roots")

for sign in (-1, 1):
    # Derive the rates from H170's ADM velocities for both signs.
    beta = sp.Rational(1, 4)
    P = Hinv * (I + sign * beta * K) * Hinv
    trace_gp = sp.factor(sp.trace(G * P))
    assert trace_gp == 2
    dot_A = 2 * (3 - trace_gp)
    dot_G = 4 * (G * P * G - (3 + trace_gp) * G / 2)
    dot_T = sp.factor(sp.trace(Ginv * dot_G) / 2)
    assert dot_A == 2 and dot_T == -6
    # A=rho=e^2=1, w=0 throughout the slice, so pi_dot=0 and B^2_dot=0.
    dot_S = -2 * ((pi_seed.T * dot_G * pi_seed)[0]
                  - norm_squared * (dot_A + 2 * dot_T))
    assert sp.factor(dot_S - (4 + sign) * S) == 0
    sS_star = sp.diff(S_x, x).subs(x, ref)
    clock_matrix = sp.Matrix([[dot_T, 0], [(4 + sign) * S_star, sS_star]])
    delta = clock_matrix.det()
    assert delta == sp.Rational(3, 8)
    # Compute the spin from coordinate matrices before orthonormalizing.
    normal = Ginv * dot_G
    curvature = -(normal * spatial - spatial * normal) / 4
    curvature_orth = H * curvature * Hinv
    assert matrix_is_zero(curvature_orth - sign * sigma_prime * J / 2)
    f_star = sp.factor(curvature_orth[1, 0]).subs(sigma_prime, sp.cos(ref) / 4)
    assert sp.simplify(f_star - sign * sp.sqrt(2) / 16) == 0
    assert sp.simplify(-f_star / delta + sign * sp.sqrt(2) / 6) == 0

print("Clock Poisson responses, signed curvature, and signed label-area angles passed")
