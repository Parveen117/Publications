"""Finite lattice checks for the 3D metric-and-field shear orientation."""

import math
import unittest

import numpy as np


def covariance_eigenvalue(q, k):
    return (1 + 4 * math.pi**2 * (k @ np.linalg.solve(q, k))) ** (-1.5)


class FlatMetricTransportTest(unittest.TestCase):
    def test_dual_lattice_transport_and_composition(self):
        q = np.diag([1.4, 1.0, 1 / 1.4])
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]], dtype=int)
        c = np.array([[1, 0, 1], [0, 1, 0], [0, 0, 1]], dtype=int)
        qb = b.T @ q @ b
        qbc = c.T @ qb @ c
        np.testing.assert_allclose(qbc, (b @ c).T @ q @ (b @ c))
        for k in (np.array([1, 0, 0]), np.array([2, -1, 3]),
                  np.array([-4, 2, 1])):
            old_k = np.linalg.solve(b.T, k)
            self.assertAlmostEqual(covariance_eigenvalue(q, old_k),
                                   covariance_eigenvalue(qb, k), places=13)
            two_step_k = np.linalg.solve(b.T, np.linalg.solve(c.T, k))
            direct_k = np.linalg.solve((b @ c).T, k)
            np.testing.assert_allclose(two_step_k, direct_k)

    def test_fixed_metric_shear_ratio_tends_to_one_twenty_seventh(self):
        a = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]], dtype=int)
        q = a.T @ a
        k = np.array([10000.0, 0.0, 0.0])
        ratio = covariance_eigenvalue(q, k) / covariance_eigenvalue(np.eye(3), k)
        self.assertLess(abs(ratio - 1 / 27), 1e-8)


if __name__ == "__main__":
    unittest.main()
