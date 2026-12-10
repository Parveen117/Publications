"""Exact cut-area return and mixed Gram-jet controls for H207."""

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


x0, x1, y0, y1, x, y = sp.symbols("x0 x1 y0 y1 x y")


def return_value(area):
    corners = [area.subs({x: s, y: t})
               for s, t in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]
    a, b, c, d = corners
    return (b - a) - (c - b) + (d - c) - (a - d)


check_zero(return_value((1 + x) * (1 + y)) + 2 * (x1 - x0) * (y1 - y0))
check_zero(return_value(1 + x + y))

# Polarized determinant coefficient with no symmetry restriction on either jet.
I = sp.eye(2)
U = sp.Matrix(2, 2, sp.symbols("u0:4"))
V = sp.Matrix(2, 2, sp.symbols("v0:4"))
T = sp.Matrix(2, 2, sp.symbols("t0:4"))
m = sp.trace(U) * sp.trace(V) - sp.trace(U * V)
determinant = (I + x * U + y * V + x * y * T).det().expand()
check_zero(determinant.coeff(x, 1).coeff(y, 1) - sp.trace(T) - m)
tracefree = T - I * sp.trace(T) / 2
check_zero(sp.trace(T.T * T) - sp.trace(tracefree.T * tracefree) - sp.trace(T)**2 / 2)

# Differentiate the actual relative-minimum equation at the corner.
A = sp.diag(1, 0)
B = sp.Matrix([[0, 1], [0, 1]])
X = -I / 2
C = I + x * A
ux = A * C.inv()
vy = (B + x * X) * C.inv()
relative = sp.trace(ux) * sp.trace(vy) - sp.trace(ux * vy)
candidate = -relative * C / 2
check_zero(candidate.subs(x, 0) - X)
Y = candidate.diff(x).subs(x, 0)
check_zero(Y - sp.diag(sp.Rational(1, 4), sp.Rational(3, 4)))

def gram_xxy(repeated, mixed):
    return repeated + repeated.T + 2 * (A.T * mixed + mixed.T * A)


area_jet = gram_xxy(Y, X)
check_zero(area_jet - sp.diag(-sp.Rational(3, 2), sp.Rational(3, 2)))
p, q, P = sp.symbols("p q P", real=True)
L = sp.Matrix([[0, 1], [1, 0]])
em_mixed = -(I + (sp.Rational(1, 2) + p * q) * L) / 2
check_zero(em_mixed + em_mixed.T - X - X.T + (sp.Rational(1, 2) + p*q) * L)
# H201.6 in the incident area labels with pq = -1/2.
em_repeated = sp.Matrix([[2 * (P + 1), 1 - 2 * P],
                         [1 - 2 * P, 6 - 2 * P]]) / 8
diff = gram_xxy(em_repeated, X) - area_jet
check_zero(sp.trace(diff))
check_zero(diff[0, 0] - diff[1, 1] + 2 * diff[0, 1] - sp.Rational(1, 2))
norm2 = sp.trace(diff.T * diff)
check_zero(norm2 - (P - sp.Rational(1, 4))**2 - sp.Rational(1, 16))
check_zero(norm2.subs(P, sp.Rational(1, 4)) - sp.Rational(1, 16))
print("H207 passed: four-event return, relative minimum, third Gram jet and sharp gap.")
