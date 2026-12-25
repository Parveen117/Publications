#!/usr/bin/env python3
"""Replay exact finite checks for THEOREM.md, Python 3.12 standard library.

Angles and lengths use pi as unit. The quadratic values are squared.
Default operation is read-only. Use --emit to print canonical JSON.
"""

import argparse
import json
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
CERTIFICATE = HERE / "certificate.json"


def require(ok, detail):
    if not ok:
        raise ValueError(f"winding check failed: {detail}")


def rational(value):
    if type(value) not in (int, Q, str):
        raise TypeError("Use an integer, Fraction or rational string")
    return Q(value)


def parameter(n, c):
    c = rational(c)
    require(type(n) is int and n > 0 and 1 + n*c > 0, ("n, c", n, c))
    return c


def quadratic(x, c):
    return sum(t*t for t in x) + c*sum(x)**2


def shifted(x, k):
    return tuple(t - 2*j for t, j in zip(x, k, strict=True))


def sector_counts(x, m):
    """A2 in original order. Tied coordinates use the input order."""
    if not x or type(m) is not int:
        raise ValueError("Expected a nonempty list and an integer sector")
    q, r = divmod(m, len(x))
    order = sorted(range(len(x)), key=x.__getitem__, reverse=True)
    k = [q] * len(x)
    for j in order[:r]:
        k[j] += 1
    return tuple(k)


def minimum(angles, c):
    """Return squared cost, turn vector and lift for the unscaled C2 norm."""
    x = tuple(map(rational, angles))
    n = len(x)
    c = parameter(n, c)
    require(max(map(abs, x)) <= 1, "angle outside the principal cube")
    options = []
    for m in range(-n, n+1):
        k = sector_counts(x, m)
        y = shifted(x, k)
        options.append((quadratic(y, c), abs(m), k, y))
    value, _, k, y = min(options)
    return value, k, y


def radius(n, c):
    c = parameter(n, c)
    return (1+c) / (1+c+(n-1)*abs(c))


def pinching():
    # A1. Repeated eigenspace on indices 0,1. Use both block signs.
    b = ((2, 1, 3), (1, 2, -2), (3, -2, -1))
    signs = [(a, a, z) for a, z in product((-1, 1), repeat=2)]
    p = tuple(tuple(Q(sum(s[i]*s[j]*b[i][j] for s in signs), 4)
                    for j in range(3)) for i in range(3))
    require(p == ((2, 1, 0), (1, 2, 0), (0, 0, -1)), "block sign average")
    # Orthogonal eigenvectors of the compressed matrix, including the full block.
    for v, d in [((1, 1, 0), 3), ((1, -1, 0), 1), ((0, 0, 1), -1)]:
        require(all(sum(a*z for a, z in zip(row, v)) == d*t
                    for row, t in zip(p, v)), "block eigenvector")

    def matrix_cost(h):
        return sum(a*a for row in h for a in row) + 4*sum(h[j][j] for j in range(3))**2

    before, after = matrix_cost(b), matrix_cost(p)
    require(before > after == quadratic((3, 1, -1), 4), "pinching inequality")
    return {"before": before, "after": int(after), "compressed_spectrum": [3, 1, -1]}


def directed_values(y):
    """Two convex directed costs on integer-scaled spectra."""
    d = max(map(abs, y))
    return d + 3*max(0, sum(y)), d + max(0, sum(sorted(y, reverse=True)[:2]))


