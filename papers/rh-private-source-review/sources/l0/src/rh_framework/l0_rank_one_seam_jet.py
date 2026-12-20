from __future__ import annotations

r"""Exact rank-one seam-jet Schur engine for the L0 endpoint route.

This module implements the finite algebra in MP 07l1, EC10--EC12, over
exact rational cut scalars. It proves the rank-one equivalence

    K0 = A_reg - tau J^dagger J >= 0
        iff
    tau J A_reg^{-1} J^dagger <= 1,

provided A_reg is strictly positive definite and tau > 0.

It does not bind the actual completed-Weil A_reg, tau, or J_Sigma. Therefore
it does not prove K0 >= 0 or the Riemann hypothesis.
"""

from dataclasses import asdict
from fractions import Fraction
import hashlib
import json
from typing import Any, Iterable

from .d03_compact_seam_integer import (
    Cut,
    CutMatrix,
    CutVector,
    Inertia,
    RealMatrix,
    cut_dagger,
    cut_hermitian_inertia,
    cut_matmul,
    cut_real_matmul,
    cut_shape,
    real_cut_matmul,
    real_inverse,
    real_is_symmetric,
    real_ldl_positive,
    real_matmul,
    real_matrix,
    real_shape,
    real_to_cut,
    real_transpose,
)

PASS = "PASS_L0_RANK_ONE_SEAM_JET_SCHUR_EXACT_CORE"
FAIL = "FAIL_L0_RANK_ONE_SEAM_JET_SCHUR_EXACT_CORE"

SOURCE_PIN = {
    "repository": "Parveen117/MP",
    "commit": "b8dff4583952723a84b639fd91758d9e41c4f628",
    "path": "papers/rh_initial_journey/sections/07l1_equivalent_endpoint_closures.tex",
    "blob": "b66ad96fe532cfee80882c8d960ef556eb0627a1",
    "theorem": "Seam-jet Birman--Schwinger closure, EC10--EC12",
}


def _fraction(value: Fraction | int | str) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def cut_row(values: Iterable[Any]) -> CutMatrix:
    row = tuple(Cut.coerce(value) for value in values)
    if not row:
        raise ValueError("the seam-jet row cannot be empty")
    return (row,)


def cut_scale(matrix_: CutMatrix, scalar: Fraction | int | str) -> CutMatrix:
    value = _fraction(scalar)
    return tuple(tuple(value * entry for entry in row) for row in matrix_)


def cut_subtract(left: CutMatrix, right: CutMatrix) -> CutMatrix:
    if cut_shape(left) != cut_shape(right):
        raise ValueError("cut subtraction shape mismatch")
    return tuple(
        tuple(left[i][j] - right[i][j] for j in range(len(left[0])))
        for i in range(len(left))
    )


def cut_is_zero(matrix_: CutMatrix) -> bool:
    return all(entry.is_zero() for row in matrix_ for entry in row)


def cut_transpose(matrix_: CutMatrix) -> CutMatrix:
    rows, cols = cut_shape(matrix_)
    return tuple(tuple(matrix_[i][j] for i in range(rows)) for j in range(cols))


def rank_one_gram(jet_row: CutMatrix) -> CutMatrix:
    rows, _ = cut_shape(jet_row)
    if rows != 1:
        raise ValueError("route (e) requires exactly one scalar seam-jet row")
    return cut_matmul(cut_dagger(jet_row), jet_row)


def seam_jet_scalar(
    a_reg: RealMatrix,
    jet_row: CutMatrix,
    tau: Fraction | int | str,
) -> Fraction:
    tau_value = _fraction(tau)
    if tau_value <= 0:
        raise ValueError("tau must be strictly positive")
    rows, cols = real_shape(a_reg)
    j_rows, j_cols = cut_shape(jet_row)
    if rows != cols or j_rows != 1 or j_cols != rows:
        raise ValueError("A_reg and the scalar seam-jet row have incompatible shapes")
    if not real_is_symmetric(a_reg):
        raise ValueError("A_reg must be real symmetric")
    real_ldl_positive(a_reg)
    inverse = real_inverse(a_reg)
    value = cut_matmul(cut_real_matmul(jet_row, inverse), cut_dagger(jet_row))[0][0]
    value = tau_value * value
    if value.turn != 0:
        raise ArithmeticError("Hermitian rank-one scalar must have zero turn component")
    return value.radial


