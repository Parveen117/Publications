from __future__ import annotations

r"""Exact D03 structural core for the finite Birman--Schwinger obstruction.

The module proves the finite algebra consumed by the D03 dock over rational
cut scalars. It does not import NumPy/SciPy, use floating tolerances, prove the
analytic source floor, or promote D03/RH.

For a positive rational source matrix S and a cut-scalar source map V,

    F = S - V V^\dagger,
    B = V^\dagger S^{-1} V,

the exact block-congruence identities imply

    N_-(F) = N_+(B-I),
    dim ker F = dim ker(B-I).

The rank-at-most-five budget is typed as one odd boundary channel plus at most
four Feshbach channels. The Pythagorean role is source-native: the Gram energy
c^\dagger B c decomposes through the rational LDL factors of S as a weighted
sum of NativeCutScalar dagger-squares.
"""

from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from typing import Any, Iterable, Sequence

from .native_summability import NativeCutScalar


Cut = NativeCutScalar
RealMatrix = tuple[tuple[Fraction, ...], ...]
CutMatrix = tuple[tuple[Cut, ...], ...]
CutVector = tuple[Cut, ...]


def _fraction(value: Fraction | int | str) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def real_matrix(rows: Iterable[Iterable[Fraction | int | str]]) -> RealMatrix:
    result = tuple(tuple(_fraction(value) for value in row) for row in rows)
    if not result:
        return tuple()
    width = len(result[0])
    if any(len(row) != width for row in result):
        raise ValueError("matrix rows must have equal length")
    return result


def cut_matrix(rows: Iterable[Iterable[Any]]) -> CutMatrix:
    result = tuple(tuple(Cut.coerce(value) for value in row) for row in rows)
    if not result:
        return tuple()
    width = len(result[0])
    if any(len(row) != width for row in result):
        raise ValueError("matrix rows must have equal length")
    return result


def real_shape(matrix_: RealMatrix) -> tuple[int, int]:
    return (len(matrix_), len(matrix_[0]) if matrix_ else 0)


def cut_shape(matrix_: CutMatrix) -> tuple[int, int]:
    return (len(matrix_), len(matrix_[0]) if matrix_ else 0)


def real_zeros(rows: int, cols: int) -> RealMatrix:
    return tuple(tuple(Fraction(0) for _ in range(cols)) for _ in range(rows))


def cut_zeros(rows: int, cols: int) -> CutMatrix:
    return tuple(tuple(Cut.zero() for _ in range(cols)) for _ in range(rows))


def real_identity(size: int) -> RealMatrix:
    return tuple(
        tuple(Fraction(int(i == j)) for j in range(size))
        for i in range(size)
    )


def cut_identity(size: int) -> CutMatrix:
    return tuple(
        tuple(Cut.one() if i == j else Cut.zero() for j in range(size))
        for i in range(size)
    )


def real_transpose(matrix_: RealMatrix) -> RealMatrix:
    rows, cols = real_shape(matrix_)
    return tuple(tuple(matrix_[i][j] for i in range(rows)) for j in range(cols))


def cut_dagger(matrix_: CutMatrix) -> CutMatrix:
    rows, cols = cut_shape(matrix_)
    return tuple(
        tuple(matrix_[i][j].dagger() for i in range(rows))
        for j in range(cols)
    )


def real_add(left: RealMatrix, right: RealMatrix) -> RealMatrix:
    if real_shape(left) != real_shape(right):
        raise ValueError("real matrix addition shape mismatch")
    rows, cols = real_shape(left)
    return tuple(
        tuple(left[i][j] + right[i][j] for j in range(cols))
        for i in range(rows)
    )


def real_subtract(left: RealMatrix, right: RealMatrix) -> RealMatrix:
    if real_shape(left) != real_shape(right):
        raise ValueError("real matrix subtraction shape mismatch")
    rows, cols = real_shape(left)
    return tuple(
        tuple(left[i][j] - right[i][j] for j in range(cols))
        for i in range(rows)
    )


