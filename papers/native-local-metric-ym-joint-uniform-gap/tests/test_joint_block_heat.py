"""Finite variable-coefficient block control and explicit gate arithmetic."""

import math
import unittest

import numpy as np


def certified_constants(radius, inertia):
    m, maximum = math.exp(-3*radius), math.exp(3*radius)
    geometry_gap = inertia*math.pi**2/(4*radius**2)
    kappa = min(geometry_gap, 3*m/4)
    z, q = math.exp(-geometry_gap), math.exp(-m/2)
    heat_diagonal = ((1+z)/(1-z))**6*((1+q)/(1-q)**3)**3
    coarse_time = 1+math.log(20*heat_diagonal)/kappa
    return maximum, kappa, heat_diagonal, coarse_time


class JointBlockHeatTest(unittest.TestCase):
    def test_explicit_gate_is_positive(self):
        maximum, kappa, heat, coarse_time = certified_constants(.05, .1)
        self.assertGreater(kappa, 0)
        self.assertGreater(heat, 1)
        self.assertLess((heat-1)*math.exp(-kappa*(coarse_time-1)), 1/20)
        theta = 1/(2400*(coarse_time+1)*maximum)
        alpha = .5+600*(coarse_time+1)*theta*maximum
        rate = math.log((1+1/alpha)/2)/(5*(coarse_time+1))
        self.assertTrue(.5 < alpha < 1)
        self.assertGreater(rate, 0)

    def test_variable_coefficient_block_spectral_to_heat_floor(self):
        shape_laplace = np.array([[1., -1., 0.],
                                  [-1., 2., -1.],
                                  [0., -1., 1.]])
        link_laplace = np.array([[1., -1.], [-1., 1.]])
        inertia, rates = .7, (.8, 1., 1.2)
        block = inertia*np.kron(shape_laplace, np.eye(2))
        for i, rate in enumerate(rates):
            sl = slice(2*i, 2*i+2)
            block[sl, sl] += rate*link_laplace
        eigen, basis = np.linalg.eigh(block)
        self.assertAlmostEqual(eigen[0], 0.)
        self.assertGreaterEqual(eigen[1]+1e-12,
                                min(inertia, 2*min(rates)))
        heat_one = (basis*np.exp(-eigen))@basis.T
        # Counting measure basis has six atoms; normalized measure kernel is 6P.
        diagonal = 6*np.diag(heat_one).max()
        tau = 1+math.log(20*diagonal)/eigen[1]
        heat_tau = 6*(basis*np.exp(-tau*eigen))@basis.T
        self.assertGreaterEqual(heat_tau.min(), 19/20-1e-12)
        self.assertLessEqual(heat_tau.max(), 21/20+1e-12)


if __name__ == "__main__":
    unittest.main()
