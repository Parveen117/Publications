"""Exact Fourier-convolution checks for the H202 spectral-edge gates.

Run with Python 3.12 and SymPy.  The Fourier dictionary uses e^(imx)
coefficients and integrates by taking 2*pi times the zero coefficient.
No floating-point quadrature or collocation is used.
"""

import sympy as s


I = s.I
pi = s.pi
lam, kap = s.symbols("lambda kappa", real=True)


def add(*terms):
    out = {}
    for term in terms:
        for n, coefficient in term.items():
            out[n] = s.expand(out.get(n, 0) + coefficient)
    return {n: coefficient for n, coefficient in out.items() if coefficient != 0}


def neg(f):
    return {n: -c for n, c in f.items()}


def scale(c, f):
    return {n: s.expand(c * a) for n, a in f.items()}


def mul(f, g):
    out = {}
    for n, a in f.items():
        for m, b in g.items():
            out[n + m] = s.expand(out.get(n + m, 0) + a * b)
    return {n: coefficient for n, coefficient in out.items() if coefficient != 0}


def deriv(f):
    return {n: s.expand(I * n * a) for n, a in f.items() if n != 0}


def proj(f, cutoff):
    return {n: a for n, a in f.items() if abs(n) <= cutoff}


def integral(f):
    return s.simplify(2 * pi * f.get(0, 0))


def cosine(n):
    return {n: s.Rational(1, 2), -n: s.Rational(1, 2)}


def sine(n):
    return {n: 1 / (2 * I), -n: -1 / (2 * I)}


def check(mode, cutoff):
    assert 1 <= mode <= cutoff
    c, t = cosine(mode), sine(mode)
    a, p, N, M = c, t, c, t

    # At A=1,G=I and gravitational momenta zero, only the one-polarization
    # Maxwell canonical pair contributes. e^2=1. In exact Galerkin,
    # coordinate and momentum gradients are projected separately.
    gaN = neg(proj(deriv(mul(N, deriv(a))), cutoff))
    gaM = neg(proj(deriv(mul(M, deriv(a))), cutoff))
    gpN = proj(mul(N, p), cutoff)
    gpM = proj(mul(M, p), cutoff)
    maxwell_bracket = integral(add(mul(gaN, gpM), neg(mul(gpN, gaM))))
    maxwell_shift = integral(scale(mode, mul(p, deriv(a))))

    # Pure gravitational kinetic symbol at A=1,G=I,a=p=P=0 and
    # Pi=lambda*cos(mode*x), N=1, M=cos(mode*x). H196.16 directly
    # differentiates the *full* kinetic density and yields 3+2=5
    # identical scalar pair contributions to this projected wedge.
    Pif = scale(lam, c)
    N0 = {0: 1}
    first = mul(proj(mul(N0, mul(Pif, Pif)), cutoff),
                proj(mul(c, Pif), cutoff))
    second = mul(proj(mul(c, mul(Pif, Pif)), cutoff),
                 proj(mul(N0, Pif), cutoff))
    kinetic_wedge = integral(add(first, neg(second)))
    cubic_bracket = s.simplify(5 * kap**2 * kinetic_wedge)

    # The curvature-potential variation is -2*pi*mode^2*lambda at
    # every cutoff retaining mode, and is equal to D[-mode*sin(mode*x)].
    # Check the latter from H170.4 directly: A'=G'=0,
    # D[xi]=int(2*Pi*xi')dx.
    xi = scale(-mode, t)
    gravity_shift = integral(scale(2, mul(Pif, deriv(xi))))
    gravity_potential_bracket = integral(scale(2, mul(Pif, deriv(deriv(c)))))
    assert s.simplify(gravity_potential_bracket - gravity_shift) == 0

    if cutoff < 2 * mode:
        assert maxwell_bracket == 0
        assert s.simplify(maxwell_shift + pi * mode**2) == 0
        assert s.simplify(kinetic_wedge + pi * lam**3 / 4) == 0
        assert s.simplify(cubic_bracket + 5 * pi * kap**2 * lam**3 / 4) == 0
    else:
        assert s.simplify(maxwell_bracket - maxwell_shift) == 0
        assert kinetic_wedge == 0
        assert cubic_bracket == 0
    assert s.simplify(gravity_shift + 2 * pi * mode**2 * lam) == 0


# Recompute H196's full gravitational kinetic coefficient independently:
A, Pi = s.symbols("A Pi", real=True)
g11, g12, g22 = s.symbols("g11 g12 g22", real=True)
P11, P12, P22 = s.symbols("P11 P12 P22", real=True)
G = s.Matrix([[g11, g12], [g12, g22]])
P = s.Matrix([[P11, P12], [P12, P22]])
T = s.trace(G * P)
U = s.trace((G * P)**2)
kin = (2 * kap / (s.sqrt(A) * s.sqrt(G.det()))) * (
    A**2 * Pi**2 + U - (A * Pi + T)**2 / 2
)
flat = {A: 1, g11: 1, g12: 0, g22: 1, P11: 0, P12: 0, P22: 0}
for v, expected in {
    A: s.Rational(3, 2) * kap * Pi**2,
    Pi: 2 * kap * Pi,
    g11: -kap * Pi**2 / 2,
    g22: -kap * Pi**2 / 2,
    P11: -2 * kap * Pi,
    P22: -2 * kap * Pi,
    g12: 0,
    P12: 0,
}.items():
    assert s.simplify(s.diff(kin, v).subs(flat) - expected) == 0

# Verify the *spatial curvature potential* derivative independently
# from H170.3, including a varying longitudinal A. Its linear part
# has no A contribution about the flat configuration.
x, t = s.symbols("x t", real=True)
hA = s.Function("hA")(x)
h1 = s.Function("h1")(x)
h2 = s.Function("h2")(x)
Af = 1 + t * hA
Gf = s.diag(1 + t * h1, 1 + t * h2)
Ds = lambda f: s.diff(f, x) / s.sqrt(Af)
shapeK = Gf.inv() * Gf.applyfunc(Ds) / 2
traceK = s.trace(shapeK)
R3 = -2 * Ds(traceK) - traceK**2 - s.trace(shapeK**2)
assert s.simplify(s.diff(R3, t).subs(t, 0)
                  + s.diff(h1 + h2, x, 2)) == 0

# Exhaustively check the predicted sharp cutoff for these first 15 bands.
for L in range(1, 16):
    for r in range(1, L + 1):
        check(r, L)

print("H202 exact Fourier edge/threshold checks passed: 120 mode-cutoff pairs")
