"""IO-5 extension. Exact rational, deterministic errors. Python 3.12 stdlib.

Run with one JSON input path. See IO5_NOISE.md for the error contract.
The shifted certificate gives a conditional lower bound on positive support.
"""
import argparse
from fractions import Fraction as Q
from itertools import product
import json
from math import comb
from pathlib import Path


def rat(x):
    if type(x) not in (int, str, Q):
        raise TypeError("use integers or rational strings")
    return Q(x)


def vec(xs, n):
    if not isinstance(xs, (tuple, list)) or len(xs) != n:
        raise ValueError(f"need a vector of length {n}")
    return list(map(rat, xs))


def check_rank(r):
    if type(r) is not int or r < 1:
        raise ValueError("rank threshold must be a positive integer")


def gram(y, r, basis="sine", gain=None):
    """Linear maps. For 'known', gain is the zeroth moment (or its change)."""
    check_rank(r)
    known = basis == "known"
    f = [Q(0)] + vec(y, 2*r-1-int(known))
    if known != (gain is not None):
        raise ValueError("gain argument is used only for the unshifted map")
    if basis == "sine":
        return [[f[i+j+1]-f[abs(i-j)] for j in range(r)] for i in range(r)]
    if basis == "cosine":
        c = [f[k+1]-2*f[k]+f[abs(k-1)] for k in range(2*r-1)]
        return [[(c[i+j]+c[abs(i-j)])/2 for j in range(r)] for i in range(r)]
    if basis not in ("hankel", "known"):
        raise ValueError("unrecognized basis")
    s = [rat(gain)] if known else []
    for k in range(1, len(f)):
        s.append(sum((-1)**(j+1)*comb(2*k, k-j)*f[j]
                     for j in range(1, k+1))/4**(k-1))
    return [[s[i+j] for j in range(r)] for i in range(r)]


def matrix(n, entry):
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in zip(*b, strict=True)] for row in a]


def norm(a):
    return max(sum(map(abs, row)) for row in a)


def det(a):
    a = [vec(row, len(a)) for row in a]
    d = Q(1)
    for i in range(len(a)):
        k = next((j for j in range(i, len(a)) if a[j][i]), None)
        if k is None:
            return Q(0)
        if k != i:
            a[i], a[k] = a[k], a[i]
            d = -d
        d *= a[i][i]
        for j in range(i+1, len(a)):
            z = a[j][i]/a[i][i]
            a[j] = [v-z*w for v, w in zip(a[j], a[i])]
    return d


