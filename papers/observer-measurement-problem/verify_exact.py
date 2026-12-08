"""Exact rational controls for OMP-1's declared two-branch quantum adapter.

These finite controls check formulas and a blind setting; the written proof
handles the quantified statements. Run with Python 3.12.
"""

from fractions import Fraction as F
import sys


HALF = F(1, 2)


def readings(c_real: F, c_imag: F) -> tuple[F, F]:
    """Tr(E_0 rho), Tr(E_(pi/2) rho) for a normalized branch state."""
    return HALF + c_real, HALF - c_imag


def reconstruct(q_zero: F, q_quarter: F) -> tuple[F, F]:
    return q_zero - HALF, HALF - q_quarter


def held_out_diagonal(q_zero: F, q_quarter: F) -> tuple[F, F]:
    """Encode q_(pi/4) as a + b/sqrt(2), retaining rational coefficients."""
    return HALF, (q_zero - HALF) + (q_quarter - HALF)


def main() -> None:
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12 for this exact control.")

    gamma, distinguished = F(3, 5), F(4, 5)
    p_left = p_right = HALF
    c_real = gamma / 2
    assert c_real**2 <= p_left * p_right

    q_zero, q_quarter = readings(c_real, F(0))
    assert (q_zero, q_quarter) == (F(4, 5), HALF)
    assert reconstruct(q_zero, q_quarter) == (c_real, F(0))
    assert held_out_diagonal(q_zero, q_quarter) == (HALF, F(3, 10))
    visibility = 2 * c_real
    assert visibility**2 + distinguished**2 == 1
    assert gamma**2 + distinguished**2 == 1

    # A quarter-turn has the same populations but a distinct quadrature.
    turned = readings(F(0), c_real)
    opposite = readings(F(0), -c_real)
    assert turned == (HALF, F(1, 5))
    assert opposite == (HALF, F(4, 5))
    assert turned[0] == opposite[0]  # the single-setting negative control
    assert reconstruct(*turned) == (F(0), c_real)
    assert reconstruct(*opposite) == (F(0), -c_real)
    assert held_out_diagonal(*turned) == (HALF, -F(3, 10))

    # Orthogonal and identical second records mark the two limiting cases.
    assert readings(F(0), F(0)) == (HALF, HALF)
    assert readings(HALF, F(0)) == (F(1), HALF)

    # Unequal branch weights: the equal-prior record contrast has an inequality.
    p_left, p_right = F(9, 25), F(16, 25)
    c_real = F(3, 5) * F(4, 5) * gamma
    v_square = 4 * c_real**2
    assert c_real == F(36, 125)
    assert v_square + distinguished**2 == 1 - (p_left - p_right)**2 * gamma**2
    assert v_square + distinguished**2 < 1
    print("PASS OMP-1: two quadratures, blind setting, record limits, visibility budget")


if __name__ == "__main__":
    main()