def cut_add(left: CutMatrix, right: CutMatrix) -> CutMatrix:
    if cut_shape(left) != cut_shape(right):
        raise ValueError("cut matrix addition shape mismatch")
    rows, cols = cut_shape(left)
    return tuple(
        tuple(left[i][j] + right[i][j] for j in range(cols))
        for i in range(rows)
    )


def cut_subtract(left: CutMatrix, right: CutMatrix) -> CutMatrix:
    if cut_shape(left) != cut_shape(right):
        raise ValueError("cut matrix subtraction shape mismatch")
    rows, cols = cut_shape(left)
    return tuple(
        tuple(left[i][j] - right[i][j] for j in range(cols))
        for i in range(rows)
    )


def real_matmul(left: RealMatrix, right: RealMatrix) -> RealMatrix:
    lr, lc = real_shape(left)
    rr, rc = real_shape(right)
    if lc != rr:
        raise ValueError("real matrix multiplication shape mismatch")
    return tuple(
        tuple(
            sum((left[i][k] * right[k][j] for k in range(lc)), Fraction(0))
            for j in range(rc)
        )
        for i in range(lr)
    )


def cut_matmul(left: CutMatrix, right: CutMatrix) -> CutMatrix:
    lr, lc = cut_shape(left)
    rr, rc = cut_shape(right)
    if lc != rr:
        raise ValueError("cut matrix multiplication shape mismatch")
    return tuple(
        tuple(
            sum((left[i][k] * right[k][j] for k in range(lc)), Cut.zero())
            for j in range(rc)
        )
        for i in range(lr)
    )


def real_cut_matmul(left: RealMatrix, right: CutMatrix) -> CutMatrix:
    lr, lc = real_shape(left)
    rr, rc = cut_shape(right)
    if lc != rr:
        raise ValueError("real/cut matrix multiplication shape mismatch")
    return tuple(
        tuple(
            sum((left[i][k] * right[k][j] for k in range(lc)), Cut.zero())
            for j in range(rc)
        )
        for i in range(lr)
    )


def cut_real_matmul(left: CutMatrix, right: RealMatrix) -> CutMatrix:
    lr, lc = cut_shape(left)
    rr, rc = real_shape(right)
    if lc != rr:
        raise ValueError("cut/real matrix multiplication shape mismatch")
    return tuple(
        tuple(
            sum((left[i][k] * right[k][j] for k in range(lc)), Cut.zero())
            for j in range(rc)
        )
        for i in range(lr)
    )


def real_to_cut(matrix_: RealMatrix) -> CutMatrix:
    return tuple(tuple(Cut(value, 0) for value in row) for row in matrix_)


def cut_is_hermitian(matrix_: CutMatrix) -> bool:
    rows, cols = cut_shape(matrix_)
    return rows == cols and matrix_ == cut_dagger(matrix_)


def real_is_symmetric(matrix_: RealMatrix) -> bool:
    rows, cols = real_shape(matrix_)
    return rows == cols and matrix_ == real_transpose(matrix_)


def real_inverse(matrix_: RealMatrix) -> RealMatrix:
    rows, cols = real_shape(matrix_)
    if rows != cols:
        raise ValueError("inverse requires a square real matrix")
    n = rows
    identity = real_identity(n)
    work = [list(matrix_[i]) + list(identity[i]) for i in range(n)]
    for col in range(n):
        pivot_row = next((i for i in range(col, n) if work[i][col] != 0), None)
        if pivot_row is None:
            raise ValueError("matrix is singular")
        work[col], work[pivot_row] = work[pivot_row], work[col]
        pivot = work[col][col]
        work[col] = [entry / pivot for entry in work[col]]
        for row in range(n):
            if row == col:
                continue
            factor = work[row][col]
            if factor == 0:
                continue
            work[row] = [
                work[row][j] - factor * work[col][j]
                for j in range(2 * n)
            ]
    return tuple(
        tuple(work[i][n + j] for j in range(n))
        for i in range(n)
    )


def real_rank(matrix_: RealMatrix) -> int:
    rows, cols = real_shape(matrix_)
    work = [list(row) for row in matrix_]
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if work[r][col] != 0), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][col]
        work[rank] = [value / scale for value in work[rank]]
        for row in range(rows):
            if row == rank:
                continue
            factor = work[row][col]
            if factor != 0:
                work[row] = [
                    work[row][j] - factor * work[rank][j]
                    for j in range(cols)
                ]
        rank += 1
        if rank == rows:
            break
    return rank


