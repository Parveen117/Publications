"""Exact finite controls for H209. Fourier coefficients use the 2 pi circle."""

import sympy as sp


def cosine(n):
    return {n: sp.Rational(1, 2), -n: sp.Rational(1, 2)}


def sine(n):
    return {n: -sp.I / 2, -n: sp.I / 2}


def product(f, g):
    result = {}
    for n, a in f.items():
        for m, b in g.items():
            result[n + m] = result.get(n + m, 0) + a * b
    return {n: sp.expand(v) for n, v in result.items() if v != 0}


def derivative(f):
    return {n: sp.I * n * a for n, a in f.items() if n}


def project(f, cutoff):
    return {n: a for n, a in f.items() if abs(n) <= cutoff}


def pairing(f, g):
    """Real integral divided by 2 pi."""
    return sum(a * g.get(-n, 0) for n, a in f.items())


def bracket(a, p, first, second, cutoff):
    # Uses the actual finite Hamiltonian gradients at flat positive metric.
    def gradients(lapse):
        ga = {n: -v for n, v in derivative(product(lapse, derivative(a))).items()}
        gp = product(lapse, p)
        return project(ga, cutoff), project(gp, cutoff)

    a_first, p_first = gradients(first)
    a_second, p_second = gradients(second)
    return pairing(a_first, p_second) - pairing(p_first, a_second)


def shift(a, p, first, second):
    d = product(p, derivative(a))
    return pairing(product(first, derivative(second)), d) - pairing(
        product(second, derivative(first)), d
    )


def fixture(cutoff, seed):
    # Conjugate pairs guarantee real fields with nontrivial phase differences.
    f = {0: sp.Rational(seed, 7)}
    for n in range(1, cutoff + 1):
        z = sp.Rational(n + seed, n + 2) + sp.I * sp.Rational(
            (n + seed) ** 2, 3 * n + seed + 1
        )
        f[n], f[-n] = z, sp.conjugate(z)
    return f


for cutoff in range(1, 7):
    a, p = fixture(cutoff, 1), fixture(cutoff, 4)
    for j in range(1, cutoff + 1):
        first, second = cosine(j), sine(j)
        defect = bracket(a, p, first, second, cutoff) - shift(a, p, first, second)
        expected = sum(
            n * (n + j) * sp.im(a[n] * sp.conjugate(p[n]))
            for n in range(cutoff - j + 1, cutoff + 1)
        )
        assert sp.expand(defect - expected) == 0
        # One real polarization and unit cosine/sine field amplitudes.
        for n in {1, cutoff, j}:
            aa, pp = cosine(n), sine(n)
            actual = bracket(aa, pp, first, second, cutoff) - shift(aa, pp, first, second)
            expected_mode = sp.Rational(n * (n + j), 4) if n + j > cutoff else 0
            assert sp.expand(actual - expected_mode) == 0


def matrix_for(f, rows, cols):
    return sp.Matrix([[f.get(k - n, 0) for n in cols] for k in rows])


# Test genuinely mixed Fourier polynomials in a complex orthonormal basis,
# where the transpose of a real linear operator is represented by its adjoint.
L, J = 5, 3
positive_edge = list(range(L + 1, L + J + 1))
discarded = [-k for k in reversed(positive_edge)] + positive_edge
retained = list(range(-L, L + 1))
first, second = fixture(J, 2), fixture(J - 1, 3)
bn, bm = (matrix_for(f, discarded, retained) for f in (first, second))
frequencies = sp.diag(*retained)
edge_frequencies = sp.diag(*discarded)
omega = sp.diag(*(abs(n) for n in retained))
omega_out = sp.diag(*(abs(n) for n in discarded))
an, am = (edge_frequencies * b * frequencies for b in (bn, bm))
assert an == omega_out * bn * omega
assert am == omega_out * bm * omega
t_matrix = (am.H * bn - an.H * bm).applyfunc(sp.expand)
assert t_matrix != sp.zeros(len(retained))
assert t_matrix.trace() == 0
skew = t_matrix * omega
assert (skew + skew.H).applyfunc(sp.expand) == sp.zeros(len(retained))
for i, n in enumerate(retained):
    if abs(n) <= L - J:
        assert t_matrix[i, :] == sp.zeros(1, len(retained))
        assert t_matrix[:, i] == sp.zeros(len(retained), 1)
aa, pp = fixture(L, 3), fixture(L, 7)
av, pv = (sp.Matrix([f[n] for n in retained]) for f in (aa, pp))
actual = bracket(aa, pp, first, second, L) - shift(aa, pp, first, second)
assert sp.expand((av.H * t_matrix * pv)[0] - actual) == 0

# Raw finite Weyl H and D beyond the active band act only by the vacuum
# scalar, because same-sign creation terms cannot reach the testing lapse.
K, j = 2, 3
for n in range(-12, 13):
    for m in range(-12, 13):
        if abs(n + m) <= j and max(abs(n), abs(m)) > K + j:
            assert min(abs(n), abs(m)) > K
            assert abs(n) * abs(m) + n * m == 0
            assert n * abs(m) + m * abs(n) == 0

# The added energy is hbar*n per real sine/cosine pair and polarization.
x, y = sp.symbols("x y", real=True)
hbar, frequency, e2 = sp.symbols("hbar frequency e2", positive=True)
g = sp.exp(-frequency * (x**2 + y**2) / (2 * hbar * e2))
electric = -e2 * hbar**2 * (sp.diff(g, x, 2) + sp.diff(g, y, 2)) / 2
magnetic = frequency**2 * (x**2 + y**2) * g / (2 * e2)
assert sp.simplify((electric + magnetic) / g - hbar * frequency) == 0
angular = x * sp.diff(g, y) - y * sp.diff(g, x)
assert sp.simplify(angular) == 0
assert sp.simplify(x * sp.diff(x * g, y) - y * sp.diff(x * g, x) + y * g) == 0

print("H209 exact Maxwell tails, Sobolev extremizing modes, edge matrices and vacuum controls pass.")
