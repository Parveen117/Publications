"""Exact controls for H192's selected electric-flux shape cylinder.

Requires SymPy. Run with python3.12 verify_exact.py.
"""

import sympy as sp


chi, q, u, a, p = sp.symbols("chi q u a p", real=True, positive=True)
I = sp.I
S = sp.Matrix([[1, chi], [chi, chi**2 + q**2]]) / q
T = sp.Matrix([[1, 1], [0, 1]])
pi = sp.Matrix([p, 0])
S_T = sp.simplify(T.T * S * T)
assert sp.simplify(S_T - S.subs(chi, chi + 1)) == sp.zeros(2)
assert T.inv() * pi == pi
assert sp.simplify((pi.T * S * pi)[0] - p**2 / q) == 0
assert sp.simplify((pi.T * S_T * pi)[0] - p**2 / q) == 0

W = sp.exp(-I / (2 * q))
assert sp.simplify(sp.diff(1 / (2 * q), q) + 1 / (2 * q**2)) == 0
assert sp.simplify(sp.diff(W, q) / W - I / (2 * q**2)) == 0
assert sp.simplify(W * sp.conjugate(W) - 1) == 0

f = sp.Function("f")(chi, q)
c = sp.symbols("c", real=True, positive=True)


def B(h):
    return -sp.Rational(4, 3) * q**2 * (
        sp.diff(h, chi, 2) + sp.diff(h, q, 2)
    ) + c * sp.exp(2 * u / 3) * p**2 / q * h


comm = sp.simplify(sp.expand(B(W * f) - W * B(f)))
expected = W * (
    -sp.Rational(4, 3) * I * sp.diff(f, q)
    + (sp.Rational(4, 3) * I / q + sp.Rational(1, 3) / q**2) * f
)
assert sp.simplify(comm - expected) == 0
assert sp.simplify(expected.subs({q: 1, f: 1, sp.diff(f, q): 0})) == (
    sp.exp(-I / 2) * (4 * I + 1) / 3
)

g = sp.Function("g")(q)
density = sp.simplify(
    q**-2 * g * expected.subs(
        {f: sp.exp(I * a * q) * g,
         sp.diff(f, q): sp.diff(sp.exp(I * a * q) * g, q)}
    ) / sp.exp(I * a * q)
)
decomp = (
    -sp.Rational(2, 3) * I * sp.diff(W * g**2 / q**2, q)
    + sp.Rational(4, 3) * a * W * g**2 / q**2
)
assert sp.simplify(density - decomp) == 0

# Boundary-form counterexample: f=q^(3/2) near q=0 has finite
# kinetic/electric integrands but its W-multiplied derivative does not.
edge = q ** sp.Rational(3, 2)
assert sp.simplify(sp.diff(edge, q)**2 - sp.Rational(9, 4) * q) == 0
assert sp.simplify(edge**2 / q**3 - 1) == 0
assert sp.simplify(
    sp.conjugate(sp.diff(W, q)) * sp.diff(W, q) * edge**2 - 1 / (4 * q)
) == 0

# Exact finite-matrix analogue of the solution-space intertwiner.
# H is positive, W_2 is unitary and [H,W_2] is nonzero.
H = sp.diag(1, 2)
W2 = sp.Matrix([[0, 1], [1, 0]])
tau, lam = sp.symbols("tau lam", real=True)
U = sp.diag(sp.exp(-I * lam * tau), sp.exp(-2 * I * lam * tau))
Uinv = sp.diag(sp.exp(I * lam * tau), sp.exp(2 * I * lam * tau))
O = U * W2 * Uinv
assert H * W2 != W2 * H
assert sp.simplify(O.conjugate().T * O) == sp.eye(2)
assert sp.simplify(I * sp.diff(O, tau) - lam * (H * O - O * H)) == sp.zeros(2)
assert sp.simplify(O * U - U * W2) == sp.zeros(2)

print("H192 PASS: fixed flux, cusp phase, nonzero commutator, packet identity, dressing")
