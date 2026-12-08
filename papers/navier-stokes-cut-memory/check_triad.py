"""Independent quadrature of the NS-1/2/3 return examples.

This sanity check does not prove a universal PDE statement.
"""

import math
import sys


def numerical_source_probe(
    m: int, hidden_sign: int, low_amplitude: float, scale: int = 1, grid: int = 96
) -> float:
    """Pair the full advective term with a unit low-wave test field."""
    total = 0.0
    for i in range(grid):
        x = 2 * math.pi * scale * i / grid
        for j in range(grid):
            y = 2 * math.pi * scale * j / grid
            b = m * x + y
            c = (m + 1) * x + y
            ux = math.cos(b) + hidden_sign * math.cos(c)
            uy = (
                low_amplitude * math.sin(x)
                - m * math.cos(b)
                - (m + 1) * hidden_sign * math.cos(c)
            )
            dy_dx = (
                low_amplitude * math.cos(x)
                + m * m * math.sin(b)
                + (m + 1) ** 2 * hidden_sign * math.sin(c)
            )
            dy_dy = m * math.sin(b) + (m + 1) * hidden_sign * math.sin(c)
            total += math.sin(x) * (ux * dy_dx + uy * dy_dy)
    # x and y in the loop are angles. The physical derivative adds 2*pi*scale.
    return 2 * math.pi * scale * total / (grid * grid)


def main() -> None:
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Run this check under Python 3.12.")
    n, m = 1, 3
    assert m >= n + 2
    for sign in (+1, -1):
        expected = sign * math.pi * (2 * m + 1) / 2
        for low_amplitude in (1.0, 0.0):
            observed = numerical_source_probe(m, sign, low_amplitude)
            print(
                f"sign={sign:+d} low={low_amplitude:.0f} "
                f"source_probe={observed:.14f} expected={expected:.14f}"
            )
            if abs(observed - expected) > 1e-10:
                raise AssertionError("The observed source differs from NS-T2/NS2-T3.")
        # At zero low amplitude, the source probe is nonzero but flux is
        # low_amplitude * source_probe = 0 (NS2-T3).
    for scale in (1, 2, 3):
        probe = numerical_source_probe(2, +1, 0.0, scale=scale)
        expected = 5 * math.pi * scale / 2
        print(f"scaled_cut={scale} source_probe={probe:.14f} expected={expected:.14f}")
        if abs(probe - expected) > 1e-10:
            raise AssertionError("The scaled source differs from NS3-T2.")


if __name__ == "__main__":
    main()
