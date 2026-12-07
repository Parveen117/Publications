"""Finite-mode 3D heat-Wick source transport under an integral shear."""

import math
import unittest

import numpy as np


class HeatWickTransportTest(unittest.TestCase):
    def test_selected_mode_source_and_window_transport(self):
        b = np.array([[1, -2, -2], [0, 1, 0], [0, 0, 1]], dtype=int)
        q = np.eye(3)
        qb = b.T @ q @ b
        m = np.array([1, 0, 0], dtype=int)
        mb = b.T @ m
        eigen = 4 * math.pi**2 * (m @ np.linalg.solve(q, m))
        eigen_b = 4 * math.pi**2 * (mb @ np.linalg.solve(qb, mb))
        self.assertAlmostEqual(eigen, eigen_b, places=12)
        lam = (1 + eigen) ** (-1.5)
        h, epsilon = 0.24, 0.015
        zero, cosine, sine = 0.13, -0.08, 0.06
        grid = np.stack(np.meshgrid(*([np.arange(11) / 11] * 3), indexing="ij"), -1)
        mapped = np.einsum("ij,...j->...i", b, grid)
        amplitude = math.sqrt(2) * math.exp(-epsilon * eigen / 2)
        phase_q = 2 * math.pi * np.einsum("i,...i->...", m, grid)
        phase_q_mapped = 2 * math.pi * np.einsum("i,...i->...", m, mapped)
        phase_qb = 2 * math.pi * np.einsum("i,...i->...", mb, grid)
        field_q = zero + amplitude * (cosine * np.cos(phase_q) + sine * np.sin(phase_q))
        field_q_mapped = zero + amplitude * (cosine * np.cos(phase_q_mapped)
                                             + sine * np.sin(phase_q_mapped))
        field_qb = zero + amplitude * (cosine * np.cos(phase_qb) + sine * np.sin(phase_qb))
        k_diag = 1 + 2 * lam * math.exp(-epsilon * eigen)
        density_q = np.exp(field_q - h * k_diag / 2)
        density_q_mapped = np.exp(field_q_mapped - h * k_diag / 2)
        density_qb = np.exp(field_qb - h * k_diag / 2)
        np.testing.assert_allclose(density_q_mapped, density_qb, rtol=0, atol=2e-15)
        window_q = 1 + 0.2 * np.cos(2 * math.pi * grid[..., 1])
        window_qb = 1 + 0.2 * np.cos(2 * math.pi * mapped[..., 1])
        self.assertAlmostEqual(np.mean(window_q * density_q),
                               np.mean(window_qb * density_qb), places=13)


if __name__ == "__main__":
    unittest.main()
