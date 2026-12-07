"""Finite SU(2) matrix and quadratic-form identities for QG-H38."""

import unittest

import numpy as np


PAULI = np.array([[[0, 1], [1, 0]],
                  [[0, -1j], [1j, 0]],
                  [[1, 0], [0, -1]]], dtype=complex)


def su2(a, vector):
    values = np.array([a, *vector], dtype=float)
    values /= np.linalg.norm(values)
    return values[0]*np.eye(2)+1j*np.einsum("a,aij->ij", values[1:], PAULI)


def flux(unitary):
    return (unitary-unitary.conj().T)/(2j)


def magnetic_potential(loops, metric, strength):
    b = [flux(u) for u in loops]
    gram = np.array([[np.trace(x@y).real/2 for y in b] for x in b])
    return strength*np.sum(metric*gram)


class FullTensorTest(unittest.TestCase):
    def test_common_root_gauge_invariance_and_quadratic_base(self):
        loops = [su2(1., [0.3, 0.2, -0.1]),
                 su2(0.8, [-0.2, 0.4, 0.3]),
                 su2(0.9, [0.2, -0.1, 0.5])]
        transform = su2(0.4, [0.3, 0.5, -0.2])
        metric = np.array([[1.2, 0.2, 0.05],
                           [0.2, 1.5, -0.1],
                           [0.05, -0.1, 0.8]])
        self.assertGreater(np.linalg.eigvalsh(metric)[0], 0)
        strength = 1/8000
        value = magnetic_potential(loops, metric, strength)
        transformed = [transform@u@transform.conj().T for u in loops]
        self.assertGreater(value, 0)
        self.assertAlmostEqual(value,
                               magnetic_potential(transformed, metric,
                                                  strength), places=14)
        isotropic = magnetic_potential(loops, np.eye(3), strength)
        wilson = [np.trace(u).real/2 for u in loops]
        self.assertAlmostEqual(isotropic,
                               strength*sum(1-w*w for w in wilson),
                               places=14)
        self.assertLess(strength, 1/4000)

    def test_electric_form_spd_bounds_and_color_rotation(self):
        metric = np.array([[1.2, 0.2, 0.05],
                           [0.2, 1.5, -0.1],
                           [0.05, -0.1, 0.8]])
        values = np.linalg.eigvalsh(metric)
        vectors = np.array([[1+1j, 2-1j, 0.4],
                            [-1j, 0.3, 1.5j],
                            [2., -0.2j, 0.7+0.1j]])
        energy = sum(np.vdot(vectors[:, a], metric@vectors[:, a]).real
                     for a in range(3))
        norm = np.sum(abs(vectors)**2)
        self.assertGreaterEqual(energy, values[0]*norm-1e-12)
        self.assertLessEqual(energy, values[-1]*norm+1e-12)
        rotation = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])
        rotated = vectors@rotation.T
        rotated_energy = sum(np.vdot(rotated[:, a], metric@rotated[:, a]).real
                             for a in range(3))
        self.assertAlmostEqual(energy, rotated_energy, places=12)

    def test_quadratic_vacuum_metric_tangent_and_entropy(self):
        # One spin-one Y mode per magnetic orientation. The toy theta is
        # enlarged for numerical precision; it is not a YM82 gap certificate.
        theta, omega = 0.05, 0.5
        l1 = np.diag([0., 4., 0.])
        l2 = np.diag([0., 0., 4.])
        l3 = np.diag([0., 4., 4.])
        y13 = np.array([[0., 0.25, 0.],
                        [0.25, 0., 0.],
                        [0., 0., 0.]])
        y23 = np.array([[0., 0., 0.25],
                        [0., 0., 0.],
                        [0.25, 0., 0.]])

        def k(t):
            a = (np.exp(2*t)*l1+np.exp(-2*t)*l2+l3
                 -theta*(np.exp(-2*t)*y13+np.exp(2*t)*y23))
            return a-np.linalg.eigvalsh(a)[0]*np.eye(3)

        base = k(0.)
        _, vectors = np.linalg.eigh(base)
        h = vectors[:, 0]
        eta = (2*(l1-l2)+2*theta*(y13-y23))@h
        self.assertAlmostEqual(np.vdot(h, eta), 0, places=12)
        self.assertGreater(np.linalg.norm(eta), 0)
        response = np.linalg.solve(base+2*omega*np.eye(3), eta)
        coefficient = 0.5*np.vdot(response, response).real
        sx = np.array([[0., 1.], [1., 0.]])
        for t in [0.01, 0.02]:
            total = (np.kron(base, np.diag([1., 0.]))
                     +np.kron(k(t), np.diag([0., 1.]))
                     +omega*np.kron(np.eye(3), np.eye(2)-sx))
            values, states = np.linalg.eigh(total)
            self.assertGreater(values[1]-values[0], 0)
            amplitudes = states[:, 0].reshape(3, 2)
            reduced = amplitudes.conj().T@amplitudes
            entropy = 1-np.trace(reduced@reduced).real
            self.assertGreater(entropy, 0)
            self.assertAlmostEqual(entropy/t**2, coefficient,
                                   delta=0.05*coefficient)

        # One Y per plane has ||D_Y||²=1/8 in this finite analog.
        self.assertAlmostEqual(coefficient/theta**2,
                               9/(16*(8+2*omega)**2), delta=0.001)


if __name__ == "__main__":
    unittest.main()
