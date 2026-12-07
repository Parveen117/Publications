"""Finite spectral fixtures for the geometry-qubit entropy transform."""

import unittest

import numpy as np


ENERGIES = np.array([3., 8., 13.])
WEIGHTS = np.array([.2, .7, .1])


def response(rate, energies=ENERGIES, weights=WEIGHTS):
    return np.sum(weights/(energies+2*rate)**2)


def integrate_half_line(function, start=0., nodes=120):
    abscissas, weights = np.polynomial.legendre.leggauss(nodes)
    x = (abscissas+1)/2
    mapped = start+x/(1-x)
    return np.sum(weights*function(mapped)/(1-x)**2)/2


class EntanglementResolventTest(unittest.TestCase):
    def test_three_moment_recovery(self):
        metric = np.sum(WEIGHTS/ENERGIES**2)
        relaxation = 2*np.sum(WEIGHTS/ENERGIES)
        variance = np.sum(WEIGHTS)
        self.assertAlmostEqual(response(0.), metric, places=12)
        integral = 4*integrate_half_line(
            lambda x: np.sum(WEIGHTS[None, :]/(ENERGIES[None, :]+2*x[:, None])**2,
                             axis=1))
        self.assertAlmostEqual(integral, relaxation, places=10)
        self.assertAlmostEqual((2*1e7)**2*response(1e7), variance, delta=2e-6)
        self.assertLessEqual(relaxation**2, 4*variance*metric+1e-12)

    def test_monotone_convex_and_stieltjes_integral(self):
        samples = [response(rate) for rate in [0., .5, 1., 2.]]
        self.assertTrue(all(a>b for a, b in zip(samples, samples[1:])))
        rate = .6
        transform = 2*integrate_half_line(
            lambda x: np.sum(WEIGHTS[None, :]/(ENERGIES[None, :]+2*x[:, None])**2,
                             axis=1), start=rate)
        self.assertAlmostEqual(transform, np.sum(WEIGHTS/(ENERGIES+2*rate)), places=10)
        h = 1e-3
        self.assertGreater(response(rate+h)-2*response(rate)+response(rate-h), 0.)

    def test_finite_rates_do_not_identify_spectrum(self):
        rates = np.array([.2, .7, 1.3])
        energies = np.array([2., 4., 7., 10., 15.])
        matrix = np.vstack([1/(energies+2*rate)**2 for rate in rates]+[
            np.ones_like(energies)
        ])
        _, _, vh = np.linalg.svd(matrix, full_matrices=True)
        direction = vh[-1]
        left = np.ones(5)+.2*direction
        right = np.ones(5)-.2*direction
        self.assertTrue(np.all(left > 0) and np.all(right > 0))
        self.assertGreater(np.linalg.norm(left-right), 0.)
        self.assertTrue(np.allclose(matrix@left, matrix@right, atol=1e-12))


if __name__ == "__main__":
    unittest.main()
