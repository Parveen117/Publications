"""Finite quadrature and two-sector transition control for H18."""

import math
import unittest

import numpy as np


class TwoSectorSourceTest(unittest.TestCase):
    def test_curved_source_correlation_and_small_parameter(self):
        x = np.arange(8192) / 8192
        cos = np.cos(2*math.pi*x)
        kappa, p = 0.1, 0.37
        density = np.exp(3*kappa*cos)
        density /= np.mean(density)
        d = float(np.mean(cos*density))
        self.assertGreater(d, 0)
        self.assertAlmostEqual(float(np.mean(density)), 1, places=13)
        self.assertLess(abs(d-3*kappa/2), 0.003)
        covariance = p*(1-p)*d
        mean_q, mean_source, mean_q_source = p, 1+p*d, p*(1+d)
        self.assertAlmostEqual(covariance, mean_q_source-mean_q*mean_source, places=13)

    def test_two_hamiltonians_have_distinct_calibrated_responses(self):
        omega, time, d = 0.73, 0.41, 0.148
        block = omega*np.array([[0, 1], [1, 0]], dtype=complex)
        self.assertAlmostEqual(float(np.linalg.norm(block@block-omega**2*np.eye(2))), 0, places=13)
        evolved = math.cos(omega*time)*np.array([1, 0]) - 1j*math.sin(omega*time)*np.array([0, 1])
        probability_curved = abs(evolved[1])**2
        response = abs(evolved[0])**2 + (1+d)*probability_curved
        self.assertAlmostEqual(response, 1+d*math.sin(omega*time)**2, places=13)
        self.assertGreater(response, 1)
        self.assertEqual(1+d*math.sin(0*time)**2, 1)


if __name__ == "__main__":
    unittest.main()
