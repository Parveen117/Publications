"""Exact ranks and observer costs for the square networks in SQ-4 to SQ-6."""
from argparse import ArgumentParser
import json


def integer(x, lower=0):
    if type(x) is not int or x < lower:
        raise ValueError(f"expected an integer at least {lower}")
    return x


def adjacency(n, edges):
    """Simple graph. Sites are one-based. Row i-1 stores column j in bit j-1."""
    rows = [0] * integer(n, 1)
    for i, j in edges:
        if max(integer(i, 1), integer(j, 1)) > n or i == j:
            raise ValueError("invalid edge")
        if rows[i-1] & (1 << (j-1)):
            raise ValueError("duplicate edge")
        rows[i-1] |= 1 << (j-1)
        rows[j-1] |= 1 << (i-1)
    return tuple(rows)


def path(n):
    return adjacency(n, ((i, i+1) for i in range(1, n)))


def identity(n):
    return tuple(1 << i for i in range(n))


def combine(mask, rows):
    out = 0
    while mask:
        i = mask.bit_length() - 1
        out ^= rows[i]
        mask ^= 1 << i
    return out


def product(left, right):
    return tuple(combine(row, right) for row in left)


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def matrices(graph, t):
    n = len(graph)
    k = tuple(r ^ e for r, e in zip(graph, identity(n), strict=True))
    powers = [identity(n)]
    for _ in range(integer(t)):
        powers.append(product(k, powers[-1]))
    return powers


def loss_profile(graph, t):
    return [len(graph) - rank(m) for m in matrices(graph, t)]


def ambiguity(graph, t, sites):
    """Remaining bits given the complete endpoint and sensitivity histories."""
    n = len(graph)
    sites = tuple(sites)
    if any(integer(i, 1) > n for i in sites):
        raise ValueError("site out of range")
    powers = matrices(graph, t)
    rows = [combine(graph[i-1], power) for power in powers[:-1] for i in sites]
    return n - rank(list(powers[-1]) + rows)


def probes(graph, t):
    """At step j, choose rows on K^j ker K^(j+1), extending backwards."""
    n = len(graph)
    powers = matrices(graph, t)
    plan = [()] * t
    sites = []
    for j in reversed(range(t)):
        # On ker K^(j+1), the row e_i K^j is the port sensitivity difference.
        rows = list(powers[j+1]) + [powers[j][i-1] for i in sites]
        r = rank(rows)
        for i, row in enumerate(powers[j], 1):
            if rank(rows + [row]) > r:
                rows.append(row)
                sites.append(i)
                r += 1
        plan[j] = tuple(sorted(sites))
    return plan


def zero_order(k):
    """Multiplicity at 1 for the path polynomial q_(k-1)."""
    integer(k, 1)
    return 0 if k % 3 else 2 * (k & -k)


def path_report(n, t, site):
    if integer(site, 1) > integer(n, 1):
        raise ValueError("site out of range")
    m = zero_order(n+1)
    d = min(integer(t), m)
    labels = (1 << d) + ((t-d) * (1 << (m-1)) if m else 0)
    return {
        "squares": n, "updates": t, "probe": site, "transient_depth": m,
        "cut_stream_decides_recurrence": m <= 2,
        "with_probe_decides_recurrence": m <= 2 or site % 3 != 0,
        "lost_bits": d, "bits_still_ambiguous": min(d, zero_order(site)),
        "endpoint_recovery_labels": 1 << d, "permutation_labels": labels
    }


def quadratic(graph, x):
    """Edge sum on a binary vector, counting every undirected edge once."""
    return sum((row & x & ((1 << i)-1)).bit_count()
               for i, row in enumerate(graph) if x & (1 << i)) & 1


def port_map(graph, x):
    """Autonomous port sensitivity w -> (I+G)w + 1 by graph symmetry."""
    return x ^ combine(x, graph) ^ ((1 << len(graph))-1)


def kernel_basis(rows, n):
    """A basis for the annihilator of binary row masks."""
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    for free in range(n):
        if free not in pivots:
            v = 1 << free
            for i in sorted(pivots):
                if (pivots[i] & v).bit_count() % 2:
                    v |= 1 << i
            yield v


def hidden_difference(graph, sites=()):
    """Return a nonzero silent difference or None. Seven candidates suffice."""
    n = len(graph)
    rows = list(matrices(graph, 1)[1])
    for i in sites:
        if integer(i, 1) > n:
            raise ValueError("site out of range")
        rows.append(1 << (i-1))
    candidates = [0]
    for v in kernel_basis(rows, n):
        for z in [x ^ v for x in candidates]:
            if quadratic(graph, z) == 0:
                return z
            candidates.append(z)
        if len(candidates) == 8:
            raise ArithmeticError("quadratic cannot be one on all seven vectors")
    return None


def odd_biclique(graph):
    """One complete bipartite component with two odd parts, plus isolates."""
    support = sum(1 << i for i, row in enumerate(graph) if row)
    if not support:
        return False
    left = next(row for row in graph if row)
    right = support ^ left
    return (left.bit_count() % 2 == right.bit_count() % 2 == 1
            and all(not row or row == (right if left & (1 << i) else left)
                    for i, row in enumerate(graph)))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--path", type=int, default=5)
    cli.add_argument("--steps", type=int, default=4)
    cli.add_argument("--probe", type=int, default=3)
    args = cli.parse_args()
    try:
        print(json.dumps(path_report(args.path, args.steps, args.probe), indent=2))
    except ValueError as error:
        cli.error(str(error))
