from __future__ import annotations

import unittest

import numpy as np

from rh_framework.t11_uniform_scaled_gram_solve_modulus import (
    STATUS_OPEN,
    STATUS_PROVED,
    certify_uniform_scaled_gram_solve_modulus,
    finite_matrix_scaled_gram_residual_audit,
    scaled_gram_solve_error_upper,
    uniform_source_hs_square_upper,
)


class UniformScaledGramSolveModulusTests(unittest.TestCase):
    def test_uniform_source_bound_formula(self) -> None:
        value = uniform_source_hs_square_upper(
            accepted_floor_lower=0.25,
            boundary_norm_square_upper=2.0,
            coupling_hs_square_upper=3.0,
        )
        self.assertGreaterEqual(value, 14.0)
        self.assertLess(value, 14.0 + 1.0e-12)

    def test_all_pins_proved_closes_schedule(self) -> None:
        result = certify_uniform_scaled_gram_solve_modulus(
            eta_values=(1.0e-2, 5.0e-3, 2.5e-3, 1.25e-3),
            accepted_floor_lower=0.5,
            boundary_norm_square_upper=1.0,
            coupling_hs_square_upper=2.0,
            pin_status={
                "accepted_A3_floor": "PROVED",
                "boundary_source_norm": "PROVED",
                "coupling_HS_norm": "PROVED",
            },
            fixed_relative_residual=1.0e-8,
        )
        self.assertEqual(result.status, STATUS_PROVED)
        self.assertTrue(all(result.checks.values()))
        self.assertEqual(len(result.scheduled_relative_residuals), 4)
        self.assertTrue(
            all(
                right < left
                for left, right in zip(
                    result.scheduled_relative_residuals,
                    result.scheduled_relative_residuals[1:],
                )
            )
        )
        for eta, error in zip(
            result.eta_values,
            result.scheduled_scaled_gram_error_bounds,
        ):
            self.assertLessEqual(error, eta / 48.0 * (1.0 + 1.0e-12))
        self.assertIsNotNone(result.fixed_residual_allocation_failure_below_eta)

    def test_missing_native_pin_remains_open(self) -> None:
        result = certify_uniform_scaled_gram_solve_modulus(
            eta_values=(1.0e-2, 5.0e-3),
            accepted_floor_lower=0.5,
            boundary_norm_square_upper=1.0,
            coupling_hs_square_upper=2.0,
            pin_status={
                "accepted_A3_floor": "PROVED",
                "boundary_source_norm": "OPEN",
                "coupling_HS_norm": "PROVED",
            },
        )
        self.assertEqual(result.status, STATUS_OPEN)
        self.assertFalse(
            result.checks["all_three_quantitative_native_pins_are_proved"]
        )

    def test_invalid_accepted_floor_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            uniform_source_hs_square_upper(
                accepted_floor_lower=0.0,
                boundary_norm_square_upper=1.0,
                coupling_hs_square_upper=2.0,
            )

    def test_scaled_error_formula(self) -> None:
        value = scaled_gram_solve_error_upper(
            source_hs_square_upper=7.0,
            maximum_column_relative_residual=2.0e-6,
        )
        self.assertGreaterEqual(value, 1.4e-5)
        self.assertLess(value, 1.4000001e-5)

    def test_finite_matrix_calibration_obeys_theorem(self) -> None:
        rng = np.random.default_rng(117)
        dimension = 8
        columns = 5
        raw_metric = rng.normal(size=(dimension, dimension))
        metric = raw_metric.T @ raw_metric + 0.5 * np.eye(dimension)
        positive_part = rng.normal(size=(dimension, dimension))
        eta = 0.02
        source_operator = (
            positive_part.T @ positive_part + eta * metric
        )
        source_columns = rng.normal(size=(dimension, columns))
        exact = np.linalg.solve(source_operator, metric @ source_columns)
        perturbation = 1.0e-7 * rng.normal(size=exact.shape)
        approximate = exact + perturbation

        report = finite_matrix_scaled_gram_residual_audit(
            metric=metric,
            source_operator=source_operator,
            source_columns=source_columns,
            approximate_solutions=approximate,
            eta=eta,
        )
        self.assertTrue(report["bound_holds"])
        self.assertLessEqual(report["scaled_gram_error"], report["theorem_bound"])

    def test_nondecreasing_eta_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            certify_uniform_scaled_gram_solve_modulus(
                eta_values=(1.0e-2, 1.0e-2),
                accepted_floor_lower=0.5,
                boundary_norm_square_upper=1.0,
                coupling_hs_square_upper=2.0,
                pin_status={name: "PROVED" for name in (
                    "accepted_A3_floor",
                    "boundary_source_norm",
                    "coupling_HS_norm",
                )},
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
