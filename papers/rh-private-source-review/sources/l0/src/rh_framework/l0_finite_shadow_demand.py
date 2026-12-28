from __future__ import annotations

"""Exact rank-one demand audit on the pinned six-node D04 shadow ladder.

The input is the Fable/Claude six-node ladder, pinned by blob.  This module
recomputes the one-line critical mass independently with the matrix determinant
lemma,

    t_* = -(v^T v) / (v^T B^{-1} v).

Two arithmetizations are kept separate:

* ``decimal`` reads the committed decimal strings as exact rationals;
* ``binary`` reproduces the original witness convention ``Fraction(float(x))``.

This distinction is load-bearing because the declared wall bracket is much
narrower than one ordinary display precision unit.  Both are finite-shadow
audits, not the completed endpoint source binding required by MP 07l1.
"""

from dataclasses import asdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from typing import Any, Literal

from .d03_compact_seam_integer import (
    Inertia,
    RealMatrix,
    real_inverse,
    real_matrix,
    real_shape,
    real_symmetric_inertia,
    real_to_cut,
)
from .l0_rank_one_seam_jet import (
    PASS as ROUTE_E_PASS,
    cut_row,
    endpoint_gap,
    exact_report,
)

PASS = "PASS_L0_FINITE_SHADOW_EXACT_RANK_ONE_DEMAND_AUDIT"
FAIL = "FAIL_L0_FINITE_SHADOW_EXACT_RANK_ONE_DEMAND_AUDIT"

ETA_C = Fraction(7628008053037797, 10**23)
WALL_LO = Fraction(76280080, 10**15)
GUARD = ETA_C / 1000
DATA_RELPATH = "provenance/d04/D04_LADDER_ARRAYS_FABLE_PIN.json"

DATA_PIN = {
    "origin_branch": "claude/t01d-adapter-lab",
    "origin_commit": "d4e4d5ccb0f45cccc3e5abaed8f0ec95a2479459",
    "origin_path": "claude_lab/d04_groundwork/d04_ladder_arrays.json",
    "blob": "bbf024f9f788529d27af6098a4644807108b49c4",
    "operator_commit": "b9891991781606945df8a6f404c72972240eeb53",
    "state_commit": "f9e2f71c2d0ef7db239d7e12b18394eff8e83a1e",
    "original_real_loader": "Fraction(float(c['re']))",
}

Embedding = Literal["decimal", "binary"]


def _fraction(value: Any, embedding: Embedding = "decimal") -> Fraction:
    if isinstance(value, Fraction):
        return value
    if embedding == "decimal":
        return Fraction(str(value))
    if embedding == "binary":
        return Fraction(float(value))
    raise ValueError(f"unknown embedding: {embedding}")


def _transpose(matrix_: RealMatrix) -> RealMatrix:
    rows, cols = real_shape(matrix_)
    return tuple(tuple(matrix_[i][j] for i in range(rows)) for j in range(cols))


