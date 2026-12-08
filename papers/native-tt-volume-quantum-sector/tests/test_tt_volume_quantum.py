"""Independent exact-ADM and finite spectral controls for QG-H61."""

import unittest

import numpy as np


def exact_diagonal_constraints(epsilon, x, a, b, sigma, k, coupling, s, repaired):
    """Evaluate full local ADM formulas, rather than the quadratic expansion."""
    c = np.cos(k * x)
    f = a * c
    f1 = -a * k * np.sin(k * x)
    f2 = -(k * k) * f
    amplitude = 7 * a * a / 64 + coupling**2 * b * b / (4 * k * k)
    psi = amplitude * np.cos(2 * k * x) if repaired else np.zeros_like(x)
    psi1 = -2 * k * amplitude * np.sin(2 * k * x) if repaired else np.zeros_like(x)
    psi2 = -4 * k * k * psi

    aa = 1 + epsilon * sigma + 2 * epsilon**2 * psi
    bb = 1 + epsilon * (sigma + f) + 2 * epsilon**2 * psi
    cc = 1 + epsilon * (sigma - f) + 2 * epsilon**2 * psi
    aa1, bb1, cc1 = 2 * epsilon**2 * psi1, epsilon * f1 + 2 * epsilon**2 * psi1, -epsilon * f1 + 2 * epsilon**2 * psi1
    bb2, cc2 = epsilon * f2 + 2 * epsilon**2 * psi2, -epsilon * f2 + 2 * epsilon**2 * psi2
    assert min(aa.min(), bb.min(), cc.min()) > 0

    scalar = (
        -bb2 / bb - cc2 / cc + bb1**2 / (2 * bb**2)
        + cc1**2 / (2 * cc**2) - bb1 * cc1 / (2 * bb * cc)
    ) / aa + aa1 * (bb1 / bb + cc1 / cc) / (2 * aa**2)
    root_q = np.sqrt(aa * bb * cc)

    t = a * b / 4 if repaired else 0
    uu = epsilon * s + epsilon**2 * t * np.cos(2 * k * x)
    vv = epsilon * (s + b * c)
    ww = epsilon * (s - b * c)
    uu1 = -epsilon**2 * 2 * k * t * np.sin(2 * k * x)
    hamiltonian = 2 * coupling / root_q * (
        (aa * uu)**2 + (bb * vv)**2 + (cc * ww)**2
        - (aa * uu + bb * vv + cc * ww)**2 / 2
    ) - root_q * scalar / (2 * coupling)
    momentum_x = uu * aa1 + vv * bb1 + ww * cc1 - 2 * (aa1 * uu + aa * uu1)
    return hamiltonian, momentum_x


class TTVolumeQuantumControls(unittest.TestCase):
    def test_full_local_adm_residual_repaired_for_tt_position_and_momentum(self):
        x = np.arange(8192) / 8192
        a, b, sigma, k, coupling = 0.7, 0.24, 0.3, 4 * np.pi, 1.3
        s = -np.sqrt((2 * coupling * b * b + a * a * k * k / (8 * coupling)) / (3 * coupling))
        residuals = []
        for epsilon in (0.02, 0.01, 0.005):
            h, d = exact_diagonal_constraints(epsilon, x, a, b, sigma, k, coupling, s, True)
            residuals.append((np.max(abs(h)), np.max(abs(d))))
        for component in (0, 1):
            self.assertLess(residuals[1][component], residuals[0][component] / 7)
            self.assertLess(residuals[2][component], residuals[1][component] / 7)

    def test_global_tt_energy_requires_volume_momentum(self):
        x = np.arange(8192) / 8192
        a, b, k, coupling = 0.7, 0.24, 4 * np.pi, 1.3
        expected = 2 * coupling * b * b + a * a * k * k / (8 * coupling)
        for epsilon in (0.02, 0.01, 0.005):
            h, _ = exact_diagonal_constraints(epsilon, x, a, b, 0, k, coupling, 0, False)
            self.assertAlmostEqual(np.mean(h) / epsilon**2, expected, delta=expected * 0.003)

    def test_oscillator_ground_and_excited_finite_difference_residual(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        x = np.linspace(-8 / np.sqrt(omega), 8 / np.sqrt(omega), 8193)
        step = x[1] - x[0]
        phi0 = (omega / np.pi)**0.25 * np.exp(-omega * x**2 / 2)
        phi1 = np.sqrt(2 * omega) * x * phi0
        for n, phi in ((0, phi0), (1, phi1)):
            laplacian = (phi[2:] - 2 * phi[1:-1] + phi[:-2]) / step**2
            residual = -laplacian + omega**2 * x[1:-1]**2 * phi[1:-1] - (2 * n + 1) * omega * phi[1:-1]
            self.assertLess(np.sqrt(np.sum(residual**2) * step), 1e-4)

    def test_delta_shell_jacobian_and_weighted_clock_unitarity(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        amplitudes = np.array([1 + 1j, -0.3 + 0.2j, 0.6 - 0.1j])
        levels = omega * (2 * np.arange(len(amplitudes)) + 1)
        weights = 1 / (2 * np.sqrt(levels))
        norm = np.sum(weights * abs(amplitudes)**2)
        for tau in (0, 0.17, 1.9):
            evolved = amplitudes * np.exp(-1j * tau * np.sqrt(levels))
            self.assertAlmostEqual(np.sum(weights * abs(evolved)**2), norm, places=13)

        for n in (0, 2, 7):
            level = (2 * n + 1) * omega
            p = np.linspace(-4 * np.sqrt(level), 4 * np.sqrt(level), 120001)
            width = 0.02 * level
            delta_approx = np.exp(-((level - p**2) / width)**2) / (np.sqrt(np.pi) * width)
            # Two roots each carry 1/(2 sqrt(level)); the integrated shell weight is 1/sqrt(level).
            self.assertAlmostEqual(np.trapezoid(delta_approx, p), 1 / np.sqrt(level), delta=0.001 / np.sqrt(level))


if __name__ == "__main__":
    unittest.main()
