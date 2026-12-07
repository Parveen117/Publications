"""Finite Gaussian affinity and block-sector coherence witnesses for QG-H29."""

import math
import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss


class SectorCoherenceTest(unittest.TestCase):
    def test_finite_gaussian_overlap_and_phase_quadratures(self):
        nodes, weights = hermgauss(80)
        z = math.sqrt(2)*nodes
        weights /= math.sqrt(math.pi)
        factors = []
        for lam in [1.2, 0.9, 1.07]:
            # Under N(0,lam), x=sqrt(lam) z and r=dN(0,1)/dN(0,lam).
            root_likelihood = lam**0.25*np.exp(-(lam-1)*z*z/4)
            factor = float(np.dot(weights, root_likelihood))
            self.assertAlmostEqual(factor,
                                   math.sqrt(2*math.sqrt(lam)/(1+lam)),
                                   places=12)
            factors.append(factor)
        affinity = math.prod(factors)
        self.assertGreater(affinity, 0)
        self.assertLess(affinity, 1)
        sine = math.sqrt(1-affinity**2)
        v = np.array([[affinity, -sine], [sine, affinity]], dtype=complex)
        zero = np.zeros((2, 2), dtype=complex)
        identity = np.eye(2, dtype=complex)
        sx = np.block([[zero, v.conj().T], [v, zero]])
        sy = np.block([[zero, -1j*v.conj().T], [1j*v, zero]])
        sz = np.block([[identity, zero], [zero, -identity]])
        np.testing.assert_allclose(sx@sx, np.eye(4), atol=1e-14)
        np.testing.assert_allclose(sy@sy, np.eye(4), atol=1e-14)
        np.testing.assert_allclose(sx@sy, 1j*sz, atol=1e-14)
        p, phase = 0.31, 0.7
        state = np.array([math.sqrt(1-p), 0.,
                          math.sqrt(p)*np.exp(1j*phase), 0.], dtype=complex)
        visibility = 2*math.sqrt(p*(1-p))*affinity
        self.assertAlmostEqual(float(np.vdot(state, sx@state).real),
                               visibility*math.cos(phase), places=12)
        self.assertAlmostEqual(float(np.vdot(state, sy@state).real),
                               visibility*math.sin(phase), places=12)
        self.assertAlmostEqual(float(np.vdot(state, sz@state).real),
                               1-2*p, places=12)
        mixture = np.diag([1-p, 0., p, 0.])
        self.assertAlmostEqual(float(np.trace(mixture@sx).real), 0, places=12)
        self.assertAlmostEqual(float(np.trace(mixture@sy).real), 0, places=12)

    def test_frame_covariance_of_off_diagonal_comparison(self):
        a, b, c = 0.3, -0.4, 0.6
        rot = lambda t: np.array([[math.cos(t), -math.sin(t)],
                                  [math.sin(t), math.cos(t)]])
        v, u0, u1 = rot(a), rot(b), rot(c)
        zero = np.zeros((2, 2))
        sx = np.block([[zero, v.T], [v, zero]])
        full_u = np.block([[u0, zero], [zero, u1]])
        vf = u1@v@u0.T
        sxf = np.block([[zero, vf.T], [vf, zero]])
        np.testing.assert_allclose(sxf, full_u@sx@full_u.T, atol=1e-14)


if __name__ == "__main__":
    unittest.main()
