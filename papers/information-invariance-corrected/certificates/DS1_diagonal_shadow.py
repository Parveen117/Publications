"""DS1: exact finite diagonal-shadow controls.

This is a two-real-channel Euclidean adapter with a declared scale and
orientation.  It checks selected rational cases without turning every
physical scalar into a universal sqrt(2) correction, and distinguishes
unit diagonal differentiation from a change of variable s=sqrt(x).
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def dot(v, w):
    return sum((a * b for a, b in zip(v, w)), Q(0))


def mv(g, v):
    return tuple(dot(row, v) for row in g)


def transpose(g):
    return tuple(zip(*g))


def result():
    # Declared first reading e_x.q=a.  The paired real channels have
    # the same units and the positive orientation q=(a,a), a>0.
    a = Q(3, 5)
    ex, ey = (Q(1), Q(0)), (Q(0), Q(1))
    q = (a, a)
    x_shadow = dot(ex, q)
    full_norm_sq = dot(q, q)
    diag_numerator = q[0] + q[1]  # q.d=diag_numerator/sqrt(2)
    transverse_numerator = q[0] - q[1]
    assert x_shadow == a
    assert transverse_numerator == 0 and diag_numerator > 0
    assert full_norm_sq == 2 * x_shadow * x_shadow
    assert diag_numerator**2 / 2 == full_norm_sq

    # If the x-axis reports *intensity* rather than signed amplitude,
    # x_I=|a|^2.  Balanced orthogonal-channel intensity is 2*x_I,
    # and its magnitude is R(x_I)=sqrt(2*x_I), not sqrt(2)*x_I.
    intensity_x = x_shadow**2
    paired_intensity = 2 * intensity_x
    assert (intensity_x, paired_intensity) == (Q(9, 25), Q(18, 25))
    assert paired_intensity == full_norm_sq
    # dR/dx_I=1/sqrt(2*x_I), encoded without irrational floats.
    d_magnitude_d_intensity_sq = Q(1) / (2 * intensity_x)
    assert d_magnitude_d_intensity_sq == Q(25, 18)
    assert 2 * intensity_x * d_magnitude_d_intensity_sq == 1

    # The same individual channel intensities do not determine phase.
    # If amplitudes are superposed into one mode, the cross term differs.
    interference_by_cos = {
        cos_phase: 2 * intensity_x + 2 * intensity_x * cos_phase
        for cos_phase in (Q(-1), Q(0), Q(1))
    }
    assert tuple(interference_by_cos.values()) == (Q(0), Q(18, 25), Q(36, 25))

    # F(x,y)=x^2+2xy+3y^2.  The derivative along unit diagonal d=(1,1)/sqrt(2)
    # is (F_x+F_y)/sqrt(2), whereas d/dt F(t,t)=F_x+F_y.
    def f(x, y):
        return x * x + 2 * x * y + 3 * y * y

    def grad_f(x, y):
        return (2 * x + 2 * y, 2 * x + 6 * y)

    gradient = grad_f(a, a)
    unit_diag_derivative_numerator = sum(gradient, Q(0))
    unit_diag_derivative_sq = unit_diag_derivative_numerator**2 / 2
    t_derivative = unit_diag_derivative_numerator
    assert gradient == (Q(12, 5), Q(24, 5))
    assert t_derivative == Q(36, 5)
    assert unit_diag_derivative_sq == Q(648, 25)
    assert t_derivative**2 == 2 * unit_diag_derivative_sq
    # The coordinate change s=sqrt(2)*t gives f(t,t)=6t^2=3s^2.
    assert f(a, a) == 6 * a**2
    assert t_derivative == 12 * a

    # Same x shadow alone leaves y unrestricted.  An unequal second
    # channel invalidates the blanket sqrt(2) norm inference.
    unequal = (a, Q(4, 5))
    assert dot(ex, unequal) == x_shadow
    assert dot(unequal, unequal) == 1
    assert dot(unequal, unequal) != 2 * x_shadow**2
    assert unequal[0] - unequal[1] != 0

    # Opposite channel retains the same norm and x shadow but is
    # orthogonal to the +45-degree direction.  Norm alone is insufficient.
    opposite = (a, -a)
    assert dot(ex, opposite) == x_shadow
    assert dot(opposite, opposite) == full_norm_sq
    assert sum(opposite) == 0
    assert opposite[0] - opposite[1] == 2 * a

    # Rational 90-degree observer rotation.  Co-transport q, both axes,
    # and the direction; the projected shadow and length are preserved.
    g = ((Q(0), Q(-1)), (Q(1), Q(0)))
    assert tuple(dot(row_i, row_j) for row_i in g for row_j in g) == (1, 0, 0, 1)
    q_rot, ex_rot, ey_rot = mv(g, q), mv(g, ex), mv(g, ey)
    assert q_rot == (-a, a)
    assert dot(ex_rot, q_rot) == x_shadow
    assert dot(ey_rot, q_rot) == a
    assert dot(q_rot, q_rot) == full_norm_sq
    assert dot(ex, q_rot) == -a  # changing state but fixing apparatus differs
    # The gradient is a covector; with an orthogonal G it co-transports
    # as a vector.  Its unit-diagonal derivative is invariant.
    gradient_rot = mv(g, gradient)
    assert dot(gradient_rot, ex_rot) + dot(gradient_rot, ey_rot) == t_derivative

    # "root x" is a different operation: if s=sqrt(x), x=s^2,
    # dF/ds=2s*dF/dx.  For F(x)=x^2 at x=9/16 this is 27/16,
    # whereas the diagonal derivative has a fixed 1/sqrt(2) factor.
    x = Q(9, 16)
    s = Q(3, 4)
    assert s * s == x and x > 0
    df_dx = 2 * x
    dx_ds = 2 * s
    df_ds = df_dx * dx_ds
    direct_df_ds = 4 * s**3
    assert (df_dx, dx_ds, df_ds) == (Q(9, 8), Q(3, 2), Q(27, 16))
    assert df_ds == direct_df_ds
    assert df_ds**2 != 2 * df_dx**2

    return {
        "certificate": "DS1",
        "scope": "selected two-real-channel Euclidean adapter; no universal physical sqrt(2) or native lambda lift",
        "positive_equal_channel_amplitude": str(a),
        "x_shadow": str(x_shadow),
        "equal_channel_full_norm_squared": str(full_norm_sq),
        "x_intensity_if_shadow_reports_squared_amplitude": str(intensity_x),
        "balanced_orthogonal_channel_full_intensity": str(paired_intensity),
        "balanced_full_magnitude_from_intensity": "sqrt(2*x_intensity)=3*sqrt(2)/5",
        "balanced_magnitude_derivative_squared_wrt_x_intensity": str(d_magnitude_d_intensity_sq),
        "balanced_magnitude_derivative_identity": "2*x_intensity*(dR/dx_intensity)^2=1, with R>0",
        "coherent_superposition_intensity_for_cos_phase_minus_one_zero_plus_one": list(map(str, interference_by_cos.values())),
        "equal_channel_signed_diagonal_coordinate": "sqrt(2)*3/5",
        "equal_channel_transverse_coordinate": "0",
        "diagonal_polynomial": "F(x,y)=x^2+2xy+3y^2",
        "gradient_at_equal_channels": list(map(str, gradient)),
        "derivative_along_t_for_F_t_t": str(t_derivative),
        "unit_diagonal_directional_derivative": "18*sqrt(2)/5",
        "unit_diagonal_directional_derivative_squared": str(unit_diag_derivative_sq),
        "unequal_y_same_x_full_norm_squared": str(dot(unequal, unequal)),
        "naive_equal_channel_norm_squared_for_unequal_control": str(2 * x_shadow**2),
        "opposite_y_same_x_full_norm_squared": str(dot(opposite, opposite)),
        "opposite_y_signed_diagonal_coordinate": "0",
        "co_transported_x_shadow": str(dot(ex_rot, q_rot)),
        "transported_state_fixed_old_x_shadow": str(dot(ex, q_rot)),
        "root_x_example_x": str(x),
        "root_x_example_s": str(s),
        "root_x_derivative_df_dx": str(df_dx),
        "root_x_derivative_df_ds": str(df_ds),
        "general_physical_quantity_reconstruction_from_x_alone": "NOT_IDENTIFIED",
    }


def canonical_bytes(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    payload = canonical_bytes(result())
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "DS1_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_DS1.sha256").write_text(digest + "\n")
    else:
        assert not sys.argv[1:], "usage: DS1_diagonal_shadow.py [--record]"
        if (ROOT / "EXPECTED_DS1.sha256").read_text().strip() != digest:
            raise SystemExit("DS1 pin mismatch")
        if (ROOT / "DS1_RESULT.json").read_bytes() != payload:
            raise SystemExit("DS1 result mismatch")
    print(f"DS1 PASS {digest}")


if __name__ == "__main__":
    verify()
