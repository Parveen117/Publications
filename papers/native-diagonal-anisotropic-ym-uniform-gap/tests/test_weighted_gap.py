"""Finite arithmetic gates for weighted SU(2) plaquette transfer."""

import math
import unittest


def half_oscillation_budget(theta, coefficients):
    minimum = min(coefficients)
    # A link in direction i sees two plaquettes of each complementary plane.
    by_direction = [theta*(sum(coefficients)-coefficients[i])/minimum
                    for i in range(3)]
    return max(by_direction)


def certified_gap(theta, coefficients):
    budget = half_oscillation_budget(theta, coefficients)
    if budget >= 1/2000:
        return None
    alpha = .5+1000*budget
    rate = (1+1/alpha)/2
    return min(coefficients)*math.log(rate)/50


class WeightedGapTest(unittest.TestCase):
    def test_exact_four_plaquette_budget(self):
        coefficients = [2., .5, 1.]
        theta = 1e-5
        # For direction 2, two each of weights 2 and 1:
        # four half-oscillations total theta*(2+1)/.5.
        self.assertAlmostEqual(half_oscillation_budget(theta, coefficients), 6e-5)
        self.assertAlmostEqual(half_oscillation_budget(theta, [1.]*3), 2*theta)

    def test_slowest_link_heat_minorization(self):
        q = math.exp(-9/2)
        character_remainder = (1+q)/(1-q)**3-1
        self.assertLess(character_remainder, 1/20)
        for rate in [1., 2., 10.]:
            q_rate = math.exp(-9*rate/2)
            self.assertLessEqual((1+q_rate)/(1-q_rate)**3-1,
                                 character_remainder+1e-15)

    def test_flat_shape_window_and_isotropic_limit(self):
        theta, extent = 1e-5, .5
        coefficients = [math.exp(2*extent), math.exp(-2*extent), 1.]
        expected = theta*(math.exp(4*extent)+math.exp(2*extent))
        self.assertAlmostEqual(half_oscillation_budget(theta, coefficients), expected)
        self.assertLess(expected, 1/2000)
        self.assertGreater(certified_gap(theta, coefficients), 0.)
        self.assertIsNone(certified_gap(1/4000, [1.]*3))
        alpha = .5+2000*theta
        isotropic = math.log((1+1/alpha)/2)/50
        self.assertAlmostEqual(certified_gap(theta, [1.]*3), isotropic)


if __name__ == "__main__":
    unittest.main()
