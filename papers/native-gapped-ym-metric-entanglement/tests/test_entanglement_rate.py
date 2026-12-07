"""Finite gapped tensor model and short-time purity witness for QG-H33."""

import unittest

import numpy as np


def linear_entropy(total, initial, time, matter_dimension):
    values, vectors = np.linalg.eigh(total)
    evolved = vectors @ (np.exp(-1j*time*values)*(vectors.conj().T@initial))
    amplitudes = evolved.reshape(matter_dimension, 2)
    reduced = amplitudes.conj().T @ amplitudes
    return float((1-np.trace(reduced@reduced)).real)


class EntanglementRateTest(unittest.TestCase):
    def test_gapped_interaction_entangles_product_vacuum(self):
        matter = np.diag([0., 1., 2.])
        f = np.array([[0.2, 0.3, 0.],
                      [0.3, -0.1, 0.2],
                      [0., 0.2, 0.1]])
        sx = np.array([[0., 1.], [1., 0.]])
        sz = np.diag([1., -1.])
        omega, eps = 0.5, 0.15
        self.assertLess(np.linalg.norm(f, ord=2), 1)
        total = (np.kron(matter, np.eye(2))
                 +omega*np.kron(np.eye(3), np.eye(2)-sx)
                 +eps*np.kron(f, sz))
        eigenvalues = np.linalg.eigvalsh(total)
        self.assertGreater(eigenvalues[1]-eigenvalues[0], 1-2*eps)
        vacuum = np.array([1., 0., 0.])
        plus = np.array([1., 1.])/np.sqrt(2)
        initial = np.kron(vacuum, plus)
        variance = float(np.vdot(vacuum, f@f@vacuum)
                         -np.vdot(vacuum, f@vacuum)**2)
        self.assertAlmostEqual(variance, 0.09, places=12)
        for time in [0.01, 0.02]:
            observed = linear_entropy(total, initial, time, 3)
            leading = 2*eps**2*variance*time**2
            self.assertGreater(observed, 0)
            self.assertAlmostEqual(observed/leading, 1, delta=0.02)
        sy = np.array([[0., -1j], [1j, 0.]])
        values, vectors = np.linalg.eigh(total)
        def y_response(t):
            evolved = vectors @ (np.exp(-1j*t*values)*(vectors.conj().T@initial))
            return float(np.vdot(evolved, np.kron(np.eye(3), sy)@evolved).real)
        slope = (y_response(1e-4)-y_response(-1e-4))/(2e-4)
        self.assertAlmostEqual(slope, 2*eps*0.2, places=8)

    def test_vacuum_eigenvector_coupling_has_no_entanglement(self):
        matter = np.diag([0., 1.])
        f = np.diag([0.2, -0.1])
        sx = np.array([[0., 1.], [1., 0.]])
        sz = np.diag([1., -1.])
        total = (np.kron(matter, np.eye(2))
                 +0.5*np.kron(np.eye(2), np.eye(2)-sx)
                 +0.1*np.kron(f, sz))
        initial = np.kron([1., 0.], [1/np.sqrt(2), 1/np.sqrt(2)])
        self.assertAlmostEqual(linear_entropy(total, initial, 0.3, 2),
                               0, places=12)


if __name__ == "__main__":
    unittest.main()
