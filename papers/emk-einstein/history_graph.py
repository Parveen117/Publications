"""IF-13. Finite count graph, independent distance and boundary weights."""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import product


def layer(n, d=2):
    return [(n, *x) for x in product(range(n+1), repeat=d)]


def graph(depth, d=2, seed=1):
    """Return increasing-depth edges with normalized weights. All links are reciprocal."""
    if (type(d) is not int or d < 1 or type(depth) is not int or depth < 1
            or not isinstance(seed, (int, Q)) or isinstance(seed, bool) or seed <= 0):
        raise ValueError("positive exact seed, depth and number of counters required")
    out = []
    for n in range(depth):
        for a in layer(n, d):
            for bits in product((0, 1), repeat=d):
                b = (n+1, *(i+k for i, k in zip(a[1:], bits)))
                weight = Q(1)
                for i, k in zip(a[1:], bits):
                    weight *= Q((i if k else n-i)+seed, n+2*seed)
                out.append((a, b, weight))
    return out


def distance(x, y):
    if (len(x) != len(y) or len(x) < 2 or any(type(i) is not int for i in x+y)
            or not all(0 <= j <= w[0] for w in (x,y) for j in w[1:])):
        raise ValueError("invalid count labels")
    h = y[0]-x[0]
    return max(abs(h), *(abs(2*(j-i)-h) for i, j in zip(x[1:], y[1:])))


def distances(edges, root):
    adj = defaultdict(set)
    for i, j, _ in edges:
        adj[i].add(j)
        adj[j].add(i)
    out = {root: 0}
    todo = deque([root])
    while todo:
        x = todo.popleft()
        for y in adj[x]:
            if y not in out:
                out[y] = out[x]+1
                todo.append(y)
    return out


def run():
    counts = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    for d, depth in [(1, 8), (2, 7), (3, 4)]:
        edges = graph(depth, d)
        outgoing, incoming, shells = Counter(), Counter(), Counter()
        for i, j, w in edges:
            outgoing[i] += w
            incoming[j] += w
            shells[i[0]] += w
        check("vertices", len(set(outgoing)|set(incoming)) == sum(k**d for k in range(1, depth+2)))
        check("edges", len(edges) == 2**d*sum(k**d for k in range(1, depth+1)))
        for n in range(depth):
            check("outgoing", all(outgoing[x] == 1 for x in layer(n, d)))
            check("incoming", all(incoming[x] == Q(n+1, n+2)**d for x in layer(n+1, d)))
            check("budget", shells[n] == (n+1)**d)
            check("profiles", len({tuple(w for u, _, w in edges if u == x)
                                   for x in layer(n, d)}) == (n+1)**d)
        for n in range(depth+1):
            def every_pair():
                for x in layer(n, d):
                    by_walk = distances(edges, x)
                    if len(by_walk) != len(set(incoming)|set(outgoing)):
                        return False
                    if any(distance(x,y) != dist for y, dist in by_walk.items()):
                        return False
                return True
            check("all_pairs_bfs", every_pair())
    # Independent chronological word enumeration before pooling.
    for n in range(1, 7):
        weights = Counter()
        for letters in product(range(4), repeat=n):
            i = j = 0
            w = Q(1)
            for r, item in enumerate(letters):
                u, v = divmod(item, 2)
                w *= Q((i+1 if u else r-i+1)*(j+1 if v else r-j+1), (r+2)**2)
                i += u
                j += v
            weights[i, j] += w
        check("chronological", len(weights) == (n+1)**2 and set(weights.values()) == {Q(1, (n+1)**2)})
    alt = graph(2, 2, 2)
    inc = Counter()
    for a, b, w in alt:
        inc[b] += w
    check("seed", inc[2, 0, 0] == Q(9,25) and inc[2, 1, 1] == Q(16,25))
    for bad in [(1, 2, 0), (3, 0, 1), (2, 2, .5)]:
        try:
            graph(*bad)
        except ValueError:
            check("reject", True)
        else:
            raise ArithmeticError(bad)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "two_counter_widths": [len(layer(k)) for k in range(8)],
            "seed_two_incoming": [str(inc[x]) for x in [(2, 0, 0), (2, 1, 1)]]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
