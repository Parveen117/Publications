"""Finite SPD checks for the H25/MG/LR common-sector bridge."""

import unittest

import numpy as np


def einstein_kinetic(q, velocity):
    tangent = np.linalg.solve(q, velocity)
    return np.trace(tangent @ tangent) - np.trace(tangent) ** 2


def split_shape_scale(q, velocity):
    density = np.linalg.det(q) ** (1 / 3)
    shape = q / density
    sigma_rate = np.trace(np.linalg.solve(q, velocity)) / 3
    shape_velocity = (velocity - sigma_rate * q) / density
    shape_tangent = np.linalg.solve(shape, shape_velocity)
    fisher = (np.pi / 5) * np.trace(shape_tangent @ shape_tangent)
    return fisher, sigma_rate


class ShapeVolumeGateControls(unittest.TestCase):
    def test_general_spd_split_preserves_all_six_symmetric_tangents(self):
        base = np.array([[1.7, 0.2, -0.1], [0.2, 1.2, 0.15], [-0.1, 0.15, 1.5]])
        self.assertGreater(np.linalg.eigvalsh(base).min(), 0)
        tangents = [
            np.diag([1.0, 0.0, 0.0]),
            np.diag([0.0, 1.0, 0.0]),
            np.diag([0.0, 0.0, 1.0]),
            np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
            np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
            np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
        ]
        for velocity in tangents + [sum(tangents)]:
            fisher, sigma_rate = split_shape_scale(base, velocity)
            self.assertAlmostEqual(
                einstein_kinetic(base, velocity),
                5 * fisher / np.pi - 6 * sigma_rate**2,
                places=12,
            )

    def test_h51_log_chart_exhibits_opposite_signature_directions(self):
        shape_x = np.diag([1.0, -1.0, 0.0])
        scale_x = -0.5 * np.eye(3)
        for coordinate_velocity, expected in ((shape_x, 2.0), (scale_x, -6.0)):
            metric_velocity = coordinate_velocity - np.trace(coordinate_velocity) * np.eye(3)
            self.assertAlmostEqual(einstein_kinetic(np.eye(3), metric_velocity), expected)
            self.assertGreater(np.sum(coordinate_velocity**2), 0)

    def test_vacuum_kasner_and_lr_positive_lambda_lapse_controls(self):
        for t in (0.7, 1.0, 2.3):
            exponents = np.array([2 / 3, 2 / 3, -1 / 3])
            q = np.diag(t ** (2 * exponents))
            velocity = np.diag(2 * exponents * t ** (2 * exponents - 1))
            self.assertAlmostEqual(einstein_kinetic(q, velocity), 0.0, places=12)
        ell = 2.5
        cosmological_constant = 3 / ell**2  # LR internal sign sigma_C=-1
        q = np.eye(3)
        velocity = (2 / ell) * q
        self.assertAlmostEqual(einstein_kinetic(q, velocity), -8 * cosmological_constant)
        fisher, sigma_rate = split_shape_scale(q, velocity)
        self.assertAlmostEqual(fisher, 0.0)
        self.assertAlmostEqual(sigma_rate, 2 / ell)


if __name__ == "__main__":
    unittest.main()
