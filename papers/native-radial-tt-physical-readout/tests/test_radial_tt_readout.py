"""Radial physical measure, log dilation and invariant readout controls."""

import math
import unittest

import numpy as np


def coherent(y, u, v, beta):
    return (beta / np.pi)**0.25 * np.exp(-beta * (y-u)**2 / 2 + 1j * v * y)


class RadialTTReadoutControls(unittest.TestCase):
    def test_weighted_laguerre_physical_norm_and_log_unitarity(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        y = np.linspace(-12, 6, 30001)
        r_star = 1.7
        r = r_star * np.exp(y)
        z = omega * r**2
        basis = [
            np.sqrt(omega / np.pi) * np.exp(-z/2) * polynomial
            for polynomial in (np.ones_like(z), 1-z, 1-2*z+z*z/2)
        ]
        a = np.array([0.4+0.2j, -0.1+0.3j, 0.5])
        levels = 2 * omega * (2*np.arange(len(a))+1)
        weights = 1/(2*np.sqrt(levels))
        radial = sum(np.sqrt(weights[j])*a[j]*basis[j] for j in range(len(a)))
        logarithmic = np.sqrt(2*np.pi)*r*radial
        self.assertAlmostEqual(np.trapezoid(abs(logarithmic)**2, y), np.sum(weights*abs(a)**2), delta=2e-9)
        # The radial density 2 pi r dr equals |W psi(y)|² dy exactly.
        self.assertAlmostEqual(np.trapezoid(2*np.pi*r**2*abs(radial)**2, y), np.trapezoid(abs(logarithmic)**2, y), places=13)

    def test_dilation_becomes_full_line_momentum(self):
        beta, r_star = 1.3, 1.7
        errors = []
        for count in (2001, 4001):
            y = np.linspace(-5, 5, count)
            r = r_star * np.exp(y)
            chi = coherent(y, 0.2, 0.9, beta)
            radial = chi/(np.sqrt(2*np.pi)*r)
            radial_derivative = np.gradient(radial, r, edge_order=2)
            transported_dilation = np.sqrt(2*np.pi)*r*(-1j*(r*radial_derivative+radial))
            expected = -1j*np.gradient(chi, y, edge_order=2)
            center = abs(y) < 3
            errors.append(np.sqrt(np.mean(abs(transported_dilation[center]-expected[center])**2)))
        self.assertLess(errors[1], errors[0]/3.8)
        self.assertLess(errors[1], 1e-4)

    def test_same_radial_distribution_opposite_dilation_is_distinguished(self):
        beta, r_star, u0, v0 = 1.3, 1.7, 0.2, 1.5
        y = np.linspace(-8, 8, 32001)
        r = r_star*np.exp(y)
        radial_plus = coherent(y, u0, v0, beta)/(np.sqrt(2*np.pi)*r)
        radial_minus = coherent(y, u0, -v0, beta)/(np.sqrt(2*np.pi)*r)
        self.assertLess(np.max(abs(abs(radial_plus)**2-abs(radial_minus)**2)), 1e-12)
        self.assertAlmostEqual(np.trapezoid(2*np.pi*r**2*abs(radial_plus)**2, y), 1, places=12)

        v = np.linspace(0, 16*np.sqrt(beta), 30001)
        p_plus = np.trapezoid(np.exp(-(v-v0)**2/(2*beta)), v)/np.sqrt(2*np.pi*beta)
        p_minus = np.trapezoid(np.exp(-(v+v0)**2/(2*beta)), v)/np.sqrt(2*np.pi*beta)
        self.assertAlmostEqual(p_plus-p_minus, math.erf(v0/np.sqrt(2*beta)), delta=2e-8)

        a, b = np.array([0.7, -0.3]), np.array([0.25, 0.8])
        angle = 0.71
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        self.assertAlmostEqual(np.linalg.norm(rotation@a), np.linalg.norm(a), places=14)
        self.assertAlmostEqual((rotation@a)@(rotation@b), a@b, places=14)


if __name__ == "__main__":
    unittest.main()
