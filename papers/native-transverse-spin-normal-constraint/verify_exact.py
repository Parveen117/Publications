"""Independent canonical verification of the H182 lapse-gradient remainders."""

import sympy as sp


def reduce_matrix(matrix):
    return matrix.applyfunc(sp.factor)


A, kap = sp.symbols("A kappa", positive=True)
A1 = sp.symbols("A1", real=True)
g = sp.symbols("a b c", real=True)
g1 = sp.symbols("a1 b1 c1", real=True)
g2 = sp.symbols("a2 b2 c2", real=True)
N, N1, N2 = sp.symbols("N N1 N2", real=True)


def symmat(v):
    return sp.Matrix([[v[0], v[1]], [v[1], v[2]]])


G, G1 = symmat(g), symmat(g1)
rho = sp.sqrt(G.det())
rho1 = sum(sp.diff(rho, q) * q1 for q, q1 in zip(g, g1))
# Periodic integration by parts in the H170 scalar-curvature Hamiltonian.
lagr = -N1 * rho1 / (kap * sp.sqrt(A))
lagr -= N * G1.det() / (4 * kap * sp.sqrt(A) * rho)

jets = list(zip(g, g1)) + list(zip(g1, g2)) + [(A, A1), (N, N1), (N1, N2)]


def x_derivative(expr):
    return sum(sp.diff(expr, jet) * next_jet for jet, next_jet in jets)


# A pointwise remainder X_H[N]-N X_H[1] is isolated after all variations
# by setting the undifferentiated N to zero with N1,N2 unrestricted.
pi_remainder = -sp.diff(lagr, A).subs(N, 0)
momentum_components = []
for q, q1, weight in zip(g, g1, (1, sp.Rational(1, 2), 1)):
    euler = x_derivative(sp.diff(lagr, q1)) - sp.diff(lagr, q)
    momentum_components.append(sp.factor(weight * euler.subs(N, 0)))
P_remainder = symmat(momentum_components)

# Independently compare the full ADM Hessian, including the x-Christoffel
# correction and the trace term that contains the second lapse derivative.
Ginv = G.inv()
hess_xx = N2 - A1 * N1 / (2 * A)
hess_ab = G1 * N1 / (2 * A)
laplacian = hess_xx / A + sp.trace(Ginv * hess_ab)
factor = sp.sqrt(A) * rho / (2 * kap)
pi_hessian = factor * (hess_xx / A**2 - laplacian / A)
P_hessian = factor * (Ginv * hess_ab * Ginv - Ginv * laplacian)
assert sp.factor(pi_remainder - pi_hessian) == 0
assert reduce_matrix(P_remainder - P_hessian) == sp.zeros(2)
assert any(sp.factor(sp.diff(component, N2)) != 0 for component in P_remainder)
print("Full symbolic Euler derivatives reproduce every ADM lapse-Hessian term")

trace_remainder = A * pi_remainder + sp.trace(P_remainder * G)
normal_remainder = 4 * kap * (
    P_remainder * G - trace_remainder * sp.eye(2) / 2
) / (sp.sqrt(A) * rho)
V_s = Ginv * G1 / sp.sqrt(A)
assert reduce_matrix(normal_remainder - N1 * V_s / sp.sqrt(A)) == sp.zeros(2)
assert reduce_matrix(normal_remainder.diff(N2)) == sp.zeros(2)

P = symmat(sp.symbols("p r h", real=True))
Pi = sp.symbols("Pi", real=True)
V_n = 4 * kap * (P * G - (A * Pi + sp.trace(P * G)) * sp.eye(2) / 2)
V_n /= sp.sqrt(A) * rho
# At N=0, delta(G') is N1 times the unit-lapse metric velocity.
G_prime_remainder = N1 * (4 * kap / (sp.sqrt(A) * rho)) * (
    G * P * G - (A * Pi + sp.trace(G * P)) * G / 2
)
spatial_remainder = Ginv * G_prime_remainder / sp.sqrt(A)
assert reduce_matrix(spatial_remainder - N1 * V_n / sp.sqrt(A)) == sp.zeros(2)
print("Two exact matrix remainders give the common boost; all N'' terms cancel")

