"""Replay the QG-H155 corner calculation with SymPy. Run with Python 3."""

import sympy as sp

u, v, x, y = coords = sp.symbols("u v x y", real=True)
p, r, lam = sp.symbols("p r lambda", real=True)
eta = sp.diag(0, 0, 1, 1)
eta[0, 1] = eta[1, 0] = -1
J = sp.Matrix([[0, -1], [1, 0]])
I2 = sp.eye(2)


def symmetric_matrix(label):
    a, b, c = sp.symbols(f"{label}11 {label}12 {label}22")
    return sp.Matrix([[a, b], [b, c]])


def homogeneous_terms(expr, degree):
    polynomial = sp.Poly(sp.expand(expr), u, v)
    return sum(coefficient * u**i * v**j
               for (i, j), coefficient in polynomial.terms()
               if i + j <= degree)


def assert_zero(matrix):
    assert all(sp.simplify(entry) == 0 for entry in matrix), matrix


# At the corner g = eta and every first derivative of g vanishes.
# Terms omitted from the linearized 4D Ricci tensor are at least quadratic
# in distance: they contain (g-eta)*d²g or (dg)*(dg).
Guv, Guuv, Guvv = (symmetric_matrix(name) for name in ("X", "Y", "Z"))
muv, muuv, muvv = sp.symbols("muv muuv muvv")
metric_jet = sp.zeros(4)
metric_jet[0, 1] = metric_jet[1, 0] = (
    muv*u*v + muuv*u*u*v/2 + muvv*u*v*v/2
)
metric_jet[2:4, 2:4] = (
    -(p*p*u*u + r*r*v*v)*I2 + Guv*u*v
    + Guuv*u*u*v/2 + Guvv*u*v*v/2
)
trace_jet = sp.trace(eta * metric_jet)


def linearized_ricci(i, j):
    result = -sp.diff(trace_jet, coords[i], coords[j])
    for k in range(4):
        for ell in range(4):
            if eta[k, ell]:
                result += eta[k, ell] * (
                    sp.diff(metric_jet[j, ell], coords[k], coords[i])
                    + sp.diff(metric_jet[i, ell], coords[k], coords[j])
                    - sp.diff(metric_jet[i, j], coords[k], coords[ell])
                )
    return sp.expand(result/2)


ricci = sp.Matrix(4, 4, linearized_ricci)
b1, b2 = sp.symbols("b1 b2")
potential = sp.Matrix([0, 0, p*u+r*v+b1*u*v, p*lam*u*u/2+b2*u*v])
field = sp.Matrix(4, 4, lambda i, j:
                  potential[j].diff(coords[i])-potential[i].diff(coords[j]))
raised = eta * field * eta
# In the Maxwell density d_mu(sqrt(-g) F^mu,nu), the derivatives of
# sqrt(-g) and of the inverse metric vanish at the origin.
divergence = sp.Matrix([sum(raised[i, j].diff(coords[i]) for i in range(4))
                        for j in range(4)])
maxwell_data = sp.solve(divergence, (b1, b2), dict=True)
assert maxwell_data == [{b1: 0, b2: 0}], maxwell_data
field = field.subs(maxwell_data[0])
source_pseudoscalar_jet = 2 * (
    field[0, 3]*field[1, 2] - field[0, 2]*field[1, 3]
)
assert sp.simplify(homogeneous_terms(source_pseudoscalar_jet, 1)
                   - 2*p*r*lam*u) == 0
raised = eta * field * eta
contraction = sum(field[i, j]*raised[i, j] for i in range(4) for j in range(4))
stress = field*eta*field.T - eta*contraction/4
einstein = ricci - 2*stress.applyfunc(lambda entry: homogeneous_terms(entry, 1))
equations = [coeff for entry in einstein for coeff in sp.Poly(entry, u, v).coeffs()]
unknowns = sorted(Guv.free_symbols | Guuv.free_symbols | Guvv.free_symbols
                  | {muv, muuv, muvv}, key=str)
solutions = sp.solve(equations, unknowns, dict=True)
assert len(solutions) == 1 and len(solutions[0]) == len(unknowns)
solution = solutions[0]
assert_zero(einstein.subs(solution))
assert_zero(Guv.subs(solution) + 2*p*r*sp.diag(1, -1))
assert_zero(Guuv.subs(solution) + 2*p*r*lam*sp.Matrix([[0, 1], [1, 0]]))
assert_zero(Guvv.subs(solution))
print("Four-dimensional Maxwell and all Einstein components give the corner jets.")

# G^{-1} = I + O((|u|+|v|)^2) and dG = O(|u|+|v|), so inverse
# corrections first enter the curvature commutator at total degree four.
G = I2 + metric_jet[2:4, 2:4].subs(solution)
du, dv = G.diff(u), G.diff(v)
curvature = (-(du*dv-dv*du)/4).applyfunc(lambda entry: homogeneous_terms(entry, 3))
assert_zero(curvature + p**2*r**2*lam*u**2*v*J)
s = sp.symbols("s", positive=True)
flux = sp.integrate(curvature[1, 0], (u, s, 2*s), (v, s, 2*s))
assert sp.simplify(-flux - sp.Rational(7, 2)*p**2*r**2*lam*s**5) == 0
print("Signed cubic curvature and interior-square fifth-order transport angle agree.")

