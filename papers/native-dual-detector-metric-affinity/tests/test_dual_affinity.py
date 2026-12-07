"""Finite reciprocal Gaussian affinity and Fisher additivity."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


def affinity(lam):
    return math.sqrt(2*math.sqrt(lam)/(1+lam))


class DualAffinityTest(unittest.TestCase):
    def test_reciprocal_quadrature_and_joint_product(self):
        nodes, weights = hermgauss(60)
        z = math.sqrt(2)*nodes
        weights /= math.sqrt(math.pi)
        single = []
        for lam in [0.77, 1.13, 1.47]:
            root_likelihood = lam**-0.25*np.exp(0.25*(1-1/lam)*z*z)
            observed = float(np.dot(weights, root_likelihood))
            self.assertAlmostEqual(observed, affinity(lam), places=12)
            self.assertAlmostEqual(affinity(lam), affinity(1/lam), places=13)
            single.append(observed)
        self.assertAlmostEqual(math.prod(single)**2,
                               math.prod(affinity(lam)*affinity(1/lam)
                                         for lam in [0.77, 1.13, 1.47]), places=12)

    def test_two_channel_fisher_coefficient(self):
        slopes = np.array([0.29, -0.17, 0.13, 0.08])
        t = 0.003
        lam = 1+t*slopes
        a_u = np.sqrt(2*np.sqrt(lam)/(1+lam))
        a_v = np.sqrt(2*np.sqrt(1/lam)/(1+1/lam))
        exact = -float(np.sum(np.log(a_u*a_v)))
        predicted = t*t*float(np.sum(slopes*slopes))/8
        self.assertLess(abs(exact-predicted)/predicted, 0.01)


if __name__ == "__main__":
    unittest.main()