def cut_realification(matrix_: CutMatrix) -> RealMatrix:
    rows, cols = cut_shape(matrix_)
    top = tuple(
        tuple(matrix_[i][j].radial for j in range(cols))
        + tuple(-matrix_[i][j].turn for j in range(cols))
        for i in range(rows)
    )
    bottom = tuple(
        tuple(matrix_[i][j].turn for j in range(cols))
        + tuple(matrix_[i][j].radial for j in range(cols))
        for i in range(rows)
    )
    return top + bottom


def cut_rank(matrix_: CutMatrix) -> int:
    rank = real_rank(cut_realification(matrix_))
    if rank % 2:
        raise ArithmeticError("cut-linear rank realification must be even")
    return rank // 2


@dataclass(frozen=True)
class Inertia:
    negative: int
    zero: int
    positive: int

    def __add__(self, other: "Inertia") -> "Inertia":
        return Inertia(
            self.negative + other.negative,
            self.zero + other.zero,
            self.positive + other.positive,
        )

    @property
    def dimension(self) -> int:
        return self.negative + self.zero + self.positive


def _permute_symmetric(matrix_: RealMatrix, order: Sequence[int]) -> RealMatrix:
    return tuple(tuple(matrix_[i][j] for j in order) for i in order)


def real_symmetric_inertia(matrix_: RealMatrix) -> Inertia:
    """Return exact inertia by rational symmetric congruence elimination."""

    if not real_is_symmetric(matrix_):
        raise ValueError("inertia requires a real symmetric matrix")
    n, _ = real_shape(matrix_)
    if n == 0:
        return Inertia(0, 0, 0)

    diagonal = next((i for i in range(n) if matrix_[i][i] != 0), None)
    if diagonal is not None:
        order = (diagonal,) + tuple(i for i in range(n) if i != diagonal)
        moved = _permute_symmetric(matrix_, order)
        pivot = moved[0][0]
        remainder = tuple(
            tuple(
                moved[i][j] - moved[i][0] * moved[0][j] / pivot
                for j in range(1, n)
            )
            for i in range(1, n)
        )
        head = Inertia(int(pivot < 0), 0, int(pivot > 0))
        return head + real_symmetric_inertia(remainder)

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
        return Inertia(0, n, 0)

    i, j = off
    order = (i, j) + tuple(k for k in range(n) if k not in {i, j})
    moved = _permute_symmetric(matrix_, order)
    a = moved[0][1]
    remainder = tuple(
        tuple(
            moved[r][c]
            - (moved[r][0] * moved[1][c] + moved[r][1] * moved[0][c]) / a
            for c in range(2, n)
        )
        for r in range(2, n)
    )
    return Inertia(1, 0, 1) + real_symmetric_inertia(remainder)


