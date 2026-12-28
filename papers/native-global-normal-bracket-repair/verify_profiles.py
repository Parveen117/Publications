"""Replay the H157 order-a² normal bracket on non-sinusoidal profiles.

Run with Python and SymPy. All reported brackets are divided by 2π.
The zero Laurent coefficient integrates every trigonometric polynomial
exactly, including the nonlocal terms in both functional derivatives.
"""

from random import Random

from sympy import QQ_I
from sympy.polys.rings import ring


fourier, w = ring("w", QQ_I)
imaginary = QQ_I(0, 1)


def rational(numerator, denominator=1):
    return QQ_I(numerator) / denominator


def cosine(mode):
    return fourier.from_dict({(mode,): rational(1, 2), (-mode,): rational(1, 2)})


def sine(mode):
    return fourier.from_dict({(mode,): -imaginary / 2, (-mode,): imaginary / 2})


def mean(profile):
    return profile.get((0,), QQ_I.zero)


def derivative(profile):
    # w = exp(ix), so d/dx = i w d/dw, including the negative powers.
    return profile.diff(w) * w * imaginary


def second(profile):
    return derivative(derivative(profile))


def projective_linearization(profile):
    return (second(profile) + profile - mean(profile)) / 2


def random_lapse(rng, constant, max_mode):
    lapse = fourier(constant)
    for mode in range(1, max_mode + 1):
        lapse += cosine(mode) * rational(rng.randint(-4, 4), 5)
        lapse += sine(mode) * rational(rng.randint(-4, 4), 7)
    return lapse


def check_pair(gamma, n, m, g, kappa, electric_momentum):
    z = gamma - g
    b = -2 / (3 * g)
    cubic = z**3 / (24 * g)
    h = z**2 / (8 * g)
    c0 = projective_linearization(gamma) * b + cubic

    def c_gradients(lapse):
        # H154.7, before substituting the canonical expression for Γ.
        hessian = (
            -gamma * second(lapse) / 2
            + derivative(gamma) * derivative(lapse) / 4
            + second(gamma) * lapse / 4
            + gamma * mean(lapse) / 4
            + 3 * g * mean(lapse) / 4
            - lapse * g / 2
            - mean(lapse * gamma) / 2
        )
        metric = -projective_linearization(lapse) + hessian * b
        metric += lapse * (cubic / 2 - gamma * h - projective_linearization(gamma) * b / 2)
        rate = projective_linearization(lapse) * b + lapse * h
        return metric, rate

    ca_n, cg_n = c_gradients(n)
    ca_m, cg_m = c_gradients(m)
    self_bracket = 2 * kappa * mean(ca_n * cg_m - cg_n * ca_m)
    adjustment = kappa * b * mean(
        c0 * (n * projective_linearization(m) - m * projective_linearization(n))
    )

    alpha = -kappa / (12 * g**2)
    beta = -kappa / (72 * g)
    chi = 5 * kappa / (576 * g**2)
    c = -kappa / (36 * g**2)
    potential = z**2 * alpha + z**3 * beta + z**4 * chi
    potential_prime = 2 * z * alpha + 3 * z**2 * beta + 4 * z**3 * chi
    qx, qxx = derivative(gamma), second(gamma)

    def g_variation(lapse):
        # Vary the actual H156.2 density, using H156.4–5 directly.
        da = lapse * gamma
        dq = 2 * second(lapse) + lapse * (2 * kappa**2 * electric_momentum**2 - gamma**2 / 2)
        d_first = derivative(dq) - da * qx / 2
        d_second = second(dq) - da * qxx - derivative(da) * qx / 2
        density = potential + (2 * z * qxx + qx**2) * c
        return da * density / 2 + potential_prime * dq + (
            2 * dq * qxx + 2 * z * d_second + 2 * qx * d_first
        ) * c

    before = self_bracket + adjustment - mean(m * g_variation(n) - n * g_variation(m))
    u = kappa * (
        z**3 / (72 * g**2) + z**2 / (24 * g) + (z - qxx) / (9 * g**2)
    )
    rank_remainder = (
        mean(n) * mean(m * u) - mean(m) * mean(n * u)
        - kappa * b * (mean(n * gamma) * mean(m * h) - mean(m * gamma) * mean(n * h))
    )
    assert before == rank_remainder, (before, rank_remainder)

    def k_variation(flow_lapse, test_lapse):
        # The normalized proper length and proper-length mean of B both
        # equal 1 at this datum. Retain their normal derivatives.
        da = flow_lapse * gamma
        db = -2 * kappa * electric_momentum * flow_lapse
        dlength = mean(da) / 2
        dmean_b = mean(db + da / 2) - dlength
        return (
            -2 * kappa * b * dlength * mean(test_lapse * h)
            - dmean_b * mean(test_lapse * u) / (2 * kappa * electric_momentum)
        )

    after = before - k_variation(n, m) + k_variation(m, n)
    assert after == QQ_I.zero, after
    return before


def main():
    g, kappa = rational(1), rational(3, 2)
    profiles = [
        cosine(2) / 6 + sine(3) / 8,
        sine(1) / 5 - cosine(4) / 7 + sine(6) / 9,
        cosine(1) / 4 + sine(2) / 11 - cosine(5) / 8 + sine(7) / 10,
    ]
    rng = Random(157)
    pairs = [
        (random_lapse(rng, 2, 4), random_lapse(rng, -1, 5)),
        (random_lapse(rng, -2, 6), random_lapse(rng, 3, 4)),
        (fourier.one, cosine(2) + sine(3)),
    ]
    count = 0
    for perturbation in profiles:
        gamma = perturbation + g
        assert mean(gamma) == g
        for n, m in pairs:
            values = [check_pair(gamma, n, m, g, kappa, rational(p)) for p in (4, 7)]
            assert values[0] == values[1]
            count += len(values)
        assert check_pair(gamma, *pairs[0], g, kappa, rational(4)) != QQ_I.zero
    print(f"{count} exact profile, lapse and momentum checks passed.")


if __name__ == "__main__":
    main()
