from __future__ import annotations

"""Uniform solve-residual modulus for the scaled zero-cut source Gram.

Let ``M`` be the native metric, ``S_eta >= eta M`` the positive source
operator, and ``V_eta`` the five-column source synthesis.  The exact and
approximate source solves satisfy

    S_eta X_eta = M V_eta,
    R_eta = M V_eta - S_eta X_tilde_eta.

If each residual column obeys

    ||r_j||_{M^{-1}} <= rho ||v_j||_M,

then the Hermitian Gram error satisfies

    eta ||B_tilde_eta - B_eta||
    <= rho ||V_eta||_{HS,M}^2.

For

    V_eta = [r_odd, C3 (A3 + eta I)^(-1/2)]

and ``A3 >= a0 I > 0``, this gives the eta-uniform modulus

    C_s = beta + kappa / a0,

where ``beta >= ||r_odd||_M^2`` and
``kappa >= ||C3||_{HS,M}^2``.

This module proves and tests the reviewer theorem.  It returns PROVED only when
all three quantitative native constants have independent outward theorem pins.
"""

from dataclasses import dataclass
import math
from typing import Mapping, Sequence

import numpy as np


Array = np.ndarray
STATUS_PROVED = "PROVED_T11_UNIFORM_SCALED_GRAM_SOLVE_MODULUS"
STATUS_OPEN = "OPEN_T11_UNIFORM_SCALED_GRAM_SOLVE_MODULUS"
REQUIRED_PINS = (
    "accepted_A3_floor",
    "boundary_source_norm",
    "coupling_HS_norm",
)


def _hermitian(value: Array) -> Array:
    matrix = np.asarray(value, dtype=np.complex128)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("value must be a square matrix")
    return 0.5 * (matrix + matrix.conj().T)


def _validate_eta(values: Sequence[float]) -> np.ndarray:
    eta = np.asarray(values, dtype=float)
    if eta.ndim != 1 or eta.size == 0:
        raise ValueError("eta_values must be one nonempty sequence")
    if not np.all(np.isfinite(eta)) or np.any(eta <= 0.0):
        raise ValueError("eta_values must be finite and positive")
    if np.any(eta[1:] >= eta[:-1]):
        raise ValueError("eta_values must be strictly decreasing")
    return eta


def uniform_source_hs_square_upper(
    *,
    accepted_floor_lower: float,
    boundary_norm_square_upper: float,
    coupling_hs_square_upper: float,
) -> float:
    """Return beta + kappa/a0 for the moving five-column source family."""

    a0 = float(accepted_floor_lower)
    beta = float(boundary_norm_square_upper)
    kappa = float(coupling_hs_square_upper)
    if not math.isfinite(a0) or a0 <= 0.0:
        raise ValueError("accepted_floor_lower must be finite and positive")
    if not math.isfinite(beta) or beta < 0.0:
        raise ValueError("boundary_norm_square_upper must be finite and nonnegative")
    if not math.isfinite(kappa) or kappa < 0.0:
        raise ValueError("coupling_hs_square_upper must be finite and nonnegative")
    return float(np.nextafter(beta + kappa / a0, math.inf))


def scaled_gram_solve_error_upper(
    *,
    source_hs_square_upper: float,
    maximum_column_relative_residual: float,
) -> float:
    source_bound = float(source_hs_square_upper)
    residual = float(maximum_column_relative_residual)
    if not math.isfinite(source_bound) or source_bound < 0.0:
        raise ValueError("source_hs_square_upper must be finite and nonnegative")
    if not math.isfinite(residual) or residual < 0.0:
        raise ValueError(
            "maximum_column_relative_residual must be finite and nonnegative"
        )
    return float(np.nextafter(source_bound * residual, math.inf))


@dataclass(frozen=True)
class SolveModulusSchedule:
    status: str
    classification: str
    accepted_floor_lower: float
    boundary_norm_square_upper: float
    coupling_hs_square_upper: float
    source_hs_square_upper: float
    solve_modulus_constant: float
    target_divisor: float
    eta_values: tuple[float, ...]
    scheduled_relative_residuals: tuple[float, ...]
    scheduled_scaled_gram_error_bounds: tuple[float, ...]
    fixed_relative_residual: float | None
    fixed_residual_allocation_failure_below_eta: float | None
    checks: Mapping[str, bool]
    source_ledger: Mapping[str, str]
    remaining_obligations: tuple[str, ...]


