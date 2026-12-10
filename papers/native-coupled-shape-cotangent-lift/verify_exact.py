"""Exact finite identities in H224's classical and Gaussian computations."""

from fractions import Fraction

import sympy as sp


def zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


r, rho, e, hbar = sp.symbols("r rho e hbar", positive=True)
chi = sp.symbols("chi", real=True)
E = sp.Matrix([[r, 0], [chi*r, 1/r]])
S = E * E.T
Ds = lambda matrix: r * matrix.diff(r)
frames = [E.inv() * Ds(E), E.inv() * E.diff(chi)]
gs, gc = frames
zero(E.det()-1)
zero(gs-sp.diag(1, -1))
zero(gc-sp.Matrix([[0, 0], [r**2, 0]]))
zero(Ds(gc) - gs.diff(chi) + gs*gc - gc*gs)

b, p, db = [sp.Matrix(sp.symbols(prefix + "0:2")) for prefix in ("b", "p", "u")]
ds, dc = sp.symbols("ds dc")
a = e * E * b
pi = E.inv().T * p / e
frame_delta = gs*ds + gc*dc
da = e*(E*db + (Ds(E)*ds+E.diff(chi)*dc)*b)
zero(pi.dot(da) - p.dot(db) - p.dot(frame_delta*b))
zero(e**2*pi.dot(S*pi) - p.dot(p))
zero(da.dot(S.inv()*da)/e**2 - (db+frame_delta*b).dot(db+frame_delta*b))

p11, p12, p22, A, pa = sp.symbols("p11 p12 p22 A pa")
old = sp.Matrix([[p11, p12], [p12, p22]])
G = rho*S
X = rho*E.T*old*E
T = sp.trace(old*G)
P_s = sp.trace(old*Ds(G))
P_chi = sp.trace(old*G.diff(chi))
zero(T-sp.trace(X))
zero(P_s-2*(X[0, 0]-X[1, 1]))
zero(P_chi-2*r**2*X[0, 1])
old_kinetic = (A*pa)**2 + sp.trace((G*old)**2) - (A*pa+T)**2/2
new_kinetic = (A*pa)**2/2 - A*pa*T + P_s**2/8 + P_chi**2/(2*r**4)
zero(old_kinetic-new_kinetic)

electric, magnetic = [sp.Matrix(sp.symbols(prefix + "0:2"))
                      for prefix in ("g", "m")]
energy = (e**2*electric.dot(S*electric)+magnetic.dot(S.inv()*magnetic)/e**2)/2
zero(energy.diff(chi).subs(chi, 0) -
     r**2*(e**2*electric[0]*electric[1]-magnetic[0]*magnetic[1]/e**2))


def symmetric(mat):
    return (mat+mat.T)/2


dS = [Ds(S), S.diff(chi)]
covariance = sp.Matrix(2, 2, lambda i, j: sp.trace(
    symmetric(frames[i])*symmetric(frames[j])))
for i in range(2):
    for j in range(2):
        zero(covariance[i, j] - sp.trace(S.inv()*dS[i]*S.inv()*dS[j])/4)
zero(covariance-sp.diag(2, r**4/2))

# Wick's three pairings for the covariance of two Gaussian quadratic readings.
B = sp.Matrix(2, 2, sp.symbols("bb0:4"))
C = sp.Matrix(2, 2, sp.symbols("cc0:4"))
wick = sum(
    B[i,j]*C[k,l]*(int(i==k and j==l)+int(i==l and j==k))
    for i in range(2) for j in range(2) for k in range(2) for l in range(2)
)
zero(wick/4 - sp.trace(symmetric(B)*symmetric(C))/2)

# Relative singular values and the Gaussian amplitude for the two dilations.
t = sp.symbols("t", positive=True)  # t is exp(rapidity)
tr = t**2+t**-2
ch = (t+t**-1)/2
sh = (t-t**-1)/2
zero(ch**-2 - 4/(2+tr))
zero(4*sh**2 - (tr-2))
single_overlap_squared = 2*t/(1+t**2)
zero(single_overlap_squared-1/ch)
print("H224 passed: coupled chart, shift, stress, shape covariance and vacuum overlap.")

# Two-sided Fourier count for a spatially varying relative shear (8).
strength = sp.symbols("strength", real=True)
x_var = sp.symbols("x", real=True)
chi_x = strength * sp.cos(x_var)
relative = sp.Matrix([[1, 0], [chi_x, 1]])
inverse_transpose = relative.inv().T
creation_multiplier = (relative - inverse_transpose) / 2
shape_one = relative * relative.T
zero(creation_multiplier.T * creation_multiplier
     - sp.eye(2) * chi_x**2 / 4)
zero(sp.trace(creation_multiplier.T * creation_multiplier)
     - (sp.trace(shape_one) / 2 - 1))
assert sp.integrate(sp.trace(creation_multiplier.T * creation_multiplier),
                    (x_var, -sp.pi, sp.pi)) / (2 * sp.pi) == strength**2 / 4
# Constant comparison: each signed frequency contributes two polarizations.
constant_d = (sp.diag(t, 1 / t) - sp.diag(1 / t, t)) / 2
zero(sp.trace(constant_d.T * constant_d) - 2 * sh**2)

for cutoff in (1, 2, 3, 8, 19):
    retained = set(range(-cutoff, cutoff+1)) - {0}
    compressed = Fraction(0)
    for incoming in retained:
        for outgoing in (incoming - 1, incoming + 1):
            if outgoing in retained:
                compressed += (Fraction(abs(outgoing), abs(incoming))
                               + Fraction(abs(incoming), abs(outgoing))) / 16
    assert compressed == (2 * cutoff - 1 - Fraction(1, cutoff)) / 4
print("H224 passed: smooth-shape creation density and finite shear control.")
