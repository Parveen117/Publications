"""Finite Gaussian conditioning check for the two LMD source readings."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class ConditionalSourceTest(unittest.TestCase):
    def test_pre_and_post_source_have_distinct_conditional_laws(self):
        h, k_low, k_tail, u = 0.24, 2.0, 0.5, 0.3
        nodes, weights = hermgauss(64)
        weights = weights / math.sqrt(math.pi)
        high = math.sqrt(2 * h * k_tail) * nodes
        low_given_u = u / 2 + math.sqrt(h * k_low) * nodes
        pre_direct = np.sum(
            weights[:, None]
            * weights[None, :]
            * np.exp(low_given_u[:, None] + high[None, :]
                     - h * (k_low + k_tail) / 2)
        )
        post_direct = np.dot(
            weights,
            np.exp(u / math.sqrt(2) + high
                   - h * (k_low + k_tail) / 2),
        )
        pre_formula = math.exp(u / 2 - h * k_low / 4)
        post_formula = math.exp(u / math.sqrt(2) - h * k_low / 2)
        self.assertAlmostEqual(pre_direct, pre_formula, places=12)
        self.assertAlmostEqual(post_direct, post_formula, places=12)
        self.assertGreater(abs(pre_formula - post_formula), 0.05)


if __name__ == "__main__":
    unittest.main()