# Use independent free matrix components to check the two scalar cancellations.
C = sp.Matrix(2, 2, sp.symbols("u:4"))
B = sp.Matrix(2, 2, sp.symbols("v:4"))
boost = sp.symbols("boost")
dC, dB = boost * B, boost * C
delta_commutator = dC * B + C * dB - dB * C - B * dC
assert reduce_matrix(delta_commutator) == sp.zeros(2)
delta_trace = sp.trace(dC * C + C * dC - dB * B - B * dB)
assert sp.expand(delta_trace) == 0

# Off-diagonal, inhomogeneous, noncommuting control with nonzero N', N''.
sample = dict(zip(g + g1, (2, 1, 3, -1, 2, 4)))
sample.update({A: 4, A1: -3, N1: 5, N2: 7, kap: 1, Pi: -2})
sample.update(dict(zip((P[0, 0], P[0, 1], P[1, 1]), (3, -2, 1))))
sample_n = reduce_matrix(V_n.subs(sample))
sample_s = reduce_matrix(V_s.subs(sample))
assert sample_n * sample_s != sample_s * sample_n
assert reduce_matrix(normal_remainder.subs(sample)) != sp.zeros(2)
assert reduce_matrix(spatial_remainder.subs(sample)) != sp.zeros(2)
assert reduce_matrix(P_remainder.diff(N2).subs(sample)) != sp.zeros(2)
print("Nonvanishing raw gradients, invariant curvature and proper-rate scalar passed")

# Full H170 Hamiltonian at unit lapse, including the electric stress. Vary
# before specializing to x=0 so that all curvature Euler derivatives survive.
electric = sp.Matrix(sp.symbols("ey ez", real=True))
kinetic = 2 * kap * (A**2 * Pi**2 + sp.trace((G * P)**2)
                     - (A * Pi + sp.trace(G * P))**2 / 2) / (sp.sqrt(A) * rho)
energy = kinetic + (electric.T * G * electric)[0] / (2 * sp.sqrt(A) * rho)
unit_density = energy + lagr.subs({N: 1, N1: 0})
eta = sp.Rational(1, 4)
I = sp.eye(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])

for sign in (-1, 1):
    at_seed = dict(zip(g + g1 + g2, (1, 0, 1, 0, eta, 0, eta**2, 0, eta**2)))
    at_seed.update({A: 1, A1: 0, Pi: 3, kap: 1, electric[0]: sp.sqrt(sp.Rational(175, 32)),
                    electric[1]: 0, P[0, 0]: 1 + sign / sp.Integer(4), P[0, 1]: 0,
                    P[1, 1]: 1 - sign / sp.Integer(4)})
    dot_A = sp.diff(unit_density, Pi).subs(at_seed)
    dot_Pi = -sp.diff(unit_density, A).subs(at_seed)
    dot_P = []
    for q, q1, weight in zip(g, g1, (1, sp.Rational(1, 2), 1)):
        dot_P.append(weight * (x_derivative(sp.diff(unit_density, q1))
                              - sp.diff(unit_density, q)).subs(at_seed))
    dot_P = symmat(dot_P)
    dot_G = (G * V_n).subs(at_seed)
    dot_rho = sp.trace(dot_G) / 2
    n_seed = V_n.subs(at_seed)
    s_seed = V_s.subs(at_seed)
    # Along this seed dot_G = H (-6I+sign*K) H, H=exp(sigma*L/2).
    dot_G1 = eta * (L * dot_G + dot_G * L) / 2
    dot_s = -dot_A * s_seed / 2 - dot_G * s_seed + dot_G1
    dot_pg = dot_P + P.subs(at_seed) * dot_G
    dot_n = 4 * (dot_pg - (3 * dot_A + dot_Pi + sp.trace(dot_pg)) * I / 2)
    dot_n -= (dot_A / 2 + dot_rho) * n_seed
    dot_R = -(dot_n * s_seed + n_seed * dot_s - dot_s * n_seed - s_seed * dot_n) / 4
    # tr(dot_J_G * R)=0 at any R=f*J_G by differentiating J_G^2=-I.
    fixed_point_drift = -sp.trace(J * dot_R) / 2
    assert fixed_point_drift == sign * sp.Rational(1, 2) - sp.Rational(175, 256)

print("Unit-lapse fixed-point drifts on the two exactly constrained seeds passed")
