"""Check the H157 finite-a bracket on its adjusted constraint datum.

Run this file with Python and SymPy. All bracket coefficients below
are divided by π. The factor of two converts normalized circle means
to this convention.
"""

from verify_profiles import cosine, derivative, mean, projective_linearization, rational, second


def main():
    kappa = g = rational(1)
    p = rational(3)
    epsilon = rational(1, 10)
    gamma = g + cosine(2) * epsilon
    z = gamma - g
    n, m = cosine(1), cosine(3)

    b = -2 / (3 * g)
    cubic = z**3 / (24 * g)
    h = z**2 / (8 * g)
    c0 = projective_linearization(gamma) * b + cubic
    alpha = -kappa / (12 * g**2)
    beta = -kappa / (72 * g)
    chi = 5 * kappa / (576 * g**2)
    c = -kappa / (36 * g**2)
    potential = z**2 * alpha + z**3 * beta + z**4 * chi
    potential_prime = 2 * z * alpha + 3 * z**2 * beta + 4 * z**3 * chi
    g0 = potential + (2 * z * second(z) + derivative(z)**2) * c

    t = (z**3 / (72 * g**2) + z**2 / (24 * g) + (z - second(z)) / (9 * g**2)) * kappa
    for lapse in (n, m):
        assert mean(lapse) == mean(gamma * lapse) == rational(0)
        # X=Y=0 pointwise on the datum. Both integrals multiplying
        # their derivatives vanish, so J[lapse] has zero first variation.
        assert mean(h * lapse) == mean(t * lapse) == rational(0)

    def c_gradients(lapse):
        linear = projective_linearization(lapse)
        # H154.7 with both lapse means zero, retaining the lapse weight.
        ca = -linear + b * (
            -gamma * second(lapse) / 2 + derivative(lapse) * derivative(gamma) / 4
            - lapse * (gamma + g) / 4
        ) + lapse * (cubic / 2 - gamma * h)
        return ca, linear * b + lapse * h

    def g_gradients(lapse):
        # At fixed A, periodic integration by parts varies q and q'.
        gg = lapse * potential_prime + 2 * c * (
            z * second(lapse) + derivative(z) * derivative(lapse) + second(z) * lapse
        )
        # Vary the proper-length derivative at fixed q, then pass to
        # fixed Γ using δq = −γ δA on the flat datum.
        ga = lapse * potential / 2 + c * (
            derivative(lapse) * z * derivative(z) + lapse * derivative(z)**2 / 2
        ) - gamma * gg
        return ga, gg

    ca_n, cg_n = c_gradients(n)
    ca_m, cg_m = c_gradients(m)
    ga_n, gg_n = g_gradients(n)
    ga_m, gg_m = g_gradients(m)

    def electric_change(energy_shift, rate_n, rate_m):
        # E = E_base − energy_shift, so δ_NΓ changes by −κ N energy_shift.
        return 2 * kappa * mean(energy_shift * (n * rate_m - m * rate_n))

    coefficient3 = 4 * kappa * mean(ca_n * gg_m - ca_m * gg_n + ga_n * cg_m - ga_m * cg_n)
    coefficient3 += electric_change(g0, cg_n, cg_m) + electric_change(c0, gg_n, gg_m)
    coefficient4 = 4 * kappa * mean(ga_n * gg_m - ga_m * gg_n)
    coefficient4 += electric_change(g0, gg_n, gg_m)
    assert coefficient3 == rational(-6967, 80000)
    assert coefficient4 == rational(4447, 103680000)

    # Reassemble the full bracket directly for five distinct a. It is a
    # polynomial of degree at most four: the electric shift and corrected
    # functional are quadratic in a, and the uncorrected D vanishes.
    for a in map(rational, (-1, 0, 1, 2, 3)):
        energy_shift = a * c0 + a**2 * g0
        energy = p * (kappa * p - gamma) - energy_shift
        # On this cosine profile the Laurent coefficients are real.
        # The triangle bound certifies strictly positive electric energy.
        assert all(coefficient.y == 0 for coefficient in energy.values())
        assert mean(energy).x > sum(abs(v.x) for mode, v in energy.items() if mode != (0,))
        metric_n, rate_n = a * ca_n + a**2 * ga_n, a * cg_n + a**2 * gg_n
        metric_m, rate_m = a * ca_m + a**2 * ga_m, a * cg_m + a**2 * gg_m

        def flow_rate(lapse):
            return 2 * second(lapse) + lapse * (
                gamma**2 / 2 + 2 * kappa**2 * p**2 - kappa * energy_shift
            )

        cross = 2 * mean(
            metric_n * m * gamma + rate_n * flow_rate(m)
            - metric_m * n * gamma - rate_m * flow_rate(n)
        )
        self_bracket = 4 * kappa * mean(metric_n * rate_m - metric_m * rate_n)
        assert cross + self_bracket == a**3 * coefficient3 + a**4 * coefficient4
    print(f"Bracket / π = ({coefficient3})a³ + ({coefficient4})a⁴. Five finite-a checks passed.")


if __name__ == "__main__":
    main()
