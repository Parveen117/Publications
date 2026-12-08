"""Complex-step exact ADM pullback versus full H59 bracket."""

import unittest

import numpy as np


def exact_smeared_hamiltonians(epsilon, u, t, p, r, k, coupling, x):
    c = np.cos(k * x)
    c1 = -k * np.sin(k * x)
    c2 = -(k * k) * c
    a, b = 1 + epsilon * u * c, 1 + epsilon * t * c
    a1, b1, b2 = epsilon * u * c1, epsilon * t * c1, epsilon * t * c2
    root = np.sqrt(a) * b
    momentum_x, momentum_t = epsilon * p * c, epsilon * r * c
    kinetic = 2 * coupling / root * (
        (a * momentum_x)**2 + 2 * (b * momentum_t)**2
        - (a * momentum_x + 2 * b * momentum_t)**2 / 2
    )
    scalar_density = (
        -2 * b2 / np.sqrt(a) + b1**2 / (2 * np.sqrt(a) * b)
        + a1 * b1 / (a**1.5)
    )
    density = kinetic - scalar_density / (2 * coupling)
    return np.mean(density), np.mean(c * density)


def complex_step_gradient(function, values, step=1e-22):
    gradient = []
    for index in range(len(values)):
        perturbed = [complex(v) for v in values]
        perturbed[index] += 1j * step
        gradient.append(np.imag(function(*perturbed)) / step)
    return np.array(gradient)


class FourierProjectionGateControls(unittest.TestCase):
    def test_restricted_exact_bracket_has_spurious_cubic_term(self):
        k, coupling, p = 4 * np.pi, 1.2, 0.4
        x = np.arange(8192) / 8192
        for epsilon in (0.1, 0.05, 0.025):
            def smear0(u, t, pp, r):
                return exact_smeared_hamiltonians(epsilon, u, t, pp, r, k, coupling, x)[0]

            def smearc(u, t, pp, r):
                return exact_smeared_hamiltonians(epsilon, u, t, pp, r, k, coupling, x)[1]

            f_u, f_t, f_p, f_r = complex_step_gradient(smear0, (0, 0, p, 0))
            g_u, g_t, g_p, g_r = complex_step_gradient(smearc, (0, 0, p, 0))
            reduced = 2 / epsilon**2 * (f_u * g_p - f_p * g_u) + 1 / epsilon**2 * (f_t * g_r - f_r * g_t)
            # Full H59: at the exactly flat metric, v^x=c' and D[v]=2 epsilon p <c c''>.
            full = -epsilon * k * k * p
            cubic = -(15 / 8) * coupling**2 * epsilon**3 * p**3
            self.assertAlmostEqual(reduced - full, cubic, delta=abs(cubic) * 1e-6)
            self.assertGreater(abs(reduced - full), 1e-7)

    def test_missing_zero_and_double_frequency_modes(self):
        k = 4 * np.pi
        x = np.arange(8192) / 8192
        c = np.cos(k * x)
        double = np.cos(2 * k * x)
        self.assertAlmostEqual(np.mean(c**2), 0.5, places=14)
        self.assertAlmostEqual(np.mean(c**2 * double), 0.25, places=14)
        self.assertAlmostEqual(np.mean(c**3), 0, places=14)
        self.assertAlmostEqual(np.mean(c**4), 3 / 8, places=14)


if __name__ == "__main__":
    unittest.main()
