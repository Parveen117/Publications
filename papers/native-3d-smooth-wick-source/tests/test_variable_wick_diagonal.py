"""Finite Gaussian check of spatial Wick normalization and curved volume."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class VariableWickDiagonalTest(unittest.TestCase):
    def test_variable_diagonal_mean_and_cross_moment(self):
        h = 0.24
        k = np.array([[1.1, 0.23], [0.23, 1.7]])
        nodes, weights = hermgauss(26)
        weights /= math.sqrt(math.pi)
        z = np.stack(np.meshgrid(nodes, nodes, indexing="ij"), axis=0).reshape(2, -1)
        probability = np.outer(weights, weights).reshape(-1)
        field = math.sqrt(2*h) * np.linalg.cholesky(k) @ z
        wick = np.exp(field - h*np.diag(k)[:, None]/2)
        np.testing.assert_allclose(wick @ probability, [1, 1], atol=2e-13)
        self.assertAlmostEqual(float(np.dot(probability, wick[0]*wick[1])),
                               math.exp(h*k[0, 1]), places=13)
        wrong_second_mean = math.exp(h*(k[1, 1]-k[0, 0])/2)
        self.assertGreater(abs(wrong_second_mean-1), 0.05)

    def test_curved_volume_pullback_for_nonlinear_shear(self):
        kappa, tau = 0.11, 0.13
        grid = np.arange(256) / 256
        x1, x2 = np.meshgrid(grid, grid, indexing="ij")
        y1 = (x1 + tau*np.sin(2*math.pi*x2)) % 1
        v = np.mean(np.exp(3*kappa*np.cos(2*math.pi*grid)))
        density = np.exp(3*kappa*np.cos(2*math.pi*y1))/v
        a = 2*math.pi*tau*np.cos(2*math.pi*x2)
        for i, j in [(31, 17), (73, 82), (127, 225)]:
            scale = (density[i, j]*v)**(2/3) / v**(2/3)
            jac = np.array([[1, a[i, j], 0], [0, 1, 0], [0, 0, 1]])
            metric = scale * jac.T @ jac
            self.assertAlmostEqual(math.sqrt(np.linalg.det(metric)), density[i, j], places=12)
        self.assertAlmostEqual(float(np.mean(density)), 1, places=12)


if __name__ == "__main__":
    unittest.main()
