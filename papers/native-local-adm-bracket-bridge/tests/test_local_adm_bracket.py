"""Nonzero off-shell 3+1 local ADM bracket control at a flat metric point."""

import unittest

import numpy as np


class LocalADMBracketControls(unittest.TestCase):
    def test_curvature_variation_generates_nontrivial_diffeomorphism(self):
        # All arrays are periodic data on T^3, constant in x2 and x3.
        x = np.arange(8192) / 8192
        p11 = np.cos(2 * np.pi * x)
        second_m = -(2 * np.pi) ** 2 * p11
        derivative_v = second_m  # N=1, M=cos(2*pi*x), v=dM/dx.
        diffeomorphism = 2 * np.mean(p11 * derivative_v)
        direct_hessian_bracket = 2 * np.mean(p11 * second_m)
        self.assertAlmostEqual(diffeomorphism, -4 * np.pi**2, places=11)
        self.assertAlmostEqual(direct_hessian_bracket, diffeomorphism, places=12)

        # Compute the Poisson contraction from *separate* metric and momentum
        # derivatives. R(q)=0 at q=I, but d(int M sqrt(q) R)/dq is nonzero.
        momentum = np.zeros((len(x), 3, 3))
        momentum[:, 0, 0] = p11
        trace = p11
        a_tensor = momentum - trace[:, None, None] * np.eye(3) / 2
        hessian = np.zeros_like(momentum)
        hessian[:, 0, 0] = second_m
        curvature_variation = hessian - second_m[:, None, None] * np.eye(3)
        for coupling in (0.7, 2.1):
            d_hn_dmomentum = 4 * coupling * a_tensor
            d_hm_dmetric = -curvature_variation / (2 * coupling)
            poisson_bracket = -np.mean(np.sum(d_hn_dmomentum * d_hm_dmetric, axis=(1, 2)))
            self.assertAlmostEqual(poisson_bracket, -4 * np.pi**2, places=11)
            self.assertNotAlmostEqual(poisson_bracket, 0)


if __name__ == '__main__':
    unittest.main()
