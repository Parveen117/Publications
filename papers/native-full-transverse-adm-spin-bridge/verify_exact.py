"""Exact symbolic checks for QG-H170's full transverse ADM chart."""

import sympy as sp

x, A, B, Pi, R, kap = sp.symbols("x A B Pi R kap", positive=True)
g11, g12, g22, p11, p12, p22 = sp.symbols(
    "g11 g12 g22 p11 p12 p22", real=True
)
G = sp.Matrix([[g11, g12], [g12, g22]])
P = sp.Matrix([[p11, p12], [p12, p22]])
rho = sp.sqrt(G.det())
T = sp.trace(G * P)
U = sp.trace((G * P) ** 2)
kin = 2 * kap * (A**2 * Pi**2 + U - (A * Pi + T) ** 2 / 2) / (
    sp.sqrt(A) * rho
)
diag_kin = sp.simplify(kin.subs({g11: B, g22: B, g12: 0,
                                 p11: R, p22: R, p12: 0}))
assert sp.simplify(diag_kin - kap * (A**sp.Rational(3, 2) * Pi**2 / B
                                   - 4 * sp.sqrt(A) * Pi * R)) == 0

# Curvature reduction, including A' terms that a frozen spatial frame loses.
Ax, Bx = sp.Function("A")(x), sp.Function("B")(x)
Ds = lambda f: sp.diff(f, x) / sp.sqrt(Ax)
k = Ds(sp.log(Bx))
K2 = sp.diff(Bx, x) ** 2 / (2 * Ax * Bx**2)
R3 = -2 * Ds(k) - k**2 - K2
curv = -sp.sqrt(Ax) * Bx * R3 / (2 * kap)
want = (2 * sp.diff(Bx, x, 2) / sp.sqrt(Ax)
        - sp.diff(Ax, x) * sp.diff(Bx, x) / Ax**sp.Rational(3, 2)
        - sp.diff(Bx, x)**2 / (2 * sp.sqrt(Ax) * Bx)) / (2 * kap)
assert sp.simplify(curv - want) == 0

# Independent Christoffel/Ricci replay on an off-diagonal transverse
# profile G=exp(x L), not just substitution in the K formula.
y, zz = sp.symbols("y zz", real=True)
coords = (x, y, zz)
q3 = sp.Matrix([[1, 0, 0],
                [0, sp.cosh(x), sp.sinh(x)],
                [0, sp.sinh(x), sp.cosh(x)]])
qi = sp.simplify(q3.inv())
Gamma = [[[sp.simplify(sum(qi[a, d] * (
    sp.diff(q3[d, b], coords[c]) + sp.diff(q3[d, c], coords[b])
    - sp.diff(q3[b, c], coords[d])) / 2 for d in range(3)))
    for c in range(3)] for b in range(3)] for a in range(3)]
Ricci = sp.Matrix(3, 3, lambda a, b: sp.simplify(sum(
    sp.diff(Gamma[c][a][b], coords[c])
    - sp.diff(Gamma[c][a][c], coords[b])
    + sum(Gamma[c][a][b]*Gamma[d][c][d]
          - Gamma[d][a][c]*Gamma[c][b][d] for d in range(3))
    for c in range(3))))
assert sp.simplify(sp.trace(qi * Ricci) + sp.Rational(1, 2)) == 0

# Two-polarization Maxwell Hamiltonian reduces to H87.3.
e2, py, ay = sp.symbols("e2 py ay", positive=True)
em = e2 * (B * py**2) / (2 * sp.sqrt(A) * B)
em += B * (ay**2 / B) / (2 * e2 * sp.sqrt(A))
assert sp.simplify(em - (e2 * py**2 + ay**2 / e2) / (2 * sp.sqrt(A))) == 0
Y, Z = sp.symbols("Y Z", positive=True)
h_aniso = (e2*sp.sqrt(Y/Z)*py**2
           + sp.sqrt(Z/Y)*ay**2/e2)/(2*sp.sqrt(A))
