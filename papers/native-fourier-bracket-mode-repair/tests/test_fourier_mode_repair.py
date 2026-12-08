"""Complex-step brackets of exact ADM functionals on nested Fourier charts."""

import unittest

import numpy as np


def exact_adm(epsilon, variables, k, coupling, x):
    c, c2 = np.cos(k*x), np.cos(2*k*x)
    modes = np.array([np.ones_like(x), c, c2])
    first = np.array([np.zeros_like(x), -k*np.sin(k*x), -2*k*np.sin(2*k*x)])
    second = np.array([np.zeros_like(x), -k*k*c, -4*k*k*c2])
    u, t, p, r = np.asarray(variables).reshape(4, 3)
    a, b = 1+epsilon*(u@modes), 1+epsilon*(t@modes)
    a1, b1, b2 = epsilon*(u@first), epsilon*(t@first), epsilon*(t@second)
    px, pr = epsilon*(p@modes), epsilon*(r@modes)
    root = np.sqrt(a)*b
    kinetic = 2*coupling/root*((a*px)**2+2*(b*pr)**2-(a*px+2*b*pr)**2/2)
    scalar_density = -2*b2/np.sqrt(a)+b1**2/(2*np.sqrt(a)*b)+a1*b1/a**1.5
    h = kinetic-scalar_density/(2*coupling)
    return np.mean(h), np.mean(c*h)


def gradient(function, variables, step=1e-22):
    derivatives = []
    for j in range(len(variables)):
        v = np.asarray(variables, dtype=complex).copy()
        v[j] += 1j*step
        derivatives.append(np.imag(function(v))/step)
    return np.asarray(derivatives).reshape(4, 3)


def projected_bracket(gf, gg, epsilon, modes):
    weights = np.array([1, 0.5, 0.5])
    result = 0.0
    for m in modes:
        result += (gf[0,m]*gg[2,m]-gf[2,m]*gg[0,m])/(epsilon**2*weights[m])
        result += (gf[1,m]*gg[3,m]-gf[3,m]*gg[1,m])/(2*epsilon**2*weights[m])
    return result


class FourierModeRepairControls(unittest.TestCase):
    def test_zero_and_double_modes_cancel_exact_cubic_projection_error(self):
        coupling, k, p = 1.2, 4*np.pi, 0.4
        x = np.arange(8192)/8192
        for epsilon in (0.07, 0.03):
            variables = np.zeros(12)
            variables[6+1] = p  # p_1, with u/t/r modes all zero.
            gf = gradient(lambda v: exact_adm(epsilon, v, k, coupling, x)[0], variables)
            gg = gradient(lambda v: exact_adm(epsilon, v, k, coupling, x)[1], variables)
            full = -epsilon*k*k*p
            cubic = coupling**2*epsilon**3*p**3
            one = projected_bracket(gf, gg, epsilon, (1,))
            with_zero = projected_bracket(gf, gg, epsilon, (0,1))
            with_double = projected_bracket(gf, gg, epsilon, (1,2))
            augmented = projected_bracket(gf, gg, epsilon, (0,1,2))
            for actual, expected in (
                (one, full-15*cubic/8),
                (with_zero, full-5*cubic/8),
                (with_double, full-10*cubic/8),
                (augmented, full),
            ):
                self.assertAlmostEqual(actual, expected, delta=abs(cubic)*1e-6)
            self.assertGreater(abs(one-full), 1e-7)

    def test_mode_product_has_two_independent_fourier_components(self):
        k = 4*np.pi
        x = np.arange(8192)/8192
        c = np.cos(k*x)
        basis = (np.ones_like(x), c, np.cos(2*k*x))
        weights = (1, 0.5, 0.5)
        coefficients = [np.mean(c*c*e)/w for e,w in zip(basis, weights)]
        reconstructed = sum(coefficient*e for coefficient,e in zip(coefficients,basis))
        self.assertLess(np.max(abs(reconstructed-c*c)), 1e-14)
        self.assertAlmostEqual(np.mean(reconstructed**2), 3/8, places=14)


if __name__ == "__main__":
    unittest.main()
