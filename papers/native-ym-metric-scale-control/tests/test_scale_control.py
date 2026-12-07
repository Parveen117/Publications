"""Finite spectral regression for the selected energy-scale control."""

import unittest

import numpy as np


def linear_entropy(state, matter_dimension):
    amplitudes = state.reshape(matter_dimension, 2)
    reduced = amplitudes.conj().T @ amplitudes
    return float(1-np.trace(reduced@reduced).real)


class MetricScaleTest(unittest.TestCase):
    def test_exact_gap_and_product_vacuum(self):
        matter = np.diag([0., 1., 2.])
        sx = np.array([[0., 1.], [1., 0.]])
        sz = np.diag([1., -1.])
        omega, kappa0, kappa1 = 0.5, 0.8, 1.2
        mean, contrast = (kappa0+kappa1)/2, (kappa0-kappa1)/2
        total = (np.kron(matter, mean*np.eye(2)+contrast*sz)
                 +omega*np.kron(np.eye(3), np.eye(2)-sx))
        values, vectors = np.linalg.eigh(total)
        predicted = min(2*omega, omega+mean-np.sqrt(omega**2+contrast**2))
        self.assertAlmostEqual(values[1]-values[0], predicted, places=12)
        self.assertGreater(predicted, 0)
        self.assertAlmostEqual(linear_entropy(vectors[:, 0], 3), 0, places=12)
        expected = np.kron([1., 0., 0.], [1/np.sqrt(2), 1/np.sqrt(2)])
        self.assertAlmostEqual(abs(np.vdot(expected, vectors[:, 0])), 1,
                               places=12)

    def test_nonconstant_matter_coupling_changes_ground(self):
        matter = np.diag([0., 1.])
        f = np.array([[0.2, 0.3], [0.3, -0.1]])
        sx = np.array([[0., 1.], [1., 0.]])
        sz = np.diag([1., -1.])
        total = (np.kron(matter, np.eye(2))
                 +0.5*np.kron(np.eye(2), np.eye(2)-sx)
                 +0.1*np.kron(f, sz))
        _, vectors = np.linalg.eigh(total)
        self.assertGreater(linear_entropy(vectors[:, 0], 2), 1e-5)


if __name__ == "__main__":
    unittest.main()
