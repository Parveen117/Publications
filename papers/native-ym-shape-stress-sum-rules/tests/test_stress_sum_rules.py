"""Finite spectral-moment and scalar-counterterm regressions."""

import unittest

import numpy as np


def leading_surface(t):
    return .75*(np.exp(2*t)+np.exp(-2*t)+1)


def bare(theta, t, counterterm=0.):
    l1 = np.diag([0., 4., 0.])
    l2 = np.diag([0., 0., 4.])
    l3 = np.diag([0., 4., 4.])
    y13 = np.array([[0., .25, 0.], [.25, 0., 0.], [0., 0., 0.]])
    y23 = np.array([[0., 0., .25], [0., 0., 0.], [.25, 0., 0.]])
    scalar = leading_surface(t)-counterterm*(leading_surface(t)-leading_surface(0.))
    return (np.exp(2*t)*l1+np.exp(-2*t)*l2+l3
            -theta*(np.exp(-2*t)*y13+np.exp(2*t)*y23)
            +theta*scalar*np.eye(3))


def moments(theta, t, counterterm=0.):
    matrix = bare(theta, t, counterterm)
    energies, vectors = np.linalg.eigh(matrix)
    h = vectors[:, 0]
    step = 1e-5
    stress = (bare(theta, t+step, counterterm)
              -bare(theta, t-step, counterterm))/(2*step)
    centered = stress@h-h*np.vdot(h, stress@h)
    excited = vectors[:, 1:].T@centered
    weights = np.abs(excited)**2
    gaps = energies[1:]-energies[0]
    return np.sum(weights), 2*np.sum(weights/gaps), np.sum(weights/gaps**2)


def curvature(theta, counterterm):
    step = 1e-3
    eplus = np.linalg.eigvalsh(bare(theta, step, counterterm))[0]
    ezero = np.linalg.eigvalsh(bare(theta, 0., counterterm))[0]
    eminus = np.linalg.eigvalsh(bare(theta, -step, counterterm))[0]
    return (eplus-2*ezero+eminus)/step**2


class StressSumRulesTest(unittest.TestCase):
    def test_ordered_single_mode_coefficients(self):
        theta = .001
        variance, relaxation, metric = moments(theta, 0.)
        self.assertAlmostEqual(variance/theta**2, 9/8, delta=.01)
        self.assertAlmostEqual(relaxation/theta**2, 9/32, delta=.005)
        self.assertAlmostEqual(metric/theta**2, 9/512, delta=.0005)
        self.assertLessEqual(relaxation**2, 4*variance*metric+1e-15)

    def test_counterterm_invariant_moments(self):
        base = moments(.03, .2, 0.)
        shifted = moments(.03, .2, 2.)
        self.assertTrue(np.allclose(base, shifted, rtol=1e-9, atol=1e-12))

    def test_same_isotropic_value_opposite_curvature(self):
        theta = .002
        self.assertAlmostEqual(
            np.linalg.eigvalsh(bare(theta, 0., 0.))[0],
            np.linalg.eigvalsh(bare(theta, 0., 2.))[0], places=12
        )
        self.assertGreater(curvature(theta, 0.), 0.)
        self.assertLess(curvature(theta, 2.), 0.)


if __name__ == "__main__":
    unittest.main()
