"""Exact four-dimensional regression for the two-label overlap control."""

import math
import unittest

import numpy as np


class OverlapGapTest(unittest.TestCase):
    def test_exact_split_and_both_bounds(self):
        eta, delta = .8, 1.3
        q = (1+eta**2/4)**(-.5)
        self.assertTrue(0 < q < 1)
        for n in (1, 5, 50):
            overlap = q**n
            h0 = np.array([1., 0.])
            h1 = np.array([overlap, math.sqrt(1-overlap**2)])
            p0, p1 = np.outer(h0, h0), np.outer(h1, h1)
            defect = 1-np.linalg.eigvalsh((p0+p1)/2)[-1]
            self.assertAlmostEqual(defect, (1-overlap)/2)
            for omega in (.1, 1., 10.):
                eye = np.eye(2)
                matrix = np.block([
                    [delta*(eye-p0)+omega*eye, -omega*eye],
                    [-omega*eye, delta*(eye-p1)+omega*eye],
                ])
                levels = np.linalg.eigvalsh(matrix)
                discriminant = delta**2+4*omega**2
                energy = (delta+2*omega
                          -math.sqrt(discriminant+4*delta*omega*overlap))/2
                gap = (math.sqrt(discriminant+4*delta*omega*overlap)
                       -math.sqrt(discriminant-4*delta*omega*overlap))/2
                self.assertAlmostEqual(levels[0], energy, places=11)
                self.assertAlmostEqual(levels[1]-levels[0], gap, places=11)
                self.assertGreaterEqual(gap+1e-12,
                                        2*delta*omega*overlap/(delta+2*omega))
                self.assertLessEqual(gap, delta*overlap+1e-12)


if __name__ == "__main__":
    unittest.main()
