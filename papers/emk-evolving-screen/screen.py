"""Exact finite EMK screen construction on calibrated real vectors.

Columns represent vectors. Rows represent linear readings. The upstream
map C never changes. The acquisition device must still have access to Cx.
"""
import sympy as sp


def projector(rows):
    """Orthogonal projector onto a row span, including the empty span."""
    rows = sp.Matrix(rows)
    basis = rows.rowspace()
    if not basis:
        return sp.zeros(rows.cols)
    b = sp.Matrix.vstack(*basis)
    return b.T * (b * b.T).inv() * b


def extend_record(cut, record, target):
    """Return the next independent screen rows, or a cut-loss witness.

    cut maps onto its declared output space. record operates on that
    output. target operates on the original source. Exact rational mode.
    """
    cut, record, target = map(sp.Matrix, (cut, record, target))
    if record.cols != cut.rows or target.cols != cut.cols:
        raise ValueError("incompatible source and receive spaces")
    if any(a.is_Rational is not True for m in (cut, record, target) for a in m):
        raise ValueError("exact rational matrices required")
    if cut.rank() != cut.rows:
        raise ValueError("choose coordinates on the image of the cut")
    for v in cut.nullspace():
        if not (target * v).is_zero_matrix:
            return {"lost": v}
    a = target * cut.T * (cut * cut.T).inv()
    p = projector(record)
    residual = a * (sp.eye(p.rows) - p)
    basis = residual.rowspace()
    extra = sp.Matrix.vstack(*basis) if basis else sp.zeros(0, p.rows)
    return {"extra": extra, "next": p + projector(extra), "factor": a}


def optimal_pair(delta0, delta1, tolerance):
    """Return (cos tilt, sin tilt) for a one-step worst-case error contract."""
    data = [sp.sympify(v) for v in (delta0, delta1, tolerance)]
    if any(v.is_Rational is not True for v in data):
        raise ValueError("exact rational inputs required")
    d0, d1, tau = data
    if d0 < 0 or d1 <= 0 or tau < d1:
        raise ValueError("require delta0 >= 0 and tolerance >= delta1 > 0")
    root = sp.sqrt(tau**2 + d0**2 - d1**2)
    den = tau**2 + d0**2
    return (tau * root - d0 * d1) / den, (tau * d1 + d0 * root) / den


def wing(g, z, a, b):
    """New unit row as a column. Inputs g,z must be orthonormal."""
    return a * g + b * z


def follow(visible, delta0, delta1, tolerance):
    """Two visible coordinates and one residual, using the measured pair.

    Keep the measured bright direction. Rotate the perpendicular row
    towards the third coordinate. At zero use a declared fixed fallback.
    """
    y = sp.Matrix(visible)
    if y.shape != (2, 1) or any(v.is_Rational is not True for v in y):
        raise ValueError("two exact rational readings required")
    a, b = optimal_pair(delta0, delta1, tolerance)
    z = sp.Matrix([0, 0, 1])
    h = sp.Matrix([y[0], y[1], 0])
    fallback = bool(h.is_zero_matrix)
    h = sp.Matrix([1, 0, 0]) if fallback else h / sp.sqrt(h.dot(h))
    g = sp.Matrix([-h[1], h[0], 0])
    q = wing(g, z, a, b)
    return {"rows": sp.Matrix.hstack(h, q).T, "decoder": q / b,
            "fixed_fallback": fallback, "gain": b}


def curvature(q, u, v):
    """Compressed commutator on a differentiable constant-rank patch."""
    du, dv = q.diff(u), q.diff(v)
    return (q * (du * dv - dv * du) * q).applyfunc(sp.factor)
