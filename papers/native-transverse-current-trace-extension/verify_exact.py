"""Exact finite controls for the H211 native sideways trace problem."""

from functools import cache
from math import factorial

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(entry) == 0 for entry in entries), value


u, v, y = sp.symbols("u v y", real=True)
a, b, p, q = sp.symbols("a b p q", real=True)
root2 = sp.sqrt(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
Ax, Ay = K / root2, -L / root2


def sideways(B):
    return 2 * sp.Matrix.hstack(B[:, 1].diff(u), B[:, 0].diff(v))


# A polynomial test with H199's corner mixed jet and nonlinear
# higher terms. These coefficients test the extension and current;
# no electrovac equations are asserted for this test polynomial.
X = -a * b * (sp.eye(2) + (sp.Rational(1, 2) + p*q) * L) / 2
A = sp.diag(a, 0)
D = sp.Matrix([[0, b], [0, b]])
C = sp.eye(2) + u*A + v*D + u*v*X + u**2*v*L + u*v**2*K
B = sp.zeros(2)
coefficient = C
degree = 0
while coefficient != sp.zeros(2):
    B += coefficient * y**degree / factorial(degree)
    coefficient = sideways(coefficient)
    degree += 1
assert degree == 4
check_zero(B.subs(y, 0) - C)
check_zero(B.diff(y) - sideways(B))
check_zero((B.diff(u) + B.diff(v)) / root2
           + (-B.diff(u) + B.diff(v)) * Ax + B.diff(y) * Ay)
check_zero(B.diff(y, 2) - 4 * B.diff(u, v))
origin = {u: 0, v: 0, y: 0}
check_zero(B.diff(y).subs(origin))
check_zero(B.diff(y, 2).subs(origin) - 4 * X)

# Current identity directly from its three quadratic readings. Factoring
# column derivatives avoids expansion of high-degree polynomial Grams.
bp, bm = B[:, 0], B[:, 1]
jy_y = -root2 * (bp.diff(y).dot(bm) + bp.dot(bm.diff(y)))
projected = 2 * root2 * (bp.dot(bp.diff(v)) + bm.dot(bm.diff(u)))
check_zero(jy_y + projected)
check_zero((jy_y.diff(u) + jy_y.diff(v)).subs(origin) / root2 - 2*a*b)
check_zero(4 * X.trace() + 4*a*b)

# Integer spatial wavenumbers and reconstruction of either channel.
alpha, beta = sp.symbols("alpha beta")
for k in range(1, 6):
    for ell in range(1, 6):
        n, m = k*k, ell*ell
        kx = m - n
        lifted = sp.zeros(2, 1)
        for sign in (1, -1):
            ky = sign * 2*k*ell
            pol = sp.Matrix([k, sign*ell])
            check_zero((n + m)**2 - kx**2 - ky**2)
            on_shell = (n + m) * sp.eye(2) / root2 + kx*Ax + ky*Ay
            check_zero(on_shell * pol)
            lifted += (alpha/(2*k) + sign*beta/(2*ell)) * pol
        check_zero(lifted - sp.Matrix([alpha, beta]))
check_zero((sp.eye(2) / root2 - Ax) * sp.Matrix([1, 0]))
check_zero((sp.eye(2) / root2 + Ax) * sp.Matrix([0, 1]))


@cache
def taylor_coefficient(d, order):
    """Coefficient of z**order in the finite Fourier atom f_d(z)."""
    nodes = [k*k for k in range(1, d + 2)]
    moment = sum(
        sp.Rational(n**order, sp.prod(n - other for other in nodes if other != n))
        for n in nodes
    )
    return sp.I**(order-d) * sp.Rational(factorial(d), factorial(order)) * moment


max_order = 6
for d in range(1, max_order):
    for j in range(d):
        check_zero(taylor_coefficient(d, j))
    check_zero(taylor_coefficient(d, d) - 1)
# Each entry has an independent amplitude; a general nonzero rational
# Taylor array checks the full scalar triangular inversion at every degree.
powers = [(i, total - i) for total in range(2, max_order + 1)
          for i in range(1, total)]
expected = {(i, j): sp.Rational((-2)**i * (j + 1), i + 3*j)
            for i, j in powers}
result = dict.fromkeys(powers, 0)
for i, j in powers:
    weight = expected[i, j] - result[i, j]
    for h, s in powers:
        result[h, s] += weight * sp.re(taylor_coefficient(i, h)
                                       * taylor_coefficient(j, s))
assert result == expected

# Exact axes, mixed positive spectral support and error budget for
# Q(x,y)=1/[(1-x)(1-y)]. The target is the real part on unit arcs.
z, w = sp.symbols("z w")
R = sp.Rational(1, 2)
theta = sp.Rational(1, 2)
M = 4  # on the radius-1/2 bidisk
point = {z: 1 + theta*R, w: 1 - theta*R}
target = z*w*(z - 1)*(w - 1)/((2 - z)*(2 - w))
for order in range(4):
    Qn = sum((z - 1)**i * (w - 1)**j
             for i in range(order + 1) for j in range(order + 1))
    defect = z*w*(z - 1)*(w - 1)*Qn
    check_zero(defect.subs(z, 1))
    check_zero(defect.subs(w, 1))
    assert all(1 <= i <= order + 2 and 1 <= j <= order + 2
               for i, j in sp.Poly(defect, z, w).monoms())
    error_bound = (1 + theta*R)**2 * (theta*R)**2 * 2*M*theta**(order+1)/(1-theta)**2
    assert abs((target - defect).subs(point)) <= error_bound

# The oscillatory multiplier for propagating amplitudes versus the
# evanescent analytic trace below.
n, m = sp.symbols("n m", positive=True)
ky = 2 * sp.sqrt(n*m)
generator = 2*sp.I * sp.Matrix([[0, n], [m, 0]])
P = sp.cos(ky*y) * sp.eye(2) + sp.sin(ky*y) * generator/ky
check_zero(P.diff(y) - generator * P)
check_zero(P.subs(y, 0) - sp.eye(2))
k0 = sp.symbols("k0", positive=True)
check_zero(P[0, 1].subs(m, k0**2/(4*n)) - 2*sp.I*n*sp.sin(k0*y)/k0)

N = sp.symbols("N", positive=True, integer=True)
wave = sp.exp(sp.I*N*(u - v))
evanescent = sp.Matrix([[wave*sp.cosh(2*N*y), -sp.I*wave*sp.sinh(2*N*y)]])
check_zero(evanescent.diff(y) - sideways(evanescent))
check_zero(evanescent.subs(y, 0) - sp.Matrix([[wave, 0]]))
check_zero(wave.diff(u, v) - N**2 * wave)
print("H211 exact: sideways trace, full current, corner exchange,")
print("integer finite jets, uniform slice approximation and stability controls pass.")
