# Count and phase on one response

Read THEOREM.md for the derivations and linked source revisions. The dated research note is a proposed extension. No changes to the upstream papers are needed to run it.

## Reproduce

Run the following from this directory with CPython 3.12. Only the standard library is required. No network, credentials, upstream checkout or environment variables are used.

```bash
python3.12 -IB verify.py --check
python3.12 -IB verify.py
```

The first command recomputes the finite results and checks the complete saved JSON, including its final newline. The second prints the deterministic JSON. A failed condition raises ArithmeticError and exits nonzero. Checks remain enabled under Python optimization. Local test environment was CPython 3.12.16.

## Interpretation

- **oct_graph** enumerates the partitions from the adjacency, reconstructs the minimal supports and accumulates integer path counts. No files are read to set the source matrix or generate the graph.
- **controls** verifies the separate-column obstruction, extremizing weights and invertible mixed detector. The printed phase units are raw charge before multiplication by three. Divide by 24 to obtain the normalized phase.
- **phase** constructs the actual signed EMK matrices, 73 process powers and the two quadratures. It also verifies an independently iterated two-scalar decoder and its exact squared separation. The bound on the angle uses arctan(x) < x for x > 0 and π > 3.
- **graph_test** checks all legal edges, including equality of direct and factored process signals, both readouts, every legal local swap and all comparable strict intervals. The proof counts are computed by dynamic programming. The verifier does not execute 38,304 separate controller preparations.
- **controller** checks the finite mark rule at q = 134, Q = 128 as arithmetic only. It tests wrap, squared relabeling and a synthetic interval calibration failure. Neither the R37 packet nor any hardware is simulated.
- **products** checks two legal orders on independent copies for nine copy counts up to 128, using exact normalized charges. No irrational matrix roots are numerically approximated. The repeated-product result in section 14 is proved by summation.
- **refinement** checks three interpolations for even sizes 2 through 512 by powers of two. Each pair in the JSON is [maximum normalized position error, mean squared normalized speed error].

## Falsification and scope

A wrong rank-only conversion is exposed by the two rank-four prefixes in section 15. The verifier also checks a false poset prefix, a deliberately broken diamond, phase aliasing, orientation loss, noncentral holonomy, counter wrap, nonlinear relabeling, a failed common rate and nonuniform refinement. Altering results.json on a disposable copy must make --check fail.

The physical comparison would need separately observed pair identities, process quadratures in a transported frame, branch resolution and independent material reference intervals. Freeze the coupling, response-channel gains and orientation before inspecting those intervals. Fit the admissible scale on a calibration subset, then intersect with the held-out constraints. Empty intersection rejects that stable conversion in the tested domain. A nonempty intersection establishes compatibility only. Record missing and ambiguous coincidences instead of silently treating them as ticks.

The mathematical program checks finite consequences of the stated assumptions. It supplies no independent field measurements, SI calibration, guarantee of autonomous activation, proof-assistant verification, or result about the arithmetic source tower.
