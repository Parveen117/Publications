"""Finite first-Fourier-mode checks of the H3 shared-detector coupling.

Gaussian tensor quadrature includes the same u field in the raw and
posterior measures. It checks a finite cutoff, not the continuum theorem.
"""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


def normal_rule(order, variance):
    x, w = hermgauss(order)
    return math.sqrt(2 * variance) * x, w / math.sqrt(math.pi)


def cutoff_cross_moments(h, order=12, circle_points=96):
    # K_1(z-y)=1+cos(2 pi(z-y)); u has covariance 2h K_1.
    u0, w0 = normal_rule(order, 2 * h)
    uc, wc = normal_rule(order, h)
    us, ws = normal_rule(order, h)
    theta = 2 * math.pi * np.arange(circle_points) / circle_points
    phase = np.exp(1j * theta)
    u = (
        u0[:, None, None, None]
        + math.sqrt(2) * uc[None, :, None, None] * np.cos(theta)
        + math.sqrt(2) * us[None, None, :, None] * np.sin(theta)
    )
    # K_1(z,z)=2. Both counterterms use the same underlying u.
    raw = np.exp(u - 2 * h)
    posterior = np.exp(u / 2 - h / 2)
    mass = raw.mean(axis=-1)
    harmonic = np.mean(raw * phase, axis=-1)
    posterior_harmonic = np.mean(posterior * phase, axis=-1)
    weights = w0[:, None, None] * wc[None, :, None] * ws[None, None, :]
    cross = np.sum(weights * harmonic / mass * posterior_harmonic.conj())
    numerator = np.sum(weights * harmonic * posterior_harmonic.conj())
    # Independently integrate the exact Gaussian cross contraction h K_1.
    exact_numerator = np.mean(
        phase * np.exp(h * (1 + np.cos(theta)))
    )
    return cross, numerator, exact_numerator


class RawShapeResponseTest(unittest.TestCase):
    def test_shared_field_cross_numerator_and_random_denominator(self):
        for h in (0.005, 0.02, 0.04):
            with self.subTest(h=h):
                cross, numerator, expected = cutoff_cross_moments(h)
                self.assertLess(abs(numerator - expected), 1e-11)
                self.assertLess(abs(cross.imag), 1e-12)
                self.assertGreater(cross.real, 0)
                # Dividing by the measured mass changes the coefficient.
                self.assertGreater(numerator.real - cross.real, h * h / 2)

    def test_first_order_raw_response(self):
        cross, _, _ = cutoff_cross_moments(0.005)
        # H2 turns this cross moment into te*C/2. First order is teh/4.
        self.assertLess(abs(cross.real / (0.005 / 2) - 1), 0.01)


if __name__ == "__main__":
    unittest.main()
