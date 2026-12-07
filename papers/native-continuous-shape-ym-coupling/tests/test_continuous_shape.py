"""Finite shape-grid witness for positive joint energy and nonproduct ground."""

import unittest

import numpy as np


def matter(theta, t):
    l1 = np.diag([0., 4., 0.])
    l2 = np.diag([0., 0., 4.])
    l3 = np.diag([0., 4., 4.])
    y13 = np.array([[0., 0.25, 0.],
                    [0.25, 0., 0.],
                    [0., 0., 0.]])
    y23 = np.array([[0., 0., 0.25],
                    [0., 0., 0.],
                    [0.25, 0., 0.]])
    a = (np.exp(2*t)*l1+np.exp(-2*t)*l2+l3
         -theta*(np.exp(-2*t)*y13+np.exp(2*t)*y23))
    return a-np.linalg.eigvalsh(a)[0]*np.eye(3)


def joint(theta):
    grid = np.linspace(0., 0.8, 9)
    step = grid[1]-grid[0]
    lap = np.diag([1.]+[2.]*(len(grid)-2)+[1.])
    lap += np.diag([-1.]*(len(grid)-1), 1)
    lap += np.diag([-1.]*(len(grid)-1), -1)
    geometry_mass = 10.
    information_metric = 8*np.pi/5
    alpha = 1/(2*geometry_mass*information_metric)
    kinetic = alpha*np.kron(lap/step**2, np.eye(3))
    blocks = np.zeros_like(kinetic)
    for i, t in enumerate(grid):
        blocks[3*i:3*i+3, 3*i:3*i+3] = matter(theta, t)
    values, vectors = np.linalg.eigh(kinetic+blocks)
    amplitudes = vectors[:, 0].reshape(len(grid), 3)
    rho_shape = amplitudes@amplitudes.conj().T
    entropy = 1-np.trace(rho_shape@rho_shape).real
    return values, entropy, np.linalg.norm(amplitudes, axis=1)


class ContinuousShapeTest(unittest.TestCase):
    def test_positive_frustration_and_entangled_ground(self):
        values, entropy, weights = joint(0.2)  # enlarged finite witness
        self.assertGreater(values[0], 1e-8)
        self.assertGreater(values[1]-values[0], 0)
        self.assertGreater(entropy, 1e-9)
        self.assertTrue(np.all(weights > 0))

    def test_free_common_vacuum_control(self):
        values, entropy, weights = joint(0.)
        self.assertAlmostEqual(values[0], 0, places=12)
        self.assertAlmostEqual(entropy, 0, places=12)
        self.assertTrue(np.allclose(weights, weights[0], atol=1e-12))

    def test_vacuum_bundle_metric_coefficient(self):
        theta = 0.01
        base = matter(theta, 0.)
        _, vectors = np.linalg.eigh(base)
        h = vectors[:, 0]
        l1 = np.diag([0., 4., 0.])
        l2 = np.diag([0., 0., 4.])
        y13 = np.array([[0., 0.25, 0.],
                        [0.25, 0., 0.], [0., 0., 0.]])
        y23 = np.array([[0., 0., 0.25],
                        [0., 0., 0.], [0.25, 0., 0.]])
        tangent = (2*(l1-l2)+2*theta*(y13-y23))@h
        derivative = -np.linalg.pinv(base)@tangent
        observed = np.vdot(derivative, derivative).real/theta**2
        self.assertAlmostEqual(observed, 9/512, delta=0.001)


if __name__ == "__main__":
    unittest.main()
