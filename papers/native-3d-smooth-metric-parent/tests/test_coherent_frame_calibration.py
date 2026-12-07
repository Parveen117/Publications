"""Finite smooth-metric coherent normalization and variable Wick calibration."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class CoherentFrameCalibrationTest(unittest.TestCase):
    def test_orthogonal_degenerate_frame_relabels_both_quadratures(self):
        h, lam, theta = 0.24, 0.073, 0.43
        u = np.array([0.17, -0.29])
        v = np.array([-0.31, 0.19])
        o = np.array([[math.cos(theta), -math.sin(theta)],
                      [math.sin(theta), math.cos(theta)]])
        z = u/(2*math.sqrt(h*lam)) + 1j*math.sqrt(lam/h)*v
        rotated = (o@u)/(2*math.sqrt(h*lam)) + 1j*math.sqrt(lam/h)*(o@v)
        np.testing.assert_allclose(rotated, o@z, atol=1e-14)
        self.assertAlmostEqual(float(np.vdot(z, z).real),
                               float(np.vdot(rotated, rotated).real), places=13)
        # The second symmetric chaos transforms by the tensor square.
        np.testing.assert_allclose(np.outer(rotated, rotated),
                                   o@np.outer(z, z)@o.T, atol=1e-14)

    def test_raw_variable_wick_source_calibrates_physical_first_moment(self):
        h = 0.24
        nodes, weights = hermgauss(26)
        weights /= math.sqrt(math.pi)
        for source_value, diagonal in [(0.23, 1.1), (-0.17, 1.7)]:
            noise = np.sqrt(2*h*diagonal)*nodes
            raw = np.dot(weights, np.exp(source_value + noise - h*diagonal))
            physical = math.exp(source_value - h*diagonal/2)
            self.assertAlmostEqual(raw, physical, places=13)


if __name__ == "__main__":
    unittest.main()
