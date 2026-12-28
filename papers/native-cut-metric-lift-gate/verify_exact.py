"""Exact 4D vacuum, spin-blindness and marked Gram controls for QG-H168."""

import sympy as sp

u, v, x, y, k, s = sp.symbols("u v x y k s", real=True)
coords = (u, v, x, y)


def tensors(a, b):
    """Full Levi-Civita tensors for -2 du dv + a(u)^2 dx^2 + b(u)^2 dy^2."""
    g = sp.Matrix([[0, -1, 0, 0], [-1, 0, 0, 0],
                   [0, 0, a**2, 0], [0, 0, 0, b**2]])
    gi = g.inv()
    gamma = [[[sp.simplify(sum(
        gi[i, h] * (sp.diff(g[h, j], coords[l])
                    + sp.diff(g[h, l], coords[j])
                    - sp.diff(g[j, l], coords[h])) / 2
        for h in range(4))) for l in range(4)] for j in range(4)]
        for i in range(4)]

    def riem(i, j, m, n):
        return sp.simplify(
            sp.diff(gamma[i][n][j], coords[m])
            - sp.diff(gamma[i][m][j], coords[n])
            + sum(gamma[i][m][h] * gamma[h][n][j]
                  - gamma[i][n][h] * gamma[h][m][j]
                  for h in range(4)))

    ric = sp.Matrix(4, 4, lambda j, n:
                    sp.simplify(sum(riem(i, j, i, n)
                                    for i in range(4))))
    ruxux = sp.simplify(sum(g[0, i] * riem(i, 2, 0, 2)
                               for i in range(4)))
    ruyuy = sp.simplify(sum(g[0, i] * riem(i, 3, 0, 3)
                               for i in range(4)))
    return g, gamma, ric, ruxux, ruyuy


g0, gamma0, ric0, ruxux0, ruyuy0 = tensors(sp.Integer(1), sp.Integer(1))
g1, gamma1, ric1, ruxux1, ruyuy1 = tensors(sp.cos(k*u), sp.cosh(k*u))
assert ric0 == sp.zeros(4)
assert ric1 == sp.zeros(4)
assert ruxux0 == ruyuy0 == 0
assert sp.simplify(sp.expand_trig(ruxux1 - k**2*sp.cos(k*u)**2).rewrite(sp.sin)) == 0
assert sp.simplify(sp.expand_trig(ruyuy1 + k**2*sp.cosh(k*u)**2).rewrite(sp.sinh)) == 0
assert g1.subs(u, 0) == g0
assert sp.diff(g1, u).subs(u, 0) == sp.zeros(4)

# A stronger Ricci-flat pair is conformal in the transverse fiber.
f = 1+s*sp.log(1+u)
gflat, _, ricflat, rxf, ryf = tensors(1+u, sp.Integer(1))
gcon, _, riccon, rxc, ryc = tensors((1+u)*f, f)
assert ricflat == riccon == sp.zeros(4)
assert rxf == ryf == 0
assert sp.simplify(rxc.subs(u, 0)+s) == 0
assert sp.simplify(ryc.subs(u, 0)-s) == 0
assert sp.simplify(gcon[2, 2]-f**2*gflat[2, 2]) == 0
assert sp.simplify(gcon[3, 3]-f**2*gflat[3, 3]) == 0
assert gcon.subs(u, 0) == gflat.subs(u, 0)
assert sp.diff(gcon, u).subs(u, 0) != sp.diff(gflat, u).subs(u, 0)

# The fixed marked diagonal cuts do not see either transverse scale.
for a, b, gamma in ((sp.Integer(1), sp.Integer(1), gamma0),
                    (sp.cos(k*u), sp.cosh(k*u), gamma1)):
    G = sp.diag(a**2, b**2)
    E = sp.diag(1/a, 1/b)
    C_u = sp.Rational(1, 2)*G.inv()*sp.diff(G, u)
    Omega_u = sp.simplify(E.inv()*(sp.diff(E, u)+C_u*E))
    assert Omega_u == sp.zeros(2)
    assert sp.simplify(gamma[2][0][3]) == 0

# Conformal blindness holds with arbitrary off-diagonal marked shape.
G = sp.Matrix([[2+u, v], [v, 3-u]])
sigma = u + 2*v
Gp = sp.exp(2*sigma)*G
for z in (u, v):
    C = sp.Rational(1, 2)*G.inv()*sp.diff(G, z)
    Cp = sp.Rational(1, 2)*Gp.inv()*sp.diff(Gp, z)
    assert sp.simplify(Cp-C-sp.diff(sigma, z)*sp.eye(2)) == sp.zeros(2)

# One symbolic marked line is arbitrary, so its equality proves the
# conformal cut projector statement for every nonzero line.
ell = sp.Matrix(sp.symbols("ell_x ell_y", real=True))
projector = lambda mat: sp.simplify(ell*(ell.T*mat)/(ell.T*mat*ell)[0])
assert sp.simplify(projector(Gp)-projector(G)) == sp.zeros(2)
Gvac0 = gflat[2:4, 2:4]
Gvacs = gcon[2:4, 2:4]
assert sp.simplify(projector(Gvacs)-projector(Gvac0)) == sp.zeros(2)

# H162's inhomogeneous on-constraint datum is geometrically spin-flat,
# despite nonzero intrinsic three-curvature and the sourced bracket.
eta = sp.Rational(40, 401)
w = 1+eta*sp.cos(2*x)
B = w**2
E_trans = sp.eye(2)/w
C_x = sp.Rational(1, 2)*(B*sp.eye(2)).inv()*sp.diff(B*sp.eye(2), x)
assert sp.simplify(E_trans.inv()*(sp.diff(E_trans, x)+C_x*E_trans)) == sp.zeros(2)
R3 = -4*sp.diff(w, x, 2)/w - 2*(sp.diff(w, x)/w)**2
assert sp.simplify(R3.subs(x, 0) - sp.Rational(640, 441)) == 0

# Three quadratic Gram probes and an explicit two-axis-probe collision.
aa, bb, cc, t = sp.symbols("aa bb cc t", real=True)
Ggeneric = sp.Matrix([[aa, cc], [cc, bb]])
e1, e2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
quad = lambda z: (z.T*Ggeneric*z)[0]
r1, r2, r3 = (quad(e1), quad(e2), quad(e1+e2))
Gdecoded = sp.Matrix([[r1, (r3-r1-r2)/2],
                      [(r3-r1-r2)/2, r2]])
assert Gdecoded == Ggeneric
Gplus, Gminus = sp.Matrix([[1, t], [t, 1]]), sp.Matrix([[1, -t], [-t, 1]])
assert Gplus != Gminus
assert all((z.T*Gplus*z)[0] == (z.T*Gminus*z)[0] for z in (e1, e2))
assert Gplus.det() == Gminus.det() == 1-t**2

print("H168 two exact 4D vacuum controls, all-line conformal cuts, spin blindness, curved datum and Gram decoding: passed")
