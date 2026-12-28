"""Exact corner controls for H205's complementary dot/wedge readings."""

import sympy as sp

a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)
x11, x12, x21, x22 = sp.symbols("x11 x12 x21 x22", real=True)
pa, qa, pb, qb = sp.symbols("pa qa pb qb", real=True)
u, v = sp.symbols("u v", real=True)


def check(expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    assert all(sp.simplify(z) == 0 for z in entries), expr


r, s = sp.Matrix([a1, a2]), sp.Matrix([b1, b2])
A = sp.Matrix([[a1, 0], [a2, 0]])
B = sp.Matrix([[0, b1], [0, b2]])
X = sp.Matrix([[x11, x12], [x21, x22]])
P = sp.Matrix([[pa, 0], [qa, 0]])
Q = sp.Matrix([[0, pb], [0, qb]])
C = sp.eye(2) + u * A + v * B + u * v * X + u**2 * P / 2 + v**2 * Q / 2
G = C.T * C
rho = C.det()
at0 = {u: 0, v: 0}
dot = (r.T * s)[0]
wedge = a1 * b2 - a2 * b1
J = sp.Matrix([[0, -1], [1, 0]])
Gu, Gv = G.diff(u).subs(at0), G.diff(v).subs(at0)
spin = -(Gu * Gv - Gv * Gu) / 4
check(spin - dot * J / 2)
check(rho.diff(u, v).subs(at0) - sp.trace(X) - wedge)
check(G[1, 1].diff(u, 2).subs(at0))
check(G[0, 0].diff(v, 2).subs(at0))

K = sp.sqrt(2) * (G[0, 0].diff(v) + G[1, 1].diff(u))
Ku, Kv = K.diff(u).subs(at0), K.diff(v).subs(at0)
check(K.subs(at0))
check(Ku - 2 * sp.sqrt(2) * x11)
check(Kv - 2 * sp.sqrt(2) * x22)
check((Ku + Kv) / sp.sqrt(2) - 2 * sp.trace(X))
solved = {x22: -wedge - x11}
check((Ku + Kv).subs(solved) + 2 * sp.sqrt(2) * wedge)
check((Ku**2 + Kv**2 - 4 * wedge**2).subs(solved)
      - 16 * (x11 + wedge / 2)**2)
check(dot**2 + wedge**2 - (r.T * r)[0] * (s.T * s)[0])
check((2 * dot / 2)**2 + ((-2 * wedge) / 2)**2
      - (r.T * r)[0] * (s.T * s)[0])
print("Generic cut jets, area/exchange, spin and complementary identity: PASS")

ct, st = sp.symbols("ct st", real=True)
R = sp.Matrix([[ct, -st], [st, ct]])
rr, ss = R * r, R * s
rot = {ct**2: 1 - st**2}
check(sp.expand((rr.T * ss)[0] - dot).subs(rot))
check(sp.expand(rr[0] * ss[1] - rr[1] * ss[0] - wedge).subs(rot))
a, b = sp.symbols("a b", real=True)
diagonal = {a1: a, a2: 0, b1: b, b2: b}
check((dot - a * b).subs(diagonal))
check((wedge - a * b).subs(diagonal))
check((dot / 2 + (-2 * wedge) / 4).subs(diagonal))
xi, zeta = sp.sqrt(2) * r, sp.sqrt(2) * s
check((xi.T * zeta)[0] / 2 - dot)
check(xi[0] * zeta[1] - xi[1] * zeta[0] - 2 * wedge)
print("Oriented frame, H199 diagonal and calibrated response coefficients: PASS")
