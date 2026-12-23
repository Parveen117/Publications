"""RC-5. Finite consistency radius on a simple graph of marked EMK turns.

Angles are rational turns modulo 1. This is an exhaustive certificate for small
graphs, with no claim of a fast large-graph algorithm.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import floor, ceil


def rational(x):
    if isinstance(x, (float, bool)):
        raise TypeError("Use exact turns and allowances")
    return F(x)


def centered(x):
    return x-floor(x+F(1, 2))


def parse(edges):
    data = []
    seen = set()
    for u, v, t, b in edges:
        if type(u) is not int or type(v) is not int or u < 0 or v < 0 or u == v:
            raise ValueError("Use distinct nonnegative integer vertices on each edge")
        key = tuple(sorted((u, v)))
        if key in seen:
            raise ValueError("This implementation uses simple graphs")
        seen.add(key)
        if rational(b) <= 0:
            raise ValueError("Nonpositive allowance")
        data.append((u, v, centered(rational(t)), rational(b)))
    if not data:
        raise ValueError("Empty graph")
    n = max(max(i, j) for i, j, _, _ in data)+1
    if n > len(data)+1:
        raise ValueError("Disconnected graph")
    return data, n


def routes(data, n):
    adj = [[] for _ in range(n)]
    labels = list(range(n))
    chords = []
    for i, (u, v, _, _) in enumerate(data):
        adj[u].append((v, i, 1))
        adj[v].append((u, i, -1))
        if labels[u] == labels[v]:
            chords.append(i)
        else:
            labels = [labels[u] if t == labels[v] else t for t in labels]
    if len(set(labels)) != 1:
        raise ValueError("Disconnected graph")

    def extend(path, trace):
        start = path[0]
        for v, i, sign in adj[path[-1]]:
            if v == start and len(path) >= 3 and path[1] < path[-1]:
                yield trace+[(i, sign)]
            elif v > start and v not in path:
                yield from extend(path+[v], trace+[(i, sign)])

    loops = [c for j in range(n) for c in extend([j], [])]
    return chords, loops


def repair(edges, grid=None):
    """Return optimum total radius, correcting increments, vertex phases,
    and the bound from separately reduced simple cycles. Use grid=4 for
    the quarter-turn subgroup. Vertices must be numbered from zero.
    """
    data, n = parse(edges)
    if grid is not None:
        if type(grid) is not int or grid <= 0 or any(
                b != 1 or (grid*t).denominator != 1 for _, _, t, b in data):
            raise ValueError("Grid needs grid-valued observations and unit allowances")
    chords, loops = routes(data, n)
    rows = [(sum(j*data[i][2] for i, j in c), sum(data[i][3] for i, _ in c),
             {i: j for i, j in c if i in chords}) for c in loops]
    local = max((abs(centered(a))/b for a, b, _ in rows), default=F(0))
    cap = max(abs(t)/b for _, _, t, b in data)
    choices = []
    for i in chords:
        a, b, signs = next(row for row in rows if set(row[2]) == {i})
        center = -signs[i]*a
        choices.append(range(ceil(center-b*cap), floor(center+b*cap)+1))
    best, lifts = None, None
    for values in product(*choices):
        k = dict(zip(chords, values))
        radius = max((abs(a+sum(sign*k[i] for i, sign in signs.items()))/b
                      for a, b, signs in rows), default=F(0))
        if best is None or radius < best:
            best, lifts = radius, k
        if best == local:
            break
    if best is None:
        raise ArithmeticError("No bounded lift")
    if grid is not None:
        best = F(ceil(grid*best), grid)
    phases = [F(0)]*n
    for _ in range(n-1):
        for i, (u, v, t, b) in enumerate(data):
            h = t+lifts.get(i, 0)
            phases[v] = min(phases[v], phases[u]+h+b*best)
            phases[u] = min(phases[u], phases[v]-h+b*best)
    increments = [centered(phases[v]-phases[u]-t) for u, v, t, b in data]
    if max(abs(x)/row[3] for row, x in zip(data, increments)) != best:
        raise ArithmeticError("Inconsistent certificate")
    if grid and any((x*grid).denominator != 1 for x in phases):
        raise ArithmeticError("Bad grid witness")
    return best, increments, phases, local


def run():
    groups = Counter()

    def test(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    def fan(turns):
        return [e for j, a in enumerate(turns) for e in
                [(0, j+2, 0, 1), (j+2, 1, a, 1)]]

    def verify(edges, grid=None):
        opt, steps, phases, local = repair(edges, grid)
        for (i, j, t, b), change in zip(edges, steps):
            test("correction", abs(change) <= opt*b and
                 centered(phases[j]-phases[i]-t-change) == 0)
        return opt, steps, local

    four = fan([F(i, 4) for i in range(4)])
    radius, steps, naive = verify(four)
    test("joint", (radius, naive) == (F(3, 16), F(1, 8)))
    test("joint", verify(four, 4)[0] == F(1, 4))
    test("joint", verify(fan([F(i, 3) for i in range(3)]))[::2] == (F(1, 6), F(1, 12)))
    # Independent finite enumeration of the primitive relative frames.
    def direct(edges, grid):
        n = max(max(i, j) for i, j, _, _ in edges)+1
        return min(max(abs(centered(x[v]-x[u]-t))/b for u, v, t, b in edges)
                   for h in product(range(grid), repeat=n-1)
                   for x in [[F(0)]+[F(a, grid) for a in h]])
    test("direct", direct(four, 4) == F(1, 4))
    # Fix the three edges from vertex zero by rephasing. Independently
    # enumerate all 64 assignments of the three remaining links and all
    # 64 relative vertex phases on each assignment.
    pairs = list(combinations(range(4), 2))
    for turns in product(range(4), repeat=3):
        values = (0, 0, 0)+turns
        graph = [(i, j, F(a, 4), 1) for (i, j), a in zip(pairs, values)]

        def cost(x):
            return max(abs((x[j]-x[i]-a+2) % 4-2) for (i, j), a in zip(pairs, values))

        brute = min(cost((0,)+v) for v in product(range(4), repeat=3))
        test("complete_four", repair(graph, 4)[0] == F(brute, 4))
    for k in (1, -1):
        example = fan([0, F(1, 4), F(k, 4)])
        test("orientation", verify(example)[0] == (F(1, 16) if k == 1 else F(1, 8)))
        test("grid", direct(example, 4) == verify(example, 4)[0])
    for a in [F(0), F(1, 4), F(1, 2), F(2, 3), F(1)]:
        changed = [(u, v, t+a*c, b) for (u, v, t, b), c in zip(four, steps)]
        test("fractional_step", repair(changed)[0] == (1-a)*radius)
    gauge = [F((i+1)**2, 7) for i in range(6)]
    framed = [(v, u, -t+gauge[u]-gauge[v]+j, b)
              for j, (u, v, t, b) in enumerate(reversed(four))]
    test("gauge", verify(framed)[0] == radius)
    triangle = [(0, 1, 0, 1), (1, 2, 0, 1), (2, 0, F(1, 2), 1)]
    test("single", verify(triangle)[0] == F(1, 6))
    test("single", verify(triangle, 4)[0] == F(1, 4))
    for sign in (-1, 1):
        test("tie", centered(F(1, 2)+3*sign*F(1, 6)) == 0)
    for h in (F(0), F(1, 100), F(1, 4), F(1, 2)):
        tri = [(0, 1, 0, 1), (1, 2, 0, 2), (2, 0, h, 3)]
        test("weights", verify(tri)[0] == h/6)
    test("tree", verify(triangle[:2])[0] == 0)
    for sign in (-1, 1):
        eps = F(1, 100)
        obs = [(i, j, t+sign*eps*b, b) for i, j, t, b in
               [(0, 1, 0, 1), (1, 2, 0, 2), (2, 0, F(1, 4), 3)]]
        test("error_attained", repair(obs)[0] == F(1, 24)+sign*eps)
    for bad in [[], [(0, 0, 1, 1)], [(0, 2, 1, 1)], triangle*2,
                [(0, 1, 0, 0)], [(0, 1, 0.5, 1)], [(0, 1, 0, -1)]]:
        try:
            repair(bad)
        except (TypeError, ValueError):
            test("invalid", True)
        else:
            raise ArithmeticError(bad)
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "four_paths_turns": {"single_loop_lower": str(naive),
                                  "joint": str(radius), "quarter_turn_grid": "1/4",
                                  "minimum_step": list(map(str, steps))}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
