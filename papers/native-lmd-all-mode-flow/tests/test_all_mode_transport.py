"""Finite canonical transport controls for QG-H6.

A smooth material flow fixes the constant mode but mixes other modes.
This matrix model checks the cotangent transpose and inverse covariance;
it does not validate the infinite-dimensional quasi-invariance theorem.
"""

import unittest

import numpy as np


class AllModeTransportTest(unittest.TestCase):
    def test_cotangent_and_gaussian_noise(self):
        h = 0.22
        covariance = np.diag([1.0, 0.5, 0.25])
        # L_g 1 = 1, but a non-rigid chart mixes other directions.
        linear_flow = np.array([
            [1.0, 0.17, -0.09],
            [0.0, 1.08, 0.13],
            [0.0, -0.07, 0.94],
        ])
        inverse = np.linalg.inv(linear_flow)
        dual = inverse.T
        moved_covariance = linear_flow @ covariance @ linear_flow.T
        old_dual_covariance = np.linalg.inv(covariance)
        moved_dual_covariance = dual @ old_dual_covariance @ dual.T
        self.assertTrue(
            np.allclose(moved_dual_covariance, np.linalg.inv(moved_covariance))
        )
        self.assertGreater(
            abs(moved_dual_covariance[0, 1]), 0.01
        )  # old Fourier noise is no longer diagonal

        rng = np.random.default_rng(20261207)
        primal = rng.multivariate_normal(
            np.zeros(3), 2 * h * covariance, size=100000
        )
        conjugate = rng.multivariate_normal(
            np.zeros(3), (h / 2) * old_dual_covariance, size=100000
        )
        u_moved = primal @ linear_flow.T
        v_moved = conjugate @ dual.T
        self.assertTrue(
            np.allclose(np.cov(u_moved, rowvar=False), 2 * h * moved_covariance, atol=0.012)
        )
        self.assertTrue(
            np.allclose(
                np.cov(v_moved, rowvar=False),
                (h / 2) * moved_dual_covariance,
                atol=0.012,
            )
        )
        self.assertTrue(
            np.allclose(np.cov(u_moved.T, v_moved.T)[:3, 3:], 0, atol=0.012)
        )
        self.assertTrue(np.allclose(v_moved[:, 0], conjugate[:, 0]))

        k = np.array([0.4, -0.6, 0.9])
        self.assertTrue(
            np.allclose(v_moved @ (linear_flow @ k), conjugate @ k)
        )
        # Using the primal matrix on v instead would violate the pairing.
        wrongly_moved = conjugate @ linear_flow.T
        self.assertGreater(
            np.max(np.abs(wrongly_moved @ (linear_flow @ k) - conjugate @ k)),
            0.05,
        )


if __name__ == "__main__":
    unittest.main()
