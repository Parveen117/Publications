"""Finite Neumann-grid regression of the abstract projection inequality."""

import unittest

import numpy as np


def finite_model(tmax, alpha, n, moving=True):
    grid = np.linspace(0., tmax, n)
    step = grid[1]-grid[0]
    lap = np.diag([1.]+[2.]*(n-2)+[1.])
    lap += np.diag([-1.]*(n-1), 1)
    lap += np.diag([-1.]*(n-1), -1)
    joint = alpha*np.kron(lap/step**2, np.eye(2))
    average = np.zeros((2, 2))
    for i, t in enumerate(grid):
        angle = t if moving else 0.
        vacuum = np.array([np.cos(angle), np.sin(angle)])
        projection = np.outer(vacuum, vacuum)
        joint[2*i:2*i+2, 2*i:2*i+2] += np.eye(2)-projection
        average += projection/n
    defect = 1-np.linalg.eigvalsh(average)[-1]
    poincare = 2*(1-np.cos(np.pi/n))/step**2
    lower = defect/(2+(2+defect)/(alpha*poincare))
    return np.linalg.eigvalsh(joint)[0], lower, defect, average


class OverlapBoundTest(unittest.TestCase):
    def test_moving_vacua_positive_bound(self):
        ground, lower, defect, average = finite_model(.8, .2, 31)
        self.assertGreater(defect, 0.)
        self.assertGreater(lower, 0.)
        self.assertGreaterEqual(ground+1e-12, lower)
        purity_bound = (1-np.trace(average@average))/2
        self.assertGreaterEqual(defect+1e-12, purity_bound)

    def test_common_vacuum_zero_control(self):
        ground, lower, defect, _ = finite_model(.8, .2, 31, moving=False)
        self.assertAlmostEqual(ground, 0., places=12)
        self.assertAlmostEqual(lower, 0., places=12)
        self.assertAlmostEqual(defect, 0., places=12)

    def test_continuous_short_interval_rate(self):
        tmax = .01
        # The continuous average of |(cos t, sin t)><...| has
        # top eigenvalue (1+sin(T)/T)/2.
        defect = (1-np.sin(tmax)/tmax)/2
        self.assertAlmostEqual(defect/tmax**2, 1/12, delta=1e-6)


if __name__ == "__main__":
    unittest.main()
