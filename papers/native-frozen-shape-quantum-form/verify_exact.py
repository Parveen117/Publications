"""Finite exact controls for H223's fixed diagonal-shape Maxwell quantization."""

import sympy as sp


def derivative(f):
    return {n: sp.I * n * v for n, v in f.items() if n}


def add(*terms):
    result = {}
    for f in terms:
        for n, x in f.items():
            result[n] = result.get(n, 0) + x
    return {n: sp.expand(x) for n, x in result.items() if sp.expand(x) != 0}


def multiply(f, g):
    result = {}
    for n, a in f.items():
        for m, b in g.items():
            result[n+m] = result.get(n+m, 0) + a*b
    return add(result)


def negative(f):
    return {n: -a for n, a in f.items()}


def cosine(n):
    return {n: sp.Rational(1, 2), -n: sp.Rational(1, 2)}


def sine(n):
    return {n: -sp.I / 2, -n: sp.I / 2}


def degree(f):
    return max(map(abs, f), default=0)


def mult_matrix(f, rows, cols):
    return sp.SparseMatrix(len(rows), len(cols), {
        (i, j): f[k-n]
        for i, k in enumerate(rows) for j, n in enumerate(cols) if k-n in f
    })


def simplify_matrix(a):
    return a.applyfunc(sp.expand)


# Weyl gradient symbols from the full shape-adapted quadratic Hamiltonian.
# These matrices use a complex orthonormal Fourier basis related unitarily
# to the real cosine/sine coordinates of the proof.
one = {0: sp.Integer(1)}
N, M = add(one, cosine(1)), add(sine(1), cosine(2))
gamma = derivative(add(sine(1), cosine(2)))
xi = add(multiply(N, derivative(M)), negative(multiply(M, derivative(N))))

def potential(lapse, g):
    return add(multiply(lapse, multiply(g, g)),
               negative(derivative(multiply(lapse, g))))

for sign in (1, -1):
    g = {j: sign*v for j, v in gamma.items()}
    u_n, u_m = (potential(f, g) for f in (N, M))
    h = multiply(xi, g)
    assert add(multiply(M, u_n), negative(multiply(N, u_m)), negative(h)) == {}
    J = max(degree(f) for f in (u_n, u_m, N, M))
    L = J + 2
    retained = list(range(-L, L+1))
    discarded = list(range(-L-J, -L)) + list(range(L+1, L+J+1))
    freq = sp.diag(*retained)
    extra_freq = sp.diag(*discarded)
    def gradients(lapse, u, modes, k):
        c = mult_matrix(lapse, modes, retained)
        b = k * c * freq + mult_matrix(u, modes, retained)
        return b, c

    bn, cn = gradients(N, u_n, retained, freq)
    bm, cm = gradients(M, u_m, retained, freq)
    bracket = simplify_matrix(bn.H * cm - bm.H * cn)
    # D = integral p(x)*(xi*b'(x)+h*b(x)). Read its old-coordinate
    # coefficient form b^* T p, i.e. take the adjoint of xi*d/dx.
    target = -sp.I * freq * mult_matrix(xi, retained, retained) + mult_matrix(
        h, retained, retained
    )
    tailn, extran = gradients(N, u_n, discarded, extra_freq)
    tailm, extram = gradients(M, u_m, discarded, extra_freq)
    predicted_error = simplify_matrix(tailm.H * extran - tailn.H * extram)
    assert simplify_matrix(bracket - target - predicted_error).is_zero_matrix
    assert not predicted_error.is_zero_matrix
    for i, n in enumerate(retained):
        if abs(n) <= L - J:
            assert predicted_error.row(i).is_zero_matrix
            assert predicted_error.col(i).is_zero_matrix

# The sum of the two scalar Wick masses equals 2*N*(s')².
up, down = potential(N, gamma), potential(N, negative(gamma))
ng2 = multiply(N, multiply(gamma, gamma))
assert add(up, down, negative(ng2), negative(ng2)) == {}
# For the cited test the longitudinal shape derivative and shift have
# unit cosine profile, hence h=cos² with mean 1/2 and no 2n mode for n>=2.
h_test = multiply(cosine(1), cosine(1))
assert h_test[0] == sp.Rational(1, 2)
for n in range(2, 16):
    assert h_test.get(2*n, 0) == 0
# Check zero-mean off-diagonal weights from the real orthonormal basis:
# their unnormalized product integral divided by pi is twice its zero mode.
for ell in range(1, 5):
    for n in range(5, 9):
        for harmonic, real_second in ((cosine, cosine), (sine, sine)):
            wave = multiply(harmonic(ell), multiply(cosine(n), real_second(n+ell)))
            assert 2*wave[0] == sp.Rational(1, 2)

# On a real oscillator vacuum, (b*p+p*b)/2 creates a normalized |2>
# with coefficient i*hbar/sqrt(2). Check the differential action
# independently using the Hermite polynomial for the second excitation.
q, hbar, n = sp.symbols("q hbar n", real=True, positive=True)
vac = sp.exp(-n*q**2/(2*hbar))
two_quanta = (2*n*q**2/hbar-1) * vac / sp.sqrt(2)
weyl_on_vac = -sp.I*hbar*(q*vac.diff(q)+vac/2)
assert sp.simplify(weyl_on_vac - sp.I*hbar*two_quanta/sp.sqrt(2)) == 0
assert 4*(hbar/(2*sp.sqrt(2)))**2 == hbar**2/2
print("H223 shape gradients, projected bracket tails, Wick trace and two-quanta controls pass.")
