"""Finite Gaussian Wick cross-law orientation for QG-H30."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class CrossSourceTest(unittest.TestCase):
    def test_positive_likelihood_does_not_preserve_wick_source(self):
        nodes, weights = hermgauss(90)
        z = math.sqrt(2)*nodes
        weights /= math.sqrt(math.pi)
        var0, var1 = 1.2, 0.9
        x0, x1 = math.sqrt(var0)*z, math.sqrt(var1)*z
        source0 = np.exp(x0-var0/2)
        source1_under_0 = np.exp(x0-var1/2)
        self.assertAlmostEqual(float(np.dot(weights, source0)), 1, places=12)
        cross = float(np.dot(weights, source1_under_0))
        self.assertAlmostEqual(cross, math.exp((var0-var1)/2), places=12)
        self.assertGreater(cross, 1)
        # r=dmu0/dmu1 at x1. Conjugation by sqrt(r) preserves the
        # same source1 functional but moves its expectation to mu0.
        likelihood = math.sqrt(var1/var0)*np.exp(
            -x1*x1/(2*var0)+x1*x1/(2*var1))
        source1_under_1 = np.exp(x1-var1/2)
        self.assertAlmostEqual(float(np.dot(weights, source1_under_1)),
                               1, places=12)
        self.assertAlmostEqual(
            float(np.dot(weights, likelihood*source1_under_1)),
            cross, places=12)
        self.assertAlmostEqual(
            float(np.dot(weights, source1_under_0**2)),
            math.exp(2*var0-var1), places=11)

    def test_diagonal_difference_is_symmetric(self):
        var0, var1, h = 1.4, 0.8, 0.3
        forward = math.exp(h*(var0-var1)/2)
        reverse = math.exp(h*(var1-var0)/2)
        self.assertAlmostEqual(forward*reverse, 1, places=13)


if __name__ == "__main__":
    unittest.main()
