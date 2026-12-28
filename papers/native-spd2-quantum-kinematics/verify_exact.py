"""Exact finite controls for QG-H178; no continuum or Hamiltonian claim."""

import sympy as sp

a, b, c, p, r, s = sp.symbols("a b c p r s", real=True)
G = sp.Matrix([[a, b], [b, c]])
P = sp.Matrix([[p, r], [r, s]])
coords = (a, b, c)
momenta = (p, r, s)
weights = (sp.Integer(1), sp.Rational(1, 2), sp.Integer(1))
X = sp.Matrix([[0, 1], [0, 0]])
Y = sp.Matrix([[0, 0], [1, 0]])
K = X * Y - Y * X


def poisson(f, g):
    return sp.expand(
        sum(
            w * (sp.diff(f, q) * sp.diff(g, pp)
                 - sp.diff(f, pp) * sp.diff(g, q))
            for q, pp, w in zip(coords, momenta, weights)
        )
    )


def vector(A):
    v = A.T * G + G * A
    return (v[0, 0], v[0, 1], v[1, 1])


def deriv(A, f):
    return sp.expand(sum(v * sp.diff(f, q) for v, q in zip(vector(A), coords)))


def moment(A):
    return sp.expand(sp.trace(P * (A.T * G + G * A)))


assert poisson(b, r) == sp.Rational(1, 2)
assert moment(X) == 2 * a * r + 2 * b * s
assert moment(Y) == 2 * b * p + 2 * c * r
assert sp.simplify(poisson(moment(X), moment(Y)) + moment(K)) == 0
for q, v in zip(coords, vector(X)):
    assert sp.simplify(poisson(q, moment(X)) - v) == 0
for q, target in ((p, (-X * P - P * X.T)[0, 0]),
                  (r, (-X * P - P * X.T)[0, 1]),
                  (s, (-X * P - P * X.T)[1, 1])):
    assert sp.simplify(poisson(q, moment(X)) - target) == 0

test = a**2 * c + b**3 + a * b * c
assert sp.simplify(deriv(X, deriv(Y, test))
                   - deriv(Y, deriv(X, test))
                   - deriv(K, test)) == 0
assert vector(X) == (0, a, 2 * b)
assert vector(Y) == (2 * b, c, 0)
assert vector(K) == (2 * a, 0, -2 * c)

u, v, w, z = sp.symbols("u v w z", real=True)
R = sp.Matrix([[u, v], [w, z]])
Gprime = R.T * G * R
map_coords = (Gprime[0, 0], Gprime[0, 1], Gprime[1, 1])
jac = sp.factor(sp.det(sp.Matrix(
    [[sp.diff(x, y) for y in coords] for x in map_coords]
)))
assert sp.simplify(jac - sp.det(R)**3) == 0
assert sp.simplify(sp.det(Gprime) - sp.det(R)**2 * sp.det(G)) == 0

x11, x12, x21, x22 = sp.symbols("x11 x12 x21 x22", real=True)
A = sp.Matrix([[x11, x12], [x21, x22]])
div_lebesgue = sp.expand(
    sum(sp.diff(vv, q) for vv, q in zip(vector(A), coords))
)
detG = sp.det(G)
assert div_lebesgue == 3 * sp.trace(A)
assert sp.simplify(deriv(A, detG) - 2 * sp.trace(A) * detG) == 0
# log((det G)^(-3/2)) has derivative -3 tr(A):
assert sp.simplify(div_lebesgue
                   - sp.Rational(3, 2) * deriv(A, detG) / detG) == 0
rho = sp.sqrt(detG)
assert sp.simplify(deriv(A, rho) - sp.trace(A) * rho) == 0
assert sp.simplify(
    deriv(X, deriv(Y, test)) - deriv(Y, deriv(X, test))
    - deriv(K, test)
) == 0

# Independent cells: the local differential actions commute.
a2, b2, c2 = sp.symbols("a2 b2 c2", real=True)
cell2 = (a2, b2, c2)
G2 = sp.Matrix([[a2, b2], [b2, c2]])
VY2 = Y.T * G2 + G2 * Y
def d2(f):
    return sp.expand(
        VY2[0, 0] * sp.diff(f, a2)
        + VY2[0, 1] * sp.diff(f, b2)
        + VY2[1, 1] * sp.diff(f, c2)
    )
mixed = a * b2 + b * c2 + a2 * c
assert sp.simplify(deriv(X, d2(mixed)) - d2(deriv(X, mixed))) == 0

print("Canonical minus-sign, congruence Jacobian, invariant measure and ordering: passed")
print("Centerless differential gl(2) and two-cell independent actions: passed")
