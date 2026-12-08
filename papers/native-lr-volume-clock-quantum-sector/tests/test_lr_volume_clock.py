"""Finite nonzero-cosmological-term checks of the LR/H25/MG adapter."""

import math
import unittest

import mpmath as mp
import numpy as np


class FiniteLRVolumeClockControls(unittest.TestCase):
    def test_lapse_potential_and_expanding_einstein_constraint(self):
        coupling, ell, tau, lapse = 1.4, 2.3, 0.7, 1.2
        lam = 3 / ell**2  # LR sigma_C=-1 with positive coupling
        a = math.sqrt(1.5)
        v = lam / (2 * coupling**2)
        F = math.exp(a * tau / 2) / (4 * coupling)
        self.assertAlmostEqual(8 * lam * F**2, v * math.exp(a * tau))

        k = np.array([0.7, -0.4])
        h = math.sqrt(np.dot(k, k) + v * math.exp(a * tau))
        p0 = -h
        self.assertAlmostEqual(-p0**2 + np.dot(k, k) + 8 * lam * F**2, 0)
        dQ0 = -lapse * p0 / F
        dQ1, dQ2 = lapse * k / F
        dsigma = dQ0 / math.sqrt(6)
        du = (dQ1 / math.sqrt(2) + dQ2 / math.sqrt(6)) / 2
        dv = (-dQ1 / math.sqrt(2) + dQ2 / math.sqrt(6)) / 2
        rates = np.array([dsigma + 2 * du, dsigma + 2 * dv, dsigma - 2 * du - 2 * dv])
        extrinsic_contraction = (np.dot(rates, rates) - sum(rates) ** 2) / (4 * lapse**2)
        self.assertAlmostEqual(extrinsic_contraction, -2 * lam, places=12)
        self.assertGreater(dQ0, 0)
        self.assertAlmostEqual(np.dot(k, k) / h**2, np.dot(k / h, k / h))
        self.assertLess(np.dot(k / h, k / h), 1)

    def test_exact_bessel_mode_solves_direct_constraint_and_has_positive_current(self):
        mp.mp.dps = 45
        a, v, K = mp.sqrt(mp.mpf(3) / 2), mp.mpf('0.3'), mp.mpf('0.8')
        nu = 2 * K / a

        def mode(t):
            z = 2 * mp.sqrt(v) * mp.exp(a * t / 2) / a
            return mp.gamma(1 - 1j * nu) * (mp.sqrt(v) / a) ** (1j * nu) * mp.besselj(-1j * nu, z) / mp.sqrt(2 * K)

        for t in (mp.mpf('-2'), mp.mpf('0'), mp.mpf('1.4')):
            value, derivative = mode(t), mp.diff(mode, t)
            residual = mp.diff(mode, t, 2) + (K**2 + v * mp.exp(a * t)) * value
            current = 1j * (mp.conj(value) * derivative - mp.conj(derivative) * value)
            self.assertLess(abs(residual), mp.mpf('1e-35'))
            self.assertLess(abs(current - 1), mp.mpf('1e-35'))

        early = mp.mpf('-20')
        plane_wave = mp.exp(-1j * K * early) / mp.sqrt(2 * K)
        self.assertLess(abs(mode(early) / plane_wave - 1), mp.mpf('1e-9'))

    def test_reduced_phase_is_exact_and_has_nonzero_wdw_residual(self):
        mp.mp.dps = 40
        a, v, K = mp.sqrt(mp.mpf(3) / 2), mp.mpf('0.4'), mp.mpf('0.7')
        start, end = mp.mpf('-0.5'), mp.mpf('1.2')

        def h(t):
            return mp.sqrt(K**2 + v * mp.exp(a * t))

        def phase_primitive(t):
            w = h(t)
            return 2 * w / a + K * mp.log((w - K) / (w + K)) / a

        phase = phase_primitive(end) - phase_primitive(start)
        self.assertLess(abs(phase - mp.quad(h, [start, end])), mp.mpf('1e-35'))
        self.assertLess(abs(mp.diff(phase_primitive, end) - h(end)), mp.mpf('1e-35'))
        # A solution of i A'=h A misses the direct second-order constraint
        # by -i h' A. This nonzero residual distinguishes the quantizations.
        hprime = a * v * mp.exp(a * end) / (2 * h(end))
        reduced_mode = mp.exp(-1j * phase)
        def reduced_solution(t):
            return mp.exp(-1j * (phase_primitive(t) - phase_primitive(start)))

        direct_residual = mp.diff(reduced_solution, end, 2) + h(end) ** 2 * reduced_mode
        self.assertLess(abs(direct_residual + 1j * hprime * reduced_mode), mp.mpf('1e-35'))
        self.assertGreater(abs(direct_residual), mp.mpf('0.1'))
        self.assertLess(abs(reduced_mode) - 1, mp.mpf('1e-35'))


if __name__ == '__main__':
    unittest.main()
