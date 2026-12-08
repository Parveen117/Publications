"""Exact-diagonal ADM and common-domain commutator controls for QG-H63."""

import unittest

import numpy as np


def exact_smeared_adm(epsilon, x, u, t, p, r, k, coupling):
    c, c1, c2 = np.cos(k * x), -k * np.sin(k * x), -(k**2) * np.cos(k * x)
    a, b = 1 + epsilon * u * c, 1 + epsilon * t * c
    a1, b1, b2 = epsilon * u * c1, epsilon * t * c1, epsilon * t * c2
    assert min(a.min(), b.min()) > 0
    root = np.sqrt(a) * b
    scalar_density = -2 * b2 / np.sqrt(a) + b1**2 / (2 * np.sqrt(a) * b) + a1 * b1 / (a**1.5)
    momentum_x = epsilon * p * c
    momentum_yz = epsilon * r * c
    kinetic = 2 * coupling / root * (
        (a * momentum_x)**2 + 2 * (b * momentum_yz)**2
        - (a * momentum_x + 2 * b * momentum_yz)**2 / 2
    )
    h = kinetic - scalar_density / (2 * coupling)
    # D_x = pi^{ij} partial_x q_ij - 2 partial_x(q_xx pi^{xx}).
    d_x = momentum_x * a1 + 2 * momentum_yz * b1 - 2 * (a1 * momentum_x + a * epsilon * p * c1)
    v_x = c1 / a  # q^{xx}(N M' - M N') with N=1, M=cos(kx).
    return np.mean(h), np.mean(c * h), np.mean(v_x * d_x)


def difference_operators(psi, u, t, step, coupling, k, hbar=1, mixed=True):
    d2u = (psi[2:, 1:-1] - 2 * psi[1:-1, 1:-1] + psi[:-2, 1:-1]) / step**2
    cross = (
        psi[2:, 2:] - psi[2:, :-2] - psi[:-2, 2:] + psi[:-2, :-2]
    ) / (4 * step**2)
    h0 = -2 * coupling * hbar**2 * d2u - k * k * t[1:-1, 1:-1]**2 * psi[1:-1, 1:-1] / (8 * coupling)
    if mixed:
        h0 = h0 + 4 * coupling * hbar**2 * cross
    return h0


class LeadingQuantumADMControls(unittest.TestCase):
    def test_exact_adm_coefficients_and_nonzero_full_bracket(self):
        x = np.arange(16384) / 16384
        u, t, p, r, k, coupling = 0.3, 0.6, 0.4, -0.2, 4 * np.pi, 1.2
        h0_expected = coupling * (p * p / 2 - 2 * p * r) - k * k * t * t / (8 * coupling)
        hk_expected = -k * k * t / (2 * coupling)
        d_expected = -k * k * p
        for epsilon in (0.01, 0.005):
            h0, hk, d = exact_smeared_adm(epsilon, x, u, t, p, r, k, coupling)
            self.assertAlmostEqual(h0 / epsilon**2, h0_expected, delta=abs(h0_expected) * 0.002)
            self.assertAlmostEqual(hk / epsilon, hk_expected, delta=abs(hk_expected) * 0.002)
            self.assertAlmostEqual(d / epsilon, d_expected, delta=abs(d_expected) * 0.002)
        self.assertGreater(abs(d_expected), 1)

    def test_nonzero_quantum_commutator_and_mixed_term_negative_control(self):
        coupling, k, hbar = 1.2, 4 * np.pi, 0.7
        errors = []
        for subdivisions in (100, 200, 400):
            coords = np.linspace(-2, 2, subdivisions + 1)
            step = coords[1] - coords[0]
            u, t = np.meshgrid(coords, coords, indexing="ij")
            psi = np.exp(-0.4 * u**2 - 0.7 * t**2 + 1j * (0.3 * u - 0.2 * t))
            hk_psi = -k * k * t * psi / (2 * coupling)
            h0_hk = difference_operators(hk_psi, u, t, step, coupling, k, hbar)
            h0 = difference_operators(psi, u, t, step, coupling, k, hbar)
            comm = h0_hk + k * k * t[1:-1, 1:-1] * h0 / (2 * coupling)
            du = (psi[2:, 1:-1] - psi[:-2, 1:-1]) / (2 * step)
            expected = -2 * hbar**2 * k * k * du
            center = (abs(u[1:-1, 1:-1]) < 1) & (abs(t[1:-1, 1:-1]) < 1)
            errors.append(np.sqrt(np.mean(abs(comm[center] - expected[center])**2)))
            self.assertGreater(np.sqrt(np.mean(abs(expected[center])**2)), 1)

            stripped_h0_hk = difference_operators(hk_psi, u, t, step, coupling, k, hbar, mixed=False)
            stripped_h0 = difference_operators(psi, u, t, step, coupling, k, hbar, mixed=False)
            stripped_comm = stripped_h0_hk + k * k * t[1:-1, 1:-1] * stripped_h0 / (2 * coupling)
            self.assertLess(np.sqrt(np.mean(abs(stripped_comm[center])**2)), 1e-9)
        self.assertLess(errors[1], errors[0] / 3.8)
        self.assertLess(errors[2], errors[1] / 3.8)
        self.assertLess(errors[2], 0.005)


if __name__ == "__main__":
    unittest.main()
