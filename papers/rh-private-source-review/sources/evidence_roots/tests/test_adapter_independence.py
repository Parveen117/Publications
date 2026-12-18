from __future__ import annotations

import unittest

from rh_framework.adapter_independence import (
    EvidenceBinding,
    FAIL,
    PASS,
    beta_from_overlap_gram,
    evaluate_adapter_independence,
)


def binding(root: str, *, kind: str = "EXECUTABLE") -> EvidenceBinding:
    return EvidenceBinding(root, kind, f"binding:{root}")


class GenericAdapterIndependenceTests(unittest.TestCase):
    def test_exact_root_overlap_and_fractional_beta(self) -> None:
        order = ("a", "b", "c")
        slots = {
            "a": ("a_private", "a_shared"),
            "b": ("b_private", "b_shared"),
            "c": ("c_private_1", "c_private_2"),
        }
        registry = {
            "a_private": binding("a_private"),
            "a_shared": binding("ab_root"),
            "b_private": binding("b_private"),
            "b_shared": binding("ab_root"),
            "c_private_1": binding("c_private_1"),
            "c_private_2": binding("c_private_2"),
        }
        report = evaluate_adapter_independence(
            adapter_name="three-channel fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            declared_overlaps={("a", "b"): {"ab_root"}},
            expected_root_counts=2,
        )
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["overlap"]["gram"], [[2, 1, 0], [1, 2, 0], [0, 0, 2]])
        self.assertEqual(report["overlap"]["beta"], "1/2")
        self.assertEqual(report["overlap"]["reserve"], "1/2")

    def test_variable_denominators_are_not_forced_to_fifths(self) -> None:
        order = ("small", "large")
        slots = {
            "small": ("s1", "s2", "s_shared"),
            "large": ("l1", "l2", "l3", "l4", "l_shared"),
        }
        registry = {
            "s1": binding("s1"),
            "s2": binding("s2"),
            "s_shared": binding("common"),
            "l1": binding("l1"),
            "l2": binding("l2"),
            "l3": binding("l3"),
            "l4": binding("l4"),
            "l_shared": binding("common"),
        }
        report = evaluate_adapter_independence(
            adapter_name="variable denominator fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            declared_overlaps={("small", "large"): {"common"}},
            expected_root_counts={"small": 3, "large": 5},
        )
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["overlap"]["row_burdens"], {"small": "1/3", "large": "1/5"})
        self.assertEqual(report["overlap"]["beta"], "1/3")

    def test_slot_rename_cannot_hide_same_canonical_root(self) -> None:
        order = ("left", "right")
        slots = {
            "left": ("left_local_name", "left_private"),
            "right": ("right_local_name", "right_private"),
        }
        registry = {
            "left_local_name": binding("same_artifact"),
            "left_private": binding("left_private"),
            "right_local_name": binding("same_artifact"),
            "right_private": binding("right_private"),
        }
        report = evaluate_adapter_independence(
            adapter_name="alias fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            declared_overlaps={("left", "right"): {"same_artifact"}},
            expected_root_counts=2,
        )
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["overlap"]["beta"], "1/2")

    def test_duplicate_root_inside_channel_is_denominator_padding(self) -> None:
        order = ("left", "right")
        slots = {
            "left": ("left_1", "left_alias"),
            "right": ("right_1",),
        }
        registry = {
            "left_1": binding("same_left_root"),
            "left_alias": binding("same_left_root"),
            "right_1": binding("right_root"),
        }
        report = evaluate_adapter_independence(
            adapter_name="padding fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            expected_root_counts={"left": 1, "right": 1},
        )
        self.assertEqual(report["status"], FAIL)
        self.assertFalse(
            report["checks"]["no_channel_pads_denominator_with_root_aliases"]
        )

    def test_undeclared_overlap_fails_even_when_beta_is_below_one(self) -> None:
        order = ("left", "right")
        slots = {"left": ("l", "s1"), "right": ("r", "s2")}
        registry = {
            "l": binding("left"),
            "r": binding("right"),
            "s1": binding("shared"),
            "s2": binding("shared"),
        }
        report = evaluate_adapter_independence(
            adapter_name="undeclared edge fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            declared_overlaps={},
            expected_root_counts=2,
        )
        self.assertEqual(report["overlap"]["beta"], "1/2")
        self.assertEqual(report["status"], FAIL)
        self.assertFalse(report["checks"]["declared_overlap_graph_is_exact"])

    def test_genuinely_disjoint_graph_can_lawfully_have_zero_beta(self) -> None:
        order = ("left", "right")
        slots = {"left": ("l1", "l2"), "right": ("r1", "r2")}
        registry = {
            "l1": binding("l1"),
            "l2": binding("l2"),
            "r1": binding("r1"),
            "r2": binding("r2"),
        }
        report = evaluate_adapter_independence(
            adapter_name="disjoint fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            expected_root_counts=2,
        )
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["overlap"]["beta"], "0")
        self.assertEqual(report["overlap"]["reserve"], "1")

    def test_beta_at_one_is_rejected(self) -> None:
        gram = ((1, 1), (1, 1))
        self.assertEqual(beta_from_overlap_gram(gram), 1)
        order = ("left", "right")
        slots = {"left": ("l",), "right": ("r",)}
        registry = {"l": binding("same"), "r": binding("same")}
        report = evaluate_adapter_independence(
            adapter_name="fully coupled fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            declared_overlaps={("left", "right"): {"same"}},
            expected_root_counts=1,
        )
        self.assertEqual(report["status"], FAIL)
        self.assertFalse(report["checks"]["strict_beta_is_below_one"])

    def test_report_hash_is_deterministic(self) -> None:
        order = ("a", "b")
        slots = {"a": ("a1",), "b": ("b1",)}
        registry = {"a1": binding("a"), "b1": binding("b")}
        first = evaluate_adapter_independence(
            adapter_name="hash fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            expected_root_counts=1,
        )
        second = evaluate_adapter_independence(
            adapter_name="hash fixture",
            channel_order=order,
            channel_slots=slots,
            evidence_registry=registry,
            expected_root_counts=1,
        )
        self.assertEqual(first["certificate_sha256"], second["certificate_sha256"])


if __name__ == "__main__":
    unittest.main()