def grid():
    # Integer units of pi/2. The reference search does not call sector_counts.
    cases = evaluations = comparisons = candidates = 0
    for n in range(1, 5):
        for x in combinations_with_replacement(range(-2, 3), n):
            moments = []
            sector_min = {}
            for k in product(range(-2, 3), repeat=n):
                y = tuple(t-4*j for t, j in zip(x, k))
                moments.append((sum(v*v for v in y), sum(y)**2))
                m = sum(k)
                values = directed_values(y)
                prior = sector_min.get(m, values)
                sector_min[m] = tuple(map(min, prior, values))
                evaluations += 1
            for m, best in sector_min.items():
                k = sector_counts(x, m)
                y = tuple(t-4*j for t, j in zip(x, k))
                require(sum(k) == m and directed_values(y) == best, ("sector", x, m))
                comparisons += 2
            for c in (-Q(3, 4*n), -Q(1, 3*n), Q(0), Q(1, 5), Q(1), Q(4), Q(19)):
                p, b = c.numerator, c.denominator
                brute = min(b*a+p*t for a, t in moments)
                value = minimum([Q(t, 2) for t in x], c)[0]
                require(4*b*value == brute, ("quadratic", x, c))
                # Direct integer subset test, against all shifts in the box.
                safe = True
                for mask in range(1, 1 << n):
                    size = mask.bit_count()
                    partial = sum(x[j] for j in range(n) if (mask >> j) & 1)
                    if abs(b*partial + p*size*sum(x)) > 2*size*(b+p*size):
                        safe = False
                original = b*sum(t*t for t in x) + p*sum(x)**2
                require(safe == (original == brute), ("subset", x, c))
                cases += 1
                candidates += 2*n + 1
    require((cases, evaluations, comparisons, candidates) == (875, 48525, 3610, 6755),
            "incomplete grid")
    return {"quadratic_and_subset_cases": cases, "integer_shift_evaluations": evaluations,
            "directed_sector_comparisons": comparisons, "quadratic_candidates": candidates,
            "dimensions": [1, 2, 3, 4], "turn_range": [-2, 2],
            "angle_grid_pi": ["-1", "-1/2", "0", "1/2", "1"]}


def witness(angles, expected, expected_turns):
    """B. Independent exhaustive box from coercivity, without a sector bound."""
    x = tuple(map(Q, angles))
    n = len(x)
    principal = quadratic(x, 4)
    omega = quadratic((x[0]-2, *x[1:]), 4)
    # Q_4 >= max |x_j-2k_j|^2 >= (2|k_j|-1)^2 for each nonzero k_j.
    bound = (1 + isqrt(int(principal))) // 2
    outside = (2*bound+1)**2
    require(outside > principal, "coercive exclusion")
    box = product(range(-bound, bound+1), repeat=n)
    best, counts = min((quadratic(shifted(x, k), 4), k) for k in box)
    value, chosen, lift = minimum(x, 4)
    require((principal, omega, best) == tuple(map(Q, expected)), ("costs", x))
    require(value == best and chosen == counts == expected_turns, ("winner", x))
    require(all(a-b == 2*j for a, b, j in zip(x, lift, chosen)), "same endpoint")
    return {"principal_angles_pi": list(angles), "c": 4, "box_abs_turn_limit": bound,
            "box_size": (2*bound+1)**n, "outside_lower_bound": outside,
            "principal": str(principal), "omega_first_turn": str(omega),
            "minimum": str(best), "saving_vs_omega": str(omega-best),
            "winner_turns": list(chosen), "winning_angles_pi": list(map(str, lift))}


