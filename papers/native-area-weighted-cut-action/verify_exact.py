"""Exact algebraic controls for the H215 action reconstruction."""
import sympy as sp


def check(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


# Three blocks at G=I: trace, tracefree pair, matter covector pair.
# Invariance under a rational rotation and a reflection already leaves
# at most three symmetric bilinear forms; the displayed three are O(2)-invariant.
c, s = sp.Rational(3, 5), sp.Rational(4, 5)
rot = sp.Matrix([[c, -s], [s, c]])
rot2 = sp.Matrix([[c*c-s*s, -2*c*s], [2*c*s, c*c-s*s]])
representation = sp.diag(1, rot2, rot)
reflection = sp.diag(1, 1, -1, 1, -1)
coeffs = sp.symbols("b0:15")
bilinear = sp.zeros(5)
n = 0
for i in range(5):
    for j in range(i, 5):
        bilinear[i, j] = bilinear[j, i] = coeffs[n]
        n += 1
conditions = []
for action in (representation, reflection):
    conditions.extend(action.T * bilinear * action - bilinear)
design, _ = sp.linear_eq_to_matrix(conditions, coeffs)
assert len(coeffs) - design.rank() == 3

I = sp.eye(2)
lu, lv, mu, mv, a, b, c, d = sp.symbols("lu lv mu mv a b c d")
Ju = sp.Matrix([[a, b], [b, -a]])
Jv = sp.Matrix([[c, d], [d, -c]])
Ku, Kv = lu*I + Ju, lv*I + Jv


def determinant_pair(U, V):
    return sp.trace(U*V) - sp.trace(U)*sp.trace(V)


check(determinant_pair(Ku, Kv) - sp.trace(Ju*Jv) + 2*lu*lv)
def current_variation(E):
    return sp.trace(E), (E[0, 0]-E[1, 1])/sp.sqrt(2), -sp.sqrt(2)*E[0, 1]


ne, je, ke = current_variation(Ku)
nf, jf, kf = current_variation(Kv)
check(determinant_pair(Ku, Kv) + (ne*nf-2*je*jf-2*ke*kf)/2)
check(determinant_pair(sp.diag(-mu, Ku), sp.diag(-mv, Kv))
      - determinant_pair(Ku, Kv) - 2*(mu*lv + mv*lu))
z, w = sp.symbols("z w")
K3, L3 = sp.diag(-mu, Ku), sp.diag(-mv, Kv)
check((sp.eye(3)+z*K3+w*L3).det().expand().coeff(z,1).coeff(w,1)
      + determinant_pair(K3,L3))
v = sp.Matrix(sp.symbols("v1 v2"))
rank_one = v*v.T
check(determinant_pair(rank_one, rank_one))
lam = sp.symbols("lambda")
check(determinant_pair(sp.diag(-lam*mu, Ku), sp.diag(-lam*mv, Kv))
      - determinant_pair(Ku, Kv) - 2*lam*(mu*lv+mv*lu))

# Vary the area without substituting its own equation.
r, ru, rv, ruv, muv = sp.symbols("rho rho_u rho_v rho_uv M_uv", nonzero=True)
A, B, D, shape = sp.symbols("A B D shape")
lag = A*ru*rv/r + B*r*shape + D*(ru*mv+rv*mu)
el_area = (lag.diff(r) - lag.diff(ru).diff(r)*ru
           - lag.diff(rv).diff(r)*rv - 2*ruv*lag.diff(ru,rv) - 2*D*muv)
check(el_area - (A*(ru*rv/r**2-2*ruv/r)+B*shape-2*D*muv))
check(el_area.subs({A:-2*B,D:2*B,ruv:0,
                    muv:-ru*rv/(2*r**2)+shape/4}))

# Check the matrix shape equation and H199 feedback at a nonidentity Gram.
# All derivatives and normalized Maxwell covectors below are algebraically free.
G = sp.Matrix([[2, 1], [1, 1]])  # det=1
Gi = G.inv()
U = sp.Matrix([[a, b], [b, c]])
V = sp.Matrix([[d, mu], [mu, mv]])
ell_u, ell_v = sp.trace(Gi*U)/2, sp.trace(Gi*V)/2
f = sp.Matrix(sp.symbols("f1 f2"))
k = sp.Matrix(sp.symbols("k1 k2"))
cross = f*k.T + k*f.T
W = -(cross-(f.T*Gi*k)[0]*G) - (ell_u*V+ell_v*U)/2 + (U*Gi*V+V*Gi*U)/2
raw = ell_u*Gi*V+ell_v*Gi*U - Gi*U*Gi*V-Gi*V*Gi*U+2*Gi*W
check(raw + 2*(Gi*cross-sp.trace(Gi*cross)*I/2))
check(sp.trace(raw))  # twice the area trace equation
check(sp.trace(Ku**2) - 2*lu**2 - sp.trace(Ju**2))

print("H215 passed: invariant dimension, Hessian, extended area/shape coefficients and source.")
