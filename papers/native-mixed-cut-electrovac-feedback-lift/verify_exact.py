"""Exact local checks for the characteristic cut-matrix lift (Python 3 + SymPy)."""

from functools import cache

import sympy as sp

a, b, p, q = sp.symbols("a b p q", real=True)
I = sp.eye(2)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
A = sp.diag(a, 0)
B = sp.Matrix([[0, b], [0, b]])
e1, e2 = I[:, 0], I[:, 1]


def check(expression):
    entries = list(expression) if isinstance(expression, sp.MatrixBase) else [expression]
    assert all(sp.factor(entry) == 0 for entry in entries), expression


def mixed_force(C, Cu, Cv, f, k):
    G = C.T * C
    Gi = G.inv()
    U = Cu.T * C + C.T * Cu
    V = Cv.T * C + C.T * Cv
    ellu, ellv = sp.trace(Gi * U) / 2, sp.trace(Gi * V) / 2
    W = (-(f * k.T + k * f.T - (f.T * Gi * k)[0] * G)
         - (ellu * V + ellv * U) / 2 + (U * Gi * V + V * Gi * U) / 2)
    X = C.inv().T * (W - Cu.T * Cv - Cv.T * Cu) / 2
    return X, W


f = p * a * e1
k = q * b * e2
X, W = mixed_force(I, A, B, f, k)
Gu = A + A.T
Gv = B + B.T
check(X + a * b * (I + (sp.Rational(1, 2) + p * q) * L) / 2)
check(X + X.T + A.T * B + B.T * A - W)
check(sp.trace(X) + a * b)
check(-(Gu * Gv - Gv * Gu) / 4 - a * b * J / 2)
check(X.subs({p: 1, q: -sp.Rational(1, 2)}) + a * b * I / 2)

# Verify the cut lift and its frame-relative orthogonality away from C=I.
Ctest = sp.Matrix([[2, 1], [1, 3]])
Atest = sp.Matrix([[1, -2], [3, 4]])
Btest = sp.Matrix([[3, 1], [-1, 2]])
Xtest, Wtest = mixed_force(Ctest, Atest, Btest, sp.Matrix([1, 3]), sp.Matrix([2, -1]))
check(Xtest.T * Ctest + Ctest.T * Xtest + Atest.T * Btest + Btest.T * Atest - Wtest)
relative = Xtest * Ctest.inv()
check(relative - relative.T)
z = sp.symbols("z", real=True)
check(sp.trace((relative + z * J).T * (relative + z * J))
      - sp.trace(relative.T * relative) - 2 * z**2)
print("Cut lift, relative squared norm, sharp corner correction and signed spin verified.")

# Check the two incident constraints at arbitrary axis positions.  Positive
# det C and nonzero s' hold locally.  M' is the derivative of the stated M.
s, ds, dds = sp.symbols("s ds dds", real=True)
r = 1 + s
for Caxis, role, strength, extra in (
    (sp.diag(r, 1), e1, p, 0),
    (sp.Matrix([[1, s], [0, r]]), e2, q, sp.Rational(1, 2)),
):
    Gaxis = Caxis.T * Caxis
    Gi_axis = Gaxis.inv()
    ell1 = ds / r
    ell2 = dds / r - ell1**2
    M1 = -dds / ds - extra * ell1 - strength**2 * r * ds
    Vaxis = Gi_axis * Gaxis.diff(s) * ds
    incident = strength * ds * Caxis.T * role
    check(-ell2 - M1 * ell1 - sp.trace(Vaxis**2) / 4
          - (incident.T * Gi_axis * incident)[0])
print("Null constraints hold identically on both full incoming arcs.")

# Four-dimensional connection and Ricci computed at the corner from metric
# values and first/second derivatives, independently of reduced Ricci formulas.
base = sp.Matrix([[0, -1], [-1, 0]])
g = sp.diag(base, I)
gi = g.inv()
Mu, Mv, Muv = -p**2 * a, -(q**2 + sp.Rational(1, 2)) * b, -a * b
dM = (Mu, Mv)
muu, mvv = sp.symbols("muu mvv")  # pure base second derivatives cancel
ddM = ((muu, Muv), (Muv, mvv))
ddG = ((2 * A.T * A, W), (W, 2 * B.T * B))
dg = [sp.zeros(4) for _ in range(4)]
ddg = [[sp.zeros(4) for _ in range(4)] for _ in range(4)]
for i, fiber_derivative in enumerate((Gu, Gv)):
    dg[i] = sp.diag(-dM[i] * base, fiber_derivative)
    for j in range(2):
        ddg[i][j] = sp.diag((dM[i] * dM[j] - ddM[i][j]) * base, ddG[i][j])
dgi = [-gi * entry * gi for entry in dg]


def gamma_numerator(n, i, j):
    return dg[i][n, j] + dg[j][n, i] - dg[n][i, j]


@cache
def connection(m, i, j):
    return sum(gi[m, n] * gamma_numerator(n, i, j) for n in range(4)) / 2


@cache
def connection_derivative(l, m, i, j):
    return sum(dgi[l][m, n] * gamma_numerator(n, i, j)
               + gi[m, n] * (ddg[l][i][n, j] + ddg[l][j][n, i] - ddg[l][n][i, j])
               for n in range(4)) / 2


def ricci(i, j):
    return sum(connection_derivative(m, m, i, j) - connection_derivative(j, m, i, m)
               + sum(connection(m, m, n) * connection(n, i, j)
                     - connection(m, j, n) * connection(n, i, m) for n in range(4))
               for m in range(4))


def two_form(fu, kv):
    field = sp.zeros(4)
    field[0, 2:] = fu.T
    field[1, 2:] = kv.T
    return field - field.T


F = two_form(f, k)
Fup = gi * F * gi
F2 = sum(F[m, n] * Fup[m, n] for m in range(4) for n in range(4))
T = F * gi * F.T - g * F2 / 4
R = sp.Matrix(4, 4, ricci)
check(R - T)
check(R[0, 0] - a**2 * p**2)
check(R[1, 1] - b**2 * q**2)
check(R[0, 1])
# Direct divergence of sqrt(|g|) F^{mn}; the fields come from a potential.
mixed_potential = -a * b * (p * e1 + (q - p) * e2) / 2
# The first two unconstrained pure derivatives do not enter divergence.
pure_u = sp.Matrix(sp.symbols("fu1 fu2"))
pure_v = sp.Matrix(sp.symbols("kv1 kv2"))
dF = [two_form(pure_u, mixed_potential), two_form(mixed_potential, pure_v),
      sp.zeros(4), sp.zeros(4)]
for n in range(4):
    divergence = 0
    for m in range(4):
        density_derivative = sp.trace(gi * dg[m]) / 2
        raised_derivative = dgi[m] * F * gi + gi * dF[m] * gi + gi * F * dgi[m]
        divergence += density_derivative * Fup[m, n] + raised_derivative[m, n]
    check(divergence)
print("All 16 Einstein residuals and four Maxwell divergences vanish at the corner.")

u, v = sp.symbols("u v")
Cfree = I + A * sp.sin(u) + B * sp.sin(v)
rho = 1 + a * sp.sin(u) + b * sp.sin(v)
check(Cfree.det() - rho - a * b * sp.sin(u) * sp.sin(v))
check(rho.diff(u, v))
check(rho.subs(v, 0) - Cfree.det().subs(v, 0))
check(rho.subs(u, 0) - Cfree.det().subs(u, 0))
print("Free and corrected areas have the same traces; their exact discrepancy is σ τ.")