shear_stress = sp.simplify((sp.diff(h_aniso, Y)
                            - sp.diff(h_aniso, Z)).subs({Y: B, Z: B}))
assert sp.simplify(shear_stress
                   - (e2*py**2-ay**2/e2)/(2*B*sp.sqrt(A))) == 0
assert sp.simplify(shear_stress.subs(py, ay/e2)) == 0

# The null coordinate change yields lapse^2=A=exp(-M) and zero shift.
du_dt = sp.sqrt(2) / 2
dv_dt = sp.sqrt(2) / 2
du_dx = -sp.sqrt(2) / 2
dv_dx = sp.sqrt(2) / 2
z = sp.symbols("z", positive=True)  # z=exp(-M)
assert sp.simplify(-2*z*du_dt*dv_dt + z) == 0
assert sp.simplify(-2*z*du_dx*dv_dx - z) == 0
assert sp.simplify(-z*(du_dt*dv_dx+du_dx*dv_dt)) == 0

# A non-diagonal SPD profile with det G=1 and two sign-related momenta.
s, spx, beta = sp.symbols("s spx beta", real=True)
L = sp.Matrix([[0, 1], [1, 0]])
Kd = sp.diag(1, -1)
J = sp.Matrix([[0, -1], [1, 0]])
Ge = sp.Matrix([[sp.cosh(s), sp.sinh(s)],
                [sp.sinh(s), sp.cosh(s)]])
Ghalf_inv = sp.Matrix([[sp.cosh(s/2), -sp.sinh(s/2)],
                       [-sp.sinh(s/2), sp.cosh(s/2)]])
Gx = spx * Ge * L
assert sp.simplify(Ge.det() - 1) == 0
assert all(sp.simplify(v) == 0 for v in Ghalf_inv * Ge * Ghalf_inv-sp.eye(2))
assert Kd*L-L*Kd == -2*J

# Direct connection-curvature check in a generic two-shape local metric.
tau, chi, aa, bb = sp.symbols("tau chi aa bb", real=True)
Glin = sp.eye(2) + tau*aa*Kd + chi*bb*L
Ct = Glin.inv()*sp.diff(Glin, tau)/2
Cx = Glin.inv()*sp.diff(Glin, chi)/2
Rtx = sp.diff(Cx, tau)-sp.diff(Ct, chi)+Ct*Cx-Cx*Ct
Rorigin = Rtx.subs({tau: 0, chi: 0})
assert all(sp.simplify(v) == 0 for v in Rorigin-aa*bb*J/2)

for sign in (1, -1):
    Pe = Ghalf_inv * (sp.eye(2) + sign*beta*Kd) * Ghalf_inv
    Te = sp.simplify(sp.trace(Ge*Pe))
    Ue = sp.simplify(sp.trace((Ge*Pe)**2))
    shift = sp.simplify(sp.trace(Pe*Gx))
    assert Te == 2
    assert sp.simplify(Ue-2*(1+beta**2)) == 0
    assert shift == 0
    assert sp.simplify(2*(3-Te)-2) == 0  # H112 full rate q=2
    hG = 2*(9+Ue-(3+Te)**2/2)+spx**2/4
    assert sp.simplify(hG-(-3+4*beta**2+spx**2/4)) == 0
    E = 3-4*beta**2-spx**2/4
    assert sp.simplify(hG+E) == 0

    # At s=0, spx=eta, N=1: G_t from the full ADM Hamiltonian.
    Pe0 = Pe.subs(s, 0)
    Gt0 = 4*(Pe0-(3+Te)*sp.eye(2)/2)
    spin = -(Gt0*(spx*L)-(spx*L)*Gt0)/4
    assert all(sp.simplify(v) == 0 for v in spin-sign*2*beta*spx*J)

eta0 = beta0 = sp.Rational(1, 4)
assert 3-4*beta0**2-eta0**2/4 == sp.Rational(175, 64)
assert 2*beta0*eta0 == sp.Rational(1, 8)
print("H86/H87 reduction, ADM host, constrained ±spin pair: exact checks passed")
