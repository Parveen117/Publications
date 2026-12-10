"""Exact corner and inverse controls for the marked H199 family (H206)."""

import sympy as sp


def equals(left, right):
    difference = left - right
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    assert all(sp.factor(entry) == 0 for entry in entries), difference


p, q, z = sp.symbols("p q z", real=True)
x, y = sp.symbols("x y", real=True)
identity = sp.eye(2)
e1, e2 = identity[:, 0], identity[:, 1]
A = sp.diag(1, 0)
D = sp.Matrix([[0, 1], [0, 1]])
U = A.T + A
V = D.T + D
f, k = p * e1, q * e2


def gram_rhs(gram, gu, gv, fx, ky):
    inverse = gram.inv()
    ell_x = sp.trace(inverse * gu) / 2
    ell_y = sp.trace(inverse * gv) / 2
    matter = fx * ky.T + ky * fx.T - (fx.T * inverse * ky)[0] * gram
    return (-matter - (ell_x * gv + ell_y * gu) / 2
            + (gu * inverse * gv + gv * inverse * gu) / 2)


W = gram_rhs(identity, U, V, f, k)
mixed_maxwell = -((identity - U) * k + (identity - V) * f) / 2
equals(mixed_maxwell, -sp.Matrix([p, q-p]) / 2)
product = p * q
equals(W, sp.Matrix([[-1, sp.Rational(1, 2) - product],
                     [sp.Rational(1, 2) - product, -1]]))

# Along each coordinate, feed the Einstein RHS the actual first variations.
# Pure Gram and Maxwell derivatives are fixed by the incoming axes.
Gxxy = gram_rhs(identity + z * U, U + z * (2 * A.T * A), V + z * W,
                 f + z * p * e1, k + z * mixed_maxwell).diff(z).subs(z, 0)
Gxyy = gram_rhs(identity + z * V, U + z * W, V + z * (2 * D.T * D),
                 f + z * mixed_maxwell, k + z * q * e2).diff(z).subs(z, 0)
expected_x = sp.Matrix([[(p**2 - 3)/2, -p**2/2 - product - sp.Rational(1, 4)],
                        [-p**2/2 - product - sp.Rational(1, 4), (3 - p**2)/2]])
expected_y = sp.Matrix([[-(3*product + q**2)/2, -product - sp.Rational(9, 4)],
                        [-product - sp.Rational(9, 4), (-5*product + q**2)/2 - 2]])
equals(Gxxy, expected_x)
equals(Gxyy, expected_y)
equals(sp.trace(Gxxy), 0)

Z = -(sp.trace(Gxyy) + 2) / 4
P = 3 + 2 * Gxxy[0, 0]
Q = -2 * Gxyy[0, 0] - 3 * Z
strengths = sp.Matrix([p, q])
outer = sp.Matrix([[P, Z], [Z, Q]])
equals(outer, strengths * strengths.T)
equals(outer.det(), 0)
equals(Z, sp.Rational(1, 2) - W[0, 1])
for matrix in (W, Gxxy, Gxyy):
    equals(matrix.subs({p: -p, q: -q}, simultaneous=True), matrix)
equals(Gxxy[0, 0].subs(q, -1/(2*p)), (p**2-3)/2)

# Check vacuum, both separate one-beam controls and both product signs.
for first, second in [(0, 0), (0, -2), (3, 0), (1, 2), (-1, 2)]:
    data = {p: first, q: second}
    expected = sp.Matrix([first, second])
    equals(outer.subs(data), expected * expected.T)
    equals(sp.diag(W[0, 0], W[1, 1]).subs(data), -identity)

Cx, Cy = identity + x * A, identity + y * D
Gx, Gy = Cx.T * Cx, Cy.T * Cy
equals(Cx.det(), 1+x)
equals(Cy.det(), 1+y)
equals(Gx[0, 0], (1+x)**2)
equals(2*Gy[1, 1] - 1, (1+2*y)**2)
# Same integrated area for every H199 calibration, read through H203.
rho = Cx.det() + Cy.det() - 1
equals(2*rho**2, 2*(1+x+y)**2)
equals(rho.diff(x, y), 0)

# The finite step and smoothness budget concern weighted integrals.
s = sp.symbols("s", nonnegative=True)
triangular = 2 * sp.integrate(s**2 * (1-s), (s, 0, 1))
uniform = sp.integrate(s**2, (s, 0, 1))
equals(triangular / 2, sp.Rational(1, 12))
equals(uniform / 2, sp.Rational(1, 6))
first_weights = [-sp.Rational(1, 2), sp.Rational(1, 2)]
second_weights = [1, -2, 1]
assert sum(abs(i*j) for i in first_weights for j in second_weights) == 4

# H204 disk transfer: bound the inverse-area map derivative below two
# on |x/a|,|y/b| ≤ d0/2, and keep half of each radius for Cauchy.
d0 = sp.Rational(1, 100000)
bound_sq = 1 / (1-(d0/2)**2)
assert bound_sq < 4
assert (d0/2)**2 * bound_sq < d0**2
assert sp.factorial(4) * sp.factorial(1) == 24
assert sp.factorial(2) * sp.factorial(3) == 12

alpha, gamma, c = sp.symbols("alpha gamma c", nonnegative=True)
distance_sq = alpha + gamma - 2*c
outer_error_sq = alpha**2 + gamma**2 - 2*c**2
equals(2*outer_error_sq - distance_sq**2,
       (alpha-gamma)**2 + 4*c*distance_sq)
r, t, w = sp.symbols("r t w", nonnegative=True)
change = {alpha: r**2, gamma: w**2, c: r*w*t}
equals(outer_error_sq.subs(change), (r-w)**2*(r+w)**2 + 2*r**2*w**2*(1-t**2))
equals(distance_sq.subs(change), (r-w)**2 + 2*r*w*(1-t))

print("H206 exact: third current jets recover p², pq and q²;")
print("relational axes, sign controls, stencil moments and stability identities pass.")
