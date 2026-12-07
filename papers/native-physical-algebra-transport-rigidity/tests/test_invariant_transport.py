"""Finite quotient analogue of invariant multiplication and electric heat."""

import unittest

import numpy as np


ELECTRIC = np.array([[1., -1., 0.],
                     [-1., 2., -1.],
                     [0., -1., 1.]])
TRACE = np.array([1., 0., -1.])


def heat(time):
    values, vectors = np.linalg.eigh(ELECTRIC)
    return (vectors*np.exp(-time*values))@vectors.T


def joint(phases, n=9, extent=.7, alpha=.3):
    step = extent/(n-1)
    phases = np.asarray(phases, dtype=float)
    link = np.diag(np.exp(-1j*phases*step))
    out = np.kron(np.eye(n), ELECTRIC).astype(complex)
    for j in range(n-1):
        left, right = slice(3*j, 3*j+3), slice(3*j+3, 3*j+6)
        out[left, left] += alpha*np.eye(3)/step**2
        out[right, right] += alpha*np.eye(3)/step**2
        out[right, left] -= alpha*link/step**2
        out[left, right] -= alpha*link.conj().T/step**2
    return out


class InvariantTransportTest(unittest.TestCase):
    def test_heat_has_unique_constant_fixed_vector(self):
        values = np.linalg.eigvalsh(ELECTRIC)
        self.assertAlmostEqual(values[0], 0., places=12)
        self.assertGreater(values[1], 0.)
        self.assertTrue(np.allclose(heat(.4)@np.ones(3), np.ones(3)))
        self.assertTrue(np.allclose(ELECTRIC@TRACE, TRACE))
        self.assertTrue(np.allclose(heat(.4)@TRACE, np.exp(-.4)*TRACE))

    def test_invariant_multiplier_needs_electric_half(self):
        trace_multiplier = 1j*np.diag(TRACE)
        any_config = np.diag([2., 3., 5.])
        self.assertTrue(np.allclose(trace_multiplier@any_config-any_config@trace_multiplier, 0.))
        self.assertGreater(np.linalg.norm(trace_multiplier@heat(.4)-heat(.4)@trace_multiplier), 0.)
        scalar = 1j*.6*np.eye(3)
        self.assertTrue(np.allclose(scalar@heat(.4)-heat(.4)@scalar, 0.))

    def test_one_sided_transport_lifts_common_vacuum(self):
        self.assertGreater(np.linalg.eigvalsh(joint(TRACE))[0], 1e-8)
        self.assertAlmostEqual(np.linalg.eigvalsh(joint([.6]*3))[0], 0., places=11)


if __name__ == "__main__":
    unittest.main()
