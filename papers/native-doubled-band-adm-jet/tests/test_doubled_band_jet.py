"""Spectral controls for sharp canonical tangent-mode completion."""

import unittest

import numpy as np


SIZE = 8192
X = np.arange(SIZE) / SIZE
F = np.fft.fftfreq(SIZE, d=1 / SIZE)
K = 2 * np.pi


def dx(a):
    return np.fft.ifft(1j * K * F * np.fft.fft(a)).real


def cut(a, band):
    modes = np.fft.fft(a)
    modes[abs(F) > band] = 0
    return np.fft.ifft(modes).real


def next_bracket(n, m, u, t, p, r, band):
    def gradients(lapse):
        a = dx(lapse) * dx(t)
        b = lapse * (2 * p - 4 * r)
        c = dx(lapse * dx(t)) - dx(dx(lapse) * u)
        d = lapse * p
        return tuple(cut(z, band) for z in (a, b, c, d))

    an, bn, cn, dn = gradients(n)
    am, bm, cm, dm = gradients(m)
    h2 = np.mean((an * bm - am * bn) / 2 - cn * dm + cm * dn)
    v = n * dx(m) - m * dx(n)
    h13 = np.mean(dx(v) * u * p)
    rhs = np.mean(v * (-p * dx(u) + 2 * r * dx(t)))
    return h2 + h13, rhs


class DoubledBandJetControls(unittest.TestCase):
    def test_all_pairs_at_a_multimode_base_datum(self):
        rng = np.random.default_rng(719)

        def band_field():
            coeffs = rng.normal(size=(3, 2))
            return sum(
                coeffs[j - 1, 0] * np.cos(j * K * X)
                + coeffs[j - 1, 1] * np.sin(j * K * X)
                for j in range(1, 4)
            )

        u, t, p, r = (band_field() for _ in range(4))
        lapses = (np.ones(SIZE), np.cos(K * X), np.sin(2 * K * X), np.cos(3 * K * X))
        for n in lapses:
            for m in lapses:
                projected, rhs = next_bracket(n, m, u, t, p, r, 6)
                self.assertAlmostEqual(projected, rhs, places=8)

    def test_every_smaller_contiguous_band_fails_top_frequency(self):
        zero = np.zeros(SIZE)
        for j in (2, 3):
            ell = K * j
            n = u = np.cos(ell * X)
            m = p = np.sin(ell * X)
            for band in range(j, 2 * j):
                projected, rhs = next_bracket(n, m, u, zero, p, zero, band)
                self.assertAlmostEqual(projected, 0, places=8)
                self.assertAlmostEqual(rhs, ell**2 / 2, places=8)
            completed, rhs = next_bracket(n, m, u, zero, p, zero, 2 * j)
            self.assertAlmostEqual(completed, rhs, places=8)


if __name__ == "__main__":
    unittest.main()
