# Can a cut tell when a state will never return?

**SQ-1 to SQ-6 · EMK cut feedback · 25 December 2026**

[Signed square and feedback rule](THEOREM.md) · [Observability and recovery proofs](OBSERVERS.md) · [Exact certificate](certificate.json) · [Prior work and limitations](SOURCES.md)

Take two groups of four switches. The instrument gives a single yes or no. For each switch, compare the answer now with the answer if just that switch were changed. Flip all switches that would change the answer, making every comparison against the same initial setting.

With the product bridge of SQ-3, 256 possible settings give 128 possible successors and then 64. The remaining 64 repeat in cycles of four. The other **192 settings can never recur** under this rule. If the instrument recomputes after each individual flip in any fixed order, **all 256 recur**. No list of visited settings is stored by either rule.

### When one answer is enough

For the coupled pair, look at the first three answers. The first change marks the first step taken from a recurrent state.

| First readings | Steps before entering a cycle |
|---|---:|
| 010 or 101 | 0 |
| 001 or 110 | 1 |
| 000 or 111 | 2 |

### When even the entire answer stream fails

On a five-square chain two different settings have the same initial answer and become the same full setting after one update. One initial setting is recurrent and the other cannot return. [See the exact inputs in SQ-4](OBSERVERS.md#what-five-squares-can-hide). A comparison at either end before the update resolves the ambiguity. The middle comparison does not.

For an arbitrary graph let $G$ denote adjacency over two elements. A hidden difference is a nonempty selection of ports such that each selected port has an odd number of selected neighbours, each unselected port has an even number, and the selected ports span an even number of edges. The scalar answer stream decides recurrence **exactly when no such selection exists**. Monitoring extra ports works exactly when they meet every such selection. [SQ-4](OBSERVERS.md) proves both statements and bounds the number of quadratic tests required after elimination.

### What the tests covered

The certificate includes all labelled simple graphs on one through five vertices, grouped by what can be inferred when the graph and rule are known.

| Least observation needed to decide recurrence | Graphs |
|---|---:|
| None, every setting recurs | 482 |
| Two consecutive answers | 44 |
| More answers, still a finite record | 433 |
| The scalar stream never suffices | 140 |
| **Total** | **1,099** |

These are counts of graphs. They give no probability for an unknown physical system. [SQ-5 and SQ-6](OBSERVERS.md) separate the bits needed to reconstruct an initial state from the capacity needed to reproduce every prefix with one reversible device.

## Exact replay

Run from this directory with Python 3.12. Everything uses the standard library.

```sh
python3.12 -IB verify.py --check
python3.12 -IB feedback.py --bridge 0001 --start 10000000
python3.12 -IB feedback.py --bridge 0000 --start 10000000
python3.12 -IB network.py --path 5 --steps 4 --probe 3
python3.12 -IB network.py --path 5 --steps 4 --probe 1
python3.12 -IB recover.py --path 2 --steps 2 --end 11111001 --record 00
python3.12 -IB recover.py --path 2 --steps 2 --end 11111001 --record 10
```

- [verify.py](verify.py) regenerates the record in memory and checks it byte for byte. Expect `PASS 400946 exact checks in 42 groups`. Omit `--check` to print a fresh JSON record. Optimized mode is supported.
- [feedback.py](feedback.py) uses truth tables in lexicographic order. The bridge lists the four answers for 00, 01, 10, 11. The two examples have final image sizes 64 and 256 respectively.
- [network.py](network.py) compares fixed placements, with sites numbered from one at the left. After four updates on five squares the middle probe with the full endpoint leaves two bits ambiguous. Site 1 leaves zero. The recurrence fields refer to streams of sufficient length, independently of the reconstruction horizon.
- [recover.py](recover.py) inverts the map using the endpoint and the record from `network.probes`, in increasing step and then site order. Here both bits come from port 1 at successive preparations. The two examples give `10000000` and `01101110` from the same endpoint. The record must have been measured before those distinctions merged. A different valid record can decode a different start.
- [permutation.py](permutation.py) constructs an actual permutation and checks its capacity against the recurrence. The verifier follows every prefix on all 288 nonempty labelled endomaps of sizes one through four for horizons zero through six, and on the product bridge through horizon twelve.

Checks also cover every two-input bridge, all 40,320 serial orders for the product bridge, direct scalar comparisons on all graphs up to three squares, full-state matrix ranks through five, and path formulas tested at selected horizons and every site through length 32. The graph stream test enumerates the reduced sensitivity space and one complete periodic tail. The tests share data and are not independent experiments. The general results rest on the proofs.

## What is assumed

The negative square gives a reversible orientation sign. The additional feedback rule uses only whether an answer changes. It requires independent settings, a choice of coupling, access to alternative answers, and a common preparation. Composition order has been specified. A physical clock, a compulsory continuation, thermal entropy and a universal arrow of time have not been derived.
