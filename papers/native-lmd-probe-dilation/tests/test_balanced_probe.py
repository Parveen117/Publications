"""Finite one-mode quadrature of the balanced LMD probe output."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


def output_amplitude(h, lam, u, v, excited, order=96):
    # MDD's balanced rotation and the -sqrt(2) B output yield the
    # Fourier kernel exp(+i v x/h). Integrate in Lebesgue coordinates.
    t, weights = hermgauss(order)
    x = math.sqrt(2 * h * lam) * t
    phase = np.exp(u * x / (2 * h * lam) + 1j * v * x / h)
    profile = x / math.sqrt(h * lam) if excited else np.ones_like(x)
    return np.dot(weights, phase * profile) / math.sqrt(math.pi)


class BalancedProbeTest(unittest.TestCase):
    def test_excited_to_vacuum_ratio_has_parent_sign_and_scale(self):
        for lam in (1.0, 0.5, 0.125):
            h, u, v = 0.23, 0.17, 0.31
            vacuum = output_amplitude(h, lam, u, v, False)
            excited = output_amplitude(h, lam, u, v, True)
            zeta = u / (2 * math.sqrt(h * lam)) + 1j * math.sqrt(lam / h) * v
            self.assertAlmostEqual(abs(excited / vacuum - zeta), 0, places=12)


if __name__ == "__main__":
    unittest.main()
