"""Finite structural checks for the local SPD map and cube projection bound."""

import math
import unittest

import numpy as np


class LocalMetricFieldTest(unittest.TestCase):
    def test_six_coordinate_metric_map(self):
        radius = .2
        x = np.array([[.17, -.11, .08],
                      [-.11, -.15, .09],
                      [.08, .09, .04]])
        eigen, basis = np.linalg.eigh(x)
        c = (basis * np.exp(eigen)) @ basis.T
        q = c/np.linalg.det(c)
        self.assertGreaterEqual(np.linalg.eigvalsh(c)[0],
                                math.exp(-3*radius)-1e-12)
        self.assertLessEqual(np.linalg.eigvalsh(c)[-1],
                             math.exp(3*radius)+1e-12)
        np.testing.assert_allclose(q/math.sqrt(np.linalg.det(q)), c,
                                   rtol=1e-12, atol=1e-12)

    def test_two_coordinate_projection_energy(self):
        laplace = np.array([[1., -1., 0.],
                            [-1., 2., -1.],
                            [0., -1., 1.]])
        alpha, delta = .7, 1.3
        cube_laplace = alpha*(np.kron(laplace, np.eye(3))
                              + np.kron(np.eye(3), laplace))
        a = np.linalg.eigvalsh(cube_laplace)[1]
        self.assertAlmostEqual(a, alpha)
        projections = []
        for i in range(3):
            for j in range(3):
                angle = .3+.08*(i+j)
                h = np.array([math.cos(angle), math.sin(angle)])
                projections.append(np.outer(h, h))
        average = sum(projections)/len(projections)
        defect = 1-np.linalg.eigvalsh(average)[-1]
        self.assertGreater(defect, 0.)
        hamiltonian = np.kron(cube_laplace, np.eye(2))
        for index, projection in enumerate(projections):
            sl = slice(2*index, 2*index+2)
            hamiltonian[sl, sl] += delta*(np.eye(2)-projection)
        levels = np.linalg.eigvalsh(hamiltonian)
        bound = defect/(2/delta+(2+defect)/a)
        self.assertGreaterEqual(levels[0]+1e-12, bound)
        self.assertGreater(levels[1]-levels[0], 0.)


if __name__ == "__main__":
    unittest.main()