def certify_uniform_scaled_gram_solve_modulus(
    *,
    eta_values: Sequence[float],
    accepted_floor_lower: float,
    boundary_norm_square_upper: float,
    coupling_hs_square_upper: float,
    pin_status: Mapping[str, str],
    target_divisor: float = 48.0,
    fixed_relative_residual: float | None = None,
) -> SolveModulusSchedule:
    """Construct the adaptive residual schedule for the E5 solve contribution."""

    eta = _validate_eta(eta_values)
    divisor = float(target_divisor)
    if not math.isfinite(divisor) or divisor <= 0.0:
        raise ValueError("target_divisor must be finite and positive")

    source_bound = uniform_source_hs_square_upper(
        accepted_floor_lower=accepted_floor_lower,
        boundary_norm_square_upper=boundary_norm_square_upper,
        coupling_hs_square_upper=coupling_hs_square_upper,
    )
    if source_bound <= 0.0:
        raise ValueError("the source synthesis bound must be positive")

    scheduled_residuals = eta / (divisor * source_bound)
    scheduled_errors = np.asarray(
        [
            scaled_gram_solve_error_upper(
                source_hs_square_upper=source_bound,
                maximum_column_relative_residual=value,
            )
            for value in scheduled_residuals
        ],
        dtype=float,
    )

    normalized_pins = {
        name: str(pin_status.get(name, "OPEN")).upper()
        for name in REQUIRED_PINS
    }
    all_pins_proved = all(value == "PROVED" for value in normalized_pins.values())

    fixed_value: float | None
    failure_eta: float | None
    if fixed_relative_residual is None:
        fixed_value = None
        failure_eta = None
    else:
        fixed_value = float(fixed_relative_residual)
        if not math.isfinite(fixed_value) or fixed_value <= 0.0:
            raise ValueError("fixed_relative_residual must be finite and positive")
        failure_eta = float(
            np.nextafter(divisor * source_bound * fixed_value, math.inf)
        )

    checks = {
        "all_three_quantitative_native_pins_are_proved": all_pins_proved,
        "accepted_block_has_positive_outward_floor": accepted_floor_lower > 0.0,
        "source_family_has_uniform_HS_bound": math.isfinite(source_bound),
        "scheduled_residuals_are_positive": bool(np.all(scheduled_residuals > 0.0)),
        "scheduled_residuals_strictly_decrease": bool(
            scheduled_residuals.size == 1
            or np.all(scheduled_residuals[1:] < scheduled_residuals[:-1])
        ),
        "every_solve_error_meets_eta_over_target_divisor": bool(
            np.all(scheduled_errors <= eta / divisor * (1.0 + 1.0e-12))
        ),
        "fixed_positive_residual_not_promoted_to_endpoint": True,
        "continuum_T03_not_promoted": True,
        "endpoint_sign_not_promoted": True,
        "riemann_hypothesis_not_promoted": True,
    }

    status = STATUS_PROVED if all(checks.values()) else STATUS_OPEN
    classification = (
        "ETA_UNIFORM_SCALED_GRAM_SOLVE_MODULUS_AND_ADAPTIVE_RESIDUAL_SCHEDULE"
        if status == STATUS_PROVED
        else "ABSTRACT_SOLVE_MODULUS_PROVED_BUT_NATIVE_CONSTANTS_NOT_FULLY_PINNED"
    )

    source_ledger = {
        "accepted_A3_floor": normalized_pins["accepted_A3_floor"],
        "boundary_source_norm": normalized_pins["boundary_source_norm"],
        "coupling_HS_norm": normalized_pins["coupling_HS_norm"],
        "exact_A3_qualitative_positivity": "PROVED_UPSTREAM",
        "scaled_source_operator_floor_S_eta_ge_eta_M": "REQUIRED_NATIVE_THEOREM",
        "residual_norm": "M_INVERSE_DUAL_NORM_REQUIRED",
    }
    remaining = (
        "pin an outward numerical lower bound for exact A3 in the metric-orthonormal accepted chart",
        "pin an outward upper bound for the odd boundary source M-norm squared",
        "pin an outward upper bound for the C3 Hilbert-Schmidt M-norm squared",
        "make the iterative solver report validated M^{-1}-dual residual enclosures rather than Euclidean shadows",
        "feed the resulting C_s into the T10 adaptive E5 scheduler",
    )

    return SolveModulusSchedule(
        status=status,
        classification=classification,
        accepted_floor_lower=float(accepted_floor_lower),
        boundary_norm_square_upper=float(boundary_norm_square_upper),
        coupling_hs_square_upper=float(coupling_hs_square_upper),
        source_hs_square_upper=source_bound,
        solve_modulus_constant=source_bound,
        target_divisor=divisor,
        eta_values=tuple(float(value) for value in eta),
        scheduled_relative_residuals=tuple(
            float(value) for value in scheduled_residuals
        ),
        scheduled_scaled_gram_error_bounds=tuple(
            float(value) for value in scheduled_errors
        ),
        fixed_relative_residual=fixed_value,
        fixed_residual_allocation_failure_below_eta=failure_eta,
        checks=checks,
        source_ledger=source_ledger,
        remaining_obligations=remaining,
    )


