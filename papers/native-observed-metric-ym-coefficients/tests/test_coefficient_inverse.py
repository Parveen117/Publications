"""Regression for the ideal shape/volume to YM coefficient dictionary."""

import unittest

import numpy as np


def recover_shape_and_scale(variances):
    t = np.array(variances)**(-2/3)
    matrix = np.diag(t[:3])
    for index, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
        matrix[i, j] = matrix[j, i] = t[3+index]-(t[i]+t[j])/2
    h = np.linalg.det(matrix)**(-0.5)
    qshape = matrix/np.linalg.det(matrix)**(1/3)
    return qshape, h


def coefficients(shape, density):
    electric = np.diag(np.linalg.inv(shape))/density**(1/3)
    magnetic = np.array([shape[0, 0]*shape[1, 1],
                         shape[0, 0]*shape[2, 2],
                         shape[1, 1]*shape[2, 2]])/density**(1/3)
    return electric, magnetic


class CoefficientInverseTest(unittest.TestCase):
    def test_six_angular_readings_and_source_mean(self):
        t, h = 0.3, 0.4
        shape = np.diag([np.exp(-2*t), np.exp(2*t), 1.])
        directions = np.eye(3).tolist()
        directions += [(np.eye(3)[i]+np.eye(3)[j])/np.sqrt(2)
                       for i, j in [(0, 1), (0, 2), (1, 2)]]
        variances = [h*(np.asarray(w)@shape@np.asarray(w))**(-1.5)
                     for w in directions]
        recovered, recovered_h = recover_shape_and_scale(variances)
        self.assertTrue(np.allclose(recovered, shape, atol=1e-12))
        self.assertAlmostEqual(recovered_h, h, places=12)
        electric, magnetic = coefficients(recovered, 1.)
        self.assertTrue(np.allclose(electric,
                                    [np.exp(2*t), np.exp(-2*t), 1.]))
        self.assertTrue(np.allclose(magnetic,
                                    [1., np.exp(-2*t), np.exp(2*t)]))

    def test_conformal_blindness_and_error_intervals(self):
        shape = np.eye(3)
        flat_e, _ = coefficients(shape, 1.)
        curved_e, curved_b = coefficients(shape, 1.7)
        self.assertTrue(np.allclose(curved_e, 1.7**(-1/3)*flat_e))
        self.assertTrue(np.allclose(curved_b, 1.7**(-1/3)))

        shape = np.diag([2., 1., 0.5])
        density = 1.2
        perturb = np.diag([1.03, 0.98, 1/(1.03*0.98)])
        fitted = perturb@shape
        rho, eta = 0.03, 0.04
        original_e, original_b = coefficients(shape, density)
        fitted_e, fitted_b = coefficients(fitted, 1.02*density)
        e_lower = (1+rho)**(-1/3)/(1+eta)
        e_upper = (1-rho)**(-1/3)/(1-eta)
        b_lower, b_upper = e_lower, e_upper
        self.assertTrue(np.all(fitted_e/original_e >= e_lower))
        self.assertTrue(np.all(fitted_e/original_e <= e_upper))
        self.assertTrue(np.all(fitted_b/original_b >= b_lower))
        self.assertTrue(np.all(fitted_b/original_b <= b_upper))

    def test_full_hodge_dual_tensor_has_offdiagonal_terms(self):
        metric = np.array([[2., 0.2, 0.1],
                           [0.2, 1.5, 0.3],
                           [0.1, 0.3, 0.8]])
        density = np.sqrt(np.linalg.det(metric))
        inverse = np.linalg.inv(metric)
        # Ordered planes (23), (31), (12) correspond to dual axes 1,2,3.
        planes = [(1, 2), (2, 0), (0, 1)]
        magnetic = np.array([
            [density*(inverse[i, k]*inverse[j, l]
                      -inverse[i, l]*inverse[j, k])
             for k, l in planes]
            for i, j in planes])
        self.assertTrue(np.allclose(magnetic, metric/density,
                                    atol=1e-12))
        self.assertGreater(abs(magnetic[0, 1]), 0)


if __name__ == "__main__":
    unittest.main()