def cut_hermitian_inertia(matrix_: CutMatrix) -> Inertia:
    if not cut_is_hermitian(matrix_):
        raise ValueError("cut inertia requires a Hermitian matrix")
    real_inertia = real_symmetric_inertia(cut_realification(matrix_))
    values = (
        real_inertia.negative,
        real_inertia.zero,
        real_inertia.positive,
    )
    if any(value % 2 for value in values):
        raise ArithmeticError("Hermitian realification inertia must be doubled")
    return Inertia(*(value // 2 for value in values))


def real_ldl_positive(matrix_: RealMatrix) -> tuple[RealMatrix, tuple[Fraction, ...]]:
    """Exact no-pivot LDL^T factorization of a positive-definite matrix."""

    if not real_is_symmetric(matrix_):
        raise ValueError("LDL factorization requires a symmetric matrix")
    n, _ = real_shape(matrix_)
    lower = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    diagonal: list[Fraction] = []
    for j in range(n):
        value = matrix_[j][j] - sum(
            lower[j][k] * lower[j][k] * diagonal[k]
            for k in range(j)
        )
        if value <= 0:
            raise ValueError("source matrix must be strictly positive definite")
        diagonal.append(value)
        for i in range(j + 1, n):
            numerator = matrix_[i][j] - sum(
                lower[i][k] * lower[j][k] * diagonal[k]
                for k in range(j)
            )
            lower[i][j] = numerator / value
    factor = tuple(tuple(row) for row in lower)
    diagonal_matrix = tuple(
        tuple(diagonal[i] if i == j else Fraction(0) for j in range(n))
        for i in range(n)
    )
    reconstructed = real_matmul(
        real_matmul(factor, diagonal_matrix),
        real_transpose(factor),
    )
    if reconstructed != matrix_:
        raise ArithmeticError("exact LDL reconstruction failed")
    return factor, tuple(diagonal)


def solve_lower_cut(lower: RealMatrix, vector: CutVector) -> CutVector:
    rows, cols = real_shape(lower)
    if rows != cols or len(vector) != rows:
        raise ValueError("lower solve shape mismatch")
    result: list[Cut] = []
    for i in range(rows):
        pivot = lower[i][i]
        if pivot == 0:
            raise ValueError("lower matrix is singular")
        value = vector[i] - sum(
            (lower[i][j] * result[j] for j in range(i)),
            Cut.zero(),
        )
        result.append(Cut(value.radial / pivot, value.turn / pivot))
    return tuple(result)


def cut_apply(matrix_: CutMatrix, vector: CutVector) -> CutVector:
    rows, cols = cut_shape(matrix_)
    if len(vector) != cols:
        raise ValueError("cut matrix/vector shape mismatch")
    return tuple(
        sum((matrix_[i][j] * vector[j] for j in range(cols)), Cut.zero())
        for i in range(rows)
    )


def cut_vector_pairing(left: CutVector, right: CutVector) -> Cut:
    if len(left) != len(right):
        raise ValueError("vector pairing shape mismatch")
    return sum(
        (left[i].dagger() * right[i] for i in range(len(left))),
        Cut.zero(),
    )


def pythagorean_source_energy(
    source: RealMatrix,
    source_map: CutMatrix,
    coefficient: CutVector,
) -> dict[str, object]:
    """Decompose c^dagger Bc into exact weighted native dagger-squares."""

    n, n2 = real_shape(source)
    vr, vc = cut_shape(source_map)
    if n != n2 or vr != n or len(coefficient) != vc:
        raise ValueError("Pythagorean source-energy shape mismatch")
    lower, diagonal = real_ldl_positive(source)
    image = cut_apply(source_map, coefficient)
    reduced = solve_lower_cut(lower, image)
    weighted = tuple(
        reduced[i].norm_square() / diagonal[i]
        for i in range(n)
    )
    source_inverse = real_inverse(source)
    birman = cut_matmul(
        cut_dagger(source_map),
        real_cut_matmul(source_inverse, source_map),
    )
    direct = cut_vector_pairing(coefficient, cut_apply(birman, coefficient))
    total = sum(weighted, Fraction(0))
    return {
        "direct": direct,
        "weighted_terms": weighted,
        "weighted_sum": total,
        "identity_holds": direct == Cut(total, 0),
        "orientation_free": all(term >= 0 for term in weighted),
    }


def cut_block(
    top_left: CutMatrix,
    top_right: CutMatrix,
    bottom_left: CutMatrix,
    bottom_right: CutMatrix,
) -> CutMatrix:
    tlr, tlc = cut_shape(top_left)
    trr, trc = cut_shape(top_right)
    blr, blc = cut_shape(bottom_left)
    brr, brc = cut_shape(bottom_right)
    if tlr != trr or blr != brr or tlc != blc or trc != brc:
        raise ValueError("cut block matrix shape mismatch")
    return tuple(top_left[i] + top_right[i] for i in range(tlr)) + tuple(
        bottom_left[i] + bottom_right[i] for i in range(blr)
    )


def real_orthogonal_transport(
    source: RealMatrix,
    source_map: CutMatrix,
    chart: RealMatrix,
) -> tuple[RealMatrix, CutMatrix]:
    """Transport S and V by an exact real orthogonal ambient chart."""

    n, n2 = real_shape(source)
    vr, _ = cut_shape(source_map)
    qr, qc = real_shape(chart)
    if n != n2 or vr != n or (qr, qc) != (n, n):
        raise ValueError("orthogonal transport shape mismatch")
    if real_matmul(real_transpose(chart), chart) != real_identity(n):
        raise ValueError("ambient chart must be exact orthogonal")
    moved_source = real_matmul(
        real_matmul(chart, source),
        real_transpose(chart),
    )
    moved_map = real_cut_matmul(chart, source_map)
    return moved_source, moved_map


def orientation_flip(matrix_: CutMatrix) -> CutMatrix:
    return tuple(tuple(entry.dagger() for entry in row) for row in matrix_)


def transpose_without_dagger(matrix_: CutMatrix) -> CutMatrix:
    rows, cols = cut_shape(matrix_)
    return tuple(tuple(matrix_[i][j] for i in range(rows)) for j in range(cols))


@dataclass(frozen=True)
class D03SourceBudget:
    odd_boundary_channels: int
    feshbach_channels: int

    @property
    def total_columns(self) -> int:
        return self.odd_boundary_channels + self.feshbach_channels

    def validate(self) -> None:
        if self.odd_boundary_channels != 1:
            raise ValueError("D03 requires exactly one odd boundary source")
        if not 0 <= self.feshbach_channels <= 4:
            raise ValueError("D03 permits at most four Feshbach source channels")
        if self.total_columns > 5:
            raise ValueError("D03 adverse source range exceeds five channels")


def canonical_sha256(payload: object) -> str:
    data = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def _render_cut(value: Cut) -> dict[str, str]:
    return {"radial": str(value.radial), "turn": str(value.turn)}


def _render_cut_matrix(matrix_: CutMatrix) -> list[list[dict[str, str]]]:
    return [[_render_cut(value) for value in row] for row in matrix_]


def _render_inertia(value: Inertia) -> dict[str, int]:
    return {
        "negative": value.negative,
        "zero": value.zero,
        "positive": value.positive,
    }


def build_d03_structural_report(
    source: RealMatrix,
    source_map: CutMatrix,
    *,
    budget: D03SourceBudget,
    favorable_even_sign: bool,
    parity_additivity_declared: bool,
    native_chart_covariance_declared: bool,
) -> dict[str, object]:
    """Build the exact structural D03 Birman--Schwinger report."""

    budget.validate()
    n, n2 = real_shape(source)
    vr, r = cut_shape(source_map)
    if n == 0 or n != n2:
        raise ValueError("source must be a nonempty square matrix")
    if vr != n:
        raise ValueError("source map ambient dimension mismatch")
    if r != budget.total_columns:
        raise ValueError("source-map width does not match the declared 1+4 budget")
    if not favorable_even_sign:
        raise ValueError("single-sector reduction requires the favorable even sign")
    if not parity_additivity_declared:
        raise ValueError("single-sector reduction requires parity additivity")
    if not native_chart_covariance_declared:
        raise ValueError("single-sector reduction requires native chart covariance")

    source_inertia = real_symmetric_inertia(source)
    if source_inertia != Inertia(0, 0, n):
        raise ValueError("odd pure source must be strictly positive")
    real_ldl_positive(source)

    source_cut = real_to_cut(source)
    source_inverse = real_inverse(source)
    vv_dagger = cut_matmul(source_map, cut_dagger(source_map))
    full_odd = cut_subtract(source_cut, vv_dagger)
    birman = cut_matmul(
        cut_dagger(source_map),
        real_cut_matmul(source_inverse, source_map),
    )
    threshold = cut_subtract(birman, cut_identity(r))

    full_inertia = cut_hermitian_inertia(full_odd)
    threshold_inertia = cut_hermitian_inertia(threshold)
    source_rank = cut_rank(source_map)

    mixed = cut_block(
        source_cut,
        source_map,
        cut_dagger(source_map),
        cut_identity(r),
    )
    s_inv_v = real_cut_matmul(source_inverse, source_map)
    p = cut_block(
        cut_identity(n),
        tuple(tuple(-entry for entry in row) for row in s_inv_v),
        cut_zeros(r, n),
        cut_identity(r),
    )
    q = cut_block(
        cut_identity(n),
        cut_zeros(n, r),
        tuple(tuple(-entry for entry in row) for row in cut_dagger(source_map)),
        cut_identity(r),
    )
    p_result = cut_matmul(cut_dagger(p), cut_matmul(mixed, p))
    q_result = cut_matmul(cut_dagger(q), cut_matmul(mixed, q))
    expected_p = cut_block(
        source_cut,
        cut_zeros(n, r),
        cut_zeros(r, n),
        cut_subtract(cut_identity(r), birman),
    )
    expected_q = cut_block(
        full_odd,
        cut_zeros(n, r),
        cut_zeros(r, n),
        cut_identity(r),
    )

    inertia_identity = full_inertia.negative == threshold_inertia.positive
    kernel_identity = full_inertia.zero == threshold_inertia.zero
    positivity_equivalence = (full_inertia.negative == 0) == (
        threshold_inertia.positive == 0
    )

    coefficient = tuple(
        Cut(Fraction(index + 1, r + 1), Fraction((-1) ** index, r + 2))
        for index in range(r)
    )
    pythagorean = pythagorean_source_energy(source, source_map, coefficient)

    flipped_birman = cut_matmul(
        cut_dagger(orientation_flip(source_map)),
        real_cut_matmul(source_inverse, orientation_flip(source_map)),
    )
    orientation_inertia = cut_hermitian_inertia(
        cut_subtract(flipped_birman, cut_identity(r))
    )

    rotation = [list(row) for row in real_identity(n)]
    if n >= 2:
        rotation[0][0] = Fraction(3, 5)
        rotation[0][1] = Fraction(-4, 5)
        rotation[1][0] = Fraction(4, 5)
        rotation[1][1] = Fraction(3, 5)
    chart = tuple(tuple(row) for row in rotation)
    moved_source, moved_map = real_orthogonal_transport(source, source_map, chart)
    moved_inverse = real_inverse(moved_source)
    moved_birman = cut_matmul(
        cut_dagger(moved_map),
        real_cut_matmul(moved_inverse, moved_map),
    )
    moved_full = cut_subtract(
        real_to_cut(moved_source),
        cut_matmul(moved_map, cut_dagger(moved_map)),
    )
    expected_moved_full = real_cut_matmul(
        chart,
        cut_real_matmul(full_odd, real_transpose(chart)),
    )

    checks = {
        "source_is_exact_strictly_positive": source_inertia == Inertia(0, 0, n),
        "adverse_source_budget_is_one_plus_at_most_four": (
            budget.odd_boundary_channels == 1
            and budget.feshbach_channels <= 4
            and r <= 5
        ),
        "actual_source_rank_is_at_most_five": source_rank <= 5,
        "birman_matrix_is_cut_hermitian": cut_is_hermitian(birman),
        "full_odd_operator_is_cut_hermitian": cut_is_hermitian(full_odd),
        "source_schur_congruence_is_exact": p_result == expected_p,
        "finite_source_schur_congruence_is_exact": q_result == expected_q,
        "negative_inertia_matches_unit_threshold_count": inertia_identity,
        "kernel_matches_unit_threshold_kernel": kernel_identity,
        "positivity_is_equivalent_to_birman_le_identity": positivity_equivalence,
        "pythagorean_gram_identity_is_exact": bool(pythagorean["identity_holds"]),
        "pythagorean_terms_are_orientation_free": bool(
            pythagorean["orientation_free"]
        ),
        "orientation_flip_preserves_threshold_inertia": (
            orientation_inertia == threshold_inertia
        ),
        "exact_orthogonal_chart_preserves_birman_matrix": moved_birman == birman,
        "exact_orthogonal_chart_transports_full_operator": (
            moved_full == expected_moved_full
        ),
        "exact_orthogonal_chart_preserves_full_inertia": (
            cut_hermitian_inertia(moved_full) == full_inertia
        ),
        "parity_additivity_is_explicitly_declared": parity_additivity_declared,
        "favorable_even_sign_is_explicitly_declared": favorable_even_sign,
        "native_chart_covariance_is_explicitly_declared": (
            native_chart_covariance_declared
        ),
    }
    passed = all(checks.values())

    body: dict[str, object] = {
        "schema": "rh-framework-d03-compact-seam-integer-structural-core-v1",
        "status": (
            "PASS_D03_COMPACT_SEAM_INTEGER_STRUCTURAL_CORE"
            if passed
            else "FAIL_D03_COMPACT_SEAM_INTEGER_STRUCTURAL_CORE"
        ),
        "dimensions": {
            "ambient": n,
            "declared_source_columns": r,
            "actual_cut_rank": source_rank,
            "odd_boundary_channels": budget.odd_boundary_channels,
            "feshbach_channels": budget.feshbach_channels,
        },
        "objects": {
            "birman_matrix": _render_cut_matrix(birman),
            "full_odd_operator": _render_cut_matrix(full_odd),
        },
        "inertia": {
            "full_odd": _render_inertia(full_inertia),
            "birman_minus_identity": _render_inertia(threshold_inertia),
            "seam_charge_from_favorable_even_sector": full_inertia.negative,
            "finite_threshold_count": threshold_inertia.positive,
        },
        "pythagorean_gram": {
            "coefficient": [_render_cut(value) for value in coefficient],
            "direct": _render_cut(pythagorean["direct"]),
            "weighted_terms": [
                str(value) for value in pythagorean["weighted_terms"]
            ],
            "weighted_sum": str(pythagorean["weighted_sum"]),
        },
        "checks": dict(sorted(checks.items())),
        "claim_boundary": {
            "structural_finite_rank_inertia_reduction": (
                "PROVED_BY_EXACT_ALGEBRA"
            ),
            "native_pythagorean_gram_positivity": (
                "PROVED_BY_EXACT_DAGGER_SQUARES"
            ),
            "actual_mp_source_positivity_and_even_sign": (
                "PINNED_SOURCE_THEOREM_NOT_REPROVED_BY_THIS_FINITE_FIXTURE"
            ),
            "d03_overall": "OPEN_PENDING_ANALYTIC_SOURCE_AND_PROMOTION_AUDIT",
            "d04": "OPEN",
            "k0_nonnegative": "NOT_PROVED",
            "riemann_hypothesis": "OPEN",
        },
    }
    body["certificate_sha256"] = canonical_sha256(body)
    return body


def canonical_fixture() -> tuple[RealMatrix, CutMatrix, D03SourceBudget]:
    """Return a nontrivial exact fixture with one boundary plus four Feshbach slots."""

    source = real_matrix(
        [
            [4, 1, 0, 0, 0, 0],
            [1, 5, 1, 0, 0, 0],
            [0, 1, 6, 1, 0, 0],
            [0, 0, 1, 7, 1, 0],
            [0, 0, 0, 1, 8, 1],
            [0, 0, 0, 0, 1, 9],
        ]
    )
    source_map = cut_matrix(
        [
            [Cut(Fraction(1, 3), Fraction(1, 7)), 0, 0, 0, 0],
            [0, Cut(Fraction(1, 4), Fraction(-1, 8)), 0, 0, 0],
            [0, 0, Cut(Fraction(1, 5), Fraction(1, 9)), 0, 0],
            [0, 0, 0, Cut(Fraction(1, 6), Fraction(-1, 10)), 0],
            [0, 0, 0, 0, Cut(Fraction(1, 7), Fraction(1, 11))],
            [
                Cut(Fraction(1, 12), Fraction(-1, 13)),
                Cut(Fraction(1, 14), Fraction(1, 15)),
                Cut(Fraction(1, 16), Fraction(-1, 17)),
                Cut(Fraction(1, 18), Fraction(1, 19)),
                Cut(Fraction(1, 20), Fraction(-1, 21)),
            ],
        ]
    )
    return source, source_map, D03SourceBudget(1, 4)


def canonical_report() -> dict[str, object]:
    source, source_map, budget = canonical_fixture()
    return build_d03_structural_report(
        source,
        source_map,
        budget=budget,
        favorable_even_sign=True,
        parity_additivity_declared=True,
        native_chart_covariance_declared=True,
    )