# Each isolated incoming wave has R_uu=-2 A''/A for G=A² I.
# Its source enters as 2 f^T G^{-1} f with f=p A(cos(lambda u),sin(lambda u)).
A = sp.cos(p*u)
incoming = p*A*sp.Matrix([sp.cos(lam*u), sp.sin(lam*u)])
assert sp.simplify(-2*A.diff(u, 2)/A-2*incoming.dot(incoming)/A**2) == 0
assert sp.simplify(-A*A.diff(u, 2) - A**2*p**2) == 0
# Aligned exact control: the two G components separate as squared cosines.
P, Q = sp.symbols("P Q", real=True)
cosP, cosQ, sinP = sp.cos(P), sp.cos(Q), sp.sin(P)
Gc = sp.diag(cosP**2, cosQ**2)
def d_u(expr):
    return p*(expr.diff(P) + expr.diff(Q))
def d_v(expr):
    return r*(expr.diff(P) - expr.diff(Q))
def d_simplify(matrix):
    return matrix.applyfunc(sp.trigsimp)
inv = Gc.inv()
U, V = d_u(Gc), d_v(Gc)
Lu, Lv = d_simplify(inv*U), d_simplify(inv*V)
rho = cosP*cosQ
f, h = sp.Matrix([p*cosP, 0]), sp.Matrix([r*cosP, 0])
S = rho*inv
assert_zero(d_simplify(d_u(S*h)+d_v(S*f)))
Ric_ab = (d_u(V) + (d_u(rho)*V + d_v(rho)*U)/(2*rho)
          - (U*inv*V+V*inv*U)/2)
stress_ab = -(f*h.T+h*f.T) + (f.T*inv*h)[0]*Gc
assert_zero(d_simplify(Ric_ab-2*stress_ab))
def ric_base(di, dj, Li, Lj):
    return -di(dj(rho)/rho) - sp.trace(Li*Lj)/4
for di, dj, Li, Lj, expected in (
    (d_u, d_u, Lu, Lu, 2*p**2), (d_v, d_v, Lv, Lv, 2*r**2),
    (d_u, d_v, Lu, Lv, 0),
):
    assert sp.trigsimp(ric_base(di, dj, Li, Lj) - expected) == 0
assert_zero(Lu*Lv-Lv*Lu)
print("Incoming focusing and the full aligned Bell–Szekeres control agree.")

# A separate off-shell, non-diagonal rational jet checks terms which vanish
# in the corner replay. The four-dimensional side uses Christoffel symbols
# and the density divergence. No reduced field equation is imposed.
def check_generic_jet():
    origin = {u: 0, v: 0}
    def at(expr):
        return expr.subs(origin)

    B = 2+3*u-v+2*u*v  # B = exp(-M)
    H = sp.Matrix([
        [2+u-3*v+4*u*v, 1+2*u+v-u*v],
        [1+2*u+v-u*v, 5-3*u+2*v+3*u*v],
    ])
    potential = sp.Matrix([0, 0, u+2*v+3*u*v, -2*u+v+u*v])
    metric = sp.diag(0, 0, H)
    metric[0, 1] = metric[1, 0] = -B
    inverse = metric.inv()
    all_indices = range(4)
    first_kind = [[[(
        metric[k, j].diff(coords[i]) + metric[k, i].diff(coords[j])
        - metric[i, j].diff(coords[k])
    ) / 2 for j in all_indices] for i in all_indices] for k in all_indices]
    gamma = [[[sum(inverse[k, ell]*first_kind[ell][i][j] for ell in all_indices)
               for j in all_indices] for i in all_indices] for k in all_indices]
    gamma0 = [[[at(gamma[k][i][j]) for j in all_indices]
               for i in all_indices] for k in all_indices]

    def ric(i, j):
        return sum(at(gamma[k][i][j].diff(coords[k])-gamma[k][i][k].diff(coords[j]))
                   + sum(gamma0[k][k][ell]*gamma0[ell][i][j]
                         - gamma0[k][j][ell]*gamma0[ell][i][k]
                         for ell in all_indices) for k in all_indices)

    ricci4 = sp.Matrix(4, 4, ric)
    H0, Hu, Hv = at(H), at(H.diff(u)), at(H.diff(v))
    Hinv = H0.inv()
    Lu, Lv = Hinv*Hu, Hinv*Hv
    ell_u, ell_v = sp.trace(Lu)/2, sp.trace(Lv)/2
    geometric = (at(H.diff(u, v)) + (ell_u*Hv+ell_v*Hu-Hu*Hinv*Hv-Hv*Hinv*Hu)/2)
    assert_zero(at(B)*ricci4[2:, 2:]-geometric)
    # Trace elimination gives the H155.5 combination even off shell.
    Muv = at(-sp.log(B).diff(u, v))
    assert (ricci4[0, 1] + sp.trace(Hinv*geometric)/2
            == Muv + ell_u*ell_v-sp.trace(Lu*Lv)/4)
    assert_zero(ricci4[:2, 2:])

    field = sp.Matrix(4, 4, lambda i, j: potential[j].diff(coords[i])
                      - potential[i].diff(coords[j]))
    raised = inverse*field*inverse
    rho = sp.sqrt(H.det())
    density = B*rho*raised
    divergence = sp.Matrix([sum(at(density[i, j].diff(coords[i])) for i in all_indices)
                            for j in all_indices])
    f, h = potential[2:, :].diff(u), potential[2:, :].diff(v)
    S = rho*H.inv()
    assert_zero(divergence[:2, :])
    assert_zero(divergence[2:, :] + at((S*h).diff(u)+(S*f).diff(v)))
    F0 = at(field)
    contraction = sum(F0[i, j]*at(raised[i, j]) for i in all_indices for j in all_indices)
    stress = F0*at(inverse)*F0.T - at(metric)*contraction/4
    f0, h0 = at(f), at(h)
    assert_zero(at(B)*stress[2:, 2:] + f0*h0.T+h0*f0.T-(f0.T*Hinv*h0)[0]*H0)
    assert stress[0, 1] == 0

check_generic_jet()
print("Non-diagonal off-shell rational jet verifies the reduced Einstein–Maxwell equations.")
