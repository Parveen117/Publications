"""Finite analogue of the full multiplication/translation commutant."""

import unittest

import numpy as np


def finite_joint(phases, n=13, extent=.8, alpha=.2):
    step = extent/(n-1)
    phases = np.asarray(phases, dtype=float)
    link = np.diag(np.exp(-1j*phases*step))
    h = np.ones(2)/np.sqrt(2)
    matter = np.eye(2)-np.outer(h, h)
    out = np.kron(np.eye(n), matter).astype(complex)
    for j in range(n-1):
        left = slice(2*j, 2*j+2)
        right = slice(2*j+2, 2*j+4)
        out[left, left] += alpha*np.eye(2)/step**2
        out[right, right] += alpha*np.eye(2)/step**2
        out[right, left] -= alpha*link/step**2
        out[left, right] -= alpha*link.conj().T/step**2
    return out


class TransportRigidityTest(unittest.TestCase):
    def test_multiplier_and_translation_commutants(self):
        projector = np.diag([1., 0.])
        swap = np.array([[0., 1.], [1., 0.]])
        nonconstant = 1j*np.diag([0., 1.])
        scalar = 1j*.7*np.eye(2)
        self.assertTrue(np.allclose(nonconstant@projector-projector@nonconstant, 0.))
        self.assertGreater(np.linalg.norm(nonconstant@swap-swap@nonconstant), 0.)
        self.assertTrue(np.allclose(scalar@swap-swap@scalar, 0.))

    def test_holonomy_only_transport_lifts_common_vacuum(self):
        nonconstant = finite_joint([0., 1.])
        scalar = finite_joint([.7, .7])
        self.assertGreater(np.linalg.eigvalsh(nonconstant)[0], 1e-8)
        self.assertAlmostEqual(np.linalg.eigvalsh(scalar)[0], 0., places=11)

    def test_scalar_connection_is_shape_phase_only(self):
        n, extent, beta = 13, .8, .7
        coupled = finite_joint([beta, beta], n=n, extent=extent)
        free = finite_joint([0., 0.], n=n, extent=extent)
        frame = np.diag(np.repeat(np.exp(1j*beta*np.linspace(0., extent, n)), 2))
        self.assertTrue(np.allclose(frame@coupled@frame.conj().T, free, atol=1e-12))


if __name__ == "__main__":
    unittest.main()
