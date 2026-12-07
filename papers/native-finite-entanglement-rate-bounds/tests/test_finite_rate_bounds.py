"""Finite spectral fixtures for one-rate and window certificates."""

import unittest

import numpy as np


def response(rate, energies, weights):
    return np.sum(weights/(energies+2*rate)**2)


def relaxation_interval(energies, weights, gap, rates, variance_bound):
    rates = np.asarray(rates)
    readings = np.array([response(x, energies, weights) for x in rates])
    widths = np.diff(rates)
    factor = (1+2*rates[0]/gap)**2
    lower = 4*(rates[0]*readings[0]+np.dot(widths, readings[1:]))
    lower += 2*(gap+2*rates[-1])*readings[-1]
    upper = 4*(rates[0]*factor*readings[0]+np.dot(widths, readings[:-1]))
    upper += 2*variance_bound/(gap+2*rates[-1])
    return lower, upper


class FiniteRateBoundsTest(unittest.TestCase):
    def test_one_rate_metric_interval_and_sharpness(self):
        energies = np.array([3., 8., 13.])
        weights = np.array([.2, .7, .1])
        gap, rate = 3., .25
        reading = response(rate, energies, weights)
        metric = np.sum(weights/energies**2)
        self.assertLessEqual(reading, metric)
        self.assertLessEqual(metric, (1+2*rate/gap)**2*reading+1e-14)
        single = response(rate, np.array([gap]), np.array([1.]))
        self.assertAlmostEqual(1/gap**2, (1+2*rate/gap)**2*single)
        high = 1e6
        ratio = (1/high**2)/response(rate, np.array([high]), np.array([1.]))
        self.assertAlmostEqual(ratio, 1., delta=1e-5)

    def test_finite_window_relaxation_interval(self):
        energies = np.array([3., 8., 13.])
        weights = np.array([.2, .7, .1])
        lower, upper = relaxation_interval(
            energies, weights, 3., [.1, .5, 2., 8.], np.sum(weights)
        )
        actual = 2*np.sum(weights/energies)
        self.assertLessEqual(lower, actual)
        self.assertLessEqual(actual, upper)
        self.assertLess(upper-lower, actual)

    def test_one_rate_does_not_bound_variance(self):
        rate, reading = .4, .03
        variances = [reading*(energy+2*rate)**2 for energy in [3., 30., 300.]]
        self.assertTrue(variances[0] < variances[1] < variances[2])
        self.assertTrue(all(abs(response(rate, np.array([energy]),
                                         np.array([variance]))-reading) < 1e-12
                            for energy, variance in zip([3., 30., 300.], variances)))


if __name__ == "__main__":
    unittest.main()
