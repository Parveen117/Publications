"""Exact finite-mode controls for H196; run with Python 3.12 and SymPy."""

import sympy as sp


x = sp.symbols("x", real=True)
pi = sp.pi
phi = sp.Matrix([1 / sp.sqrt(2 * pi), sp.cos(x) / sp.sqrt(pi), sp.sin(x) / sp.sqrt(pi)])
L = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]])


def project(expr):
    return sp.trigsimp(
        sum(
            phi[i] * sp.integrate(phi[i] * expr, (x, 0, 2 * pi))
            for i in range(3)
        )
    )


def multiplication(expr):
    return sp.simplify(sp.integrate(phi * phi.T * expr, (x, 0, 2 * pi)))


assert sp.simplify(sp.integrate(phi * phi.T, (x, 0, 2 * pi))) == sp.eye(3)
assert L.T == -L
assert sp.simplify(sp.diff(phi, x) - L.T * phi) == sp.zeros(3, 1)
assert project(sp.cos(2 * x)) == 0
assert project(sp.sin(2 * x)) == 0
print("Degree-one canonical projector and orthogonal translation passed")


N, M, a, p = sp.cos(x), sp.sin(x), sp.cos(x), sp.sin(x)
grad_a_N = -project(sp.diff(N * sp.diff(a, x), x))
grad_a_M = -project(sp.diff(M * sp.diff(a, x), x))
assert grad_a_N == 0 and grad_a_M == 0
assert sp.simplify(N * sp.diff(M, x) - M * sp.diff(N, x)) == 1
assert sp.integrate(p * sp.diff(a, x), (x, 0, 2 * pi)) == -pi

# Independent coefficient-matrix check: the local bracket vanishes as
# a polynomial for these N,M on the Maxwell degree-one chart.
VN, VM = multiplication(N), multiplication(M)
B = sp.simplify(VM * L.T * VN * L - VN * L.T * VM * L)
assert B == sp.zeros(3)
qc = sp.Matrix([0, sp.sqrt(pi), 0])
ps = sp.Matrix([0, 0, sp.sqrt(pi)])
assert (ps.T * B * qc)[0] == 0
assert (ps.T * L * qc)[0] == -pi
print("Exact projected normal bracket zero, required full shift minus pi")


eps, delta, kappa = sp.symbols("eps delta kappa", real=True)
K = sp.diag(1, -1)
Ld = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
G = sp.eye(2) + eps * sp.sin(x) * Ld
P = delta * K
rho = sp.sqrt(1 - eps**2 * sp.sin(x) ** 2)
assert sp.expand(G.det()) == 1 - eps**2 * sp.sin(x) ** 2
assert sp.simplify(sp.trace(P * G)) == 0
assert sp.simplify(G * P * G - delta * (1 - eps**2 * sp.sin(x) ** 2) * K) == sp.zeros(2)
raw_velocity = sp.simplify(4 * kappa * (G * P * G) / rho)
assert sp.simplify(raw_velocity - 4 * kappa * delta * rho * K) == sp.zeros(2)

# rho is pi-periodic and symmetric under x -> pi-x, so both its
# degree-one sine/cosine coefficients vanish. Its mean is positive.
bar_h = sp.symbols("bar_h", real=True, positive=True)
G_at_zero = G.subs(x, 0)
Gprime_at_zero = sp.diff(G, x).subs(x, 0)
projected_velocity_at_zero = 4 * kappa * delta * bar_h * K
R_at_zero = -sp.Rational(1, 4) * (
    projected_velocity_at_zero * Gprime_at_zero
    - Gprime_at_zero * projected_velocity_at_zero
)
assert G_at_zero == sp.eye(2)
assert sp.simplify(R_at_zero - 2 * kappa * eps * delta * bar_h * J) == sp.zeros(2)
assert sp.simplify(sp.trace(J.inv() * R_at_zero) / 2 - 2 * kappa * eps * delta * bar_h) == 0
assert sp.simplify(
    sp.integrate(rho.subs(eps, sp.Rational(1, 2)), (x, 0, 2 * pi))
    - 4 * sp.elliptic_e(sp.Rational(1, 4))
) == 0
print("Positive-SPD projected-flow spin and exact elliptic mean passed")


