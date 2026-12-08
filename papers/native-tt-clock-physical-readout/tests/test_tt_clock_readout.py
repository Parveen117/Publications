"""Physical weighting and independent coherent-readout quadrature controls."""

import math
import unittest

import numpy as np


def coherent(x, center, momentum, omega):
    return (omega / np.pi)**0.25 * np.exp(-omega * (x - center)**2 / 2 + 1j * momentum * x)


class TTClockReadoutControls(unittest.TestCase):
    def test_weighted_physical_norm_is_unweighted_only_after_j(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        x = np.linspace(-9 / np.sqrt(omega), 9 / np.sqrt(omega), 16385)
        hermite = [
            np.ones_like(x), 2 * np.sqrt(omega) * x,
            4 * omega * x**2 - 2, 8 * omega**1.5 * x**3 - 12 * np.sqrt(omega) * x,
        ]
        basis = [
            (omega / np.pi)**0.25 * h * np.exp(-omega * x**2 / 2) / np.sqrt(2**n * math.factorial(n))
            for n, h in enumerate(hermite)
        ]
        a = np.array([0.4 + 0.1j, -0.2, 0.3j, 0.6 - 0.2j])
        levels = (2 * np.arange(len(a)) + 1) * omega
        weights = 1 / (2 * np.sqrt(levels))
        for tau in (0, 0.8):
            evolved = a * np.exp(-1j * tau * np.sqrt(levels))
            physical_norm = np.sum(weights * abs(evolved)**2)
            position_wave = sum(np.sqrt(weights[n]) * evolved[n] * basis[n] for n in range(len(a)))
            self.assertAlmostEqual(np.trapezoid(abs(position_wave)**2, x), physical_norm, places=11)
        self.assertGreater(abs(np.sum(abs(a)**2) - np.sum(weights * abs(a)**2)), 0.1)

    def test_coherent_overlap_and_normalized_joint_outcome(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        x = np.linspace(-9 / np.sqrt(omega), 9 / np.sqrt(omega), 16385)
        center0, momentum0 = 0.3, 1.1
        input_wave = coherent(x, center0, momentum0, omega)
        for center, momentum in ((-0.4, 0.2), (0.6, -0.7), (center0, momentum0)):
            overlap = np.trapezoid(np.conj(coherent(x, center, momentum, omega)) * input_wave, x)
            expected = np.exp(-omega * (center-center0)**2 / 2 - (momentum-momentum0)**2 / (2 * omega))
            self.assertAlmostEqual(abs(overlap)**2, expected, places=10)

        u = np.linspace(center0-9/np.sqrt(omega), center0+9/np.sqrt(omega), 1201)
        v = np.linspace(momentum0-9*np.sqrt(omega), momentum0+9*np.sqrt(omega), 1201)
        pu = np.exp(-omega * (u-center0)**2 / 2)
        pv = np.exp(-(v-momentum0)**2 / (2 * omega))
        total = np.trapezoid(pu, u) * np.trapezoid(pv, v) / (2 * np.pi)
        self.assertAlmostEqual(total, 1, places=12)

    def test_same_amplitude_opposite_momentum_readout(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        x = np.linspace(-9 / np.sqrt(omega), 9 / np.sqrt(omega), 16385)
        plus = coherent(x, 0.2, 1.4, omega)
        minus = coherent(x, 0.2, -1.4, omega)
        self.assertLess(np.max(abs(abs(plus)**2-abs(minus)**2)), 1e-14)
        v = np.linspace(0, 14 * np.sqrt(omega), 20001)
        prob_plus = np.trapezoid(np.exp(-(v-1.4)**2/(2*omega)), v) / np.sqrt(2*np.pi*omega)
        prob_minus = np.trapezoid(np.exp(-(v+1.4)**2/(2*omega)), v) / np.sqrt(2*np.pi*omega)
        self.assertAlmostEqual(prob_plus-prob_minus, math.erf(1.4/np.sqrt(2*omega)), delta=3e-8)
        self.assertGreater(prob_plus-prob_minus, 0.5)


if __name__ == "__main__":
    unittest.main()
