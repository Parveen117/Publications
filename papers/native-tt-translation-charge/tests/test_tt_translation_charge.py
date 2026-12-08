"""Exact ADM and two-dimensional oscillator controls for QG-H62."""

import unittest

import numpy as np


def exact_constraints(epsilon, x, a, b, sigma, k, coupling, s):
    c, d = np.cos(k * x), np.sin(k * x)
    f, g = a[0] * c + a[1] * d, b[0] * c + b[1] * d
    f1, g1 = k * (-a[0] * d + a[1] * c), k * (-b[0] * d + b[1] * c)
    f2, g2 = -k * k * f, -k * k * g
    psi = 7 / 32 * (f * f - np.dot(a, a) / 2) + coupling**2 / (2 * k * k) * (g * g - np.dot(b, b) / 2)
    psi1 = 7 / 16 * f * f1 + coupling**2 / (k * k) * g * g1
    psi2 = 7 / 16 * (f1 * f1 + f * f2) + coupling**2 / (k * k) * (g1 * g1 + g * g2)
    t = (f * g - np.dot(a, b) / 2) / 2
    t1 = (f1 * g + f * g1) / 2

    aa = 1 + epsilon * sigma + 2 * epsilon**2 * psi
    bb = aa + epsilon * f
    cc = aa - epsilon * f
    aa1 = 2 * epsilon**2 * psi1
    bb1, cc1 = aa1 + epsilon * f1, aa1 - epsilon * f1
    bb2, cc2 = 2 * epsilon**2 * psi2 + epsilon * f2, 2 * epsilon**2 * psi2 - epsilon * f2
    assert min(aa.min(), bb.min(), cc.min()) > 0
    scalar = (
        -bb2 / bb - cc2 / cc + bb1**2 / (2 * bb**2)
        + cc1**2 / (2 * cc**2) - bb1 * cc1 / (2 * bb * cc)
    ) / aa + aa1 * (bb1 / bb + cc1 / cc) / (2 * aa**2)
    root = np.sqrt(aa * bb * cc)
    uu, vv, ww = epsilon * s + epsilon**2 * t, epsilon * (s + g), epsilon * (s - g)
    uu1 = epsilon**2 * t1
    h = 2 * coupling / root * (
        (aa * uu)**2 + (bb * vv)**2 + (cc * ww)**2
        - (aa * uu + bb * vv + cc * ww)**2 / 2
    ) - root * scalar / (2 * coupling)
    dx = uu * aa1 + vv * bb1 + ww * cc1 - 2 * (aa1 * uu + aa * uu1)
    return h, dx


class TwoPhaseTTControls(unittest.TestCase):
    def test_two_global_charges_control_exact_local_residual_order(self):
        x = np.arange(8192) / 8192
        a, b, k, coupling = np.array([0.7, 0.2]), np.array([0.245, 0.07]), 4 * np.pi, 1.3
        s = -np.sqrt((2 * coupling * np.dot(b, b) + k * k * np.dot(a, a) / (8 * coupling)) / (3 * coupling))
        residuals = []
        for epsilon in (0.02, 0.01, 0.005):
            h, dx = exact_constraints(epsilon, x, a, b, 0.3, k, coupling, s)
            residuals.append((np.max(abs(h)), np.max(abs(dx))))
        for component in (0, 1):
            self.assertLess(residuals[1][component], residuals[0][component] / 7)
            self.assertLess(residuals[2][component], residuals[1][component] / 7)

    def test_nonzero_killing_charge_survives_periodic_second_order_repair(self):
        x = np.arange(8192) / 8192
        a, b, k, coupling = np.array([0.7, 0.2]), np.array([0.24, -0.1]), 4 * np.pi, 1.3
        charge = k * (a[1] * b[0] - a[0] * b[1])
        s = -np.sqrt((2 * coupling * np.dot(b, b) + k * k * np.dot(a, a) / (8 * coupling)) / (3 * coupling))
        for epsilon in (0.01, 0.005):
            h, dx = exact_constraints(epsilon, x, a, b, 0, k, coupling, s)
            self.assertAlmostEqual(np.mean(dx) / epsilon**2, charge, delta=abs(charge) * 0.002)
            self.assertLess(np.max(abs(h)), abs(charge) * epsilon**2 / 10)
        self.assertGreater(abs(charge), 1)

    def test_radial_oscillator_levels_and_compact_translation_projection(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        coords = np.linspace(-6 / np.sqrt(omega), 6 / np.sqrt(omega), 601)
        step = coords[1] - coords[0]
        xx, yy = np.meshgrid(coords, coords, indexing="ij")
        radius2 = xx**2 + yy**2
        ground = np.sqrt(omega / np.pi) * np.exp(-omega * radius2 / 2)
        for j, phi in ((0, ground), (1, ground * (1 - omega * radius2))):
            lap = (
                phi[2:, 1:-1] + phi[:-2, 1:-1] + phi[1:-1, 2:] + phi[1:-1, :-2]
                - 4 * phi[1:-1, 1:-1]
            ) / step**2
            level = 2 * omega * (2 * j + 1)
            residual = -lap + omega**2 * radius2[1:-1, 1:-1] * phi[1:-1, 1:-1] - level * phi[1:-1, 1:-1]
            self.assertLess(np.sqrt(np.sum(abs(residual)**2) * step**2), 0.005)

        times = np.arange(4096) / 4096
        k = 4 * np.pi
        for m in (-2, -1, 0, 1, 2):
            projection = np.mean(np.exp(-1j * k * m * times))
            self.assertAlmostEqual(abs(projection), float(m == 0), places=12)

    def test_radial_physical_weight_and_clock_phase(self):
        omega = abs(4 * np.pi) / (4 * 1.3)
        levels = 2 * omega * (2 * np.arange(4) + 1)
        a = np.array([0.2 + 0.4j, -0.7, 0.3j, 1.1 - 0.2j])
        weights = 1 / (2 * np.sqrt(levels))
        initial = np.sum(weights * abs(a)**2)
        for tau in (0.1, 0.7, 3.1):
            evolved = a * np.exp(-1j * tau * np.sqrt(levels))
            self.assertAlmostEqual(np.sum(weights * abs(evolved)**2), initial, places=13)


if __name__ == "__main__":
    unittest.main()