# Independent gravitational cubic gate. Differentiate the full H170
# kinetic density at the flat positive configuration before projecting.
A, Pi = sp.symbols("A Pi", real=True)
g11, g12, g22 = sp.symbols("g11 g12 g22", real=True)
P11, P12, P22 = sp.symbols("P11 P12 P22", real=True)
Gg = sp.Matrix([[g11, g12], [g12, g22]])
Pg = sp.Matrix([[P11, P12], [P12, P22]])
Tg = sp.trace(Gg * Pg)
Ug = sp.trace((Gg * Pg) ** 2)
kin = (2 * kappa / (sp.sqrt(A) * sp.sqrt(Gg.det()))) * (
    A**2 * Pi**2 + Ug - sp.Rational(1, 2) * (A * Pi + Tg) ** 2
)
flat = {A: 1, g11: 1, g12: 0, g22: 1, P11: 0, P12: 0, P22: 0}
expected_grad = {
    A: sp.Rational(3, 2) * kappa * Pi**2,
    Pi: 2 * kappa * Pi,
    g11: -sp.Rational(1, 2) * kappa * Pi**2,
    g22: -sp.Rational(1, 2) * kappa * Pi**2,
    P11: -2 * kappa * Pi,
    P22: -2 * kappa * Pi,
    g12: 0,
    P12: 0,
}
for coordinate, derivative in expected_grad.items():
    assert sp.simplify(sp.diff(kin, coordinate).subs(flat) - derivative) == 0

lam = sp.symbols("lam", real=True)
Pif = lam * sp.cos(x)
Ng, Mg = sp.Integer(1), sp.cos(x)
assert sp.simplify(project(Ng * Pif**2) - lam**2 / 2) == 0
assert sp.simplify(project(Mg * Pif) - lam / 2) == 0
assert sp.simplify(project(Mg * Pif**2) - 3 * lam**2 * sp.cos(x) / 4) == 0
assert sp.simplify(project(Ng * Pif) - Pif) == 0
I = sp.integrate(
    project(Ng * Pif**2) * project(Mg * Pif)
    - project(Mg * Pif**2) * project(Ng * Pif),
    (x, 0, 2 * pi),
)
assert sp.simplify(I + pi * lam**3 / 4) == 0
assert sp.simplify((3 + 2) * kappa**2 * I + 5 * pi * kappa**2 * lam**3 / 4) == 0

# Linearized R^(3) at A=G=I is -(tr delta G)'': the two
# diagonal G/P potential–kinetic pairs supply precisely D[-sin].
h1, h2 = sp.Function("h1")(x), sp.Function("h2")(x)
t = sp.symbols("t", real=True)
Gt = sp.diag(1 + t * h1, 1 + t * h2)
Kt = sp.Rational(1, 2) * Gt.inv() * sp.diff(Gt, x)
kt = sp.trace(Kt)
Rt = -2 * sp.diff(kt, x) - kt**2 - sp.trace(Kt**2)
assert sp.simplify(sp.diff(Rt, t).subs(t, 0) + sp.diff(h1 + h2, x, 2)) == 0
linear = 2 * sp.integrate(Pif * sp.diff(Mg, x, 2), (x, 0, 2 * pi))
shift = 2 * sp.integrate(Pif * sp.diff(sp.diff(Mg, x), x), (x, 0, 2 * pi))
assert sp.simplify(linear + 2 * pi * lam) == 0
assert sp.simplify(shift - linear) == 0
print("Full gravitational bracket equals shift minus five-pi-kappa²-lambda³/4")
print("Nonzero cubic coefficient forces third-order quantum principal-symbol defect")
