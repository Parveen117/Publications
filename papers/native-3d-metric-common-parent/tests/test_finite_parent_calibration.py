"""Finite Gaussian coherent normalization and 3D Wick calibration."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class FiniteParentCalibrationTest(unittest.TestCase):
    def test_complex_label_moments_and_wick_first_moment(self):
        h, lam = 0.24, 0.07
        nodes, weights = hermgauss(24)
        weights = weights / math.sqrt(math.pi)
        u = math.sqrt(4 * h * lam) * nodes
        v = math.sqrt(h / lam) * nodes
        zeta = (u[:, None] / (2 * math.sqrt(h * lam))
                + 1j * math.sqrt(lam / h) * v[None, :])
        joint = weights[:, None] * weights[None, :]
        self.assertAlmostEqual(abs(np.sum(joint * zeta)), 0, places=13)
        self.assertAlmostEqual(np.sum(joint * np.abs(zeta) ** 2), 1, places=13)
        self.assertAlmostEqual(abs(np.sum(joint * zeta**2)), 0, places=13)

        s, k_diag = 0.31, 1 + 2 * lam
        xi = math.sqrt(2 * h * k_diag) * nodes
        raw_mean = np.dot(weights, np.exp(s + xi - h * k_diag))
        physical = math.exp(s - h * k_diag / 2)
        self.assertAlmostEqual(raw_mean, physical, places=13)

    def test_signed_sine_transport_keeps_covariance_and_complex_label(self):
        b = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]], dtype=int)
        q = np.diag([1.4, 1.0, 1 / 1.4])
        qb = b.T @ q @ b
        old_k = np.array([0.0, 1.0, 0.0])
        target_k = b.T @ old_k
        self.assertLess(target_k[0], 0)  # positive-half-lattice flips
        new_k = -target_k
        old_lambda = (1 + 4 * math.pi**2 * old_k @ np.linalg.solve(q, old_k)) ** -1.5
        new_lambda = (1 + 4 * math.pi**2 * new_k @ np.linalg.solve(qb, new_k)) ** -1.5
        self.assertAlmostEqual(old_lambda, new_lambda, places=13)
        u_sine, v_sine = 0.13, -0.21
        old_zeta = (u_sine / (2 * math.sqrt(0.24 * old_lambda))
                    + 1j * math.sqrt(old_lambda / 0.24) * v_sine)
        new_zeta = ((-u_sine) / (2 * math.sqrt(0.24 * new_lambda))
                    + 1j * math.sqrt(new_lambda / 0.24) * (-v_sine))
        self.assertAlmostEqual(abs(new_zeta + old_zeta), 0, places=13)


if __name__ == "__main__":
    unittest.main()
