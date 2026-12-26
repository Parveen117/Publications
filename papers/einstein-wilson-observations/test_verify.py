"""Boundary cases, independent identities and rejection tests. Run with -IB."""

import importlib.util
import unittest
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("wilson_check", Path(__file__).with_name("verify.py"))
v = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v)


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = v.generate()

    def test_frozen_bytes(self):
        v.verify(v.CERTIFICATE.read_bytes(), self.record)

    def test_tamper_and_truncation(self):
        raw = v.canonical(self.record)
        for field in (b"81/2", b"13143/62500", b"8/125", b"1096", b"2/250047"):
            self.assertIn(field, raw)
            with self.assertRaises(ValueError):
                v.verify(raw.replace(field, b"0"), self.record)
        for changed in (raw[:-1], raw+raw, b"{}"):
            with self.assertRaises(ValueError):
                v.verify(changed, self.record)

    def test_signed_jet_with_mixed_entries(self):
        jet = tuple(Q(i-4, i+1) for i in range(9))
        self.assertEqual(v.recover(v.readings(jet)), jet)
        # R(u)-R(-u) fixes the acceleration, whereas unsigned readings
        # do not determine the complete jet.
        self.assertEqual(v.readings(jet)[0]-v.readings(jet)[1], 2*jet[0])
        self.assertEqual(v.readings(v.ZERO), v.ZERO)
        with self.assertRaises(ValueError):
            v.recover(v.ZERO[:-1])

    def test_link_and_mesh_fail_closed(self):
        self.assertEqual(v.link_cap(Q(2), Q(0), Q(1), Q(0), Q(0)), 2)
        for angle in (1/v.C_UP, Q(1)):
            with self.assertRaises(ValueError):
                v.link_cap(Q(1), Q(0), Q(1), Q(0), angle)
        for length in (0, -1):
            with self.assertRaises(ValueError):
                v.link_cap(Q(1), Q(0), Q(length), Q(0), Q(0))
        for radius in (1, -1):
            with self.assertRaises(ValueError):
                v.shell_cap(Q(1), Q(radius), Q(5), Q(1))

    def test_angular_error_requires_separate_row_control(self):
        # Nine copies of e1 lose a nonzero jet.
        b = v.basis(9, 1)
        self.assertEqual(v.recover((v.readings(b)[0],)*9), v.ZERO)
        self.assertEqual(v.size2(b), 1)

    def test_free_multipliers_and_continuation_constants(self):
        # Riccati subsolution margin is a(a-1)/beta^2.
        for l, beta in product(range(1, 8), (Q(2), Q(17), Q(400))):
            a = Q(2*l+1, 2)
            f = 1-a/beta
            self.assertEqual(1-2*a*f/beta-f*f-a/beta**2, a*(a-1)/beta**2)
        self.assertEqual(v.gap_window(5, Q(1, 100), Q(1, 1024000)), Q(8, 125))
        for args in ((3, Q(0), Q(1, 4000)), (4, Q(11, 1000), Q(1, 10**9)),
                     (5, Q(1, 100), Q(1, 1023999)), (4, Q(0), Q(0))):
            with self.assertRaises(ValueError):
                v.gap_window(*args)

    def test_noncommuting_resolvent_identity(self):
        # Exact two-mode algebra in T3, independent of any spectral estimate.
        def add(a, b, scale=1):
            return tuple(x+scale*y for x, y in zip(a, b, strict=True))

        def mul(a, b):
            w, x, y, z = a
            r, s, t, u = b
            return (w*r+x*t, w*s+x*u, y*r+z*t, y*s+z*u)

        def inv(a):
            w, x, y, z = a
            return tuple(Q(i)/(w*z-x*y) for i in (z, -x, -y, w))

        eye = (1, 0, 0, 1)
        r, re = (Q(1, 5), 0, 0, Q(1, 13)), (Q(1, 5), 0, 0, Q(1, 11))
        z, pot = (0, -1, -1, 1), (0, 1, 1, 0)
        self.assertNotEqual(mul(re, z), mul(z, re))
        u, ue = inv(add(inv(r), pot, -1)), inv(add(inv(re), z))
        middle = add(add(re, r, -1), mul(mul(re, add(z, pot)), r), -1)
        rhs = mul(mul(inv(add(eye, mul(re, z))), middle), inv(add(eye, mul(pot, r), -1)))
        self.assertEqual(add(ue, u, -1), rhs)

    def test_reversed_plaquette_order(self):
        i, j, k = [v.basis(4, d) for d in (1, 2, 3)]
        self.assertEqual(v.quaternion(i, j), k)
        self.assertEqual(v.quaternion(j, i), v.inv(k))
        self.assertEqual(v.plaquette((i, j, i, j)), -1)
        self.assertEqual(v.plaquette((i, j, j, i)), 1)

    def test_periodic_seam(self):
        cells = v.face((7, 0, 0, 0), 0, 1, (8, 4, 4, 4))
        self.assertIn(((0, 0, 0, 0), 1), cells)
        self.assertIn(((7, 1, 0, 0), 0), cells)

    def test_possibly_stationary_or_null(self):
        with self.assertRaises(ValueError):
            v.quotient((Q(1), Q(1), Q(1)), (Q(1),))
        with self.assertRaises(ValueError):
            v.moments(((Q(3, 2), Q(1)),), 2)
        with self.assertRaises(ValueError):
            v.moments(((Q(0), -1),), 2)
        with self.assertRaises(ValueError):
            v.quotient((Q(1), Q(1, 2)), (Q(1),))

    def test_strict_rejection_is_one_sided(self):
        c = v.moments(((Q(5, 6), Q(1)),), 2)
        h = v.mul((-Q(3, 4), 1), (1, -1))
        bound = v.dot(c, h)/sum(map(abs, h))
        self.assertTrue(v.rejects(c, h, bound/2))
        self.assertFalse(v.rejects(c, h, bound))
        self.assertFalse(v.rejects((1, 1, 1), h, 0))
        with self.assertRaises(ValueError):
            v.rejects(c, h, -1)

    def test_a_visible_band_does_not_bound_the_gap(self):
        # Exact transfer modes with fixed visible weight but an edge tending to 1.
        for d in (10, 100, 10000):
            c = v.moments(((Q(1, 2), Q(1, 2)), (1-Q(1, d), Q(1, 2))), 2)
            self.assertGreater(c[1]-c[2], Q(1, 8))
        with self.assertRaises(ValueError):
            v.band(Q(-1, 100))


if __name__ == "__main__":
    unittest.main(verbosity=2)
