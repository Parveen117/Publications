"""Finite critical conformal symbol and anisotropic negative controls."""

import math
import unittest

import numpy as np


def symbol(metric, xi, alpha):
    return np.linalg.det(metric)**-0.5 * (xi @ np.linalg.solve(metric, xi))**-alpha


class PrincipalSymbolBoundaryTest(unittest.TestCase):
    def test_first_order_conformal_fourier_cancellation(self):
        # Linearize u at one Fourier mode, with 2pi absorbed into frequencies.
        # Half-density Laplacian perturbation between n and n+1 is
        # -(n^2+(n+1)^2+1/2); two density factors contribute -3/2(f(a)+f(b)).
        def variation(n):
            a, b = 1+n*n, 1+(n+1)**2
            f = lambda x: x**-1.5
            delta_a = -(n*n+(n+1)**2+0.5)
            return -1.5*(f(a)+f(b))+(f(b)-f(a))/(b-a)*delta_a

        ratio = abs(variation(40)/variation(80))
        self.assertGreater(ratio, 28)
        self.assertLess(ratio, 34)  # fifth-order, rather than fourth-order decay
        self.assertLess(abs(variation(80))*80**4, 0.05)

    def test_critical_conformal_factor_cancels_only_at_alpha_three_halves(self):
        base = np.array([[1.5, 0.1, 0], [0.1, 0.9, 0], [0, 0, 1.1]])
        xi = np.array([1.0, 2.0, -1.0])
        u = 0.23
        conformal = math.exp(2*u)*base
        self.assertAlmostEqual(symbol(base, xi, 1.5), symbol(conformal, xi, 1.5), places=13)
        self.assertAlmostEqual(symbol(conformal, xi, 1.1)/symbol(base, xi, 1.1),
                               math.exp((2*1.1-3)*u), places=13)
        self.assertGreater(abs(symbol(conformal, xi, 1.1)/symbol(base, xi, 1.1)-1), 0.1)

    def test_nonlinear_shear_changes_directional_symbol(self):
        a = 0.41
        q = np.array([[1, a, 0], [a, 1+a*a, 0], [0, 0, 1]])
        self.assertAlmostEqual(np.linalg.det(q), 1, places=13)
        ratios = [symbol(q, np.eye(3)[j], 1.5)/symbol(np.eye(3), np.eye(3)[j], 1.5)
                  for j in range(3)]
        self.assertGreater(abs(ratios[0]-1), 0.1)
        self.assertNotAlmostEqual(ratios[0], ratios[1])
        self.assertAlmostEqual(ratios[2], 1, places=13)


if __name__ == "__main__":
    unittest.main()
