"""Finite independent witnesses for QG-H23's Fourier rate and transport."""

import math
import unittest

import numpy as np


def modes(n):
    axes = [np.arange(-n, n + 1)] * 3
    return np.stack(np.meshgrid(*axes, indexing="ij"), axis=-1).reshape(-1, 3)


def cost(q, n):
    k = modes(n)
    baseline = 1 + 4 * math.pi**2 * np.sum(k * k, axis=1)
    shifted = 1 + 4 * math.pi**2 * np.einsum("ni,ij,nj->n", k, np.linalg.inv(q), k)
    log_ratio = -1.5 * np.log(shifted / baseline)
    z = log_ratio / 2
    return float(np.sum(0.5 * (np.logaddexp(z, -z) - math.log(2))))


class ResolutionRateTest(unittest.TestCase):
    def test_shear_fixed_cube_and_transported_cube(self):
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]])
        q = b.T @ b
        self.assertEqual(round(np.linalg.det(q)), 1)
        ray_ratio = ((1 + 4*math.pi**2*300**2) /
                     (1 + 36*math.pi**2*300**2))**1.5
        self.assertAlmostEqual(ray_ratio, 1/27, places=6)
        self.assertGreater(cost(q, 9), cost(q, 4))
        self.assertGreater(cost(q, 9), 0)
        for ell in modes(3):
            k = b.T @ ell
            self.assertAlmostEqual(k @ np.linalg.inv(q) @ k,
                                   ell @ ell, places=12)
        k = modes(4)
        ratio = ((1 + 4*math.pi**2*np.einsum("ni,ij,nj->n", k, np.linalg.inv(q), k)) /
                 (1 + 4*math.pi**2*np.sum(k*k, axis=1)))**(-1.5)
        # The selected v variance has the inverse ratio.
        def affinity(r):
            return np.sqrt(2*np.sqrt(r)/(1+r))
        self.assertTrue(np.allclose(affinity(ratio), affinity(1/ratio),
                                    atol=1e-14, rtol=1e-14))

    def test_angular_rate_against_independent_midpoint_cubature(self):
        q = np.diag([2., 1., 0.5])
        x = (np.arange(80)+0.5)/40-1
        points = np.stack(np.meshgrid(x, x, x, indexing="ij"), axis=-1).reshape(-1, 3)
        omega = points / np.linalg.norm(points, axis=1)[:, None]
        principal = np.einsum("ni,ij,nj->n", omega, np.linalg.inv(q), omega)
        log_ratio = -1.5*np.log(principal)
        z = log_ratio/2
        cubature = 8 * float(np.mean(0.5*(np.logaddexp(z, -z) - math.log(2))))
        low, high = cost(q, 16)/16**3, cost(q, 32)/32**3
        self.assertGreater(cubature, 0)
        self.assertLess(abs(high-cubature), abs(low-cubature))
        self.assertLess(abs(high-cubature), 0.01)

    def test_fisher_coefficient_and_cubic_growth(self):
        h = np.diag([1., -1., 0.])
        n = 9
        k = modes(n)
        kk = np.sum(k*k, axis=1)
        d = 1.5 * 4*math.pi**2 * np.einsum("ni,ij,nj->n", k, h, k) / (1 + 4*math.pi**2*kk)
        fisher = float(0.5 * np.sum(d*d))
        t = 0.0003
        qt = np.diag(np.exp(t*np.diag(h)))
        self.assertAlmostEqual(np.linalg.det(qt), 1, places=12)
        self.assertAlmostEqual(cost(qt, n) / t**2, fisher / 8,
                               delta=0.005*fisher/8)
        n2 = 18
        k2 = modes(n2)
        kk2 = np.sum(k2*k2, axis=1)
        d2 = 1.5*4*math.pi**2*np.einsum("ni,ij,nj->n", k2, h, k2) / (1+4*math.pi**2*kk2)
        fisher2 = float(0.5*np.sum(d2*d2))
        self.assertGreater(fisher2/fisher, 6)
        self.assertLess(fisher2/fisher, 10)


if __name__ == "__main__":
    unittest.main()
