"""Run directly with unittest or collect alongside the historical pytest tests."""

import hashlib
import importlib.util
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

CERT = Path(__file__).resolve().parents[1] / "certificates"
spec = importlib.util.spec_from_file_location("actual_deck", CERT / "emkg3_actual_deck.py")
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)
g = d.g
P = (F(1, 3), F(-2, 7), (5, F(1, 7), -3))


class ActualDeck(unittest.TestCase):
    def test_replay(self):
        result = d.payload(d.build_certificate())
        self.assertEqual(result, (CERT / "EMKG3_ACTUAL_DECK_RESULT.json").read_bytes())
        self.assertEqual(hashlib.sha256(result).hexdigest(),
                         (CERT / "EXPECTED_EMKG3_ACTUAL_DECK.sha256").read_text().strip())

    def test_same_start_two_distinct_maps(self):
        u, v, (phi, sigma, k) = P
        t, w, (p, s, j) = g.deck(P, 1)
        self.assertEqual((t, w, p, s, j), (u+5, v, 2, sigma-F(2, 5), k-2))
        old = g.compensated(u, phi, sigma)
        self.assertEqual(g.compensated(t, phi+3, sigma+F(2, 5)), old)
        # Starting at phi=5 avoids a wrap, exposing the full -6 difference.
        a, b = g.compensated(t, p, s)
        self.assertEqual((a-old[0], b-old[1]), (-6, F(-4, 5)))
        self.assertEqual(a % 6, old[0] % 6)
        self.assertEqual(d.compensated(P), (F(26, 5), sigma+F(2, 75), F(-43, 15)))
        self.assertEqual(d.compensated(g.deck(P, 1)), d.compensated(P))

    def test_wrong_plus_pitch_has_positive_defect(self):
        pitch = (d.PITCH[0], d.PITCH[1]+F(1, 4), d.PITCH[2])
        for n in (-1, 0, 1):
            after = d.compensated(g.deck(P, n), pitch)
            self.assertEqual(after[1]-d.compensated(P, pitch)[1], F(5*n, 4))

    def test_negative_strip_and_exact_seam(self):
        _, v, f = P
        for u, r, turns in ((-6, 4, -2), (-5, 0, -1), (-1, 4, -1),
                            (0, 0, 0), (5, 0, 1), (11, 1, 2)):
            self.assertEqual(d.canonical((F(u), v, f)), (r, v, g.rho_power(f, turns)))

    def test_signed_circuits_by_iteration(self):
        u, v, f = P
        for sign, step in ((1, g.rho), (-1, g.rho_inv)):
            acc = f
            for m in range(10):
                self.assertEqual(d.circuit(P, sign*m), (u, v, acc))
                acc = step(acc)
        self.assertEqual(d.circuit(d.circuit(P, -7), 9), d.circuit(P, 2))

    def test_sheet_is_signed_and_unbounded(self):
        for n in (-6, -2, 0, 2, 6):
            phase, scale, sheet = d.check_circuit(P, n, d.check_holonomy(n))
            self.assertEqual((phase, scale, sheet), (0, F(2*n, 5), 2*n))
            self.assertEqual(g.lifted_returns(3, F(0), 2, n), n == 0)
            self.assertTrue(g.lifted_returns(3, F(0), 0, n))

    def test_flat_and_curved_holonomy(self):
        self.assertEqual(d.check_holonomy(-2), [-6, F(-4, 5)])
        a = g.bp({(0, 0): g.P_PHI, (0, 1): F(1)})
        self.assertEqual(g.abelian_curvature(a, {}), {(0, 0): -1})
        for right in (-2, 2):
            self.assertEqual(g.loop_holonomy(a, {}, F(0), F(right), F(-1), F(1)),
                             -2*right)


