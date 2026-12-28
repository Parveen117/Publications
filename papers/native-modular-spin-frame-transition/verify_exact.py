"""Exact H189 modular shape connection and cusp-loop controls."""

import sympy as sp


x = sp.symbols("x", real=True)
v = sp.symbols("v", positive=True)
J = sp.Matrix([[0, -1], [1, 0]])
I = sp.eye(2)


def shape(xx, yy):
    return sp.Matrix([[1, xx], [xx, xx**2 + yy**2]]) / yy


def frame(xx, yy):
    return sp.Matrix([[sp.sqrt(yy), -xx / sp.sqrt(yy)],
                      [0, 1 / sp.sqrt(yy)]])


S = shape(x, v)
E = frame(x, v)
assert sp.simplify(E.T * S * E - I) == sp.zeros(2)
assert sp.simplify(E.det() - 1) == 0
Cx = sp.simplify(E.inv() * (E.diff(x) + S.inv() * S.diff(x) * E / 2))
Cv = sp.simplify(E.inv() * (E.diff(v) + S.inv() * S.diff(v) * E / 2))
assert sp.simplify(Cx - J / (2 * v)) == sp.zeros(2)
assert sp.simplify(Cv) == sp.zeros(2)
print("Upper-triangular orthonormal frame and half-area connection: passed")

# T=[[1,1],[0,1]]: z -> z+1 with zero frame transition.
T = sp.Matrix([[1, 1], [0, 1]])
assert sp.simplify(T.T * S * T - shape(x + 1, v)) == sp.zeros(2)
assert sp.simplify(frame(x + 1, v) - T.inv() * E) == sp.zeros(2)

# S0=[[0,-1],[1,0]]: z -> -1/z.  Its connection transition is d arg z.
S0 = J
D = x**2 + v**2
xp, vp = -x / D, v / D
assert sp.simplify(S0.T * S * S0 - shape(xp, vp)) == sp.zeros(2)
rot = sp.Matrix([[x, -v], [v, x]]) / sp.sqrt(D)
assert sp.simplify(rot.T * rot - I) == sp.zeros(2)
assert sp.simplify(frame(xp, vp) - S0.inv() * E * rot) == sp.zeros(2)
pull_A = sp.Matrix([sp.diff(xp, x), sp.diff(xp, v)]) / (2 * vp)
A = sp.Matrix([1 / (2 * v), 0])
darg = sp.Matrix([-v / D, x / D])
assert sp.simplify(pull_A - A - darg) == sp.zeros(2, 1)
jac = sp.det(sp.Matrix([[sp.diff(xp, x), sp.diff(xp, v)],
                        [sp.diff(vp, x), sp.diff(vp, v)]]))
assert sp.simplify(jac / vp**2 - 1 / v**2) == 0
print("T/S modular generators, nontrivial frame transition and area invariance: passed")

# A nonidentity re-marking U=[[1,0],[1,1]] at an exact nonidentity shape.
U = sp.Matrix([[1, 0], [1, 1]])
q = {x: sp.Rational(2, 3), v: sp.Rational(5, 4)}
zxp = (x + x**2 + v**2) / ((1 + x)**2 + v**2)
zvp = v / ((1 + x)**2 + v**2)
theta_d = (1 + x)**2 + v**2
rot_u = sp.Matrix([[1 + x, -v], [v, 1 + x]]) / sp.sqrt(theta_d)
assert sp.simplify((U.T * S * U - shape(zxp, zvp)).subs(q)) == sp.zeros(2)
assert sp.simplify((frame(zxp, zvp) - U.inv() * E * rot_u).subs(q)) == sp.zeros(2)
pull_u = sp.Matrix([sp.diff(zxp, x), sp.diff(zxp, v)]) / (2 * zvp)
darg_u = sp.Matrix([-v / theta_d, (1 + x) / theta_d])
assert sp.simplify(pull_u - A - darg_u) == sp.zeros(2, 1)

# The center is invisible to S but rotates transverse vector components.
minus_I = -I
assert sp.simplify(minus_I.T * S * minus_I - S) == sp.zeros(2)
assert sp.simplify(E - minus_I.inv() * E * minus_I) == sp.zeros(2)
assert minus_I != I
print("Nonidentity modular action and central -I vector sign: passed")

v2, v3 = sp.Rational(2), sp.Rational(3)
angle2, angle3 = -1 / (2 * v2), -1 / (2 * v3)
strip_area = 1 / v2 - 1 / v3
assert angle2 == -sp.Rational(1, 4)
assert angle3 == -sp.Rational(1, 6)
assert sp.simplify(angle2 - angle3 + strip_area / 2) == 0
assert strip_area == sp.Rational(1, 6)

# Endpoint transition and connection shift cancel under a frame rotation
# phi=k*x, for the same T-identified loop at any positive height.
k = sp.symbols("k", real=True)
gauge_phi = k * x
theta_gauged = sp.simplify(gauge_phi.subs(x, sp.Rational(1, 2))
                           - gauge_phi.subs(x, -sp.Rational(1, 2)))
integral_gauged = 1 / (2 * v) + k
assert sp.simplify(theta_gauged - integral_gauged + 1 / (2 * v)) == 0
print("Continuous cusp phases and signed strip-area difference: passed")
