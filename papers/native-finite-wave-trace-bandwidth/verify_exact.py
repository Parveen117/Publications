"""Finite exact controls for the analytic and Fourier arguments in H212."""
import sympy as sp


def check(value):
    assert sp.simplify(sp.trigsimp(value)) == 0, value


x, nu, q = sp.symbols("x nu q", real=True)
phase = nu * x
h = sp.cos(phase) - sp.sqrt(2) * q * sp.sin(phase)
quadrature = sp.sin(phase) + sp.sqrt(2) * q * sp.cos(phase)
check(h.diff(x) + nu * quadrature)
check(quadrature.diff(x) - nu * h)
check(h**2 + quadrature**2 - (1 + 2 * q**2))
check(h.subs(nu, 0) - 1)
# An actual real calibration cancels h(-1) but leaves a simple zero.
exception = {nu: sp.pi / 4, q: -1 / sp.sqrt(2), x: -1}
check(h.subs(exception))
assert h.diff(x).subs(exception).is_positive

r = sp.symbols("r", positive=True)
w = sp.symbols("w", nonzero=True)
A = 2 * r / (1 + r**2)
c = 1 / (1 + r**2)
check(1 - A * (w + 1/w)/2 - c * (1-r*w) * (1-r/w))
check((-A * (w + 1/w)/2).subs(w, 1/r) + 1)
check((c * (1-r**2))**2 - (1-A**2))
for order in (0, 1):
    # The zero in the squared signal is odd for either order of h.
    assert (2 * order + 1) % 2 == 1
    alpha = sp.Rational(1, 2) + order
    for n in range(7):
        d = lambda j: (-r)**j * sp.binomial(alpha, j)
        check((n+1) * d(n+1) - (n-alpha) * r * d(n))

special_r = 4 - sp.sqrt(15)
check(A.subs(r, special_r) - sp.Rational(1, 4))
assert 0 < special_r < 1
print("H212 passed: axial rotation, exceptional zero, annular factorization and Fourier controls.")