def endpoint_gap(
    a_reg: RealMatrix,
    jet_row: CutMatrix,
    tau: Fraction | int | str,
) -> CutMatrix:
    tau_value = _fraction(tau)
    if tau_value <= 0:
        raise ValueError("tau must be strictly positive")
    rows, cols = real_shape(a_reg)
    j_rows, j_cols = cut_shape(jet_row)
    if rows != cols or j_rows != 1 or j_cols != rows:
        raise ValueError("A_reg and the scalar seam-jet row have incompatible shapes")
    if not real_is_symmetric(a_reg):
        raise ValueError("A_reg must be real symmetric")
    real_ldl_positive(a_reg)
    return cut_subtract(real_to_cut(a_reg), cut_scale(rank_one_gram(jet_row), tau_value))


def predicted_inertia(
    dimension: int,
    scalar: Fraction,
    *,
    jet_is_zero: bool,
) -> Inertia:
    if jet_is_zero:
        return Inertia(0, 0, dimension)
    if scalar < 1:
        return Inertia(0, 0, dimension)
    if scalar == 1:
        return Inertia(0, 1, dimension - 1)
    return Inertia(1, 0, dimension - 1)


def threshold_kernel_vector(
    a_reg: RealMatrix,
    jet_row: CutMatrix,
    tau: Fraction | int | str,
) -> CutVector | None:
    scalar = seam_jet_scalar(a_reg, jet_row, tau)
    if scalar != 1:
        return None
    column = cut_dagger(jet_row)
    inverse = real_inverse(a_reg)
    vector_matrix = real_cut_matmul(inverse, column)
    return tuple(row[0] for row in vector_matrix)


def _column(vector: CutVector) -> CutMatrix:
    return tuple((entry,) for entry in vector)


def _serialize_cut(value: Cut) -> dict[str, str]:
    return {"radial": str(value.radial), "turn": str(value.turn)}


def _serialize_cut_matrix(matrix_: CutMatrix) -> list[list[dict[str, str]]]:
    return [[_serialize_cut(value) for value in row] for row in matrix_]


