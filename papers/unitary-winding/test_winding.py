"""Regression and tamper checks. Run with python3.12 -IB test_winding.py."""

import importlib.util
import unittest
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path

FILE = Path(__file__).resolve().with_name("verify_winding.py")
SPEC = importlib.util.spec_from_file_location("winding_replay", FILE)
w = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(w)


class WindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = w.generate()

    def test_frozen_certificate(self):
        w.verify(w.CERTIFICATE.read_bytes(), self.result)

    def test_reject_changed_or_incomplete_evidence(self):
        good = w.canonical(self.result)
        for old, new in [(b"1049/200", b"1089/200"), (b"3610", b"0"),
                         (b"5/13", b"5/9"), (b"7225", b"7224"), (b"756", b"756.0")]:
            bad = good.replace(old, new)
            self.assertNotEqual(good, bad)
            with self.assertRaisesRegex(ValueError, "certificate bytes"):
                w.verify(bad, self.result)
        for bad in (good[:-1], b"{}", good+good):
            with self.assertRaises(ValueError):
                w.verify(bad, self.result)

    def test_negative_sectors_and_ties(self):
        x = (Q(-1), Q(1), Q(0))
        self.assertEqual(w.sector_counts(x, -1), (-1, 0, 0))
        self.assertEqual(w.sector_counts(x, -4), (-2, -1, -1))
        self.assertEqual(w.sector_counts((1, 1, 0), 1), (1, 0, 0))
        self.assertEqual(w.minimum((1, 1), 4)[0], w.minimum((-1, 1), 4)[0])
        self.assertEqual(w.minimum((1, 1), 4)[0], 2)

    def test_u3_all_permutations_and_reversal(self):
        for order in permutations((Q(2, 5), Q(9, 20), Q(7, 20))):
            for sign in (-1, 1):
                x = tuple(sign*t for t in order)
                value, k, y = w.minimum(x, 4)
                self.assertEqual(value, Q(1049, 200))
                self.assertEqual(k, tuple(sign*int(t == Q(9, 20)) for t in order))
                self.assertEqual(y, w.shifted(x, k))

    def test_radius_cut_and_almost_degenerate(self):
        self.assertEqual(w.radius(1, "-99/100"), 1)
        self.assertEqual(w.radius(3, 0), 1)
        self.assertEqual(w.radius(10, 4), Q(5, 41))
        for c in (Q(-333, 1000), Q(4)):
            r = w.radius(3, c)
            for delta in (Q(-1, 10**7), Q(0), Q(1, 10**7)):
                t = r + delta
                s = -t if c < 0 else t
                x = (t, s, s)
                best = w.minimum(x, c)[0]
                self.assertEqual(best == w.quadratic(x, c), delta <= 0)
                if not delta:
                    self.assertEqual(best, w.quadratic((t-2, s, s), c))

    def test_directed_controls(self):
        self.assertEqual(w.face_gauge(Q(1), Q(1, 4)), Q(9, 8))
        self.assertEqual(w.face_gauge(Q(-1), Q(1, 4)), Q(9, 8))
        self.assertEqual(w.face_gauge(Q(-1), Q(-1, 4)), 1)

    def test_invalid_domain(self):
        for x, c in [((), 0), ((0, 0), "-1/2"), ((0, 0), -1),
                     (("101/100",), 0), ((-2,), 4)]:
            with self.assertRaises(ValueError):
                w.minimum(x, c)
        for bad in (0.5, True):
            with self.assertRaises(TypeError):
                w.minimum((bad,), 4)
        with self.assertRaises(ValueError):
            w.radius(0, 4)
        with self.assertRaises(ValueError):
            w.sector_counts((0,), Q(1, 2))


if __name__ == "__main__":
    unittest.main()
