"""Finite chart checks for H4's noise drift and smoothing pullback."""

import math
import unittest


def flow(z, eps=0.23):
    return z + eps * math.sin(2 * math.pi * z) / (2 * math.pi)


def derivative(z, eps=0.23):
    return 1 + eps * math.cos(2 * math.pi * z)


def inverse_flow(y):
    lower, upper = 0.0, 1.0
    for _ in range(60):
        middle = (lower + upper) / 2
        if flow(middle) < y:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


def heat_kernel(x, ell=0.55, modes=12):
    return 1 + 2 * sum(
        math.exp(-ell * ell * n * n) * math.cos(2 * math.pi * n * x)
        for n in range(1, modes + 1)
    )


class MaterialCalibrationTest(unittest.TestCase):
    def test_affine_noise_and_posterior_cocycles(self):
        h = 0.24
        eps = 0.23
        delta = 0.08
        for z in (0.11, 0.27, 0.61, 0.93):
            gp = derivative(z, eps)
            k = z + delta * math.sin(4 * math.pi * z) / (2 * math.pi)
            kp = 1 + 2 * delta * math.cos(4 * math.pi * z)
            composed_derivative = derivative(k, eps) * kp
            noise_drift = (h / 2) * math.log(composed_derivative)
            sequential_drift = (h / 2) * (
                math.log(derivative(k, eps)) + math.log(kp)
            )
            self.assertAlmostEqual(noise_drift, sequential_drift, places=14)
            posterior_power = 0.5 - h / 4
            self.assertAlmostEqual(
                composed_derivative**posterior_power,
                derivative(k, eps) ** posterior_power * kp**posterior_power,
                places=14,
            )
            # The changed diagonal variance cancels the drift; the
            # unchanged centred-noise prescription leaves a defect.
            diagonal_change = -h * math.log(gp)
            self.assertAlmostEqual(
                (h / 2) * math.log(gp) + diagonal_change / 2, 0.0, places=14
            )
            self.assertGreater(abs(diagonal_change / 2), 1e-5)

    def test_smoothing_pullback_preserves_mass(self):
        atoms = [(0.19, 0.37), (0.76, 0.63)]
        transported = [(inverse_flow(y), mass) for y, mass in atoms]
        count = 4000
        step = 1 / count
        total = 0.0
        fixed_kernel_difference = 0.0
        for j in range(count):
            z = (j + 0.5) * step
            pulled = derivative(z) * sum(
                mass * heat_kernel(flow(z) - y) for y, mass in atoms
            )
            transported_kernel = derivative(z) * sum(
                mass * heat_kernel(flow(z) - flow(x))
                for x, mass in transported
            )
            fixed_kernel = sum(
                mass * heat_kernel(z - x) for x, mass in transported
            )
            self.assertAlmostEqual(pulled, transported_kernel, places=12)
            self.assertGreater(pulled, 0)
            total += pulled * step
            fixed_kernel_difference += abs(fixed_kernel - pulled) * step
        self.assertLess(abs(total - 1), 1e-8)
        self.assertGreater(fixed_kernel_difference, 0.05)


if __name__ == "__main__":
    unittest.main()