class Mutations(unittest.TestCase):
    """Alter one behavior at a time in memory. Require the intended failure."""

    def test_positive_fibre_deck(self):
        def positive(point, n):
            u, v, f = point
            return u + n*g.L, v, g.rho_power(f, n)

        with patch.object(g, "deck", positive), self.assertRaisesRegex(AssertionError, "T1 action"):
            d.check_deck(P, 1)

    def test_minus_scale(self):
        original = d.compensated

        def wrong(point):
            a, _, c = original(point)
            return a, g.compensated(point[0], *point[2][:2])[1], c

        with patch.object(d, "compensated", wrong), self.assertRaisesRegex(AssertionError, "plus pitch"):
            d.check_deck(P, 1)

    def test_minus_phase_despite_alias(self):
        original = d.compensated

        def wrong(point, pitch=d.PITCH):
            return original(point, (-pitch[0], *pitch[1:]))

        with patch.object(d, "compensated", wrong):
            self.assertEqual(wrong(g.deck(P, 1)), wrong(P))  # the pin alone is blind
            with self.assertRaisesRegex(AssertionError, "control plus phase"):
                d.check_phase_control()

    def test_extra_phase_period(self):
        original = d.compensated

        def wrong(point, pitch=d.PITCH):
            return original(point, (pitch[0]+F(6, 5), *pitch[1:]))

        with patch.object(d, "compensated", wrong):
            self.assertEqual(wrong(g.deck(P, 1)), wrong(P))
            with self.assertRaisesRegex(AssertionError, "reconstruction"):
                d.check_deck(P, 1)

    def test_sheet_pitch_omitted(self):
        original = d.compensated
        with patch.object(d, "compensated", lambda p: original(p, (*d.PITCH[:2], 0))):
            with self.assertRaisesRegex(AssertionError, "plus pitch"):
                d.check_deck(P, -1)

    def test_truncation_towards_zero(self):
        with patch.object(d, "canonical", lambda p: g.deck(p, -int(p[0]/g.L))):
            with self.assertRaisesRegex(AssertionError, "half-open strip"):
                d.check_deck((F(-1), *P[1:]), 1)

    def test_unsigned_winding(self):
        original = d.circuit
        with patch.object(d, "circuit", lambda p, n: original(p, abs(n))):
            with self.assertRaisesRegex(AssertionError, "signed circuit"):
                d.check_circuit(P, -2, [-6, F(-4, 5)])

    def test_reversed_period(self):
        original = g.bp_int_du
        with patch.object(g, "bp_int_du", lambda *args: -original(*args)):
            with self.assertRaisesRegex(AssertionError, "signed periods"):
                d.check_holonomy(1)

    def test_wrapped_sheet(self):
        original = d.circuit

        def wrapped(point, n):
            u, v, (phi, sigma, k) = original(point, n)
            return u, v, (phi, sigma, k % 6)

        with patch.object(d, "circuit", wrapped):
            with self.assertRaisesRegex(AssertionError, "signed circuit"):
                d.check_circuit(P, 6, [18, F(12, 5)])

    def test_visible_as_full_return(self):
        with patch.object(g, "lifted_returns", lambda a, b, q, n: g.visible_returns(a, n)):
            with self.assertRaisesRegex(AssertionError, "full return"):
                d.check_circuit(P, 2, [6, F(4, 5)])

    def test_ignore_missing_sheet_ledger(self):
        with patch.object(g, "classify_return", lambda *args: "memory_bearing_return"):
            with self.assertRaisesRegex(AssertionError, "missing sheet ledger"):
                d.check_circuit(P, 2, [6, F(4, 5)])

    def test_changed_frozen_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "certificates"
            root.mkdir()
            (root.parent / "tests").mkdir()
            for name in d.PIN:
                (root / name).write_bytes((CERT / name).read_bytes())
            d.verify_files(root)
            name = "EMKG3_RESULT.json"
            (root / name).write_bytes((root / name).read_bytes() + b" ")
            with self.assertRaisesRegex(AssertionError, name):
                d.verify_files(root)


if __name__ == "__main__":
    unittest.main()
