"""Exact Fourier and independent trig replay for QG-H156.

Run: python verify_exact.py
Requires SymPy. Laurent modes here encode smooth trigonometric test
functions; no sharp cutoff is used as a quantum representation.
"""

from collections import defaultdict

import sympy as s


eps, g, kappa, pstar = s.symbols("eps g kappa pstar", real=True, nonzero=True)
I = s.I


def add(*parts):
    out = defaultdict(lambda: s.S.Zero)
    for part in parts:
        for mode, coefficient in part.items():
            out[mode] += coefficient
    return {mode: s.expand(value) for mode, value in out.items() if value != 0}


def scale(part, coefficient):
    return {mode: s.expand(coefficient * value) for mode, value in part.items()}


def product(left, right):
    out = defaultdict(lambda: s.S.Zero)
    for m, a in left.items():
        for n, b in right.items():
            out[m + n] += a * b
    return {mode: s.expand(value) for mode, value in out.items() if value != 0}


def derivative(part, order=1):
    return {mode: s.expand((I * mode) ** order * value)
            for mode, value in part.items()}


def average(part):
    return part.get(0, s.S.Zero)


def power(part, n):
    result = {0: s.S.One}
    for _ in range(n):
        result = product(result, part)
    return result


def cosine(n):
    return {n: s.S.Half, -n: s.S.Half} if n else {0: s.S.One}


def L(part):
    return {mode: s.expand((1 - mode * mode) * value / 2)
            for mode, value in part.items() if mode}


gamma = {0: g, 2: eps / 2, -2: eps / 2}
z = {2: eps / 2, -2: eps / 2}
v = derivative(gamma)
w = derivative(gamma, 2)
b = -s.Rational(2, 3) / g
F = scale(power(z, 3), s.Rational(1, 24) / g)
F_prime = scale(power(z, 2), s.Rational(1, 8) / g)
C0 = add(scale(L(gamma), b), F)
normal_scalar = add({0: 2 * kappa**2 * pstar**2},
                    scale(power(gamma, 2), -s.S.Half))
V = add(scale(F, s.S.Half), scale(product(gamma, F_prime), -1),
        scale(L(gamma), -b / 2))


def second_projective_adjoint(N):
    """H112.9 adjoint in its first variation, including circle means."""
    return add(
        scale(product(gamma, derivative(N, 2)), -s.S.Half),
        scale(product(v, derivative(N)), s.Rational(1, 4)),
        scale(product(w, N), s.Rational(1, 4)),
        scale(gamma, average(N) / 4),
        {0: 3 * g * average(N) / 4},
        scale(N, -g / 2),
        {0: -average(product(N, gamma)) / 2},
    )


def correction_gamma_gradient(N):
    return add(scale(L(N), b), product(N, F_prime))


def correction_A_gradient(N):
    return add(scale(L(N), -1),
               scale(second_projective_adjoint(N), b), product(N, V))


def normal_variations(N):
    delta_A = product(N, gamma)
    delta_q = add(scale(derivative(N, 2), 2), product(N, normal_scalar))
    delta_v = add(derivative(delta_q),
                  scale(product(delta_A, v), -s.S.Half))
    delta_w = add(derivative(delta_q, 2),
                  scale(product(delta_A, w), -1),
                  scale(product(derivative(delta_A), v), -s.S.Half))
    return delta_A, delta_q, delta_v, delta_w


def variation(N, kind, order):
    """Variation of sqrt(A) times z**order, z**order D_s²q, or
    z**order (D_sq)² at A=1. The branch z=q-g is held fixed in g.
    """
    f = power(z, order)
    df = scale(power(z, order - 1), order) if order else {}
    delta_A, delta_q, delta_v, delta_w = normal_variations(N)
    if kind == "rate":
        return add(scale(product(delta_A, f), s.S.Half),
                   product(df, delta_q))
    if kind == "laplacian":
        return add(scale(product(product(delta_A, f), w), s.S.Half),
                   product(product(df, delta_q), w), product(f, delta_w))
    if kind == "gradient_square":
        vv = product(v, v)
        return add(scale(product(product(delta_A, f), vv), s.S.Half),
                   product(product(df, delta_q), vv),
                   scale(product(product(f, v), delta_v), 2))
    raise ValueError(kind)