def _matvec(matrix_: RealMatrix, vector: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    rows, cols = real_shape(matrix_)
    if cols != len(vector):
        raise ValueError("matrix/vector shape mismatch")
    return tuple(
        sum((matrix_[i][j] * vector[j] for j in range(cols)), Fraction(0))
        for i in range(rows)
    )


def _dot(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> Fraction:
    if len(left) != len(right):
        raise ValueError("dot-product shape mismatch")
    return sum((a * b for a, b in zip(left, right)), Fraction(0))


def _quadratic(matrix_: RealMatrix, vector: tuple[Fraction, ...]) -> Fraction:
    return _dot(vector, _matvec(matrix_, vector))


def _shift(matrix_: RealMatrix, scalar: Fraction) -> RealMatrix:
    rows, cols = real_shape(matrix_)
    if rows != cols:
        raise ValueError("shift requires a square matrix")
    return tuple(
        tuple(matrix_[i][j] + (scalar if i == j else 0) for j in range(cols))
        for i in range(rows)
    )


def _rank_one_update(
    matrix_: RealMatrix,
    vector: tuple[Fraction, ...],
    mass: Fraction,
) -> RealMatrix:
    rows, cols = real_shape(matrix_)
    if rows != cols or rows != len(vector):
        raise ValueError("rank-one update shape mismatch")
    norm_square = _dot(vector, vector)
    if norm_square <= 0:
        raise ValueError("rank-one direction must be nonzero")
    return tuple(
        tuple(
            matrix_[i][j] + mass * vector[i] * vector[j] / norm_square
            for j in range(cols)
        )
        for i in range(rows)
    )


def _symmetrized_real_array(
    raw: list[list[dict[str, Any]]],
    embedding: Embedding,
) -> RealMatrix:
    size = len(raw)
    if size == 0 or any(len(row) != size for row in raw):
        raise ValueError("response metric must be square")
    real = [
        [_fraction(raw[i][j]["re"], embedding) for j in range(size)]
        for i in range(size)
    ]
    return real_matrix(
        [
            [(real[i][j] + real[j][i]) / 2 for j in range(size)]
            for i in range(size)
        ]
    )


def _permute_symmetric(matrix_: RealMatrix, order: tuple[int, ...]) -> RealMatrix:
    return tuple(tuple(matrix_[i][j] for j in order) for i in order)


def _negative_witness(matrix_: RealMatrix) -> tuple[Fraction, ...]:
    """Construct an exact vector of negative quadratic value.

    The recursion follows the same Schur congruence used by the exact inertia
    engine and maps the sub-witness back through the inverse transpose.
    """
    if matrix_ != _transpose(matrix_):
        raise ValueError("negative witness requires a symmetric matrix")
    n, _ = real_shape(matrix_)
    if real_symmetric_inertia(matrix_).negative == 0:
        raise ValueError("matrix has no negative direction")

    diagonal = next((i for i in range(n) if matrix_[i][i] != 0), None)
    if diagonal is None:
        off = next(
            (
                (i, j)
                for i in range(n)
                for j in range(i + 1, n)
                if matrix_[i][j] != 0
            ),
            None,
        )
        if off is None:
            raise ValueError("zero matrix has no negative direction")
        i, j = off
        vector = [Fraction(0) for _ in range(n)]
        vector[i] = 1
        vector[j] = -1 if matrix_[i][j] > 0 else 1
        result = tuple(vector)
        if _quadratic(matrix_, result) >= 0:
            raise ArithmeticError("2x2 negative witness construction failed")
        return result

    order = (diagonal,) + tuple(i for i in range(n) if i != diagonal)
    moved = _permute_symmetric(matrix_, order)
    pivot = moved[0][0]
    if pivot < 0:
        moved_vector = (Fraction(1),) + tuple(Fraction(0) for _ in range(n - 1))
    else:
        remainder = tuple(
            tuple(
                moved[i][j] - moved[i][0] * moved[0][j] / pivot
                for j in range(1, n)
            )
            for i in range(1, n)
        )
        tail = _negative_witness(remainder)
        head = -sum(
            (moved[0][j + 1] * tail[j] for j in range(n - 1)),
            Fraction(0),
        ) / pivot
        moved_vector = (head,) + tail

    result_list = [Fraction(0) for _ in range(n)]
    for moved_index, original_index in enumerate(order):
        result_list[original_index] = moved_vector[moved_index]
    result = tuple(result_list)
    if _quadratic(matrix_, result) >= 0:
        raise ArithmeticError("recursive negative witness failed")
    return result


def _critical_mass(
    shadow: RealMatrix,
    vector: tuple[Fraction, ...],
) -> Fraction:
    inverse = real_inverse(shadow)
    denominator = _quadratic(inverse, vector)
    norm_square = _dot(vector, vector)
    if denominator >= 0:
        raise ValueError("chosen line cannot heal the unique negative direction")
    mass = -norm_square / denominator
    if mass <= 0:
        raise ArithmeticError("critical mass must be positive")
    return mass


def _bisection_bracket(
    shadow: RealMatrix,
    vector: tuple[Fraction, ...],
    eta: Fraction,
) -> tuple[Fraction, Fraction]:
    low, high = Fraction(0), 2 * eta
    if real_symmetric_inertia(_rank_one_update(shadow, vector, low)).negative == 0:
        raise ValueError("shadow is not adverse at zero supply")
    if real_symmetric_inertia(_rank_one_update(shadow, vector, high)).negative != 0:
        raise ValueError("declared high bracket does not heal the shadow")
    while high - low >= GUARD:
        middle = (low + high) / 2
        if real_symmetric_inertia(_rank_one_update(shadow, vector, middle)).negative == 0:
            high = middle
        else:
            low = middle
    return low, high


def _canonical_sha256(payload: object) -> str:
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def build_finite_shadow_report(root: Path | str = ".") -> dict[str, object]:
    repo = Path(root)
    payload = json.loads((repo / DATA_RELPATH).read_text(encoding="utf-8"))
    provenance = payload.get("provenance", {})
    per_node: dict[str, object] = {}
    binary_ratios: list[Fraction] = []
    decimal_ratios: list[Fraction] = []
    all_checks: dict[str, bool] = {
        "data_operator_commit_pinned": provenance.get("operator_commit") == DATA_PIN["operator_commit"],
        "data_state_commit_pinned": provenance.get("state_commit") == DATA_PIN["state_commit"],
    }

    for eta_text, packet in payload["runs"].items():
        eta = Fraction(eta_text)
        raw = packet["arrays"]["response_metric"]
        decimal_response = _symmetrized_real_array(raw, "decimal")
        binary_response = _symmetrized_real_array(raw, "binary")
        size, _ = real_shape(binary_response)
        decimal_shadow = _shift(decimal_response, -eta)
        binary_shadow = _shift(binary_response, -eta)
        decimal_inertia = real_symmetric_inertia(decimal_shadow)
        binary_inertia = real_symmetric_inertia(binary_shadow)

        binary_wall = _shift(binary_shadow, WALL_LO)
        decimal_wall = _shift(decimal_shadow, WALL_LO)
        binary_wall_inertia = real_symmetric_inertia(binary_wall)
        decimal_wall_inertia = real_symmetric_inertia(decimal_wall)

        vector = _negative_witness(binary_wall)
        binary_mass = _critical_mass(binary_shadow, vector)
        decimal_mass = _critical_mass(decimal_shadow, vector)
        binary_ratio = binary_mass / ETA_C
        decimal_ratio = decimal_mass / ETA_C
        binary_ratios.append(binary_ratio)
        decimal_ratios.append(decimal_ratio)

        binary_below = _rank_one_update(binary_shadow, vector, binary_mass - GUARD)
        binary_at = _rank_one_update(binary_shadow, vector, binary_mass)
        binary_above = _rank_one_update(binary_shadow, vector, binary_mass + GUARD)
        decimal_at = _rank_one_update(decimal_shadow, vector, decimal_mass)
        decimal_above = _rank_one_update(decimal_shadow, vector, decimal_mass + GUARD)
        low, high = _bisection_bracket(binary_shadow, vector, eta)

        norm_square = _dot(vector, vector)
        binary_inverse_q = _quadratic(real_inverse(binary_shadow), vector)
        decimal_inverse_q = _quadratic(real_inverse(decimal_shadow), vector)
        binary_determinant_identity = (
            Fraction(1) + binary_mass * binary_inverse_q / norm_square
        )
        decimal_determinant_identity = (
            Fraction(1) + decimal_mass * decimal_inverse_q / norm_square
        )

        a_reg = binary_above
        tau = (binary_mass + GUARD) / norm_square
        jet = cut_row(vector)
        route = exact_report(a_reg, jet, tau)
        reconstructed = endpoint_gap(a_reg, jet, tau)
        route_matches_shadow = reconstructed == real_to_cut(binary_shadow)

        wrong = tuple(Fraction(int(i == 0)) for i in range(size))
        wrong_line_still_adverse = (
            real_symmetric_inertia(
                _rank_one_update(binary_shadow, wrong, binary_mass)
            ).negative
            > 0
        )

        node_checks = {
            "binary_shadow_has_exactly_one_negative_direction": binary_inertia == Inertia(1, 0, size - 1),
            "decimal_shadow_has_exactly_one_negative_direction": decimal_inertia == Inertia(1, 0, size - 1),
            "binary_declared_wall_is_still_adverse": binary_wall_inertia.negative == 1,
            "binary_determinant_lemma_zero_is_exact": binary_determinant_identity == 0,
            "decimal_determinant_lemma_zero_is_exact": decimal_determinant_identity == 0,
            "binary_below_mass_remains_adverse": real_symmetric_inertia(binary_below).negative == 1,
            "binary_critical_mass_has_one_kernel": real_symmetric_inertia(binary_at) == Inertia(0, 1, size - 1),
            "binary_above_mass_is_strictly_positive": real_symmetric_inertia(binary_above) == Inertia(0, 0, size),
            "decimal_critical_mass_has_one_kernel": real_symmetric_inertia(decimal_at) == Inertia(0, 1, size - 1),
            "decimal_above_mass_is_strictly_positive": real_symmetric_inertia(decimal_above) == Inertia(0, 0, size),
            "bisection_bracket_contains_exact_binary_mass": low < binary_mass <= high,
            "bisection_width_is_below_guard": high - low < GUARD,
            "route_e_engine_reconstructs_original_binary_shadow": route_matches_shadow,
            "route_e_engine_reports_supercritical_scalar": (
                route["status"] == ROUTE_E_PASS
                and Fraction(str(route["scalar_obstruction"])) > 1
            ),
            "wrong_boundary_axis_does_not_heal": wrong_line_still_adverse,
        }
        for name, value in node_checks.items():
            all_checks[f"{eta_text}:{name}"] = value

        per_node[eta_text] = {
            "binary_shadow_inertia": asdict(binary_inertia),
            "decimal_shadow_inertia": asdict(decimal_inertia),
            "binary_wall_inertia": asdict(binary_wall_inertia),
            "decimal_wall_inertia": asdict(decimal_wall_inertia),
            "binary_critical_mass": str(binary_mass),
            "decimal_critical_mass": str(decimal_mass),
            "binary_critical_mass_over_eta_c": str(binary_ratio),
            "decimal_critical_mass_over_eta_c": str(decimal_ratio),
            "binary_ratio_decimal": float(binary_ratio),
            "decimal_ratio_decimal": float(decimal_ratio),
            "embedding_mass_drift": str(decimal_mass - binary_mass),
            "bisection_bracket": [str(low), str(high)],
            "bisection_width": str(high - low),
            "route_e_guarded_scalar": route["scalar_obstruction"],
            "route_e_guarded_inertia": route["endpoint_gap_inertia"],
            "checks": node_checks,
        }

    binary_min = min(binary_ratios)
    binary_max = max(binary_ratios)
    decimal_min = min(decimal_ratios)
    decimal_max = max(decimal_ratios)
    all_checks["ratio_equality_is_reported_not_assumed"] = True
    passed = all(all_checks.values())

    body: dict[str, object] = {
        "schema": "rh-framework-l0-finite-shadow-exact-demand-v2",
        "status": PASS if passed else FAIL,
        "data_pin": DATA_PIN,
        "method": {
            "critical_mass": "-(v^T v)/(v^T B^{-1}v)",
            "binary_arithmetic": "exact Fraction after the original float embedding",
            "decimal_arithmetic": "exact Fraction from the committed decimal strings",
            "bisection_role": "negative control only; not the certificate value",
            "line_source": "exact negative witness of the binary declared lower wall",
        },
        "per_node": per_node,
        "ratio_summary": {
            "binary": {
                "minimum": str(binary_min),
                "maximum": str(binary_max),
                "spread": str(binary_max - binary_min),
                "exactly_constant_across_nodes": binary_min == binary_max,
            },
            "decimal": {
                "minimum": str(decimal_min),
                "maximum": str(decimal_max),
                "spread": str(decimal_max - decimal_min),
                "exactly_constant_across_nodes": decimal_min == decimal_max,
            },
        },
        "checks": all_checks,
        "claim_boundary": {
            "finite_shadow_one_line_demand": "EXACTLY_RECOMPUTED_IN_TWO_EMBEDDINGS",
            "full_complex_packet": "NOT_CLAIMED_REAL_SYMMETRIC_SHADOW_ONLY",
            "completed_target_j_sigma": "NOT_IDENTIFIED",
            "actual_route_e_source_binding": "OPEN",
            "k0_nonnegative": "NOT_PROVED",
            "riemann_hypothesis": "OPEN",
        },
    }
    body["certificate_sha256"] = _canonical_sha256(body)
    return body
