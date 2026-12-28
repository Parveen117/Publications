"""Exact algebraic controls for H203's marked native-current exchange gate."""

import sympy as sp


def check(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(sp.factor(item)) == 0 for item in entries), value


a, b, p, q, x, y, z = sp.symbols("a b p q x y z", real=True)
u, v = sp.symbols("u v", real=True)
I = sp.eye(2)
L = sp.Matrix([[0, 1], [1, 0]])

# Verify the R36 x-generator and native quadratic current in its fixed
# characteristic eigenbasis.  The component pair itself may be arbitrary.
Ax = sp.Matrix([[1, 1], [1, -1]]) / 2
check(Ax**2 - I / 2)
c = sp.sqrt(2 + sp.sqrt(2)) / 2
s = sp.sqrt(2 - sp.sqrt(2)) / 2
P = sp.Matrix([[c, -s], [s, c]])
check(P.T * P - I)
check(P.T * Ax * P - sp.diag(sp.sqrt(2) / 2, -sp.sqrt(2) / 2))

r11, r12, r21, r22 = sp.symbols("r11 r12 r21 r22", real=True)
R = sp.Matrix([[r11, r21], [r12, r22]])
H = R.T * R
ra, rb, h = H[0, 0], H[1, 1], H[0, 1]
n = ra + rb
jx = (ra - rb + 2 * h) / 2
jy = (ra - rb - 2 * h) / 2
Hchar = P.T * H * P
check(n - sp.trace(Hchar))
check(jx - (Hchar[0, 0] - Hchar[1, 1]) / sp.sqrt(2))
check(n**2 / 2 - jx**2 - jy**2 - 2 * H.det())
check(Hchar.det() - H.det())
print("R36 characteristic current and mismatch/Gram identities: PASS")

A = sp.diag(a, 0)
B = sp.Matrix([[0, b], [0, b]])
X = sp.Matrix([[x, y], [z, -a * b - x]])
check(sp.trace(X) + sp.trace(A) * sp.trace(B) - sp.trace(A * B))
Guv = X.T + X + A.T * B + B.T * A
Guu = 2 * A.T * A  # Both pure second cut jets vanish at the corner.
Gvv = 2 * B.T * B
Ku = sp.sqrt(2) * (Guv[0, 0] + Guu[1, 1])
Kv = sp.sqrt(2) * (Gvv[0, 0] + Guv[1, 1])
check(Ku - 2 * sp.sqrt(2) * x)
check(Kv - 2 * sp.sqrt(2) * (-a * b - x))
check(Ku + Kv + 2 * sp.sqrt(2) * a * b)
check((Ku + Kv) / sp.sqrt(2) + 2 * a * b)
check(Ku**2 + Kv**2 - 4 * a**2 * b**2 - 16 * (x + a * b / 2)**2)
print("Generic area-corrected cut current defect and sharp bound: PASS")

Cfree = sp.Matrix([[1 + a * sp.sin(u), b * sp.sin(v)],
                   [0, 1 + b * sp.sin(v)]])
Gfree = Cfree.T * Cfree
Kfree = sp.sqrt(2) * (Gfree[0, 0].diff(v) + Gfree[1, 1].diff(u))
check(Kfree)
check(Cfree.det().diff(u, v).subs({u: 0, v: 0}) - a * b)
check(Cfree.det() - (1 + a * sp.sin(u)) * (1 + b * sp.sin(v)))

X199 = -a * b * (I + (sp.Rational(1, 2) + p * q) * L) / 2
check(sp.trace(X199) + a * b)
check(X199[0, 0] + a * b / 2)
check(X199[1, 1] + a * b / 2)
check(Ku.subs({x: X199[0, 0]}) + sp.sqrt(2) * a * b)
check(Kv.subs({x: X199[0, 0]}) + sp.sqrt(2) * a * b)
rho0 = (1 + a * sp.sin(u)) * (1 + b * sp.sin(v))
rhoint = 1 + a * sp.sin(u) + b * sp.sin(v)
check(2 * Cfree.det()**2 - 2 * rho0**2)
check(rho0 - rhoint - a * b * sp.sin(u) * sp.sin(v))
check(rhoint.diff(u, v))
print("Free flow and H199 all-polarization saturation: PASS")
