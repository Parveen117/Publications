"""Finite Gaussian likelihood, affinity and singular-limit controls."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class GaussianAffinityTest(unittest.TestCase):
    def test_likelihood_moments_and_hellinger_product(self):
        nodes, weights = hermgauss(70)
        z = math.sqrt(2)*nodes
        weights /= math.sqrt(math.pi)
        factors = []
        for lam in [1.3, 0.9, 1.1]:
            likelihood = lam**-0.5*np.exp(0.5*(1-1/lam)*z*z)
            self.assertAlmostEqual(np.dot(weights, likelihood), 1, places=12)
            observed = float(np.dot(weights, np.sqrt(likelihood)))
            expected = math.sqrt(2*math.sqrt(lam)/(1+lam))
            self.assertAlmostEqual(observed, expected, places=12)
            factors.append(observed)
        self.assertGreater(math.prod(factors), 0.98)

    def test_square_summable_and_constant_shift_limits(self):
        lam = 1 + 0.4/np.arange(1, 2001, dtype=float)**2
        affinity = np.sqrt(2*np.sqrt(lam)/(1+lam))
        self.assertGreater(float(np.prod(affinity)), 0.98)
        self.assertLess(float(np.prod(affinity)), 1)
        bad = math.sqrt(2*math.sqrt(2)/(1+2))
        self.assertLess(bad**200, 0.01)

    def test_common_vacuum_noise_scaling_preserves_affinity(self):
        for a, b in [(0.8, 1.3), (1.0, 2.0)]:
            h = lambda x, y: math.sqrt(2*math.sqrt(x*y)/(x+y))
            self.assertAlmostEqual(h(a, b), h(2*a, 2*b), places=13)


if __name__ == "__main__":
    unittest.main()
