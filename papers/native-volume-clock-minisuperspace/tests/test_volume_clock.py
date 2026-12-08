"""Independent finite controls for the H25/MG diagonal vacuum adapter."""

import math
import unittest

import numpy as np


class VolumeClockControls(unittest.TestCase):
    def test_exact_coefficients_and_expanding_null_branch(self):
        kappa = 1.7
        for sigma, u, v, du, dv in (
            (0.0, 0.4, -0.2, 0.5, -0.3),
            (0.7, -0.1, 0.8, -0.2, 0.6),
            (-0.5, 0.5, 0.1, 0.2, 0.7),
        ):
            dshape = np.array([2 * du, 2 * dv, -2 * du - 2 * dv])
            dsigma = np.linalg.norm(dshape) / math.sqrt(6)
            rates = dsigma + dshape
            metric = np.diag(np.exp(sigma + np.array([2 * u, 2 * v, -2 * u - 2 * v])))
            tangent = np.diag(np.diag(metric) * rates)
            matrix_rate = np.linalg.solve(metric, tangent)
            adm_kinetic = np.trace(matrix_rate @ matrix_rate) - np.trace(matrix_rate) ** 2

            dQ0 = math.sqrt(6) * dsigma
            dQ = np.array([math.sqrt(2) * (du - dv), math.sqrt(6) * (du + dv)])
            self.assertAlmostEqual(adm_kinetic, -dQ0**2 + np.dot(dQ, dQ), places=12)
            self.assertAlmostEqual(adm_kinetic, 0, places=12)

            F = math.exp(1.5 * sigma) / (4 * kappa)
            N = 1.3
            non_null_rate = 0.8 * dsigma + dshape
            non_null_matrix = np.diag(non_null_rate)
            non_null_kinetic = np.trace(non_null_matrix @ non_null_matrix) - np.trace(non_null_matrix) ** 2
            direct_lagrangian = math.sqrt(np.linalg.det(metric)) * non_null_kinetic / (8 * kappa * N)
            reduced_lagrangian = F * (-(math.sqrt(6) * 0.8 * dsigma) ** 2 + np.dot(dQ, dQ)) / (2 * N)
            self.assertGreater(abs(direct_lagrangian), 1e-5)
            self.assertAlmostEqual(direct_lagrangian, reduced_lagrangian, places=12)

            p0 = -F * dQ0 / N
            k = F * dQ / N
            self.assertLess(p0, 0)
            self.assertAlmostEqual(p0**2, np.dot(k, k), places=12)
            np.testing.assert_allclose(dQ / dQ0, k / np.linalg.norm(k), atol=1e-14)
            self.assertAlmostEqual((math.pi / 5) * np.dot(dQ / dQ0, dQ / dQ0), math.pi / 5)

    def test_cone_jacobian_physical_measure_and_unitary_phase(self):
        # For A(k)=exp(-a|k|^2) on an annulus, the 2D physical integral
        # equals pi*int exp(-2*a*r^2)dr; the factor 1/(2r) is essential.
        a, inner, outer, tau = 0.8, 0.2, 3.0, 2.7
        r = np.linspace(inner, outer, 20001)
        amplitude = np.exp(-a * r**2)
        phase_amplitude = amplitude * np.exp(-1j * tau * r)
        radial_measure = np.pi * np.trapezoid(abs(phase_amplitude) ** 2, r)
        exact = (
            np.pi * math.sqrt(math.pi) / (2 * math.sqrt(2 * a))
            * (math.erf(math.sqrt(2 * a) * outer) - math.erf(math.sqrt(2 * a) * inner))
        )
        self.assertAlmostEqual(radial_measure, exact, places=7)
        self.assertAlmostEqual(radial_measure, np.pi * np.trapezoid(abs(amplitude) ** 2, r), places=12)
        # J=A/sqrt(2r) turns the weighted cone integral into ordinary L2.
        ordinary_L2 = 2 * np.pi * np.trapezoid(r * abs(phase_amplitude / np.sqrt(2 * r)) ** 2, r)
        self.assertAlmostEqual(radial_measure, ordinary_L2, places=12)

    def test_weight_term_is_required_by_the_cone_measure(self):
        # Analytic derivative of a real radial packet: D_i A=-2a*k_i*A.
        # The transported coordinate has D_i A-k_i/(2r^2)A. A finite
        # annulus avoids the singular chart point and checks the weight.
        a, x, y = 0.8, 0.9, -0.5
        r2 = x * x + y * y
        amplitude = math.exp(-a * r2)
        J = amplitude / math.sqrt(2 * math.sqrt(r2))
        dJ_dx = J * (-2 * a * x - x / (2 * r2))
        transported = (amplitude * (-2 * a * x - x / (2 * r2))) / math.sqrt(2 * math.sqrt(r2))
        self.assertAlmostEqual(dJ_dx, transported, places=14)
        self.assertNotAlmostEqual(dJ_dx, (-2 * a * x * amplitude) / math.sqrt(2 * math.sqrt(r2)))


if __name__ == "__main__":
    unittest.main()
