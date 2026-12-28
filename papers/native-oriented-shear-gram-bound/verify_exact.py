"""Exact QG-H176 shear Gram, frame and constrained-pair controls."""

import sympy as sp


def matzero(matrix):
    return all(sp.simplify(z) == 0 for z in matrix)


I = sp.eye(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
a, b, c, d, tau, ups = sp.symbols(
    "a b c d tau ups", real=True
)
An = tau * I + a * K + b * L
As = ups * I + c * K + d * L
F = -(An * As - As * An) / 4
f = (a * d - b * c) / 2
assert matzero(F - f * J)

Wn = An - sp.trace(An) * I / 2
Ws = As - sp.trace(As) * I / 2
sn2 = sp.trace(Wn * Wn) / 2
ss2 = sp.trace(Ws * Ws) / 2
mixed = sp.trace(Wn * Ws) / 2
assert sp.simplify(sn2 - a**2 - b**2) == 0
assert sp.simplify(ss2 - c**2 - d**2) == 0
assert sp.simplify(mixed - a * c - b * d) == 0
assert sp.simplify(4 * f**2 - (sn2 * ss2 - mixed**2)) == 0
print("Tracefree commutator and oriented Gram determinant: passed")

# A nonidentity positive metric: orthonormalization is not an
# assumption G=I.  Construct coordinate metric changes from arbitrary
# real symmetric orthonormal-frame changes and verify they are
# symmetric and produce the same curvature.
G = sp.Matrix([[2, 1], [1, 3]])
E = (G.cholesky().T).inv()
assert matzero(E.T * G * E - I)
assert sp.simplify(E.det()) > 0
Vn = E * An * E.inv()
Vs = E * As * E.inv()
Gn = G * Vn
Gs = G * Vs
assert matzero(Gn - Gn.T)
assert matzero(Gs - Gs.T)
F_coord = -(Vn * Vs - Vs * Vn) / 4
assert matzero(E.inv() * F_coord * E - f * J)

R = sp.Matrix([[1, -1], [1, 1]]) / sp.sqrt(2)
assert matzero(R * R.T - I) and sp.simplify(R.det() - 1) == 0
assert matzero(R * K * R.T - L)
F_rot = -(R.T * An * R * R.T * As * R
          - R.T * As * R * R.T * An * R) / 4
assert matzero(F_rot - f * J)
phi = sp.symbols("phi", real=True)
Q = sp.Matrix([[sp.cos(phi), -sp.sin(phi)], [sp.sin(phi), sp.cos(phi)]])
passive = Q.T * (a * K + b * L) * Q
assert sp.trigsimp(passive[0, 0] - a * sp.cos(2 * phi)
                  - b * sp.sin(2 * phi)) == 0
assert sp.trigsimp(passive[0, 1] + a * sp.sin(2 * phi)
                  - b * sp.cos(2 * phi)) == 0
print("Nonidentity SPD frame, SO(2) covariance and 45-degree axes: passed")

# Full-chart H170 constrained pair at x=0 and its pointwise extension
# in the symmetric-root frame.  The underlying positive electric
# energy and constraints are independently checked by H170.
beta = eta = sp.Rational(1, 4)
for sign in (1, -1):
    Vn_h = -6 * I + sign * 4 * beta * K
    Vs_h = eta * L
    fh = -(Vn_h * Vs_h - Vs_h * Vn_h) / 4
    assert matzero(fh - sign * sp.Rational(1, 8) * J)
    dn = (sp.trace(Vn_h * Vn_h)
          - sp.trace(Vs_h * Vs_h)) / 4
    assert sp.simplify(dn - sp.Rational(591, 32)) == 0
    wn = Vn_h - sp.trace(Vn_h) * I / 2
    ws = Vs_h - sp.trace(Vs_h) * I / 2
    assert sp.simplify(sp.trace(wn * wn) / 2 - 1) == 0
    assert sp.simplify(sp.trace(ws * ws) / 2 - sp.Rational(1, 16)) == 0
    assert sp.simplify(sp.trace(wn * ws)) == 0
print("H170 same scalar 591/32, opposite spin ±1/8, sharp bound: passed")

t, u = sp.symbols("t u", real=True)
iso_n, iso_s = t * I, u * I
iso_d = (sp.trace(iso_n * iso_n)
         - sp.trace(iso_s * iso_s)) / 4
assert sp.simplify(iso_d - (t**2 - u**2) / 2) == 0
assert matzero(iso_n * iso_s - iso_s * iso_n)
print("H165 isotropic proper-rate reduction and flat spin: passed")
