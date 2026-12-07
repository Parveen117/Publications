"""Finite coherent-POVM phase witness for the LMD apparatus boundary."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


def measured_characteristic(h, b, k, order=80):
    # Under the coherent isometry, W exp(-i b s0/h) =
    # exp(-b^2/(2h)) exp(-i b zeta/sqrt(h)).
    # Its modulus squared tilts the v0 reference N(0,h/2).
    x, weights = hermgauss(order)
    v = math.sqrt(h) * x
    reference_weights = weights / math.sqrt(math.pi)
    outcome_weight = np.exp(-b * b / h + 2 * b * v / h)
    return (
        np.dot(reference_weights, outcome_weight * np.exp(1j * k * v)),
        np.dot(reference_weights, outcome_weight),
    )


class PhaseWitnessTest(unittest.TestCase):
    def test_same_density_different_conjugate_outcome(self):
        h, b, k = 0.24, 0.38, 0.73
        vacuum, normal_vacuum = measured_characteristic(h, 0, k)
        phased, normal_phased = measured_characteristic(h, b, k)
        self.assertLess(abs(normal_vacuum - 1), 1e-12)
        self.assertLess(abs(normal_phased - 1), 1e-12)
        self.assertLess(abs(vacuum - math.exp(-h * k * k / 4)), 1e-12)
        self.assertLess(
            abs(phased - np.exp(1j * k * b - h * k * k / 4)),
            1e-12,
        )
        self.assertGreater(abs(phased - vacuum), 0.2)

if __name__ == "__main__":
    unittest.main()
