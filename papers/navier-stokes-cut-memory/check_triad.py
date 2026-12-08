"""Independent quadrature check of the NS-1 three-mode transfer coefficient.

This sanity check does not prove a universal PDE statement.
"""

import math
import sys


def numerical_flux(m: int, hidden_sign: int, grid: int = 96) -> float:
    """Average low-wave dot full advective term on the unit torus."""
    total = 0.0
    for i in range(grid):
        x = 2 * math.pi * i / grid
        for j in range(grid):
            y = 2 * math.pi * j / grid
            b = m * x + y
            c = (m + 1) * x + y
            ux = math.cos(b) + hidden_sign * math.cos(c)
            uy = math.sin(x) - m * math.cos(b) - (m + 1) * hidden_sign * math.cos(c)
            dy_dx = (
                math.cos(x)
                + m * m * math.sin(b)
                + (m + 1) ** 2 * hidden_sign * math.sin(c)
            )
            dy_dy = m * math.sin(b) + (m + 1) * hidden_sign * math.sin(c)
            total += math.sin(x) * (ux * dy_dx + uy * dy_dy)
    # x and y in the loop are angles. The physical derivative adds 2*pi.
    return 2 * math.pi * total / (grid * grid)


def main() -> None:
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Run this check under Python 3.12.")
    n, m = 1, 3
    assert m >= n + 2
    for sign in (+1, -1):
        observed = numerical_flux(m, sign)
        expected = sign * math.pi * (2 * m + 1) / 2
        print(f"sign={sign:+d} observed={observed:.14f} expected={expected:.14f}")
        if abs(observed - expected) > 1e-10:
            raise AssertionError("The observed triad flux differs from NS-T2.")


if __name__ == "__main__":
    main()
