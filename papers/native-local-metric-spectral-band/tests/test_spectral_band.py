"""Finite three-level spectral witness with weight above and below the band."""

import math
import unittest

import numpy as np


class SpectralBandTest(unittest.TestCase):
    def test_weight_moments_band_and_time_bounds(self):
        alpha = .7
        laplace = alpha*np.array([[1., -1., 0.],
                                  [-1., 2., -1.],
                                  [0., -1., 1.]])
        energy, basis = np.linalg.eigh(laplace)
        ground = np.ones(3)/math.sqrt(3)
        observable = np.array([-1., .3, 1.])
        centered = (observable-np.dot(ground, observable*ground))*ground
        weight = (basis.T@centered)**2
        variance = weight[1:].sum()
        first = np.dot(energy[1:], weight[1:])
        inverse = np.dot(1/energy[1:], weight[1:])
        floor = .5
        self.assertGreater(variance, floor)
        self.assertAlmostEqual(first, centered@(laplace@centered))
        self.assertGreaterEqual(inverse+1e-12, variance**2/first)
        self.assertLessEqual(inverse, variance/energy[1]+1e-12)
        band = 2*first/floor
        self.assertLess(band, energy[2])  # A nonempty high-frequency tail.
        in_band = weight[(energy>=energy[1]-1e-12)&(energy<=band)].sum()
        self.assertGreaterEqual(in_band+1e-12, floor/2)
        for t in (0., .5, 2.):
            euclidean = np.dot(weight[1:], np.exp(-t*energy[1:]))
            self.assertGreaterEqual(euclidean+1e-12, floor/2*math.exp(-band*t))
            self.assertLessEqual(euclidean, math.exp(-energy[1]*t)+1e-12)


if __name__ == "__main__":
    unittest.main()
