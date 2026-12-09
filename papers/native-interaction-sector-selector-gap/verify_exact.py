"""Exact finite checks for H201's conditional selector/jet claims.

Requires Python 3 and SymPy.  The local existence and constraint
propagation theorem is H199's analytic proof, not inferred from jets.
"""

import sympy as sp

a, b, p, q, z = sp.symbols("a b p q z", real=True)
I = sp.eye(2)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
e1, e2 = I[:, 0], I[:, 1]
A = sp.diag(a, 0)
B = sp.Matrix([[0, b], [0, b]])
f, k = p * a * e1, q * b * e2


def exact_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


def mixed_cut(C, Cu, Cv, fu, kv):
    G = C.T * C
    Gi = G.inv()
    U = Cu.T * C + C.T * Cu
    V = Cv.T * C + C.T * Cv
    lu = sp.trace(Gi * U) / 2
    lv = sp.trace(Gi * V) / 2
    W = (-(fu * kv.T + kv * fu.T - (fu.T * Gi * kv)[0] * G)
         - (lu * V + lv * U) / 2
         + (U * Gi * V + V * Gi * U) / 2)
    X = C.inv().T * (W - Cu.T * Cv - Cv.T * Cu) / 2
    return X, W, U, V


X, W, Gu, Gv = mixed_cut(I, A, B, f, k)
expected = -a * b * (I + (sp.Rational(1, 2) + p * q) * L) / 2
exact_zero(X - expected)
exact_zero(sp.trace(X) + a * b)
exact_zero(X.subs({p: 0, q: 0}) + a * b * (I + L / 2) / 2)
calibration = {q: -1 / (2 * p)}
exact_zero(X.subs(calibration) + a * b * I / 2)
exact_zero((X.T * X).trace()
           - a**2 * b**2 * (1 + (sp.Rational(1, 2) + p*q)**2) / 2)
exact_zero((X.T * X).trace().subs({p: 0, q: 0}) - 5 * a**2 * b**2 / 8)
exact_zero((X.T * X).trace().subs(calibration) - a**2 * b**2 / 2)
exact_zero(-(Gu * Gv - Gv * Gu) / 4 - a * b * J / 2)
base = sp.Matrix([[0, -1], [-1, 0]])
g = sp.diag(base, I)
F = sp.zeros(4)
F[0, 2] = p * a
F[1, 3] = q * b
F = F - F.T
gi = g.inv()
Fup = gi * F * gi
F2 = sum(F[i, j] * Fup[i, j] for i in range(4) for j in range(4))
R = F * gi * F.T - g * F2 / 4
expected_R = sp.Matrix([[p**2 * a**2, 0, 0, 0],
                        [0, q**2 * b**2, 0, 0],
                        [0, 0, 0, -p * q * a * b],
                        [0, 0, -p * q * a * b, 0]])
exact_zero(R - expected_R)
exact_zero(sp.trace(gi * R * gi * R) - 4 * p**2 * q**2 * a**2 * b**2)
# Wedge F∧F in the oriented (u,v,X¹,X²) coordinate volume.
eps_f = (F[0, 1] * F[2, 3] - F[0, 2] * F[1, 3]
         + F[0, 3] * F[1, 2]) * 2
exact_zero(eps_f + 2 * p * q * a * b)

u, v = sp.symbols("u v", real=True)
Cseed = I + A * sp.sin(u) + B * sp.sin(v)
rho = 1 + a * sp.sin(u) + b * sp.sin(v)
exact_zero(Cseed.det() - rho - a * b * sp.sin(u) * sp.sin(v))
exact_zero(rho.diff(u, v))
exact_zero(Cseed.subs(v, 0) - sp.diag(1 + a * sp.sin(u), 1))
exact_zero(Cseed.subs(u, 0)
           - sp.Matrix([[1, b * sp.sin(v)], [0, 1 + b * sp.sin(v)]]))

# The incident null constraint is tested at arbitrary positions, not
# just at the corner.  The base-axis M derivative is H199.4.
s, ds, dds = sp.symbols("s ds dds", real=True)
r = 1 + s
for Caxis, role, strength, h in (
        (sp.diag(r, 1), e1, p, 0),
        (sp.Matrix([[1, s], [0, r]]), e2, q, sp.Rational(1, 2))):
    Gaxis = Caxis.T * Caxis
    Gi_axis = Gaxis.inv()
    ell_i = ds / r
    ell_ii = dds / r - ell_i**2
    Mi = -dds / ds - h * ell_i - strength**2 * r * ds
    Vi = Gi_axis * Gaxis.diff(s) * ds
    incident = strength * ds * Caxis.T * role
    Rii = -ell_ii - Mi * ell_i - sp.trace(Vi**2) / 4
    exact_zero(Rii - (incident.T * Gi_axis * incident)[0])
    exact_zero(Rii - strength**2 * ds**2)

# Differentiate the actual mixed cut and Gram equations along u.
# Cuu(0)=0 for the prescribed sine trace; fu is its prescribed
# axis derivative, while ku=beta_uv follows from Maxwell evolution.
Su = a * I - Gu
Sv = b * I - Gv
ku = -(Su * k + Sv * f) / 2
fu = p * a**2 * e1
exact_zero(ku + a * b * (p * e1 + (q - p) * e2) / 2)
Xz, Wz, _, _ = mixed_cut(I + z * A, A, B + z * X,
                         f + z * fu, k + z * ku)
Y = Xz.diff(z).subs(z, 0).subs(calibration)
expected_Y = a**2 * b * sp.Matrix([
    [2 * (p**2 + 1), -(2 * p**2 - 1)],
    [-(2 * p**2 - 1), -2 * (p**2 - 3)]]) / 8
exact_zero(Y - expected_Y)
Xcal = X.subs(calibration)
G3 = Y.T + Y + 2 * Xcal.T * A + 2 * A.T * Xcal
W3 = Wz.diff(z).subs(z, 0).subs(calibration)
exact_zero(G3 - W3)  # independent Gram and cut evolution routes
exact_zero(G3[0, 0] - a**2 * b * (p**2 - 3) / 2)
exact_zero(G3[0, 0].subs(p, 2) - G3[0, 0].subs(p, 1)
           - 3 * a**2 * b / 2)
exact_zero(X.subs({p: 1, q: -sp.Rational(1, 2)})
           - X.subs({p: 2, q: -sp.Rational(1, 4)}))

print("H201 exact: common incoming cuts, vacuum/electrovac axis constraints,")
print("sharp-cost second-jet family, spin, and third-jet strength recovery pass.")