def _canonical_sha256(payload: object) -> str:
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def exact_report(
    a_reg: RealMatrix,
    jet_row: CutMatrix,
    tau: Fraction | int | str,
) -> dict[str, object]:
    tau_value = _fraction(tau)
    rows, cols = real_shape(a_reg)
    j_rows, j_cols = cut_shape(jet_row)
    shape_ok = rows == cols and j_rows == 1 and j_cols == rows and rows > 0
    if not shape_ok:
        raise ValueError("route-(e) packet requires square A_reg and one 1xn jet row")
    if tau_value <= 0:
        raise ValueError("tau must be strictly positive")
    if not real_is_symmetric(a_reg):
        raise ValueError("A_reg must be symmetric")
    lower, diagonal = real_ldl_positive(a_reg)
    del lower

    scalar = seam_jet_scalar(a_reg, jet_row, tau_value)
    gap = endpoint_gap(a_reg, jet_row, tau_value)
    inertia = cut_hermitian_inertia(gap)
    jet_zero = all(value.is_zero() for value in jet_row[0])
    expected = predicted_inertia(rows, scalar, jet_is_zero=jet_zero)
    kernel = threshold_kernel_vector(a_reg, jet_row, tau_value)
    kernel_check = True
    if kernel is not None:
        kernel_check = cut_is_zero(cut_matmul(gap, _column(kernel)))

    orientation_row = cut_row(Cut.iota() * value for value in jet_row[0])
    orientation_scalar = seam_jet_scalar(a_reg, orientation_row, tau_value)
    orientation_gap = endpoint_gap(a_reg, orientation_row, tau_value)

    chart = real_matrix(
        [
            [1, 1, 0, 0, 0],
            [0, 1, 0, 0, 0],
            [0, 0, 1, 1, 0],
            [0, 0, 0, 1, 0],
            [0, 0, 0, 0, 1],
        ]
    ) if rows == 5 else real_matrix(
        [[1 if i == j else 0 for j in range(rows)] for i in range(rows)]
    )
    chart_a = real_matmul(real_matmul(real_transpose(chart), a_reg), chart)
    chart_j = cut_real_matmul(jet_row, chart)
    chart_scalar = seam_jet_scalar(chart_a, chart_j, tau_value)
    chart_inertia = cut_hermitian_inertia(endpoint_gap(chart_a, chart_j, tau_value))

    unsafe = cut_matmul(cut_transpose(jet_row), jet_row)
    unsafe_is_hermitian = unsafe == cut_dagger(unsafe)
    has_turn_component = any(value.turn != 0 for value in jet_row[0])

    checks = {
        "a_reg_strictly_positive": all(value > 0 for value in diagonal),
        "scalar_is_nonnegative": scalar >= 0,
        "exact_inertia_matches_rank_one_prediction": inertia == expected,
        "k0_psd_iff_scalar_at_most_one": (
            (inertia.negative == 0) == (scalar <= 1)
        ),
        "threshold_kernel_verified_when_present": kernel_check,
        "orientation_rotation_preserves_scalar": orientation_scalar == scalar,
        "orientation_rotation_preserves_gap": orientation_gap == gap,
        "exact_chart_covariance_preserves_scalar": chart_scalar == scalar,
        "exact_chart_covariance_preserves_inertia": chart_inertia == inertia,
        "transpose_without_dagger_is_rejected_when_orientation_is_present": (
            (not unsafe_is_hermitian) if has_turn_component else True
        ),
        "rank_one_update_has_at_most_one_negative_direction": inertia.negative <= 1,
    }
    passed = all(checks.values())

    body: dict[str, object] = {
        "schema": "rh-framework-l0-rank-one-seam-jet-schur-v1",
        "status": PASS if passed else FAIL,
        "source_pin": SOURCE_PIN,
        "dimensions": {
            "carrier": rows,
            "jet_fibre": 1,
            "rank_budget": 1,
        },
        "tau": str(tau_value),
        "scalar_obstruction": str(scalar),
        "scalar_reserve": str(Fraction(1) - scalar),
        "endpoint_gap_inertia": asdict(inertia),
        "predicted_inertia": asdict(expected),
        "endpoint_gap": _serialize_cut_matrix(gap),
        "checks": checks,
        "claim_boundary": {
            "ec10_ec11_exact_algebra": "PROVED_FOR_EXACT_RATIONAL_CUT_SCALAR_PACKETS",
            "actual_a_reg": "OPEN_SOURCE_BINDING",
            "actual_tau": "OPEN_SOURCE_BINDING",
            "actual_j_sigma": "OPEN_SOURCE_BINDING",
            "normalization_binding": "OPEN",
            "k0_nonnegative": "NOT_PROVED",
            "riemann_hypothesis": "OPEN",
        },
    }
    body["certificate_sha256"] = _canonical_sha256(body)
    return body


def fixture_packet(kind: str = "threshold") -> tuple[RealMatrix, CutMatrix, Fraction]:
    a_reg = real_matrix(
        [
            [2, 0, 0, 0, 0],
            [0, 3, 0, 0, 0],
            [0, 0, 5, 0, 0],
            [0, 0, 0, 7, 0],
            [0, 0, 0, 0, 11],
        ]
    )
    jet = cut_row(
        [
            Cut(1, 1),
            Cut(1, 0),
            Cut.zero(),
            Cut.zero(),
            Cut.zero(),
        ]
    )
    tau_by_kind = {
        "subcritical": Fraction(3, 8),
        "threshold": Fraction(3, 4),
        "supercritical": Fraction(9, 8),
    }
    try:
        tau = tau_by_kind[kind]
    except KeyError as exc:
        raise ValueError(f"unknown fixture kind: {kind}") from exc
    return a_reg, jet, tau


def fixture_report(kind: str = "threshold") -> dict[str, object]:
    return exact_report(*fixture_packet(kind))
