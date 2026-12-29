from __future__ import annotations

import inspect
import unittest
from pathlib import Path

from rh_framework.l0_finite_shadow_demand import (
    DATA_PIN,
    PASS,
    build_finite_shadow_report,
)


class L0FiniteShadowDemandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = build_finite_shadow_report(Path("."))

    def test_exact_six_node_report_passes(self) -> None:
        self.assertEqual(self.report["status"], PASS)
        self.assertEqual(len(self.report["per_node"]), 6)
        self.assertTrue(all(self.report["checks"].values()))

    def test_each_node_has_exact_rank_one_threshold_signature(self) -> None:
        for eta, node in self.report["per_node"].items():
            with self.subTest(eta=eta):
                expected = {"negative": 1, "zero": 0, "positive": 4}
                self.assertEqual(node["binary_shadow_inertia"], expected)
                self.assertEqual(node["decimal_shadow_inertia"], expected)
                checks = node["checks"]
                self.assertTrue(
                    checks["binary_determinant_lemma_zero_is_exact"]
                )
                self.assertTrue(
                    checks["decimal_determinant_lemma_zero_is_exact"]
                )
                self.assertTrue(
                    checks["binary_critical_mass_has_one_kernel"]
                )
                self.assertTrue(
                    checks["decimal_critical_mass_has_one_kernel"]
                )
                self.assertTrue(
                    checks["binary_above_mass_is_strictly_positive"]
                )
                self.assertTrue(
                    checks["decimal_above_mass_is_strictly_positive"]
                )
                self.assertTrue(
                    checks[
                        "route_e_engine_reconstructs_original_binary_shadow"
                    ]
                )
                self.assertTrue(
                    checks["route_e_engine_reports_supercritical_scalar"]
                )

    def test_bisection_is_only_a_control_and_contains_exact_price(self) -> None:
        for eta, node in self.report["per_node"].items():
            with self.subTest(eta=eta):
                checks = node["checks"]
                self.assertTrue(
                    checks["bisection_bracket_contains_exact_binary_mass"]
                )
                self.assertTrue(checks["bisection_width_is_below_guard"])

    def test_binary_wall_is_adverse_and_wrong_axis_does_not_heal(self) -> None:
        for eta, node in self.report["per_node"].items():
            with self.subTest(eta=eta):
                self.assertEqual(node["binary_wall_inertia"]["negative"], 1)
                self.assertTrue(
                    node["checks"]["wrong_boundary_axis_does_not_heal"]
                )

    def test_embedding_distinction_is_explicit(self) -> None:
        method = self.report["method"]
        self.assertIn("original float embedding", method["binary_arithmetic"])
        self.assertIn("decimal strings", method["decimal_arithmetic"])
        for node in self.report["per_node"].values():
            self.assertIn("embedding_mass_drift", node)

    def test_data_lineage_is_pinned(self) -> None:
        self.assertEqual(
            DATA_PIN["blob"],
            "bbf024f9f788529d27af6098a4644807108b49c4",
        )
        self.assertTrue(self.report["checks"]["data_operator_commit_pinned"])
        self.assertTrue(self.report["checks"]["data_state_commit_pinned"])

    def test_claim_boundary_keeps_endpoint_open(self) -> None:
        boundary = self.report["claim_boundary"]
        self.assertEqual(boundary["completed_target_j_sigma"], "NOT_IDENTIFIED")
        self.assertEqual(boundary["actual_route_e_source_binding"], "OPEN")
        self.assertEqual(boundary["k0_nonnegative"], "NOT_PROVED")
        self.assertEqual(boundary["riemann_hypothesis"], "OPEN")

    def test_audit_uses_no_float_eigensolver_or_tolerance_decision(self) -> None:
        import rh_framework.l0_finite_shadow_demand as module

        source = inspect.getsource(module).lower()
        self.assertNotIn("import numpy", source)
        self.assertNotIn("import scipy", source)
        self.assertNotIn("eigval", source)
        self.assertNotIn("allclose", source)


if __name__ == "__main__":
    unittest.main()