def inverse(a):
    n = len(a)
    b = [vec(row, n)+[Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        k = next((j for j in range(i, n) if b[j][i]), None)
        if k is None:
            raise ValueError("singular center")
        b[i], b[k] = b[k], b[i]
        b[i] = [x/b[i][i] for x in b[i]]
        for j in range(n):
            if i != j:
                b[j] = [v-b[j][i]*w for v, w in zip(b[j], b[i])]
    return [row[n:] for row in b]


def pd(a):
    """Symmetric inputs only. Exact Schur complements, strict pivots."""
    b = [vec(row, len(a)) for row in a]
    while b:
        if b[0][0] <= 0:
            return False
        b = [[b[i][j]-b[i][0]*b[0][j]/b[0][0] for j in range(1, len(b))]
             for i in range(1, len(b))]
    return True


def envelope(directions, n):
    return matrix(n, lambda i, j: sum((abs(m[i][j]) for m in directions), Q(0)))


def comparison(a, e):
    return matrix(len(a), lambda i, j: (a[i][i] if i == j else -abs(a[i][j]))-e[i][j])


def signed_z(a):
    return all((-1)**(i+j)*a[i][j] <= 0 for i in range(len(a)) for j in range(i))


def vertices(a, directions):
    """Exact test for robust strict PD over the supplied affine cube."""
    for signs in product((-1, 1), repeat=len(directions)):
        v = matrix(len(a), lambda i, j: a[i][j]+sum(
            s*m[i][j] for s, m in zip(signs, directions)))
        if not pd(v):
            return False, signs
    return True, None


def echoes(atoms, t, gain, count):
    """Direct sine-squared echo recurrence, including silent atoms."""
    t, g = rat(t), rat(gain)
    pairs = [vec(pair, 2) for pair in atoms]
    if not (0 < t <= 1 and g > 0 and sum(p for _, p in pairs) == 1
            and all(0 <= k <= 1 and p > 0 for k, p in pairs)):
        raise ValueError("invalid witness")
    result = [Q(0)]*count
    for k, p in pairs:
        x = t*k
        prev, cur = Q(0), x
        for i in range(count):
            result[i] += g*p*cur
            prev, cur = cur, 2*(1-2*x)*cur-prev+2*x
    return result


def analyze(r, y, radii, blank=0, extra=(), enumerate_vertices=False,
            witness=None, known_gain=None):
    """One parameter per independent echo, one shared blank and extra columns.

    known_gain selects the unshifted all-support variant. The witness, if
    supplied, proves existence for this error set, never uniqueness.
    """
    check_rank(r)
    known = known_gain is not None
    if known and rat(known_gain) <= 0:
        raise ValueError("gain must be positive")
    if type(enumerate_vertices) is not bool:
        raise TypeError("enumerate_vertices must be boolean")
    n = 2*r-1-int(known)
    y, radii, blank = vec(y, n), vec(radii, n), rat(blank)
    if min([blank]+radii) < 0:
        raise ValueError("negative bound")
    cols = [[e*int(i == j) for j in range(n)] for i, e in enumerate(radii) if e]
    if blank and n:
        cols.append([blank]*n)
    extra = [vec(col, n) for col in extra]
    cols.extend(col for col in extra if any(col))
    result = {"target": "all_support" if known else "positive_support",
              "threshold": r, "compatibility": "unchecked", "directions": len(cols)}
    if witness is not None:
        if known and rat(witness["gain"]) != rat(known_gain):
            raise ValueError("gain mismatch")
        f = echoes(witness["atoms"], witness["t"], witness["gain"], n)
        u = vec(witness["coefficients"], len(cols))
        if any(abs(q) > 1 for q in u) or any(
                f[i] != y[i]+sum(q*d[i] for q, d in zip(u, cols)) for i in range(n)):
            raise ValueError("witness outside the specified uncertainty set")
        result["compatibility"] = "explicit_mixture"
    # Necessary constraints on every ideal echo and its Hausdorff moments.
    # Test a linear functional against its exact support over the supplied cube.
    def impossible(value, shifts):
        return value + sum(map(abs, shifts)) < 0

    reason = None
    for i, value in enumerate(y):
        if impossible(value, [d[i] for d in cols]):
            reason = "negative_echo"
        if known and impossible(rat(known_gain)-value, [d[i] for d in cols]):
            reason = "echo_above_gain"
    def moments(v, gain):
        a = gram(v, r, "known" if known else "hankel", gain)
        return a[0] + a[-1][1:]
    z = moments(y, known_gain)
    dz = [moments(d, 0 if known else None) for d in cols]
    for _ in range(len(z)):
        if any(impossible(v, [d[i] for d in dz]) for i, v in enumerate(z)):
            reason = "negative_moment_difference"
        z = [a-b for a, b in zip(z, z[1:])]
        dz = [[a-b for a, b in zip(d, d[1:])] for d in dz]
    if reason:
        if witness is not None:
            raise ArithmeticError("necessary condition contradicts witness")
        result.update(compatibility="excluded", reason=reason, decision="inconsistent")
        return result
    robust = False
    for name in (["known"] if known else ["sine", "hankel", "cosine"]):
        a = gram(y, r, name, known_gain)
        ds = [gram(col, r, name, 0 if known else None) for col in cols]
        e = envelope(ds, r)
        info = {"det": str(det(a)), "center_pd": pd(a),
                "comparison_pd": pd(comparison(a, e)), "row_bound": str(norm(e))}
        robust |= info["comparison_pd"]
        if info["center_pd"]:
            inv = inverse(a)
            simple = norm(inv)*norm(e)
            structured = norm(envelope([mul(inv, d) for d in ds], r))
            info.update(inverse_norm=str(norm(inv)), simple_product=str(simple),
                        structured_product=str(structured))
            robust |= min(simple, structured) < 1
        result[name] = info
    first = "known" if known else "sine"
    if not known and not any(map(any, extra)) and signed_z(gram(y, r)):
        result["exact_robust_pd"] = result["sine"]["comparison_pd"]
    if enumerate_vertices:
        ok, signs = vertices(gram(y, r, first, known_gain),
                             [gram(d, r, first, 0 if known else None) for d in cols])
        if "exact_robust_pd" in result and ok != result["exact_robust_pd"]:
            raise ArithmeticError("signed comparison disagrees with vertices")
        result.update(exact_robust_pd=ok, non_pd_signs=signs)
        robust |= ok
    if "exact_robust_pd" in result and robust != result["exact_robust_pd"]:
        raise ArithmeticError("contradictory bounds")
    result["decision"] = ("at_least_r" if witness is not None else
                          "at_least_r_conditional") if robust else "unresolved"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(**json.loads(args.input.read_text(encoding="utf-8"))),
                     indent=2, sort_keys=True))
