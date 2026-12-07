"""Finite analog of the stationary selected YM/metric-register result."""

import unittest

import numpy as np


def ground_entropy(matter, coupling, omega, epsilon):
    dimension = matter.shape[0]
    sx = np.array([[0., 1.], [1., 0.]])
    sz = np.diag([1., -1.])
    total = (np.kron(matter, np.eye(2))
             + omega*np.kron(np.eye(dimension), np.eye(2)-sx)
             + epsilon*np.kron(coupling, sz))
    values, vectors = np.linalg.eigh(total)
    amplitudes = vectors[:, 0].reshape(dimension, 2)
    reduced = amplitudes.conj().T @ amplitudes
    return 1-np.trace(reduced@reduced).real, values[1]-values[0]


class GroundEntanglementTest(unittest.TestCase):
    def test_resolvent_coefficient_with_positive_gap(self):
        matter = np.diag([0., 1., 2.])
        coupling = np.array([[0.2, 0.3, 0.],
                             [0.3, -0.1, 0.2],
                             [0., 0.2, 0.1]])
        omega = 0.5
        self.assertLess(np.linalg.norm(coupling, ord=2), 1)
        vacuum = np.array([1., 0., 0.])
        mean = vacuum @ coupling @ vacuum
        eta = coupling @ vacuum-mean*vacuum
        resolvent_eta = np.linalg.solve(matter+2*omega*np.eye(3), eta)
        coefficient = 2*np.vdot(resolvent_eta, resolvent_eta).real
        self.assertAlmostEqual(coefficient, 0.045, places=12)
        for epsilon in [0.02, 0.01]:
            entropy, gap = ground_entropy(matter, coupling, omega, epsilon)
            self.assertGreater(entropy, 0)
            self.assertGreater(gap, 1-2*epsilon)
            self.assertAlmostEqual(entropy/(epsilon**2), coefficient,
                                   delta=0.001)

    def test_constant_coupling_is_product_control(self):
        matter = np.diag([0., 1., 2.])
        coupling = 0.3*np.eye(3)
        for epsilon in [0.01, 0.1]:
            entropy, gap = ground_entropy(matter, coupling, 0.5, epsilon)
            self.assertAlmostEqual(entropy, 0, places=12)
            self.assertGreater(gap, 0)


if __name__ == "__main__":
    unittest.main()
