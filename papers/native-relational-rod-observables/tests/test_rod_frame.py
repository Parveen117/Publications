"""Finite gauge-orientation and curved source witnesses for QG-H24."""

import math
import unittest

import numpy as np


class RodFrameTest(unittest.TestCase):
    def test_integral_shear_relational_metric_and_modes(self):
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]])
        q_b = b.T @ b
        inverse = np.linalg.inv(b)
        rod_metric = inverse.T @ q_b @ inverse
        np.testing.assert_allclose(rod_metric, np.eye(3), atol=1e-14)
        for ell in [np.array([1, 0, 0]), np.array([3, -1, 2]),
                    np.array([-2, 5, 1])]:
            transported_k = b.T @ ell
            self.assertAlmostEqual(
                transported_k @ np.linalg.inv(q_b) @ transported_k,
                ell @ ell, places=12)

    def test_nonlinear_shear_curved_rod_source_mean(self):
        n = 96
        x = (np.arange(n)+0.5)/n
        x1, x2 = np.meshgrid(x, x, indexing="ij")
        kappa, tau = 0.2, 0.17
        y1 = x1 + tau*np.sin(2*math.pi*x2)
        # f(x)=(x1+tau sin(2 pi x2),x2,x3) has determinant one.
        base_u = np.cos(2*math.pi*x1)
        pulled_u = np.cos(2*math.pi*y1)
        base_weight = np.exp(3*kappa*base_u)
        pulled_weight = np.exp(3*kappa*pulled_u)
        mean_base = float(np.mean((1+base_u)*base_weight)/np.mean(base_weight))
        mean_pulled = float(np.mean((1+pulled_u)*pulled_weight)/np.mean(pulled_weight))
        self.assertAlmostEqual(mean_base, mean_pulled, places=12)
        self.assertGreater(mean_base, 1)
        p = 0.37
        self.assertGreater(p*(1-p)*(mean_pulled-1), 0)

    def test_distinct_flat_torus_rod_metric_survives_recharting(self):
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]])
        q_d = np.diag([2., 1., 0.5])
        pulled = b.T @ q_d @ b
        inverse = np.linalg.inv(b)
        np.testing.assert_allclose(inverse.T @ pulled @ inverse, q_d, atol=1e-14)
        grid = np.stack(np.meshgrid(*([np.arange(-2, 3)]*3),
                                    indexing="ij"), axis=-1).reshape(-1, 3)
        grid = grid[np.any(grid != 0, axis=1)]
        self.assertEqual(float(np.min(np.sum(grid*grid, axis=1))), 1)
        self.assertEqual(float(np.min(np.einsum("ni,ij,nj->n", grid, q_d, grid))), 0.5)
        # One rod Fourier variance ratio already differs, hence finite
        # Gaussian affinity is strictly below one for these two sectors.
        k = np.array([0, 0, 1])
        ratio = ((1+4*math.pi**2*k @ np.linalg.inv(q_d) @ k) /
                 (1+4*math.pi**2*k @ k))**(-1.5)
        self.assertNotAlmostEqual(ratio, 1, places=4)


if __name__ == "__main__":
    unittest.main()
