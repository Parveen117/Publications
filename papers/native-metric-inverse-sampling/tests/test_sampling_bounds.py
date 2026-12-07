"""Finite centered-window and Gaussian moment witnesses for QG-H28."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class SamplingBoundsTest(unittest.TestCase):
    def test_centered_window_volume_bias_is_quadratic(self):
        z = np.linspace(-0.999, 0.999, 2001)
        bump = np.exp(-1/(1-z*z))
        bump /= np.trapezoid(bump, z)
        self.assertAlmostEqual(np.trapezoid(z*bump, z), 0, places=12)
        kappa, x0 = 0.22, 0.13
        period = np.linspace(0, 1, 8192, endpoint=False)
        norm = float(np.mean(np.exp(3*kappa*np.cos(2*math.pi*period))))
        density = lambda x: np.exp(3*kappa*np.cos(2*math.pi*x))/norm
        truth = float(density(x0))
        errors = []
        for eps in [0.10, 0.05]:
            average = np.trapezoid(bump*density(x0+eps*z), z)
            errors.append(abs(average-truth))
        self.assertGreater(errors[0]/errors[1], 3.7)
        self.assertLess(errors[0]/errors[1], 4.3)

    def test_gaussian_square_moment_and_source_exponent(self):
        nodes, weights = hermgauss(80)
        variance = 0.37
        z = math.sqrt(2*variance)*nodes
        weights /= math.sqrt(math.pi)
        second = float(np.dot(weights, z*z))
        fourth = float(np.dot(weights, z**4))
        self.assertAlmostEqual(second, variance, places=13)
        self.assertAlmostEqual(fourth-second**2, 2*variance**2, places=13)
        gamma = 0.4/(2*math.pi**2)
        self.assertLess(gamma, 1/(4*math.pi**2))
        self.assertLess(gamma, 3)
        self.assertGreater(0.05**(-gamma), 0.1**(-gamma))


if __name__ == "__main__":
    unittest.main()
