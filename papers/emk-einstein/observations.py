"""IF-3. Exact sparse phase observations, winding, and predictive memory."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, prod


def turns(x):
    if not isinstance(x, (F, int)) or isinstance(x, bool):
        raise TypeError("Use rational turns")
    return F(x)


def profile(limits, errors):
    """Return the sharp global uniqueness tests and an attaining witness."""
    L = tuple(map(turns, limits))
    e = tuple(map(turns, errors))
    if (not L or len(e) != len(L)+1 or min(L) < 0 or min(e) < 0
            or max(e) >= F(1, 4)):
        raise ValueError("Check lengths, step bounds and phase errors")
    A, C = list(e), list(e)
    for i, bound in enumerate(L):
        A[i+1] = min(e[i+1], A[i]+bound)
    for i in reversed(range(len(L))):
        C[i] = min(e[i], C[i+1]+L[i])
    scores = tuple(A[i]+b+C[i+1] for i, b in enumerate(L))
    for i, s in enumerate(scores):
        if s >= F(1, 2):
            h = [F(0)]*len(e)
            h[i], h[i+1] = A[i], F(1, 2)-C[i+1]
            for j in reversed(range(i)):
                h[j] = max(F(0), h[j+1]-L[j])
            for j in range(i+2, len(e)):
                h[j] = min(F(1, 2), h[j-1]+L[j-1])
            reports = [F(0) if j <= i else F(1, 2) for j in range(len(e))]
            return scores, (reports, h, [-x for x in h])
    return scores, None


def decode(reports, limits, errors):
    """Exhaustive small-record decoder, conditional on the actual reports."""
    L = tuple(map(turns, limits))
    e = tuple(map(turns, errors))
    profile(L, e)
    r = tuple(turns(x) % 1 for x in reports)
    if len(r) != len(e):
        raise ValueError("Wrong report count")
    paths = {(0,): (r[0]-e[0], r[0]+e[0])}
    for y, b, a in zip(r[1:], L, e[1:]):
        new = {}
        for path, (lo, hi) in paths.items():
            for k in range(ceil(lo-b-y-a), floor(hi+b-y+a)+1):
                new[path+(k,)] = max(lo-b, y+k-a), min(hi+b, y+k+a)
        paths = new
    return paths


def gap_counts(g, r):
    """Signed seam carries and number of quarter-turn words for each."""
    if type(g) is not int or g < 1 or type(r) is not int or abs(r) > 3:
        raise ValueError("Use positive gaps and a raw phase-index difference")
    counts = {0: 1}
    for _ in range(g):
        counts = {d: sum(counts.get(d-s, 0) for s in (-1, 0, 1))
                  for d in range(min(counts)-1, max(counts)+2)}
    return {k: counts[r+4*k] for k in range(ceil(F(-g-r, 4)), floor(F(g-r, 4))+1)}


def sizes(times, phases):
    """Minimum fixed transcript side-alphabet sizes, or zeroes if infeasible."""
    if (len(times) != len(phases) or len(times) < 2
            or any(type(t) is not int for t in times)
            or any(type(a) is not int or a not in range(4) for a in phases)):
        raise ValueError("Use indexed quarter-turn readings")
    blocks = [gap_counts(u-t, b-a) for t, u, a, b in
              zip(times, times[1:], phases, phases[1:])]
    if not all(blocks):
        return 0, 0, 0
    return (1+sum(len(d)-1 for d in blocks), prod(map(len, blocks)),
            prod(sum(d.values()) for d in blocks))


def step(q, k, s):
    carry, phase = divmod(q+s, 4)
    return phase, k+carry


def walk(word):
    q = k = area = 0
    for s in word:
        q, k = step(q, k, s)
        area = (area+q) % 4
    return q, k, area


def run():
    groups = Counter()

    def check(key, result):
        if not result:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    for q, k, s in product(range(4), range(-2, 3), (-1, 0, 1)):
        check("inverse", step(*step(q, k, s), -s) == (q, k))
    for n in range(1, 9):
        explicit = Counter(sum(w) for w in product((-1, 0, 1), repeat=n))
        for r in range(-3, 4):
            reference = {(d-r)//4: m for d, m in explicit.items() if (d-r) % 4 == 0}
            check("counts", gap_counts(n, r) == reference)
    # Compare all feasible transcripts to a direct enumeration of whole words.
    for times in [(7, 11), (7, 11, 13), (5, 7, 11, 13)]:
        bank = defaultdict(Counter)
        for word in product((-1, 0, 1), repeat=times[-1]-times[0]):
            points = [walk(word[:j-times[0]])[:2] for j in times]
            q, k = zip(*points)
            bank[q][k] += 1
        for q, census in bank.items():
            check("transcript", sizes(times, q) == (len({k[-1] for k in census}),
                                                    len(census), sum(census.values())))
        check("worst", max(sizes(times, q)[0] for q in bank)
              == 1+sum((b-a)//2 for a, b in zip(times, times[1:])))
    check("empty", sizes([2, 3], [0, 2]) == (0, 0, 0))
    check("prime_gap", gap_counts(4, 0) == {-1: 1, 0: 19, 1: 1})
    check("prime_gap", sizes([7, 11, 13], [0, 0, 2]) == (4, 6, 42))
    check("order", walk((1, -1, 0, 0)) == (0, 0, 1))
    check("order", walk((-1, 1, 0, 0)) == (0, 0, 3))
    # Compute the proposed next reflection on each of the four input axes.
    for k in range(-4, 5):
        image = tuple((k-(q-k)) % 4 for q in range(4))
        check("predictive", image == tuple((-q+2*(k % 2)) % 4 for q in range(4)))
    check("entropy", sum(F(a, 21) for a in gap_counts(4, 0).values()) == 1)
    check("entropy", F(19, 21)*F(1, 19) == F(1, 21))
    e = [0, F(1, 6), F(1, 6), 0]
    L = [F(1, 12), F(1, 4), F(1, 12)]
    scores, witness = profile(L, e)
    check("shared", scores[1] == F(5, 12) and witness is None)
    check("shared", L[1]+e[1]+e[2] == F(7, 12))
    L[1] = F(1, 3)
    scores, (r, x, y) = profile(L, e)
    check("boundary", scores[1] == F(1, 2))
    check("boundary", x == [0, F(1, 12), F(5, 12), F(1, 2)])
    check("boundary", y == [-t for t in x])
    check("boundary", set(decode(r, L, e)) == {(0, 0, 0, 0), (0, 0, -1, -1)})
    check("boundary", not decode([0, F(1, 2)], [F(1, 4)], [0, 0]))
    # Independent feasibility test. Any competing sheets yield feasible
    # opposite histories on a common 0 / half-turn report by centering.
    for a, b in product(range(7), repeat=2):
        bounds = [F(a, 12), F(b, 12)]
        def survey():
            for offsets in product(range(3), repeat=3):
                errors = [F(t, 12) for t in offsets]
                _, counter = profile(bounds, errors)
                feasible = any(len(decode([0, F(u, 2), F(v, 2)], bounds, errors)) > 1
                               for u, v in product((0, 1), repeat=2))
                if feasible != (counter is not None):
                    return False
                if counter is not None:
                    reports, left, right = counter
                    for z in (left, right):
                        if any(abs(w-t) > bnd for t, w, bnd in zip(z, z[1:], bounds)):
                            return False
                        if any(abs((w-t+F(1, 2)) % 1-F(1, 2)) > eta
                               for w, t, eta in zip(z, reports, errors)):
                            return False
            return True
        check("survey", survey())
    for limits, errors in [([], [0]), ([1], [0]), ([-1], [0, 0]),
                           ([1], [0, F(1, 4)]), ([0.5], [0, 0])]:
        try:
            profile(limits, errors)
        except (TypeError, ValueError):
            check("invalid", True)
        else:
            raise ArithmeticError("Expected invalid profile")
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "seven_to_eleven": {"counts": [1, 19, 1], "turns": [-1, 0, 1]},
            "seven_eleven_thirteen": list(sizes([7, 11, 13], [0, 0, 2])),
            "noise": {"pair": "7/12", "joint": "5/12", "boundary": "1/2"}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
