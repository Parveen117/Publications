"""Exact-metric controls for the compact TT/volume second-order jet."""

import unittest

import numpy as np


def constraint_density(epsilon, x, amplitude, wave_number, coupling, volume_momentum, repair):
    f = amplitude * np.cos(wave_number * x)
    f1 = -amplitude * wave_number * np.sin(wave_number * x)
    f2 = -wave_number**2 * f
    psi = repair * (7 * amplitude**2 / 64) * np.cos(2 * wave_number * x)
    psi1 = repair * (-7 * amplitude**2 / 64) * 2 * wave_number * np.sin(2 * wave_number * x)
    psi2 = repair * (-7 * amplitude**2 / 64) * (2 * wave_number) ** 2 * np.cos(2 * wave_number * x)

    c = 1 + 2 * epsilon**2 * psi
    a = 1 + epsilon * f + 2 * epsilon**2 * psi
    b = 1 - epsilon * f + 2 * epsilon**2 * psi
    c1, a1, b1 = 2 * epsilon**2 * psi1, epsilon * f1 + 2 * epsilon**2 * psi1, -epsilon * f1 + 2 * epsilon**2 * psi1
    a2, b2 = epsilon * f2 + 2 * epsilon**2 * psi2, -epsilon * f2 + 2 * epsilon**2 * psi2
    assert min(c.min(), a.min(), b.min()) > 0

    scalar_curvature = -(1 / c) * (
        a2 / a + b2 / b - a1**2 / (2 * a**2) - b1**2 / (2 * b**2)
        - c1 / (2 * c) * (a1 / a + b1 / b) + a1 * b1 / (2 * a * b)
    )
    root_q = np.sqrt(c * a * b)
    momentum = epsilon * volume_momentum
    momentum_square = momentum**2 * (c**2 + a**2 + b**2)
    momentum_trace = momentum * (c + a + b)
    hamiltonian = 2 * coupling / root_q * (momentum_square - momentum_trace**2 / 2) - root_q * scalar_curvature / (2 * coupling)
    # For a contravariant density pi^ij=epsilon*s*delta^ij, the density
    # divergence uses Gamma^i_{jk} pi^jk; at this diagonal point only D_1.
    momentum_1 = -momentum * (c1 - a1 - b1)
    return hamiltonian, momentum_1


class TTVolumeIntegrabilityControls(unittest.TestCase):
    def test_pure_tt_wave_has_positive_second_order_global_obstruction(self):
        x = np.arange(8192) / 8192
        amplitude, wave_number, coupling = 0.7, 4 * np.pi, 1.3
        coefficient = amplitude**2 * wave_number**2 / (8 * coupling)
        for epsilon in (0.02, 0.01, 0.005):
            hamiltonian, momentum = constraint_density(epsilon, x, amplitude, wave_number, coupling, 0, False)
            self.assertAlmostEqual(np.mean(hamiltonian) / epsilon**2, coefficient, delta=coefficient * 0.002)
            self.assertEqual(np.max(abs(momentum)), 0)

    def test_tuned_volume_and_conformal_wave_cancel_through_order_two(self):
        x = np.arange(8192) / 8192
        amplitude, wave_number, coupling = 0.7, 4 * np.pi, 1.3
        volume_momentum = -amplitude * wave_number / (2 * np.sqrt(6) * coupling)
        residuals = []
        for epsilon in (0.02, 0.01, 0.005):
            hamiltonian, momentum = constraint_density(epsilon, x, amplitude, wave_number, coupling, volume_momentum, True)
            residuals.append((np.max(abs(hamiltonian)), np.max(abs(momentum))))
        for j in (0, 1):
            # Halving epsilon should reduce a cubic-or-higher residual by at
            # least approximately eight, distinguishing it from an O(e^2) miss.
            self.assertLess(residuals[1][j], residuals[0][j] / 7)
            self.assertLess(residuals[2][j], residuals[1][j] / 7)

    def test_same_metric_with_two_momenta_has_opposite_constraint_status(self):
        x = np.arange(8192) / 8192
        amplitude, wave_number, coupling, epsilon = 0.7, 4 * np.pi, 1.3, 0.005
        s = -amplitude * wave_number / (2 * np.sqrt(6) * coupling)
        geometry_only, _ = constraint_density(epsilon, x, amplitude, wave_number, coupling, 0, True)
        balanced, _ = constraint_density(epsilon, x, amplitude, wave_number, coupling, s, True)
        positive_coefficient = amplitude**2 * wave_number**2 / (8 * coupling)
        self.assertAlmostEqual(np.mean(geometry_only) / epsilon**2, positive_coefficient, delta=positive_coefficient * 0.002)
        self.assertLess(np.max(abs(balanced)), np.mean(geometry_only) / 50)


if __name__ == '__main__':
    unittest.main()
