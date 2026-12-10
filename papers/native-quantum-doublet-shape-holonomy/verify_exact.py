"""H226 exact Gaussian, projected connection, loop and vacuum-overlap controls."""

import sympy as sp


def equal(left, right):
    delta = left - right
    entries = list(delta) if isinstance(delta, sp.MatrixBase) else [delta]
    assert all(sp.simplify(value) == 0 for value in entries), delta


# Conjugate the oscillator by its Gaussian: acting on f times Omega,
# the two derivatives act on f as (partial_i + partial_i log Omega).
hbar, n, e = sp.symbols("hbar n e", positive=True)
c = n / (hbar * e**2)
a1, a2 = sp.symbols("a1 a2", real=True)
a = sp.Matrix([a1, a2])
shape = sp.Matrix([[1, 1], [1, 2]])
equal(shape.det(), 1)
log_grad = -c * shape.inv() * a
potential = n**2 / (2*e**2) * (a.T * shape.inv() * a)[0]


def act(poly):
    kinetic = 0
    for i in range(2):
        for j in range(2):
            first = poly.diff(a[j]) + log_grad[j] * poly
            second = first.diff(a[i]) + log_grad[i] * first
            kinetic += shape[i, j] * second
    return -e**2 * hbar**2 * kinetic / 2 + potential * poly


equal(act(sp.S.One), hbar*n)
for mode in a:
    equal(act(mode), 2*hbar*n*mode)

# Full shape chart and direct Gaussian fourth moments of the doublet projection.
chi = sp.symbols("chi", real=True)
v = sp.symbols("v", positive=True)
L = sp.Matrix([[1/sp.sqrt(v), 0], [chi/sp.sqrt(v), sp.sqrt(v)]])
S = L * L.T
E = L.inv().T
J = sp.Matrix([[0, -1], [1, 0]])
equal(S.det(), 1)
equal(E.T * S * E, sp.eye(2))
cov = S / (2*c)


def fourth(i, j, k, l):
    return (cov[i, j]*cov[k, l] + cov[i, k]*cov[j, l]
            + cov[i, l]*cov[j, k])


forms = []
coords = (chi, v)
for parameter in coords:
    dS = S.diff(parameter)
    insert = S.inv() * dS * S.inv()
    vacuum_projection = c * sp.trace(cov * insert) / 2
    equal(vacuum_projection, 0)
    overlaps = sp.Matrix(2, 2, lambda i, j: c**2 * sum(
        insert[k, l] * fourth(i, j, k, l) for k in range(2) for l in range(2)
    ))
    equal(overlaps, dS/2)
    connection = S.inv() * overlaps
    forms.append(sp.simplify(E.inv() * (E.diff(parameter) + connection * E)))

equal(forms[0], J/(2*v))
equal(forms[1], sp.zeros(2))
curvature = forms[1].diff(chi) - forms[0].diff(v) + forms[0]*forms[1] - forms[1]*forms[0]
equal(curvature, J/(2*v**2))
equal(-sp.integrate(sp.integrate(curvature[1, 0], (v, 1, 2)), (chi, 0, 1)),
      -sp.Rational(1, 4))

# Positive commuting diagonal control and arbitrary noncommuting chart pair.
eta = sp.symbols("eta", real=True)
w = sp.symbols("w", positive=True)
T = S.subs({chi: eta, v: w}, simultaneous=True)
equal((S.inv() + T.inv()).det(), 2 + sp.trace(S * T.inv()))
relative_stretch = sp.symbols("r", positive=True)
diag = sp.diag(relative_stretch, 1/relative_stretch)
overlap_sq = 4 / (sp.eye(2) + diag.inv()).det()
equal(1 - overlap_sq, (relative_stretch-1)**2/(relative_stretch+1)**2)
# At eigenvalues 4,1/4 the single-harmonic overlap is 4/5,
# so the two-real-harmonic full-shell overlap is 16/25.
equal(overlap_sq.subs(relative_stretch, 4), sp.Rational(16, 25))

print("H226 exact: oscillator doublet, projected Gaussian moments, oriented")
print("half-area curvature and loop, and shape-vacuum overlaps pass.")
