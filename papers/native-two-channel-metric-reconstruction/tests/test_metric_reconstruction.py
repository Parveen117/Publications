"""Algebraic and curved-sector controls for QG-H27's two-channel inverse."""

import math
import unittest

import numpy as np


def angular_data(q, scale):
    basis = np.eye(3)
    directions = [*basis, (basis[0]+basis[1])/math.sqrt(2),
                  (basis[0]+basis[2])/math.sqrt(2),
                  (basis[1]+basis[2])/math.sqrt(2)]
    density = math.sqrt(np.linalg.det(q))
    return [scale/density*(omega @ np.linalg.inv(q) @ omega)**(-1.5)
            for omega in directions]


def inverse_from_channels(variances, source_density):
    t = np.array(variances)**(-2/3)
    tilde = np.diag(t[:3]).astype(float)
    for (i, j), value in zip([(0, 1), (0, 2), (1, 2)], t[3:]):
        tilde[i, j] = tilde[j, i] = value-(t[i]+t[j])/2
    scale = np.linalg.det(tilde)**(-0.5)
    shape = tilde/np.linalg.det(tilde)**(1/3)
    metric = source_density**(2/3)*np.linalg.inv(shape)
    return metric, scale


class MetricReconstructionTest(unittest.TestCase):
    def test_generic_metric_and_differential_trace(self):
        q = np.array([[1.7, 0.25, 0.02],
                      [0.25, 1.2, -0.1],
                      [0.02, -0.1, 0.9]])
        scale = 0.31
        density = math.sqrt(np.linalg.det(q))
        recovered, recovered_scale = inverse_from_channels(angular_data(q, scale), density)
        np.testing.assert_allclose(recovered, q, atol=1e-12)
        self.assertAlmostEqual(recovered_scale, scale, places=12)
        tangent = np.array([[0.3, 0.1, 0.0],
                            [0.1, -0.15, 0.08],
                            [0.0, 0.08, 0.2]])
        eps = 1e-5
        rho = (math.log(np.linalg.det(q+eps*tangent))
               -math.log(np.linalg.det(q-eps*tangent)))/(4*eps)
        self.assertAlmostEqual(rho, 0.5*np.trace(np.linalg.inv(q) @ tangent), places=9)

    def test_curved_conformal_seed_angular_blind_volume_visible(self):
        kappa, scale = 0.35, 0.2
        x = np.arange(2048)/2048
        norm = float(np.mean(np.exp(3*kappa*np.cos(2*math.pi*x))))
        flat_variances = angular_data(np.eye(3), scale)
        for y1 in [0., 0.25, 0.5]:
            density = math.exp(3*kappa*math.cos(2*math.pi*y1))/norm
            curved = density**(2/3)*np.eye(3)
            np.testing.assert_allclose(angular_data(curved, scale),
                                       flat_variances, atol=1e-12)
            recovered, recovered_scale = inverse_from_channels(
                angular_data(curved, scale), density)
            np.testing.assert_allclose(recovered, curved, atol=1e-12)
            self.assertAlmostEqual(recovered_scale, scale, places=12)
            if y1 == 0:
                self.assertGreater(density, 1)
            if y1 == 0.5:
                self.assertLess(density, 1)


if __name__ == "__main__":
    unittest.main()
