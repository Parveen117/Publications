"""Independent spectral controls for the next ADM bracket coefficient."""

import unittest

import numpy as np


SIZE = 8192
X = np.arange(SIZE) / SIZE
FREQUENCIES = np.fft.fftfreq(SIZE, d=1 / SIZE)
K = 2 * np.pi


def derivative(values):
    return np.fft.ifft(1j * K * FREQUENCIES * np.fft.fft(values)).real


def project(values, band):
    spectrum = np.fft.fft(values)
    spectrum[np.abs(FREQUENCIES) > band] = 0
    return np.fft.ifft(spectrum).real


def bracket_second_order(n, m, u, t, p, r, band):
    def gradients(lapse):
        a = derivative(lapse) * derivative(t)
        b = lapse * (2 * p - 4 * r)
        c = derivative(lapse * derivative(t)) - derivative(derivative(lapse) * u)
        d = lapse * p
        return [project(value, band) for value in (a, b, c, d)]

    an, bn, cn, dn = gradients(n)
    am, bm, cm, dm = gradients(m)
    h2_h2 = np.mean((an * bm - am * bn) / 2 - cn * dm + cm * dn)
    v = n * derivative(m) - m * derivative(n)
    h1_h3 = np.mean(derivative(v) * u * p)
    rhs = np.mean(v * (-p * derivative(u) + 2 * r * derivative(t)))
    return h1_h3 + h2_h2, rhs


class NextOrderFourierBracketControls(unittest.TestCase):
    def test_in_band_constant_shift_missing_double_harmonic(self):
        frequency = 2 * K
        n = u = np.cos(frequency * X)
        m = p = np.sin(frequency * X)
        zero = np.zeros(SIZE)
        projected, rhs = bracket_second_order(n, m, u, zero, p, zero, 2)
        repaired, repaired_rhs = bracket_second_order(n, m, u, zero, p, zero, 4)
        self.assertAlmostEqual(projected, 0, places=10)
        self.assertAlmostEqual(rhs, frequency**2 / 2, places=10)
        self.assertAlmostEqual(repaired, rhs, places=10)
        self.assertAlmostEqual(repaired_rhs, rhs, places=10)

    def test_nonconstant_shift_missing_third_harmonic(self):
        a, momentum = 0.7, -0.4
        n, m = np.cos(2 * K * X), np.cos(K * X)
        t, p = a * np.cos(K * X), momentum * np.cos(2 * K * X)
        zero = np.zeros(SIZE)
        projected, rhs = bracket_second_order(n, m, zero, t, p, zero, 2)
        repaired, repaired_rhs = bracket_second_order(n, m, zero, t, p, zero, 3)
        self.assertAlmostEqual(rhs, 0, places=10)
        self.assertAlmostEqual(projected, -a * momentum * K**2 / 8, places=10)
        self.assertAlmostEqual(repaired, 0, places=10)
        self.assertAlmostEqual(repaired_rhs, 0, places=10)


if __name__ == "__main__":
    unittest.main()
