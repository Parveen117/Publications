"""Exact controls for the projected/total current completion in H208."""

import sympy as sp


def check_zero(expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    assert all(sp.simplify(entry) == 0 for entry in entries), expr


u, v, a, b, p, q = sp.symbols("u v a b p q", real=True)
m11, m22, m12 = sp.symbols("m11 m22 m12", real=True)
M = sp.Matrix([[m11, m12], [m12, m22]])
root2 = sp.sqrt(2)
Kdiag = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
theta = sp.pi / 8
R = sp.Matrix([[sp.cos(theta), -sp.sin(theta)],
               [sp.sin(theta), sp.cos(theta)]])
check_zero(R.T * ((Kdiag + L) / 2) * R - Kdiag / root2)
check_zero(R.T * ((Kdiag - L) / 2) * R + L / root2)
density = sp.trace(M)
jx, jy = (m11 - m22) / root2, -root2 * m12
check_zero(density**2 / 2 - jx**2 - jy**2 - 2 * M.det())


def divergence(gram):
    return root2 * (gram[0, 0].diff(v) + gram[1, 1].diff(u))


origin = {u: 0, v: 0}
lp, lm = sp.symbols("lambda_plus lambda_minus", positive=True)
# A rational area-compatible example with nonzero exchange. The mixed
# trace is -ab but the two diagonal accelerations differ from H199.
C = sp.Matrix([[1 + a * u, b * v],
               [0, 1 + b * v / (1 + a * u)]])
G = C.T * C
check_zero(C.det() - (1 + a * u + b * v))
check_zero(C[:, 1].subs(v, 0) - sp.Matrix([0, 1]))
check_zero(C[:, 0].subs(u, 0) - sp.Matrix([1, 0]))
X = C.diff(u, v).subs(origin)
check_zero(X - sp.diag(0, -a * b))
rads = [lp + G[0, 0].subs(v, 0) - G[0, 0],
        lm + G[1, 1].subs(u, 0) - G[1, 1]]
for rad, level in zip(rads, [lp, lm]):
    check_zero(rad.subs(u, 0) - level)
    check_zero(rad.subs(v, 0) - level)
H = sp.Matrix([[sp.sqrt(rad) for rad in rads]])
T = G + H.T * H
check_zero(divergence(T))
K = divergence(G)
check_zero(K.subs(origin))
check_zero((K.diff(u) + K.diff(v)).subs(origin) / root2 + 2 * a * b)
check_zero((divergence(H.T * H) + K))
Z = H.diff(u, v).subs(origin)
check_zero(Z - sp.Matrix([[0, a * b / sp.sqrt(lm)]]))

# For a general coupled characteristic, differentiate the hidden
# amplitude using constant full norm and check the exact skew action.
c1, c2, d1, d2, h = sp.symbols("c1 c2 d1 d2 h", real=True, nonzero=True)
c = sp.Matrix([c1, c2, 0])
dc = sp.Matrix([d1, d2, 0])
e = sp.Matrix([0, 0, 1])
omega = (dc * e.T - e * dc.T) / h
check_zero(omega + omega.T)
check_zero(omega * (c + h * e) - (dc - e * c.dot(dc) / h))

# Two hidden rows include both rank-one and genuinely rank-two cases.
A, B, E, F = sp.symbols("A B E F", real=True)
H0 = sp.Matrix([[A, B], [E, F]])
B0 = H0.T * H0
I = sp.eye(2)
excess = 2 * ((I + B0).det() - 1)
check_zero(excess - 2 * (sum(x**2 for x in H0) + (A * F - B * E)**2))
# Cauchy--Schwarz in the two column lengths and signs is in the proof.
# Explicit H199 norm product from its mixed-equation corner evaluation.
lam = sp.symbols("lambda", positive=True)
X199 = -a * b * (I + (sp.Rational(1, 2) + p * q) * L) / 2
hm = sp.Matrix([[sp.sqrt(lam), sp.sqrt(lam)]])
zm = sp.Matrix([[-X199[i, i] / hm[0, i] for i in range(2)]])
surcharge = 2 * ((I + hm.T * hm).det() - 1)
check_zero(surcharge - 4 * lam)
check_zero(surcharge * zm.dot(zm) - 2 * a**2 * b**2)

# Full versus projected area at an arbitrary SPD Gram, for one row.
row = sp.Matrix([[A, B]])
check_zero((M + row.T * row).det() - M.det()
           - (row * M.adjugate() * row.T)[0])

# Constant nonzero background cannot be hidden by a single overall
# rescaling on H199's two axes, including arbitrary-rank backgrounds.
x, y = sp.symbols("x y", real=True)
G_u_axis = sp.diag((1 + x)**2, 1)
C_v_axis = sp.Matrix([[1, y], [0, 1 + y]])
G_v_axis = C_v_axis.T * C_v_axis
ratio_u = (G_u_axis + B0).det() / G_u_axis.det()
check_zero(ratio_u - (1 + B0[1, 1] + (B0[0, 0] + B0.det()) / (1 + x)**2))
# PSD with B0[0,0]=0 implies the first column of H0 vanishes.
one_col = B0.subs({A: 0, E: 0})
ratio_v = (G_v_axis + one_col).det() / G_v_axis.det()
check_zero(ratio_v - (1 + one_col[1, 1] / (1 + y)**2))

# Nonconstant incoming hidden data can affect the jet even at H(0)=0.
d = a * b / 2 - 1
Hvariable = sp.Matrix([[d * u + v, u + d * v]])
Kvar = divergence(Hvariable.T * Hvariable)
check_zero(Kvar.subs(origin))
check_zero(Kvar.diff(u).subs(origin) - root2 * a * b)
check_zero(Kvar.diff(v).subs(origin) - root2 * a * b)

print("H208 exact: full-current lift, skew transfer, deficit surcharge,")
print("sharp H199 tradeoff and calibration/variable-axis controls pass.")
