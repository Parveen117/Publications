"""Finite coherent-POVM checks for the QG-H2 joint characteristic.

These quadratures verify a finite one-mode instance independently of the
operator sandwich derivation. They do not certify continuum GMC or gravity.
"""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


def gaussian_rule(order, variance):
    nodes, weights = hermgauss(order)
    return math.sqrt(2 * variance) * nodes, weights / math.sqrt(math.pi)


def normalized_hermites(x, count):
    values = [np.ones_like(x), x]
    for n in range(1, count - 1):
        values.append((x * values[n] - math.sqrt(n) * values[n - 1]) / math.sqrt(n + 1))
    return values[:count]


def direct_coherent_characteristic(h, t, tau, k, order=70, modes=24):
    """Integrate the actual coherent outcome density of a truncated pulse."""
    s, ws = gaussian_rule(order, h)
    pulse = np.exp(-1j * t * np.exp(s - h / 2) / h)
    coeffs = np.array([
        np.dot(ws, hn * pulse) for hn in normalized_hermites(s / math.sqrt(h), modes)
    ])
    u, wu = gaussian_rule(order, 2 * h)
    v, wv = gaussian_rule(order, h / 2)
    zeta = u[:, None] / (2 * math.sqrt(h)) + 1j * v[None, :] / math.sqrt(h)
    wave = np.zeros_like(zeta)
    monomial = np.ones_like(zeta)
    for n, c in enumerate(coeffs):
        if n:
            monomial *= zeta / math.sqrt(n)
        wave += c * monomial
    characteristic = np.sum(
        wu[:, None] * wv[None, :] * np.abs(wave) ** 2
        * np.exp(1j * (tau * u[:, None] + k * v[None, :]))
    )
    return characteristic, np.sum(np.abs(coeffs) ** 2)


def theorem_characteristic(h, t, tau, k, order=70):
    """H2.10 for g(u)=exp(i tau u) and J(s)=exp(s-h/2)."""
    s, ws = gaussian_rule(order, h)
    a = 2 * t * math.sinh(h * k / 2) / h
    return (
        math.exp(-h * k * k / 4 - h * tau * tau / 2)
        * np.dot(ws, np.exp(1j * tau * s + 1j * a * np.exp(s - h / 2)))
    )


class JointResponseTest(unittest.TestCase):
    def test_nonzero_pulse_same_outcome_characteristic(self):
        h, t, tau, k = 0.2, 0.075, 0.43, 0.34
        for pulse, phase in [(t, k), (-t, k), (t, -k), (0.0, k)]:
            with self.subTest(t=pulse, k=phase):
                direct, norm = direct_coherent_characteristic(h, pulse, tau, phase)
                predicted = theorem_characteristic(h, pulse, tau, phase)
                self.assertLess(abs(norm - 1), 1e-9)
                self.assertLess(abs(direct - predicted), 2e-8)

    def test_mixed_first_moment_sign_and_scale(self):
        h, t, tau = 0.2, 0.075, 0.43
        delta = 1e-4
        plus, _ = direct_coherent_characteristic(h, t, tau, delta)
        minus, _ = direct_coherent_characteristic(h, t, tau, -delta)
        observed = (plus - minus) / (2j * delta)
        # Direct zero-mode Gaussian integration of E[g(u) J(s)] under
        # the physical source, without applying the H2.10 formula.
        expected = t * np.exp(-h * tau * tau + 1j * h * tau)
        self.assertLess(abs(observed - expected), 2e-7)


if __name__ == "__main__":
    unittest.main()
