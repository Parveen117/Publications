"""Finite two-block witness for variance and spectral susceptibility bounds."""

import math
import unittest

import numpy as np


class MetricResponseTest(unittest.TestCase):
    def test_stated_variance_margin(self):
        epsilon = 1/576
        self.assertAlmostEqual(1/3-2*math.sqrt(epsilon)-4*epsilon,
                               35/144)
        self.assertGreater(35/144, 1/5)

    def test_two_block_positive_ground_response(self):
        geometry = np.array([[1., -1., 0.],
                             [-1., 2., -1.],
                             [0., -1., 1.]])
        link = np.array([[1., -1.], [-1., 1.]])
        inertia, theta = .7, .001
        block = inertia*np.kron(geometry, np.eye(2))
        for i, rate in enumerate((.8, 1., 1.2)):
            sl = slice(2*i, 2*i+2)
            block[sl, sl] += rate*link
        kappa = np.linalg.eigvalsh(block)[1]
        identity = np.eye(6)
        coordinate = np.repeat(np.array([-1., 0., 1.]), 2)
        f = np.kron(np.diag(coordinate), identity)
        f2 = np.kron(identity, np.diag(coordinate))
        potential = theta*(np.eye(36)+f@f2)/2
        hamiltonian = np.kron(block, identity)+np.kron(identity, block)+potential
        levels, basis = np.linalg.eigh(hamiltonian)
        ground = basis[:, 0]
        if ground.sum() < 0:
            ground *= -1
        self.assertGreater(ground.min(), 0.)
        block_energy = ground@(np.kron(block, identity)@ground)
        free = np.ones(6)/math.sqrt(6)
        projection = np.kron(np.outer(free, free), identity)
        epsilon = 1-ground@(projection@ground)
        self.assertLessEqual(epsilon, block_energy/kappa+1e-12)
        mean = ground@(f@ground)
        variance = ground@(f@f@ground)-mean**2
        self.assertGreaterEqual(variance+1e-12,
                                2/3-2*math.sqrt(max(0., epsilon))-4*epsilon)
        reduced = basis[:, 1:].T@(f@ground)
        susceptibility = 2*np.sum(reduced**2/(levels[1:]-levels[0]))
        dirichlet = ground@(f@(hamiltonian-levels[0]*np.eye(36))@f@ground)
        self.assertGreaterEqual(susceptibility+1e-12,
                                2*variance**2/dirichlet)
        self.assertLessEqual(susceptibility,
                             2*variance/(levels[1]-levels[0])+1e-12)


if __name__ == "__main__":
    unittest.main()
