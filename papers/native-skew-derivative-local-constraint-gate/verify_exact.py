"""Exact classical/quantum controls for H191's three-site regulator."""

import sympy as sp

h = sp.symbols("h", positive=True, real=True)
a = sp.symbols("a0:3", real=True)
p = sp.symbols("p0:3", real=True)
K = sp.Matrix([[0, 1, -1], [-1, 0, 1], [1, -1, 0]]) / 2
A, P = sp.Matrix(a), sp.Matrix(p)
Y = K * A
assert K.T == -K and K * sp.ones(3, 1) == sp.zeros(3, 1)

def pb(f, g):
    return sp.expand(sum(sp.diff(f, ai) * sp.diff(g, pi)
                         - sp.diff(f, pi) * sp.diff(g, ai)
                         for ai, pi in zip(a, p)))

H = [(p[i] ** 2 + Y[i] ** 2) / 2 for i in range(3)]
D = [p[i] * Y[i] for i in range(3)]
H0, D0 = sum(H), sum(D)

# Both the global symmetry and every pairwise bracket are exact.
assert pb(D0, H0) == 0
for i in range(3):
    for j in range(3):
        target = K[i, j] * (p[i] * Y[j] + p[j] * Y[i])
        assert sp.expand(pb(H[i], H[j]) - target) == 0

# One phase-space point defeats even regular field-dependent
# coefficients multiplying the diagonal shifts.
point = {a[0]: 0, a[1]: 2, a[2]: 2,
         p[0]: 1, p[1]: 0, p[2]: 0}
assert [sp.sympify(y).subs(point) for y in Y] == [0, 1, -1]
assert [sp.sympify(d).subs(point) for d in D] == [0, 0, 0]
assert pb(H[0], H[1]).subs(point) == sp.Rational(1, 2)

# The local failure embeds in a 21-dimensional homogeneous
# quadratic algebra, but a nested bracket adds a generator.
B23 = pb(H[1], H[2])
nested = pb(H[0], B23)
new_generator = (Y[0] * (Y[2] - Y[1])
                 + p[0] * (p[2] - p[1])) / 4
assert sp.expand(nested - new_generator) == 0
first_span = H + D + [pb(H[i], H[j])
                      for i in range(3) for j in range(i + 1, 3)]
assert all(sp.diff(sp.diff(f, p[0]), p[2]) == 0 for f in first_span)
assert sp.diff(sp.diff(nested, p[0]), p[2]) == sp.Rational(1, 4)
assert 3 * (2 * 3 + 1) == 21

# Direct Weyl differential operators on a generic smooth psi.
psi = sp.Function("psi")(*a)
def pop(i, f):
    return -sp.I * h * sp.diff(f, a[i])
def hop(i, f):
    return (pop(i, pop(i, f)) + Y[i] ** 2 * f) / 2
def dop(f):
    return -sp.I * h * sum(Y[i] * sp.diff(f, a[i]) for i in range(3))
def htotal(f):
    return sum(hop(i, f) for i in range(3))

global_comm = dop(htotal(psi)) - htotal(dop(psi))
assert sp.simplify(sp.expand(global_comm)) == 0

local_comm = hop(0, hop(1, psi)) - hop(1, hop(0, psi))
weyl_symbol_op = K[0, 1] * (
    (Y[1] * pop(0, psi) + pop(0, Y[1] * psi)) / 2
    + (Y[0] * pop(1, psi) + pop(1, Y[0] * psi)) / 2)
assert sp.simplify(sp.expand(local_comm - sp.I * h * weyl_symbol_op)) == 0

# The commutator acts nontrivially on a Schwartz test state.
test = a[0] * sp.exp(-sum(ai ** 2 for ai in a) / 2)
comm_test = hop(0, hop(1, test)) - hop(1, hop(0, test))
assert sp.simplify(comm_test.subs({a[0]: 0, a[1]: 2, a[2]: 2})
                   - h ** 2 * sp.exp(-4) / 2) == 0

print("H191 exact global shift and local normal-normal obstruction: passed")
