"""Finite surrogate for bare-vacuum shape potential and subtraction control."""

import unittest

import numpy as np


def leading_potential(t, volume=1):
    return .75*volume*(np.exp(2*t)+np.exp(-2*t)+1)


def fiber(theta, t, shifted=False):
    potential = leading_potential(t)
    mixing = np.sinh(2*t)
    a = np.diag([0., 4.]) + theta*np.array([[potential, mixing],
                                             [mixing, potential]])
    if shifted:
        a -= np.linalg.eigvalsh(a)[0]*np.eye(2)
    return a


def shape_mean(theta, shifted=False, n=25, extent=.8, alpha=.25):
    grid = np.linspace(0., extent, n)
    step = grid[1]-grid[0]
    lap = np.diag([1.]+[2.]*(n-2)+[1.])
    lap += np.diag([-1.]*(n-1), 1)
    lap += np.diag([-1.]*(n-1), -1)
    h = alpha*np.kron(lap/step**2, np.eye(2))
    for j, t in enumerate(grid):
        h[2*j:2*j+2, 2*j:2*j+2] += fiber(theta, t, shifted)
    _, vectors = np.linalg.eigh(h)
    density = np.sum(np.abs(vectors[:, 0].reshape(n, 2))**2, axis=1)
    return np.dot(grid, density)


class ShapeForceTest(unittest.TestCase):
    def test_leading_curvature_and_average(self):
        step = 1e-4
        curvature = (leading_potential(step)-2*leading_potential(0.)
                     +leading_potential(-step))/step**2
        self.assertAlmostEqual(curvature, 6., delta=1e-6)
        extent = .8
        grid = np.linspace(0., extent, 4001)
        average = np.trapezoid(leading_potential(grid), grid)/extent
        exact = .75*(1+np.sinh(2*extent)/extent)
        self.assertAlmostEqual(average, exact, delta=1e-7)

    def test_raw_shape_bias_and_subtracted_control(self):
        baseline = shape_mean(0.)
        raw = shape_mean(.002)
        subtracted = shape_mean(.002, shifted=True)
        self.assertLess(raw, baseline-1e-6)
        self.assertAlmostEqual(subtracted, baseline, delta=1e-6)

    def test_neumann_perturbative_bias_sign(self):
        extent = .8
        grid = np.linspace(0., extent, 4001)
        v = leading_potential(grid)
        average = np.trapezoid(v, grid)/extent
        primitive = np.zeros_like(grid)
        primitive[1:] = np.cumsum((v[:-1]+v[1:])/2-average)*np.diff(grid)
        coefficient = np.trapezoid(grid*(extent-grid)*primitive, grid)/(.25*extent)
        self.assertLess(coefficient, 0.)


if __name__ == "__main__":
    unittest.main()
