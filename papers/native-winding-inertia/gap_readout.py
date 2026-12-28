"""Estimate a conditional moment-gap interval from dimensionless readings."""
import argparse
import json
from pathlib import Path
from sweep_triangle import factor
from triangle import Q, Box, box, UNIT, log_factor, sqrt_box

KEYS = {"t", "winding_bound", "ab", "bc", "ac", "log_mB_over_mA", "log_mC_over_mB"}


def interval(pair):
    if type(pair) is not list or len(pair) != 2 or any(type(x) is not str for x in pair):
        raise ValueError("expected a pair of rational strings")
    a, b = map(Q, pair)
    if a > b:
        raise ValueError("reversed interval")
    return Box(box(a).lo, box(b).hi)


def estimate(data):
    if type(data) is not dict or set(data) != KEYS or type(data["t"]) is not str:
        raise ValueError("incorrect reading schema")
    t, N = Q(data["t"]), data["winding_bound"]
    if t <= 0 or type(N) is not int or N < 0 or box(t*t).lo <= 0:
        raise ValueError("positive resolved spacing and nonnegative integer bound required")
    f = box(factor(N, t))
    if f.lo <= 0:
        raise ValueError("spacing too wide for this two-sided estimate")
    x, y, z = (interval(data[key]) for key in ("ab", "bc", "ac"))
    if not all(0 <= value.lo <= value.hi < UNIT for value in (x, y, z)):
        raise ValueError("expected three half-trace excesses in [0,1)")
    a, b, cross = x*(2+x), y*(2+y), x+y+x*y-z
    if (a*b-cross*cross).hi < 0:
        raise ValueError("impossible shape triangle")
    gx, gy = log_factor(x), log_factor(y)
    turn = 2*sqrt_box(a*gx*gx+b*gy*gy+2*cross*gx*gy)/box(t*t)
    left, right = (interval(data[key]) for key in ("log_mB_over_mA", "log_mC_over_mB"))
    response = 4*(left-right)/box(t*t)
    if response.hi < 0 or response.lo > UNIT or turn.lo > UNIT:
        raise ValueError("outside the calibrated source range")
    P = Box(max(0, response.lo), min(UNIT, response.hi))
    R = Box(turn.lo, min(UNIT, turn.hi))
    lower = max(0, (box(1)-(R/f)*(R/f)).lo)
    upper = min(UNIT, (P*P-R*R).hi)
    if lower > upper:
        raise ValueError("empty source interval")
    return R, P, Box(lower, upper)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readings", type=Path)
    args = parser.parse_args()
    try:
        values = estimate(json.loads(args.readings.read_text(encoding="utf-8")))
    except (ValueError, ZeroDivisionError, OSError) as error:
        parser.error(str(error))
    result = {name: value.decimals(12) for name, value in
              zip(("turn", "response", "conditional_gap_squared"), values, strict=True)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
