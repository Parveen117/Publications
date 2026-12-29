"""Pointwise contraction data, exact joint feasibility for either coupling sign."""
from fractions import Fraction as Q
from collections import Counter


def exact(value):
    if isinstance(value, (float, bool)):
        raise TypeError("Supply exact rational inputs")
    return Q(value)


def observations(rows):
    rows = [tuple(map(exact, row)) for row in rows]
    if not rows or any(len(r) != 4 or min(r[2:]) < 0 for r in rows):
        raise ValueError("Need (density, sum, density_error, sum_error) with nonnegative bounds")
    return rows


def band(rows, coupling):
    """Closed interval of allowed Lambda at fixed kappa, or None."""
    k = exact(coupling)
    centers = [(s-k*r, ds+abs(k)*dr) for r, s, dr, ds in observations(rows)]
    lower = max(v-d for v, d in centers)
    upper = min(v+d for v, d in centers)
    return None if lower > upper else (lower, upper)


def slope(rows, sign=1):
    """Closed feasible interval for |kappa| at this sign. Upper None means unbounded."""
    if sign not in (1, -1):
        raise ValueError("Use sign +1 or -1")
    data = observations(rows)
    lower, upper = Q(0), None
    for r, s, dr, ds in data:
        for t, u, dt, du in data:
            # s-ds - (u+du) <= |k| (sign*(r-t) + dr + dt).
            gap = s-ds-u-du
            a = sign*(r-t)+dr+dt
            if a > 0:
                lower = max(lower, gap/a)
            elif a < 0:
                upper = gap/a if upper is None else min(upper, gap/a)
            elif gap > 0:
                return None
    return None if upper is not None and lower > upper else (lower, upper)


def run():
    import sympy as s
    from compass import frames, ETA, design, pack, PAIRS
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    F = frames()
    T = s.diag(1, s.Rational(11, 16), -s.Rational(7, 16), -s.Rational(7, 16))
    G = 2*T+ETA
    ric = G-s.trace(ETA*G)*ETA/2
    P = (ric-s.trace(ETA*ric)*ETA/6)/2
    H = s.diag(*(ETA[i, i]*P[j, j]+ETA[j, j]*P[i, i] for i, j in PAIRS))
    readings = design(F)*pack(H)
    rows = []
    for i, f in enumerate(F):
        rho = Q((f[:, 0].T*T*f[:, 0])[0])
        total = Q(sum(readings[3*i:3*i+3, :]))
        check("geometry", total == 2*rho-1 and 1 <= rho <= 4)
        rows.append((rho, total, Q(1, 10), Q(1, 10)))
    check("geometry", rows[0][0] == 1 and rows[1][0] == rows[4][0] == 4)
    fit = slope(rows[:2])
    check("calibration", fit == (Q(29, 16), Q(31, 14)))
    check("calibration", slope(rows) == fit and slope(rows, -1) is None)
    check("calibration", band(rows, 2) == (Q(-13, 10), Q(-7, 10)))
    for k in fit:
        b = band(rows, k)
        check("boundary", b is not None and b[0] == b[1])
    check("boundary", band(rows, fit[0]-Q(1, 1000)) is None)
    check("boundary", band(rows, fit[1]+Q(1, 1000)) is None)
    bad = rows.copy()
    bad[4] = (Q(4), Q(8), Q(1, 10), Q(1, 10))
    check("disagreement", slope(bad) is None and slope(bad, -1) is None)
    check("sign", slope([(-r, t, a, b) for r, t, a, b in rows], -1) == fit)
    check("zero", slope([(1, 2, 0, 0), (2, 2, 0, 0)]) == (0, 0))
    check("unbounded", slope([(1, 2, 0, 0)]*2) == (0, None))
    check("parallel", slope([(1, 2, 0, 0), (1, 3, 0, 0)]) is None)
    for invalid in ([], [(0, 0, -1, 0)], [(0, 0, 0)], [(1.0, 1, 1, 1)]):
        try:
            slope(invalid)
        except (TypeError, ValueError):
            check("rejected_input", True)
        else:
            raise ArithmeticError("invalid input accepted")
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "synthetic_readings": [list(map(str, row[:2])) for row in rows],
            "coupling": list(map(str, fit)),
            "Lambda_at_2": list(map(str, band(rows, 2))),
            "fifth_sum_changed_to_8": "infeasible"}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
