"""Independent exact Fourier controls for the selected H154 branch.

Python 3.12 + SymPy. Laurent powers of z=e^(i x) make circle
means exact coefficient extractions, with no numerical quadrature.
"""

import sympy as s


z = s.symbols("z")
eps, g, kappa, a = s.symbols("eps g kappa a", real=True, nonzero=True)
b = -s.Rational(2, 3) / g
I = s.I
pi = s.pi


def expand(expr):
    return s.expand(expr)


def d(expr):
    return expand(I * z * s.diff(expr, z))


def mean(expr):
    return s.simplify(expand(expr).coeff(z, 0))


def integral(expr):
    return 2 * pi * mean(expr)


def cos_mode(m):
    return (z**m + z**-m) / 2


def L(expr):
    return expand((d(d(expr)) + expr - mean(expr)) / 2)


gamma = g + eps * cos_mode(2)
Fp = (gamma - g) ** 2 / (8 * g)
F = (gamma - g) ** 3 / (24 * g)
C0 = expand(b * L(gamma) + F)


def Bstar(N):
    """Adjoint in h of H112.9's D²S_1[h,gamma]."""
    return expand(
        -gamma * d(d(N)) / 2
        + d(gamma) * d(N) / 4
        + d(d(gamma)) * N / 4
        + gamma * mean(N) / 4
        + 3 * g * mean(N) / 4
        - g * N / 2
        - mean(N * gamma) / 2
    )


def second_projective(h, k):
    """The independently supplied H112.9 bilinear source formula."""
    return expand(
        -(d(d(h)) * k + d(d(k)) * h) / 2
        - 5 * d(h) * d(k) / 4
        + mean(h * k) / 4
        + 3 * mean(h) * mean(k) / 4
        - (h * mean(k) + k * mean(h)) / 2
    )


for h in (s.Integer(1), cos_mode(1), cos_mode(2), cos_mode(5)):
    for readout in (s.Integer(1), cos_mode(1), cos_mode(3)):
        assert s.simplify(
            integral(readout * second_projective(h, gamma))
            - integral(h * Bstar(readout))
        ) == 0


def dA(N):
    """Functional derivative of C[N] in A at fixed Gamma."""
    return expand(
        -L(N)
        + b * Bstar(N)
        + N * (F / 2 - gamma * Fp - b * L(gamma) / 2)
    )


def dGamma(N):
    """Functional derivative of C[N] in Gamma at fixed A."""
    return expand(b * L(N) + N * Fp)


def self_bracket(N, M):
    return s.factor(
        2 * kappa
        * integral(dA(N) * dGamma(M) - dGamma(N) * dA(M))
    )


def electric_cross(N, M):
    """Includes Hamiltonian bracket sign: delta_N F={F,H0[N]}."""
    return s.factor(
        a**2
        * kappa
        * b
        * integral(C0 * (N * L(M) - M * L(N)))
    )


def full_residual(N, M):
    # H113.7's unadjusted first cross vanishes exactly.
    # Bare H0-H0 is D0, zero on H113.8's constraint datum.
    return s.factor(a**2 * self_bracket(N, M) + electric_cross(N, M))


N1, M1 = cos_mode(1), cos_mode(3)
N2, M2 = cos_mode(3), cos_mode(5)
expected_self1 = pi * kappa * eps * (3 * eps**2 - 9 * eps * g + 16) / (36 * g**2)
expected_cross1 = a**2 * pi * kappa * eps * (eps**2 + 32) / (24 * g**2)
expected_total1 = a**2 * pi * kappa * eps * (9 * eps**2 - 18 * eps * g + 128) / (72 * g**2)
expected_self2 = pi * kappa * eps * (3 * eps**2 + 208) / (18 * g**2)
expected_cross2 = a**2 * pi * kappa * eps * (eps**2 + 32) / (12 * g**2)
expected_total2 = a**2 * pi * kappa * eps * (9 * eps**2 + 512) / (36 * g**2)

for actual, expected in (
    (self_bracket(N1, M1), expected_self1),
    (electric_cross(N1, M1), expected_cross1),
    (full_residual(N1, M1), expected_total1),
    (self_bracket(N2, M2), expected_self2),
    (electric_cross(N2, M2), expected_cross2),
    (full_residual(N2, M2), expected_total2),
):
    assert s.simplify(actual - expected) == 0

datum = {g: 1, kappa: 1, eps: s.Rational(1, 10)}
assert s.simplify(
    full_residual(N1, M1).subs(datum)
    - s.Rational(12629, 72000) * pi * a**2
) == 0
assert s.simplify(
    full_residual(N2, M2).subs(datum)
    - s.Rational(51209, 36000) * pi * a**2
) == 0
assert s.simplify(
    C0.subs(datum)
    - (
        s.Rational(1, 10) * cos_mode(2)
        + s.Rational(1, 24000) * cos_mode(2) ** 3
    )
) == 0

# One fixed C² rate-only F4 produces a leading cross proportional
# to ∫gamma' (N M' - M N'), with ratio 1:2 for these mode pairs.
W1 = N1 * d(M1) - M1 * d(N1)
W2 = N2 * d(M2) - M2 * d(N2)
assert s.simplify(integral(d(gamma) * W1) - 4 * pi * eps) == 0
assert s.simplify(integral(d(gamma) * W2) - 8 * pi * eps) == 0
lead1 = s.diff(expected_total1 / a**2, eps).subs(eps, 0)
lead2 = s.diff(expected_total2 / a**2, eps).subs(eps, 0)
assert s.simplify(lead2 / lead1 - 8) == 0
print("H154 self, adjusted cross, exact rational witnesses: PASS")
print("H154 two-mode rate-only mismatch (residual 1:8, repair 1:2): PASS")
