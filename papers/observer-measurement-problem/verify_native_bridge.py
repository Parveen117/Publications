"""Exact finite controls for OMP-2's typed native-record bridge.

The written proof covers all admitted inputs; this checks rational examples
and reconstructs the hidden-memory witness using native signed path updates.
Python 3.12 only, matching the source repository's verified environment.
"""

from collections import defaultdict
from fractions import Fraction as F
import sys


Port = tuple[int, int]
Label = tuple[int, int, int, int]  # address, role, record b, record c


def overlap(u: int, v: int) -> F:
    """B(mu,K mu)/B(mu,mu), calculated before any probability adapter."""
    assert u or v
    return F(2 * u * v, u * u + v * v)


def adapter_readings(kappa: F) -> tuple[F, F, F, F]:
    """q_0, q_(pi/2), V² and D_F² under OMP-1's declared quantum adapter."""
    return (F(1, 2) + kappa / 2, F(1, 2), kappa**2, 1 - kappa**2)


def reduced_pair(state: dict[Label, int], scale_squared: F) -> dict[
    tuple[Port, Port], F
]:
    """Contract all record labels, retaining native address and role ports."""
    by_port: dict[Port, dict[tuple[int, int], int]] = defaultdict(dict)
    for (x, a, b, c), amplitude in state.items():
        by_port[(x, a)][(b, c)] = amplitude
    result = {}
    for p, left in by_port.items():
        for q, right in by_port.items():
            value = scale_squared * sum(
                coefficient * right.get(record, 0)
                for record, coefficient in left.items()
            )
            if value:
                result[p, q] = value
    return result


def next_native_step(state: dict[Label, int]) -> dict[Label, int]:
    """Apply R18 U, then R20 W on slot b; common amplitude factor 1/sqrt(2)."""
    result = defaultdict(int)
    for (x, a, b, c), coefficient in state.items():
        for output_role in (0, 1):
            sign = -1 if (a, output_role) == (1, 1) else 1
            direction = 1 if output_role == 0 else -1
            output_b = b ^ output_role
            result[(x + direction, output_role, output_b, c)] += sign * coefficient
    return {label: value for label, value in result.items() if value}


def current(pair: dict[tuple[Port, Port], F], x: int) -> F:
    return pair.get(((x, 0), (x, 1)), F(0)) + pair.get(
        ((x, 1), (x, 0)), F(0)
    )


def energy(pair: dict[tuple[Port, Port], F], x: int) -> F:
    return pair.get(((x, 0), (x, 0)), F(0)) + pair.get(
        ((x, 1), (x, 1)), F(0)
    )


def main() -> None:
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12 for this exact control.")

    for u, v in ((1, 3), (1, -3), (1, 0), (1, 1), (2, 5)):
        kappa = overlap(u, v)
        assert -1 <= kappa <= 1
        q_zero, q_quarter, visibility_square, distinction_square = (
            adapter_readings(kappa)
        )
        assert q_zero == F((u + v) ** 2, 2 * (u * u + v * v))
        assert q_quarter == F(1, 2)
        assert visibility_square + distinction_square == 1
    assert overlap(1, 3) == F(3, 5)
    assert adapter_readings(overlap(1, 3)) == (
        F(4, 5), F(1, 2), F(9, 25), F(16, 25)
    )
    assert adapter_readings(overlap(1, -3))[0] == F(1, 5)
    assert adapter_readings(overlap(1, 0))[0] == F(1, 2)
    assert adapter_readings(overlap(1, 1))[0] == F(1)

    # Each initial coefficient is multiplied by 1/sqrt(2).
    omega = {(1, 0, 0, 0): 1, (-1, 1, 1, 0): 1}
    xi = {(1, 0, 0, 0): 1, (-1, 1, 1, 1): 1}
    before_omega = reduced_pair(omega, F(1, 2))
    before_xi = reduced_pair(xi, F(1, 2))
    assert before_omega == before_xi
    assert before_omega == {
        ((1, 0), (1, 0)): F(1, 2),
        ((-1, 1), (-1, 1)): F(1, 2),
    }

    # The same U then W_b acts on both; the new factor is 1/2 per amplitude.
    after_omega = reduced_pair(next_native_step(omega), F(1, 4))
    after_xi = reduced_pair(next_native_step(xi), F(1, 4))
    assert energy(after_omega, 0) == energy(after_xi, 0) == F(1, 2)
    assert current(after_omega, 0) == F(1, 2)
    assert current(after_xi, 0) == 0
    assert after_omega != after_xi

    # A record-only invertible relabelling changes no unresolved pair entry.
    relabelled = {
        (x, a, b ^ 1, c): coefficient
        for (x, a, b, c), coefficient in next_native_step(omega).items()
    }
    assert reduced_pair(relabelled, F(1, 4)) == after_omega
    print("PASS OMP-2: native overlap, typed adapter, fixed-step memory witness")


if __name__ == "__main__":
    main()
