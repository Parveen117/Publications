"""SQ-5. Recover the initial blocks from the final blocks and minimal port bits."""
from argparse import ArgumentParser
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from feedback import checked_word
import network as net


def unpack(bits, n):
    checked_word(bits, 4*n)
    return tuple(sum(int(bits[4*i+j]) << i for i in range(n)) for j in range(4))


def pack(state, n):
    return "".join(str((v >> i) & 1) for i in range(n) for v in state)


def solve(rows, n):
    """Solve an exact possibly overdetermined binary system, rejecting bad data."""
    pivots = {}
    for v, b in rows:
        while v:
            i = v.bit_length()-1
            if i not in pivots:
                pivots[i] = (v, b)
                break
            u, c = pivots[i]
            v ^= u
            b ^= c
        if not v and b:
            raise ValueError("unreachable endpoint or inconsistent data")
    if len(pivots) != n:
        raise ValueError("insufficient data")
    x = 0
    for i in range(n):
        v, b = pivots[i]
        x |= (b ^ ((x & v).bit_count() & 1)) << i
    return x


def recover(graph, t, endpoint, record):
    """Use the ordered minimal plan of network.probes. Record is a string of bits."""
    n = len(graph)
    a, b, c, d = unpack(endpoint, n)
    plan = net.probes(graph, t)
    stream = iter(checked_word(record, sum(map(len, plan))))
    wt = b ^ c ^ net.combine(a, graph)
    powers = net.matrices(graph, t)
    equations = []
    offset = 0
    for j, sites in enumerate(plan):
        for i in sites:
            equations.append((powers[j][i-1], int(next(stream)) ^ ((offset >> (i-1)) & 1)))
        offset = net.port_map(graph, offset)
    equations.extend((row, ((wt ^ offset) >> i) & 1) for i, row in enumerate(powers[-1]))
    w = solve(equations, n)
    trajectory = []
    for _ in range(t):
        trajectory.append(w)
        w = net.port_map(graph, w)
    p = b ^ c
    for w in reversed(trajectory):
        a ^= w
        p = w ^ net.combine(a, graph)
        d ^= p ^ ((1 << n)-1)
        b ^= a ^ d
    return pack((a, b, b ^ p, d), n)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--path", type=int, required=True)
    cli.add_argument("--steps", type=int, required=True)
    cli.add_argument("--end", required=True)
    cli.add_argument("--record", required=True)
    args = cli.parse_args()
    try:
        print(recover(net.path(args.path), args.steps, args.end, args.record))
    except ValueError as error:
        cli.error(str(error))
