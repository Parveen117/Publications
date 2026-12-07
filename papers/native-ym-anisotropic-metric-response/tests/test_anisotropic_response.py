"""Finite analog of electric/magnetic anisotropy and entanglement tangent."""

import unittest

import numpy as np


def family(theta, t):
    # Vacuum, 13 plaquette mode, 23 plaquette mode; each mode has L_E=3.
    l1 = np.diag([0., 1.5, 0.])
    l2 = np.diag([0., 0., 1.5])
    l3 = np.diag([0., 1.5, 1.5])
    w13 = np.array([[0., 0.5, 0.], [0.5, 0., 0.], [0., 0., 0.]])
    w23 = np.array([[0., 0., 0.5], [0., 0., 0.], [0.5, 0., 0.]])
    a = np.exp(2*t)*l1+np.exp(-2*t)*l2+l3
    a -= theta*(np.exp(-2*t)*w13+np.exp(2*t)*w23)
    energy = np.linalg.eigvalsh(a)[0]
    return a-energy*np.eye(3), l1, l2, w13, w23


def entropy(state):
    amplitudes = state.reshape(3, 2)
    rho = amplitudes.conj().T @ amplitudes
    return float(1-np.trace(rho@rho).real)


class AnisotropyTest(unittest.TestCase):
    def test_tangent_and_register_entropy(self):
        theta, omega = 0.05, 0.5  # enlarged toy coupling, not YM82 certification
        k0, l1, l2, w13, w23 = family(theta, 0.)
        energies, vectors = np.linalg.eigh(k0)
        h = vectors[:, 0]
        derivative = 2*(l1-l2)+2*theta*(w13-w23)
        eta = derivative @ h
        self.assertAlmostEqual(np.vdot(h, eta), 0., places=12)
        self.assertGreater(np.linalg.norm(eta), 0.01)
        r_eta = np.linalg.solve(k0+2*omega*np.eye(3), eta)
        coefficient = 0.5*np.vdot(r_eta, r_eta).real
        sx = np.array([[0., 1.], [1., 0.]])
        for t in [0.01, 0.02]:
            kp, *_ = family(theta, t)
            total = (np.kron(k0, np.diag([1., 0.]))
                     +np.kron(kp, np.diag([0., 1.]))
                     +omega*np.kron(np.eye(3), np.eye(2)-sx))
            values, states = np.linalg.eigh(total)
            self.assertGreater(values[1]-values[0], 0)
            self.assertGreater(entropy(states[:, 0]), 0)
            self.assertAlmostEqual(entropy(states[:, 0])/t**2,
                                   coefficient, delta=0.02*coefficient)

    def test_zero_plaquette_source_is_product(self):
        sx = np.array([[0., 1.], [1., 0.]])
        for t in [0., 0.1]:
            kp, *_ = family(0., t)
            k0, *_ = family(0., 0.)
            total = (np.kron(k0, np.diag([1., 0.]))
                     +np.kron(kp, np.diag([0., 1.]))
                     +0.5*np.kron(np.eye(3), np.eye(2)-sx))
            _, states = np.linalg.eigh(total)
            self.assertAlmostEqual(entropy(states[:, 0]), 0, places=12)

    def test_mixed_susceptibility_one_mode_per_orientation(self):
        omega = 0.5
        # The two normalized modes each carry a Haar-motivated W amplitude
        # 1/2, so the toy's D norm squared is 1/2 (one plaquette per plane).
        for theta in [0.01, 0.005]:
            k0, l1, l2, w13, w23 = family(theta, 0.)
            _, vectors = np.linalg.eigh(k0)
            tangent = (2*(l1-l2)+2*theta*(w13-w23))@vectors[:, 0]
            response = np.linalg.solve(k0+2*omega*np.eye(3), tangent)
            coefficient = 0.5*np.vdot(response, response).real/theta**2
            self.assertAlmostEqual(coefficient, 9/(4*(3+2*omega)**2),
                                   delta=0.04)


if __name__ == "__main__":
    unittest.main()
