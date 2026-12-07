"""Finite algebraic witnesses for QG-H26's shape and tangent recovery."""

import math
import unittest

import numpy as np


def leading_variance(q, direction, scale):
    volume_density = math.sqrt(np.linalg.det(q))
    quadratic = direction @ np.linalg.inv(q) @ direction
    return scale/volume_density * quadratic**(-1.5)


def directions():
    basis = np.eye(3)
    return [*basis, (basis[0]+basis[1])/math.sqrt(2),
            (basis[0]+basis[2])/math.sqrt(2),
            (basis[1]+basis[2])/math.sqrt(2)]


class ShapeTomographyTest(unittest.TestCase):
    def test_six_variances_recover_shape_and_scale(self):
        q = np.array([[2., 0.2, 0.], [0.2, 1.5, 0.1], [0., 0.1, 0.8]])
        h = 0.73
        t = [leading_variance(q, v, h)**(-2/3) for v in directions()]
        recovered = np.diag(t[:3]).astype(float)
        for (i, j), value in zip([(0, 1), (0, 2), (1, 2)], t[3:]):
            recovered[i, j] = recovered[j, i] = value-(t[i]+t[j])/2
        recovered_h = np.linalg.det(recovered)**(-0.5)
        recovered_shape = recovered / np.linalg.det(recovered)**(1/3)
        exact_shape = np.linalg.det(q)**(1/3)*np.linalg.inv(q)
        self.assertAlmostEqual(recovered_h, h, places=12)
        np.testing.assert_allclose(recovered_shape, exact_shape, atol=1e-12)
        self.assertAlmostEqual(np.linalg.det(recovered_shape), 1, places=12)
        for v in directions():
            self.assertAlmostEqual(leading_variance(q, v, h),
                                   leading_variance(np.exp(0.8)*q, v, h),
                                   places=12)

    def test_five_scores_recover_trace_free_tangent(self):
        q = np.diag([2., 1., 0.5])
        h = np.array([[0.5, 0.14, -0.08],
                      [0.14, 0.3, 0.06],
                      [-0.08, 0.06, -0.2]])
        root_inv = np.diag(1/np.sqrt(np.diag(q)))
        a = root_inv @ h @ root_inv
        exact = a-np.trace(a)/3*np.eye(3)
        eps = 1e-5
        angles = directions()
        scores = []
        for nu in [angles[0], angles[1], *angles[3:]]:
            omega = np.sqrt(np.diag(q))*nu
            plus = math.log(leading_variance(q+eps*h, omega, 0.7))
            minus = math.log(leading_variance(q-eps*h, omega, 0.7))
            scores.append((plus-minus)/(2*eps))
        recovered = np.zeros((3, 3))
        recovered[0, 0], recovered[1, 1] = 2*scores[0]/3, 2*scores[1]/3
        recovered[2, 2] = -recovered[0, 0]-recovered[1, 1]
        for (i, j), score in zip([(0, 1), (0, 2), (1, 2)], scores[2:]):
            recovered[i, j] = recovered[j, i] = (
                2*score/3-(recovered[i, i]+recovered[j, j])/2)
        np.testing.assert_allclose(recovered, exact, atol=1e-9)
        conformal = 0.31*q
        omega = np.array([1., 2., -1.])
        derivative = (math.log(leading_variance(q+eps*conformal, omega, 0.7))
                      -math.log(leading_variance(q-eps*conformal, omega, 0.7)))/(2*eps)
        self.assertAlmostEqual(derivative, 0, places=9)


if __name__ == "__main__":
    unittest.main()