def response_over_pi(N, M, kind, order):
    return s.factor(2 * average(add(product(M, variation(N, kind, order)),
                                     scale(product(N, variation(M, kind, order)), -1))))


def h154_residual_over_pi(N, M):
    E_N, E_M = correction_A_gradient(N), correction_A_gradient(M)
    J_N, J_M = correction_gamma_gradient(N), correction_gamma_gradient(M)
    self_bracket = 4 * kappa * average(add(product(E_N, J_M),
                                             scale(product(J_N, E_M), -1)))
    electric = 2 * kappa * b * average(product(
        C0, add(product(N, L(M)), scale(product(M, L(N)), -1))))
    return s.factor(self_bracket), s.factor(electric)


coefficients = {
    ("rate", 2): -kappa / (12 * g**2),
    ("rate", 3): -kappa / (72 * g),
    ("rate", 4): 5 * kappa / (576 * g**2),
    ("laplacian", 1): -kappa / (18 * g**2),
    ("gradient_square", 0): -kappa / (36 * g**2),
}


def new_response_over_pi(N, M):
    return s.factor(sum(coefficient * response_over_pi(N, M, *basis)
                        for basis, coefficient in coefficients.items()))


expected_basis = {
    ("rate", 2): (16 * eps, 32 * eps),
    ("rate", 3): (12 * eps**2, s.S.Zero),
    ("rate", 4): (24 * eps**3, 48 * eps**3),
}
for basis, pair in expected_basis.items():
    for (n, m), target in zip(((1, 3), (3, 5)), pair):
        assert s.simplify(response_over_pi(cosine(n), cosine(m), *basis) - target) == 0

for n, m, target in (
    (1, 3, eps * (3 * eps**2 + 3 * eps * g - 112)),
    (3, 5, 2 * eps * (3 * eps**2 - 304)),
    (2, 4, 6 * eps * (eps**2 - 48)),
):
    observed = 2 * response_over_pi(cosine(n), cosine(m), "laplacian", 1)
    observed += response_over_pi(cosine(n), cosine(m), "gradient_square", 0)
    assert s.simplify(observed - target) == 0

targets = {
    (1, 3): kappa * eps * (9 * eps**2 - 18 * eps * g + 128) / (72 * g**2),
    (3, 5): kappa * eps * (9 * eps**2 + 512) / (36 * g**2),
    (2, 4): kappa * eps * (13 * eps**2 + 288) / (48 * g**2),
}
for pair, target in targets.items():
    N, M = [cosine(mode) for mode in pair]
    own, adjusted = h154_residual_over_pi(N, M)
    assert s.simplify(own + adjusted - target) == 0
    repaired = s.factor(own + adjusted - new_response_over_pi(N, M))
    expected = kappa * eps**3 / (48 * g**2) if pair == (2, 4) else 0
    assert s.simplify(repaired - expected) == 0

# Separate trigonometric integration checks the pair (2,4) self-bracket
# without using Laurent convolution or the earlier calculation's result.
x = s.symbols("x", real=True)
gamma_x = g + eps * s.cos(2 * x)
gprime = s.diff(gamma_x, x)
gsecond = s.diff(gamma_x, x, 2)
F_x = (gamma_x - g)**3 / (24 * g)
Fp_x = (gamma_x - g)**2 / (8 * g)
Lg_x = (gsecond + gamma_x - g) / 2


def trig_gradients(mode):
    N = s.cos(mode * x)
    LN = (1 - mode * mode) * N / 2
    mean_N_gamma = eps / 2 if mode == 2 else 0
    B = (-gamma_x * s.diff(N, x, 2) / 2 + gprime * s.diff(N, x) / 4
         + gsecond * N / 4 - g * N / 2 - mean_N_gamma / 2)
    E = -LN + b * B + N * (F_x / 2 - gamma_x * Fp_x - b * Lg_x / 2)
    J = b * LN + N * Fp_x
    return E, J


E2, J2 = trig_gradients(2)
E4, J4 = trig_gradients(4)
integrand = s.expand_trig(2 * kappa * (E2 * J4 - J2 * E4))
direct_trig_self = s.factor(s.integrate(integrand, (x, 0, 2 * s.pi)) / s.pi)
assert s.simplify(direct_trig_self -
                  kappa * eps * (3 * eps**2 + 64) / (16 * g**2)) == 0

print("H156 exact basis responses, adjusted brackets, two repairs and third-mode residual: PASS")
