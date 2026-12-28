"""Exact classical controls for H242. Run with Python 3.12 and SymPy."""

from itertools import product

import sympy as sp


def zero(expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    assert all(sp.simplify(sp.expand_complex(v)) == 0 for v in entries), expr


def canonical(f, g, q, p):
    return sum(f.diff(a) * g.diff(b) - f.diff(b) * g.diff(a)
               for a, b in zip(q, p, strict=True))


I2 = sp.eye(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = L * K
axes = [L, sp.I * J, K]
Ax, Ay = (K + L) / 2, (K - L) / 2
q = sp.Matrix(sp.symbols('q0:2', real=True))
p = sp.Matrix(sp.symbols('p0:2', real=True))
z = q + sp.I * p


def value(z, operator):
    return sp.expand((z.H * operator * z)[0])


n = value(z, I2)
m = sp.Matrix([value(z, axis) for axis in axes])
X, Y, Z = m
jx, jy = value(z, Ax), value(z, Ay)
zero(Ax * Ay - Ay * Ax - J)
zero(sp.Matrix([jx - jy - X, jx + jy - Z, n**2 - m.dot(m)]))
zero(z * z.H - (n * I2 + sum((v * a for v, a in zip(m, axes)), sp.zeros(2))) / 2)
zero(Y - 2 * (p.T * J * q)[0])
zero(2 * (n**2 / 2 - jx**2 - jy**2) - Y**2)
real_channels = sp.Matrix([q[0], p[0], q[1], p[1]])
real_readout = sp.kronecker_product(J, J)
zero(real_readout - real_readout.T)
zero((real_channels.T * real_readout * real_channels)[0] - Y)
U = sp.diag((1 + sp.I) / sp.sqrt(2), (1 - sp.I) / sp.sqrt(2))
zero(U.H * L * U - sp.I * J)
D = sum((v * v.H for v in [I2.col(0), I2.col(1)]), sp.zeros(2))
assert D.det() == 1 and (D * sp.I * J).trace() == 0
for i, j in product(range(3), repeat=2):
    zero(canonical(m[i], m[j], q, p)
         - 4 * sum(sp.LeviCivita(i, j, a) * m[a] for a in range(3)))
    zero(canonical(n, m[j], q, p))
print("PASS pure-pair current, real role analyzer, mixed-role gate and coadjoint brackets")

mag, rho, a, c, e = sp.symbols('a_k rho a c e', positive=True)
b = sp.symbols('b', real=True)
phys_c, phys_d = e * q / sp.sqrt(mag), sp.sqrt(mag) * p / e
M = e**2 * phys_d * phys_d.T + mag**2 / e**2 * phys_c * phys_c.T
zero(M - mag * (n * I2 + X * L + Z * K) / 2)
zero(M.det() - mag**2 * Y**2 / 4)
zero((phys_d.T * J * phys_c)[0] - Y / 2)
for T, readout in [(I2, n), (L, X), (K, Z)]:
    zero((M * T).trace() / mag - readout)
g = sp.Matrix([[a, b], [b, c]])
sM, tM, vM = sp.symbols('m11 m12 m22', real=True)
stress = sp.Matrix([[sM, tM], [tM, vM]])
# Work inside ac>b^2. Here d rho/d a,b,c follows det g=rho^2.
def physical_gradient(F, x):
    return F.diff(x) + F.diff(rho) * g.det().diff(x) / (2 * rho)


energy = (g * stress).trace() / (2 * rho)
grad = sp.Matrix([[physical_gradient(energy, a), physical_gradient(energy, b) / 2],
                  [physical_gradient(energy, b) / 2, physical_gradient(energy, c)]])
ginv = g.adjugate() / rho**2
zero(grad - stress / (2 * rho) + energy * ginv / 2)
zero(stress - 2 * rho * grad - rho * energy * ginv)
print("PASS matter scalar, stress, momentum, metric gradient and inverse")

beta, shift, s0, s1, s3 = sp.symbols('beta kxi s0 s1 s3', real=True)
h = sp.Matrix([beta * s1, shift, beta * s3])
H = beta * s0 * I2 + sum((v * a for v, a in zip(h, axes)), sp.zeros(2))
mdot = sp.Matrix([value(z, sp.I * (H * a - a * H)) for a in axes])
zero(mdot - 2 * h.cross(m))
zero(s1 * (mdot[2] + 2 * shift * X) - s3 * (mdot[0] - 2 * shift * Z)
     - 2 * beta * (s1**2 + s3**2) * Y)
print("PASS precession from the marked spinor equation and current-derivative sign")

# Hyperbolic radial functions S,C and angular functions v,w stand for
# sinh r,cosh r,sin(phi),cos(phi). Their differential operators preserve
# C^2-S^2 and v^2+w^2. E is exp(u)*|k|/kappa.
S, C = sp.symbols('S C', positive=True)
v, w, E, lam, P, T, nx, xx, yy, zz = sp.symbols(
    'v w E lam p_r p_phi n X Y Z', real=True, nonzero=True)
B3 = sp.Matrix([xx, yy, zz])
l1, l2 = zz * w + xx * v, xx * w - zz * v
Hclock = -lam / 2 - ((P**2 + T**2 / S**2) / 2
                       + E * (nx * C + l1 * S) / 4 + E**2 * S**2 / 2) / lam


def dr(f):
    return C * f.diff(S) + S * f.diff(C)


def dphi(f):
    return w * f.diff(v) - v * f.diff(w)


def deriv(f):
    """d/du for scalar observables in the full finite classical Hamiltonian."""
    grad_f = sp.Matrix([f.diff(b) for b in B3])
    grad_h = sp.Matrix([Hclock.diff(b) for b in B3])
    return (E * f.diff(E) + dr(f) * Hclock.diff(P) - f.diff(P) * dr(Hclock)
            + dphi(f) * Hclock.diff(T) - f.diff(T) * dphi(Hclock)
            + 4 * B3.dot(grad_f.cross(grad_h)))


def at_constraint(f):
    return sp.factor(f.subs(T, -yy / 4))


circle = {v: 0, w: 1}  # Relative statements suffice in the principal basis.
for obs, expected in [(l1, yy * l2 / (4 * lam * S**2)),
                      (l2, yy * (E * S / lam - l1 / (4 * lam * S**2))),
                      (yy, -E * S * l2 / lam)]:
    zero((at_constraint(deriv(obs)) - expected).subs(circle))
zero(deriv(2 * T + yy / 2))
# The sign-blind locus: even a nonzero Y can have identical first relative jets.
blind = {v: 0, w: 1, xx: 0, zz: 4 * E * S**3}
zero(sp.Matrix([at_constraint(deriv(f)).subs(blind) for f in (l1, l2)]))
print("PASS gauge-invariant clock rates, angular constraint and exceptional analyzer locus")

r1 = Hclock.diff(P)
r2 = deriv(r1)
r3 = deriv(r2)
def conjugate_difference(expr):
    expr = at_constraint(expr).subs(circle)
    return sp.factor(expr - expr.subs(yy, -yy))


zero(conjugate_difference(r1))
zero(conjugate_difference(r2))
zero(conjugate_difference(r3) + 3 * E * yy * xx * C / (8 * lam**3 * S**2))
for sign in (-1, 1):
    z_test = sp.Matrix([1, 1 + sign * sp.I])
    assert [value(z_test, t) for t in [I2, L, sp.I * J, K]] == [3, 2, 2 * sign, -1]
    zero(at_constraint(deriv(l1)).subs(circle).subs({xx: 2, yy: 2 * sign})
         - sign / (lam * S**2))
print("PASS unequal intrinsic radius third jets at equal stress, radius, rate and acceleration")

# At a circularly polarized datum solve for both real free Fourier entries
# using first jets; differentiate the actual Hamiltonian again before imposing D.
Qx, Qy = sp.symbols('Qx Qy', real=True)
hfree = -sp.Matrix([Qx - Qy, 0, Qx + Qy]) / 2
native_first = 2 * hfree.cross(B3)
native_second = 2 * hfree.cross(native_first)
circ = {xx: 0, yy: nx, zz: 0, v: 0, w: 1}
coupled_first = sp.Matrix([at_constraint(deriv(b)).subs(circ) for b in B3])
match = sp.solve(list((native_first.subs(circ) - coupled_first)), [Qx, Qy], dict=True)
assert len(match) == 1 and match[0] == {Qx: E * S / (2 * lam), Qy: E * S / (2 * lam)}
z_second = at_constraint(deriv(deriv(zz))).subs(circ)
free_z_second = native_second[2].subs(circ).subs(match[0])
zero(z_second - free_z_second + E * nx**2 / (4 * lam**2 * S))
print("PASS fixed free native Fourier momentum uniquely matches first jet and fails second jet")