def threshold():
    # C2. Test the full list of p ratios and cube vertices up to permutation.
    safe = failures = ties = 0
    for n in range(1, 10):
        for c in (-Q(9, 10*n), -Q(1, 2*n), Q(0), Q(1, 16), Q(1), Q(4), Q(100)):
            r = radius(n, c)
            ratios = [(1+c*p)/(1+c*p+abs(c)*(n-p)) for p in range(1, n+1)]
            require(min(ratios) == r, ("minimum ratio", n, c))
            for scale in (r/2, r):
                for q in range(n+1):
                    x = (scale,)*q + (-scale,)*(n-q)
                    require(minimum(x, c)[0] == quadratic(x, c), ("safe", x, c))
                    safe += 1
            at = (r,) + ((r if c >= 0 else -r),)*(n-1)
            require(quadratic(at, c) == quadratic((r-2, *at[1:]), c), ("tie", n, c))
            ties += 1
            if r < 1:
                t = (1+r)/2
                x = (t,) + ((t if c >= 0 else -t),)*(n-1)
                require(minimum(x, c)[0] < quadratic(x, c), ("failure", x, c))
                failures += 1
    require((safe, failures, ties) == (756, 48, 63), "threshold coverage")
    # C1. Scalar directed cost. B=5 gives |m| <= 3 in the normalized search.
    def directed(x):
        return abs(x) + 4*max(x, 0)

    scalar_radius = Q(1, 3)
    for t in (scalar_radius/2, scalar_radius, scalar_radius + Q(1, 100)):
        for x in (t, -t):
            other = min(directed(x-2*m) for m in range(-3, 4) if m)
            require((directed(x) <= other) == (x <= scalar_radius), ("scalar radius", x))
            require((directed(x) == other) == (x == scalar_radius), ("scalar tie", x))
    return {"scalar_directed_radius_over_pi": str(scalar_radius),
            "c4_radius_over_pi": {str(n): str(radius(n, 4)) for n in (2, 3, 4, 10)},
            "safe_vertices": safe, "strict_improvements": failures, "exact_ties": ties}


def face_gauge(x, y):
    return max(abs(x), abs(y), abs(x)+y/2, abs(y)+x/2, 3*(abs(x)+abs(y))/4)


def faces():
    # D. Inputs are Fractions throughout, including both signs at the cut.
    vs = [Q(j, 8) for j in range(-8, 9)]
    gaps = comparisons = 0
    for t in vs:
        require(face_gauge(Q(1), t) == face_gauge(Q(-1), t), ("face", t))
        for c in (-Q(1, 4), Q(0), Q(4)):
            delta = quadratic((1, t), c) - quadratic((-1, t), c)
            require(delta == 4*c*t, ("quadratic face", c, t))
            gaps += int(delta != 0)
        for u in vs:
            for a, b in product(range(-2, 3), repeat=2):
                require(face_gauge(t, u) <= face_gauge(t-2*a, u-2*b), ("lift", t, u))
                comparisons += 1
    forward, reverse = face_gauge(Q(1), Q(1, 4)), face_gauge(Q(-1), Q(-1, 4))
    require((forward, reverse) == (Q(9, 8), 1), "nonreversible positive control")
    # Scalar negative control. A face gap and a strict failure in the open cube.
    def directed(t):
        return abs(t) + 4*max(t, 0)

    t = Q(1, 2)
    require(directed(1) > directed(-1) and directed(t) > directed(t-2), "directed failure")
    require(gaps == 32 and comparisons == 7225, "face coverage")
    return {"equal_face_pairs": len(vs), "nonzero_quadratic_gaps": gaps,
            "directed_lift_comparisons": comparisons,
            "forward_reverse": [str(forward), str(reverse)],
            "scalar_principal_shifted": [str(directed(t)), str(directed(t-2))]}


def generate():
    return {
        "schema": "unitary-winding/v1",
        "scope": "Exact finite checks. Continuous path arguments are in THEOREM.md.",
        "units": "Angles / pi, quadratic costs / pi^2, directed lengths / pi",
        "A": {"block_pinching": pinching(), "grid_A2_C2": grid()},
        "B": {"U2": witness(("4/5", "1/2"), ("153/20", "73/20", "73/20"), (1, 0)),
              "U3": witness(("2/5", "9/20", "7/20"),
                            ("1249/200", "1089/200", "1049/200"), (0, 1, 0))},
        "C": threshold(),
        "D": faces(),
    }


def canonical(result):
    return (json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("ascii")


def verify(record, result):
    require(record == canonical(result), "certificate bytes differ from fresh computation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print fresh JSON instead of comparing")
    args = parser.parse_args()
    result = generate()
    if args.emit:
        print(canonical(result).decode("ascii"), end="")
    else:
        verify(CERTIFICATE.read_bytes(), result)
        print("PASS A-D | U(2) 73/20 | U(3) 1049/200 | certificate matches")


if __name__ == "__main__":
    main()
