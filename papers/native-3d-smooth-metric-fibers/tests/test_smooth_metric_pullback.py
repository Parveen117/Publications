"""Finite nonlinear pullback and genuinely curved seed checks for H15."""

import math
import unittest

import numpy as np


class SmoothMetricPullbackTest(unittest.TestCase):
    def test_nonlinear_shear_volume_and_laplacian(self):
        tau = 0.13
        for x1, x2 in [(0.17, 0.23), (0.41, 0.67), (0.87, 0.93)]:
            a = 2 * math.pi * tau * math.cos(2 * math.pi * x2)
            q = np.array([[1, a, 0], [a, 1 + a*a, 0], [0, 0, 1]])
            self.assertAlmostEqual(np.linalg.det(q), 1, places=13)
            psi = np.exp(2j * math.pi * (x1 + tau * math.sin(2 * math.pi * x2)))
            grad = 2j * math.pi * psi * np.array([1, a, 0])
            flux = np.linalg.solve(q, grad)
            np.testing.assert_allclose(flux, 2j * math.pi * psi * np.array([1, 0, 0]), atol=1e-13)

            def laplace_flux(y1, y2, index):
                b = 2 * math.pi * tau * math.cos(2 * math.pi * y2)
                metric = np.array([[1, b], [b, 1 + b*b]])
                field = np.exp(2j * math.pi * (y1 + tau * math.sin(2 * math.pi * y2)))
                gradient = 2j * math.pi * field * np.array([1, b])
                return np.linalg.solve(metric, gradient)[index]

            step = 1e-5
            divergence = ((laplace_flux(x1 + step, x2, 0) - laplace_flux(x1 - step, x2, 0))
                          + (laplace_flux(x1, x2 + step, 1) - laplace_flux(x1, x2 - step, 1))) / (2*step)
            self.assertAlmostEqual(abs(divergence + (2*math.pi)**2 * psi), 0, delta=2e-7)

    def test_curved_unit_volume_seed_and_curvature_sign(self):
        kappa = 0.11
        grid = np.arange(4096) / 4096
        volume_factor = np.mean(np.exp(3*kappa*np.cos(2*math.pi*grid)))
        density = np.exp(3*kappa*np.cos(2*math.pi*grid)) / volume_factor
        self.assertAlmostEqual(float(np.mean(density)), 1, places=13)

        def curvature(x1):
            u = kappa * math.cos(2*math.pi*x1)
            lap_u = -(2*math.pi)**2 * u
            grad_sq = (2*math.pi*kappa*math.sin(2*math.pi*x1))**2
            return volume_factor**(2/3) * math.exp(-2*u) * (-4*lap_u-2*grad_sq)

        self.assertGreater(curvature(0), 0)
        self.assertLess(curvature(0.5), 0)
        self.assertNotAlmostEqual(curvature(0), curvature(0.5))


if __name__ == "__main__":
    unittest.main()
