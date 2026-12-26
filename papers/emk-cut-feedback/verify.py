"""Rebuild SQ-1 to SQ-6 from truth tables, graph matrices and finite maps."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import feedback as fb
import network as net
import permutation as pm
import recover


counts = Counter()


def check(group, condition, *details):
    if not condition:
        raise ArithmeticError((group, details))
    counts[group] += 1


def square_tests():
    for x in range(16):
        a, b, c, d = map(int, f"{x:04b}")
        check("ordinary cut polynomial", fb.square(x) == a*b-a*c-b*d+c+d-c*d)
    edges = {}
    for i, j in combinations(range(4), 2):
        s, t = 8 >> i, 8 >> j
        values = {fb.square(x+s+t)-fb.square(x+s)-fb.square(x+t)+fb.square(x)
                  for x in range(16) if not x & (s | t)}
        check("context independence", len(values) == 1)
        edges[i, j] = edges[j, i] = values.pop()
    check("edge signs", [edges[e] for e in [(0,1),(1,3),(3,2),(2,0),(0,3),(1,2)]]
          == [1,-1,-1,-1,0,0])
    for frame in product((-1, 1), repeat=4):
        def walk(start, word):
            x, sign = start, 1
            for letter in word:
                y = x ^ (1 if letter == "X" else 2)
                sign *= edges[x, y] * frame[x] * frame[y]
                x = y
            return x, sign
        for i in range(4):
            j, s = walk(i, "XY")
            check("opposite order", walk(i, "YX") == (j, -s))
            check("signed return", walk(i, "XYXY") == (i, -1)
                  and walk(i, "XYXY"*2) == (i, 1))
    f = fb.response(fb.square, 4)
    for x in range(16):
        check("isolated four-cycle", f[f[x]] == 15-x and fb.square(f[x]) != fb.square(x))
    for table in product((0, 1), repeat=8):
        for i in (1, 2, 4):
            toggle = [x ^ (i if table[x] != table[x ^ i] else 0) for x in range(8)]
            check("individual involution", all(toggle[toggle[x]] == x for x in range(8)))


def pair_tests():
    for b in range(16):
        bridge = f"{b:04b}"
        cut = fb.pair(bridge)
        f = fb.response(cut, 8)
        levels = fb.layers(f)
        coupled = b.bit_count() % 2
        check("all bridge images", list(map(len, levels)) == ([256,128,64] if coupled else [256]))
        check("serial recomputation", len(set(fb.response(cut, 8, reversed(range(8))))) == 256)
        depths = Counter()
        for x in range(256):
            chain = list(fb.trace(f, x, 7))
            j = next(t for t, y in enumerate(chain) if y in levels[-1])
            depths[j] += 1
            check("periodic tail", chain[j] == chain[j+4] != chain[j+2])
            if coupled:
                changes = [int(cut(y) != cut(f[y])) for y in chain]
                check("first change detector", changes == [0]*j + [1]*(7-j))
        check("depth counts", depths == ({0:64, 1:64, 2:128} if coupled else {0:256}))
    f = fb.response(fb.pair(), 8)
    x, y = 0b10000000, 0b01101110
    check("visible merger", fb.pair()(x) == fb.pair()(y) == 0 and f[x] == f[y] == 0b11011011)
    check("opposite old answers", fb.pair()(0) != fb.pair()(238) and f[0] == f[238] == 51)
    check("prefix census", fb.example("0001", "10000000")["three_readings_over_all_starts"]
          == {"000":64, "001":32, "010":32, "101":32, "110":32, "111":64})
    # Enumerate every order by composing precomputed bijections on the eight basis
    # differences. Each conditional coordinate response here is affine.
    cut = fb.pair()
    transforms = []
    for e in net.identity(8):
        def single(v):
            return v ^ (e if cut(v) != cut(v ^ e) else 0)
        transforms.append([single(x) ^ single(0) for x in range(256)])
    for order in permutations(transforms):
        basis = net.identity(8)
        for g in order:
            basis = tuple(g[x] for x in basis)
        check("all serial orders", net.rank(basis) == 8)


def truth_network(graph, x):
    """Direct scalar answer, square 1 at the left of the printed bit string."""
    n = len(graph)
    blocks = [(x >> (4*(n-1-i))) & 15 for i in range(n)]
    total = sum(map(fb.square, blocks))
    for i, row in enumerate(graph):
        if blocks[i] & 8:
            total += sum((blocks[j] >> 3) for j in range(i) if (row >> j) & 1)
    return total & 1


def raw_step(graph, x):
    n = len(graph)
    old = truth_network(graph, x)
    flips = sum((old ^ truth_network(graph, x ^ (1 << i))) << i for i in range(4*n))
    w = sum(((flips >> (4*(n-i)-1)) & 1) << i for i in range(n))
    return x ^ flips, w


def silent_example():
    g = net.path(5)
    pair = [int(s, 2) for s in ("00100000000000000010", "11001110000011101100")]
    (u, w), (v, z) = [raw_step(g, x) for x in pair]
    check("silent pair", w == 17 and z == 10 and u == v
          and truth_network(g, pair[0]) == truth_network(g, pair[1]) == 0)
    f = [net.port_map(g, x) for x in range(32)]
    core = fb.layers(f)[-1]
    check("one recurrent one transient", w in core and z not in core and f[w] == f[z] == 4)
    return {"starts": [f"{x:020b}" for x in pair], "initial_answers": [0, 0],
            "w": ["10001", "01010"], "same_next_state": f"{u:020b}"}


def raw_matrix(graph):
    """Reconstruct the full linear part and sensor rows by black-box differences."""
    n = len(graph)
    y, w = raw_step(graph, 0)
    columns = [raw_step(graph, 1 << j) for j in range(4*n)]
    def rows(k, offset, size):
        return tuple(sum(((offset ^ col[k]) >> i & 1) << j for j, col in enumerate(columns))
                     for i in range(size))
    return rows(0, y, 4*n), rows(1, w, n)


def network_test(graph):
    n = len(graph)
    t = n+1
    losses = net.loss_profile(graph, t)
    M, sensors = raw_matrix(graph)
    plan = net.probes(graph, t)
    rows = []
    power = net.identity(4*n)
    for j, sites in enumerate(plan):
        if j:
            check("nested sites", set(sites) <= set(plan[j-1]))
        rows.extend(net.combine(sensors[i-1], power) for i in sites)
        power = net.product(M, power)
        check("full map loss", 4*n - net.rank(power) == losses[j+1])
        check("optimal sensor plan", len(rows) == losses[j+1] and
              net.rank(list(power)+rows) == 4*n)
    # Build the sensitivity dynamics directly on the entire port space.
    f = tuple(net.port_map(graph, x) for x in range(1 << n))
    levels = fb.layers(f)
    core = levels[-1]
    check("port image counts", [len(s) for s in levels] ==
          [1 << (n-d) for d in dict.fromkeys(losses)])
    delta = [(n ^ net.quadratic(graph, x)) & 1 for x in range(1 << n)]
    if len(levels) > 1:
        change_sets = [{delta[x] for x in s} for s in (core, levels[0]-core)]
        check("single transition classification", net.odd_biclique(graph) ==
              change_sets[0].isdisjoint(change_sets[1]))
    period = 1
    for x in core:
        y, k = f[x], 1
        while y != x:
            y, k = f[y], k+1
        period = lcm(period, k)
    m = len(levels)-1
    # Independent exhaustive stream test. m+period entries fix the infinite tail.
    for site in range(n+1):
        sites = (site,) if site else ()
        mask = (1 << (site-1)) if site else 0
        signatures = {}
        collision = False
        predicted = net.hidden_difference(graph, sites)
        for x in range(1 << n):
            chain = list(fb.trace(f, x, m+period))
            sig = tuple((delta[y], y & mask) for y in chain)
            if signatures.setdefault(sig, x in core) != (x in core):
                collision = True
            if predicted is None:
                depth = 1 + max((j for j in range(m) if sig[j] != sig[j+period]), default=-1)
                check("last mismatch depth", depth == next(i for i, y in enumerate(chain) if y in core))
        check("infinite stream test", collision == (predicted is not None), graph, sites)
        if predicted is not None:
            check("silent witness", f[predicted] == f[0] and predicted != 0
                  and delta[predicted] == delta[0] and not predicted & mask)
    width, _ = pm.construct(f, t)
    check("affine simulation formula", width == pm.affine_labels(losses))


def graph_tests():
    census = Counter()
    for n in range(1, 6):
        edges = list(combinations(range(1, n+1), 2))
        for flags in product((0, 1), repeat=len(edges)):
            graph = net.adjacency(n, [e for e, flag in zip(edges, flags) if flag])
            network_test(graph)
            if net.rank(net.matrices(graph, 1)[1]) == n:
                census["all_recurrent"] += 1
            elif net.odd_biclique(graph):
                census["one_change"] += 1
            elif net.hidden_difference(graph) is None:
                census["longer_stream"] += 1
            else:
                census["scalar_blind"] += 1
            if n <= 3:
                for x in range(1 << (4*n)):
                    y, w = raw_step(graph, x)
                    _, u = raw_step(graph, y)
                    check("port reduction from scalar cut", net.port_map(graph, w) == u)
                    check("change identity from scalar cut",
                          truth_network(graph, y) ^ truth_network(graph, x) ==
                          (n ^ net.quadratic(graph, w)) & 1)
    return dict(census)


def path_tests():
    for n in range(1, 33):
        g = net.path(n)
        m = net.zero_order(n+1)
        check("path loss profile", net.loss_profile(g, n+1) == [min(j, m) for j in range(n+2)])
        check("path recurrence", (net.hidden_difference(g) is None) == (m <= 2))
        for i in range(1, n+1):
            check("port recurrence", (net.hidden_difference(g, (i,)) is None) ==
                  (m <= 2 or i % 3 != 0))
            for t in sorted({0, 1, 2, 3, m//2, m, m+1, n+2}):
                r = net.path_report(n, t, i)
                check("path observation ranks", net.ambiguity(g, t, (i,)) == r["bits_still_ambiguous"])
                check("path simulator count", pm.affine_labels([min(k, m) for k in range(t+1)]) ==
                      r["permutation_labels"])


def simulator_test(f, horizon):
    width, p = pm.construct(f, horizon)
    check("permutation", sorted(p) == list(range(len(f)*width)))
    # Independent lower bound by terminal starts and shorter source starts.
    sources = set(range(len(f))) - set(f)
    bound = Counter()
    for x in range(len(f)):
        v = x
        for k in range(horizon+1):
            if k == horizon or x in sources:
                bound[v] += 1
            v = f[v]
    for x in range(len(f)):
        j, v = x*width, x
        for k in range(horizon+1):
            check("all simulated prefixes", j//width == v, x, k)
            j, v = p[j], f[v]
    check("source counting bound", [bound[y] for y in range(len(f))] == pm.slots(f, horizon)
          and width == max(bound.values()))
    return width


def all_simulators():
    for n in range(1, 5):
        for f in product(range(n), repeat=n):
            for t in range(7):
                simulator_test(f, t)
    f = fb.response(fb.pair(), 8)
    sizes = [simulator_test(f, h) for h in range(13)]
    check("two-square reversible cost", sizes == [1]+[2*h for h in range(1, 13)])
    return sizes


def reconstruction(graph, steps, starts):
    n = len(graph)
    plan = net.probes(graph, steps)
    for x in starts:
        y = x
        record = ""
        for sites in plan:
            y, w = raw_step(graph, y)
            record += "".join(str((w >> (i-1)) & 1) for i in sites)
        bits = recover.recover(graph, steps, f"{y:0{4*n}b}", record)
        check("decode from raw paired probes", bits == f"{x:0{4*n}b}", x, steps)


def decoder_tests():
    for steps in range(5):
        reconstruction(net.path(2), steps, range(256))
    for n in [3, 5, 8, 11]:
        reconstruction(net.path(n), n+1, (0, (1 << (4*n))-1, 0x42))
    graph = net.adjacency(4, [(1, 2), (3, 4)])
    reconstruction(graph, 3, range(0, 65536, 257))
    for x in (0, 1, 2, 3):
        record = f"{x:02b}"
        bits = recover.recover(net.path(2), 2, "11111001", record)
        y = int(bits, 2)
        f = fb.response(fb.pair(), 8)
        check("four valid records", f[f[y]] == 249)
    check("two explicit decodings",
          recover.recover(net.path(2), 2, "11111001", "00") == "10000000" and
          recover.recover(net.path(2), 2, "11111001", "10") == "01101110")


def invalid_cases():
    for bad in [lambda: recover.recover(net.path(2), 2, "00000000", "00"),
                lambda: recover.recover(net.path(2), 2, "11111001", "1"),
                lambda: recover.solve([(1, 0)], 2),
                lambda: fb.pair("01"), lambda: fb.pair("0002"), lambda: fb.square(-1),
                lambda: fb.response(fb.square, 4, [0, 0, 1, 2]),
                lambda: net.adjacency(3, [(1, 2), (2, 1)]), lambda: net.adjacency(2, [(2, 2)]),
                lambda: net.path_report(3, -1, 2), lambda: net.path_report(3, 1, 0),
                lambda: net.hidden_difference(net.path(3), (4,)),
                lambda: pm.slots((1,), 2), lambda: pm.construct([], 1),
                lambda: pm.construct([0], -1), lambda: pm.affine_labels([0, 1, 3])]:
        try:
            bad()
        except ValueError:
            counts["invalid rejected"] += 1
        else:
            raise ArithmeticError("accepted invalid data")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    counts.clear()
    square_tests()
    pair_tests()
    witness = silent_example()
    census = graph_tests()
    path_tests()
    sizes = all_simulators()
    decoder_tests()
    invalid_cases()
    report = {
        "record": "SQ-1 to SQ-6", "checks": dict(counts),
        "total": sum(counts.values()), "groups": len(counts),
        "two_squares": fb.example("0001", "10000000"),
        "five_square_collision": witness, "graphs_1_to_5": census,
        "reversible_labels_0_to_12": sizes,
        "path_examples": [net.path_report(*args) for args in
                          [(2, 8, 1), (5, 4, 1), (5, 4, 3), (8, 8, 3), (11, 8, 3)]],
    }
    record = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.check:
        if record.encode() != Path(__file__).with_name("certificate.json").read_bytes():
            raise SystemExit("FAIL certificate mismatch")
        print(f"PASS {sum(counts.values())} exact checks in {len(counts)} groups")
    else:
        sys.stdout.write(record)


if __name__ == "__main__":
    main()
