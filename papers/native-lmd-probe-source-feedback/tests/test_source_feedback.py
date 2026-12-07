"""Finite matched-probe Gaussian Wick feedback regression."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class SourceFeedbackTest(unittest.TestCase):
    def test_probe_average_changes_low_mode_wick_subtraction(self):
        h, k_diag, s_low = 0.24, 2.0, 0.37
        x, weight = hermgauss(80)
        a_low = math.sqrt(2 * h * k_diag) * x
        for theta in (0.0, math.pi / 4, 0.83):
            c, t = math.cos(theta), math.sin(theta)
            direct = np.dot(
                weight / math.sqrt(math.pi),
                np.exp(c * s_low + t * a_low - h * k_diag / 2),
            )
            expected = math.exp(c * s_low - h * c * c * k_diag / 2)
            self.assertAlmostEqual(direct, expected, places=12)

    def test_two_fresh_probe_transfers_compose(self):
        h, k_diag, s_low = 0.24, 2.0, 0.37
        c, d = 0.8, 0.6
        x, weights = hermgauss(48)
        probes = math.sqrt(2 * h * k_diag) * x
        joint = (
            c * d * s_low
            + d * math.sqrt(1 - c * c) * probes[:, None]
            + math.sqrt(1 - d * d) * probes[None, :]
        )
        direct = np.sum(
            (weights[:, None] * weights[None, :] / math.pi)
            * np.exp(joint - h * k_diag / 2)
        )
        expected = math.exp(c * d * s_low - h * (c * d) ** 2 * k_diag / 2)
        self.assertAlmostEqual(direct, expected, places=12)


if __name__ == "__main__":
    unittest.main()