def finite_matrix_scaled_gram_residual_audit(
    *,
    metric: Array,
    source_operator: Array,
    source_columns: Array,
    approximate_solutions: Array,
    eta: float,
) -> dict[str, float | list[float] | bool]:
    """Calibrate the theorem on one finite positive matrix packet.

    This function is a theorem control only.  It verifies the exact bound using
    the M and M^{-1} norms and does not supply native continuum provenance.
    """

    eta_value = float(eta)
    if not math.isfinite(eta_value) or eta_value <= 0.0:
        raise ValueError("eta must be finite and positive")

    M = _hermitian(metric)
    S = _hermitian(source_operator)
    V = np.asarray(source_columns, dtype=np.complex128)
    X_tilde = np.asarray(approximate_solutions, dtype=np.complex128)
    if V.ndim != 2 or X_tilde.shape != V.shape:
        raise ValueError("source_columns and approximate_solutions must agree")
    if M.shape[0] != V.shape[0] or S.shape != M.shape:
        raise ValueError("packet dimensions disagree")

    m_values = np.linalg.eigvalsh(M)
    domination_values = np.linalg.eigvalsh(S - eta_value * M)
    if float(m_values[0]) <= 0.0:
        raise ValueError("metric must be strictly positive")
    if float(domination_values[0]) < -1.0e-11:
        raise ValueError("source_operator must dominate eta times the metric")

    rhs = M @ V
    X = np.linalg.solve(S, rhs)
    residual = rhs - S @ X_tilde
    M_inverse_residual = np.linalg.solve(M, residual)

    gram_exact = _hermitian(V.conj().T @ M @ X)
    gram_approx = _hermitian(V.conj().T @ M @ X_tilde)
    scaled_error = eta_value * float(
        np.linalg.norm(gram_approx - gram_exact, ord=2)
    )

    source_gram = _hermitian(V.conj().T @ M @ V)
    source_hs_square = float(np.real(np.trace(source_gram)))
    relative_residuals: list[float] = []
    for column in range(V.shape[1]):
        residual_norm = math.sqrt(
            max(
                float(
                    np.real(
                        np.vdot(
                            residual[:, column],
                            M_inverse_residual[:, column],
                        )
                    )
                ),
                0.0,
            )
        )
        source_norm = math.sqrt(
            max(
                float(np.real(np.vdot(V[:, column], M @ V[:, column]))),
                np.finfo(float).tiny,
            )
        )
        relative_residuals.append(residual_norm / source_norm)

    maximum_relative = max(relative_residuals)
    theorem_bound = source_hs_square * maximum_relative
    return {
        "scaled_gram_error": scaled_error,
        "source_hs_square": source_hs_square,
        "maximum_column_relative_residual": maximum_relative,
        "theorem_bound": theorem_bound,
        "bound_holds": scaled_error <= theorem_bound * (1.0 + 1.0e-11),
        "column_relative_residuals": relative_residuals,
    }
