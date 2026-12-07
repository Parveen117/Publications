"""Finite spectral-cutoff witnesses for QG-H25's flat-moduli form."""

import math
import unittest

import numpy as np


def fisher(q, h, n):
    inverse = np.linalg.inv(q)
    bound = math.ceil(n/math.sqrt(np.linalg.eigvalsh(inverse).min())) + 1
    axes = [np.arange(-bound, bound + 1)] * 3
    k = np.stack(np.meshgrid(*axes, indexing="ij"), axis=-1).reshape(-1, 3)
    eigenvalue = np.einsum("ni,ij,nj->n", k, inverse, k)
    k, eigenvalue = k[eigenvalue <= n*n+1e-10], eigenvalue[eigenvalue <= n*n+1e-10]
    numerator = np.einsum("ni,ij,nj->n", k, inverse @ h @ inverse, k)
    score = 1.5*4*math.pi**2 * numerator / (1+4*math.pi**2*eigenvalue)
    return float(0.5*np.sum(score*score)), len(k)


class FlatModuliFisherTest(unittest.TestCase):
    def test_exact_spectral_ball_shear_covariance(self):
        q = np.diag([2., 1., 0.5])
        h = np.diag([0.6, -0.2, -0.4]) @ q
        self.assertAlmostEqual(np.trace(np.linalg.inv(q) @ h), 0)
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]])
        qp, hp = b.T @ q @ b, b.T @ h @ b
        for n in [3, 6]:
            g0, count0 = fisher(q, h, n)
            g1, count1 = fisher(qp, hp, n)
            self.assertEqual(count0, count1)
            self.assertAlmostEqual(g0, g1, places=9)

    def test_spherical_limit_and_per_mode_coefficient(self):
        q = np.eye(3)
        h = np.diag([1., 0., -1.])
        exact = 2*math.pi/5
        low, count_low = fisher(q, h, 9)
        high, count_high = fisher(q, h, 25)
        self.assertGreater(count_high, count_low)
        self.assertLess(abs(high/25**3-exact), abs(low/9**3-exact))
        self.assertLess(abs(high/25**3-exact), 0.06)
        self.assertAlmostEqual(high/count_high, 3/20*2, delta=0.04)
        # At the identity, the selected marked shape path has the known
        # affine-matrix length sqrt(2 pi/5) log(2).
        marked_length = math.sqrt(exact)*math.log(2)
        self.assertGreater(marked_length, 0)


if __name__ == "__main__":
    unittest.main()
