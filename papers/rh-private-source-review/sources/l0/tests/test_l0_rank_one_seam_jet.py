from __future__ import annotations

import inspect
import unittest
from fractions import Fraction

from rh_framework.d03_compact_seam_integer import (
    Cut,
    cut_matmul,
    real_matrix,
)
from rh_framework.l0_rank_one_seam_jet import (
    PASS,
    SOURCE_PIN,
    _column,
    cut_is_zero,
    cut_row,
    endpoint_gap,
    exact_report,
    fixture_packet,
    fixture_report,
    seam_jet_scalar,
    threshold_kernel_vector,
)


class L0RankOneSeamJetSchurTests(unittest.TestCase):
    def test_subcritical_fixture_is_positive(self) -> None:
        report = fixture_report("subcritical")
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["scalar_obstruction"], "1/2")
        self.assertEqual(
            report["endpoint_gap_inertia"],
            {"negative": 0, "zero": 0, "positive": 5},
        )

    def test_threshold_fixture_has_one_exact_kernel(self) -> None:
        a_reg, jet, tau = fixture_packet("threshold")
        report = exact_report(a_reg, jet, tau)
        self.assertEqual(report["scalar_obstruction"], "1")
        self.assertEqual(
            report["endpoint_gap_inertia"],
            {"negative": 0, "zero": 1, "positive": 4},
        )
        kernel = threshold_kernel_vector(a_reg, jet, tau)
        self.assertIsNotNone(kernel)
        assert kernel is not None
        self.assertFalse(all(value.is_zero() for value in kernel))
        self.assertTrue(
            cut_is_zero(
                cut_matmul(endpoint_gap(a_reg, jet, tau), _column(kernel))
            )
        )

    def test_supercritical_fixture_has_exactly_one_negative_direction(self) -> None:
        report = fixture_report("supercritical")
        self.assertEqual(report["scalar_obstruction"], "3/2")
        self.assertEqual(
            report["endpoint_gap_inertia"],
            {"negative": 1, "zero": 0, "positive": 4},
        )

    def test_orientation_and_chart_covariance_are_load_bearing(self) -> None:
        checks = fixture_report("threshold")["checks"]
        self.assertTrue(checks["orientation_rotation_preserves_scalar"])
        self.assertTrue(checks["orientation_rotation_preserves_gap"])
        self.assertTrue(checks["exact_chart_covariance_preserves_scalar"])
        self.assertTrue(checks["exact_chart_covariance_preserves_inertia"])

    def test_transpose_is_not_dagger_for_oriented_jet(self) -> None:
        checks = fixture_report("threshold")["checks"]
        self.assertTrue(
            checks[
                "transpose_without_dagger_is_rejected_when_orientation_is_present"
            ]
        )

    def test_zero_jet_is_lawful_and_keeps_a_reg_positive(self) -> None:
        a_reg = real_matrix([[1, 0], [0, 2]])
        report = exact_report(a_reg, cut_row([0, 0]), 1)
        self.assertEqual(report["status"], PASS)
        self.assertEqual(report["scalar_obstruction"], "0")
        self.assertEqual(
            report["endpoint_gap_inertia"],
            {"negative": 0, "zero": 0, "positive": 2},
        )

    def test_tau_must_be_strictly_positive(self) -> None:
        a_reg, jet, _ = fixture_packet("threshold")
        for bad in (0, -1):
            with self.subTest(tau=bad), self.assertRaises(ValueError):
                exact_report(a_reg, jet, bad)

    def test_a_reg_must_be_strictly_positive(self) -> None:
        with self.assertRaises(ValueError):
            exact_report(
                real_matrix([[1, 0], [0, 0]]),
                cut_row([Cut.one(), Cut.zero()]),
                1,
            )

    def test_a_reg_must_be_symmetric(self) -> None:
        with self.assertRaises(ValueError):
            exact_report(
                real_matrix([[1, 1], [0, 2]]),
                cut_row([Cut.one(), Cut.zero()]),
                1,
            )

    def test_route_rejects_rank_two_jet_packet(self) -> None:
        a_reg = real_matrix([[1, 0], [0, 1]])
        rank_two = (
            (Cut.one(), Cut.zero()),
            (Cut.zero(), Cut.one()),
        )
        with self.assertRaises(ValueError):
            exact_report(a_reg, rank_two, 1)

    def test_dimension_mismatch_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            exact_report(
                real_matrix([[1, 0], [0, 1]]),
                cut_row([Cut.one(), Cut.zero(), Cut.zero()]),
                1,
            )

    def test_scalar_formula_is_exact(self) -> None:
        a_reg, jet, tau = fixture_packet("threshold")
        self.assertEqual(seam_jet_scalar(a_reg, jet, tau), Fraction(1))

    def test_source_pin_and_claim_boundary_do_not_promote_rh(self) -> None:
        report = fixture_report("threshold")
        self.assertEqual(
            SOURCE_PIN["blob"],
            "b66ad96fe532cfee80882c8d960ef556eb0627a1",
        )
        boundary = report["claim_boundary"]
        self.assertEqual(boundary["actual_a_reg"], "OPEN_SOURCE_BINDING")
        self.assertEqual(boundary["actual_tau"], "OPEN_SOURCE_BINDING")
        self.assertEqual(boundary["actual_j_sigma"], "OPEN_SOURCE_BINDING")
        self.assertEqual(boundary["k0_nonnegative"], "NOT_PROVED")
        self.assertEqual(boundary["riemann_hypothesis"], "OPEN")

    def test_core_uses_no_numpy_scipy_or_float_tolerance(self) -> None:
        import rh_framework.l0_rank_one_seam_jet as module

        source = inspect.getsource(module).lower()
        self.assertNotIn("import numpy", source)
        self.assertNotIn("import scipy", source)
        self.assertNotIn("eigenvalue", source)
        self.assertNotIn("1e-", source)


if __name__ == "__main__":
    unittest.main()
