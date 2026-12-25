# SRC — Does the residue generate its own next cut?

**25 December 2026.** The new result has two sides: a constructive
recognition theorem and an exact obstruction to interpreting it as a
universal physical arrow. Read [the proofs](THEOREM.md) and [source audit](SOURCE_AUDIT.md).

## Derived operation and order

For a finite relational matching carrier with current partition/cut P
and persistent response A, set R=(I-P)AP. The next cut is the
partition of the *current* cells by their full typed residual profiles.
It is uniquely characterized as the least refinement recovering every
old reading and every present relational response. In algebra notation,

```text
W_next = alg(W + A W) = alg(W + Ran R).
```

The algebra is closed under pointwise products. This is strictly different
from the old fixed-alphabet linear closure target (MR-04). No external
selector picks a candidate address or fixes a tie; all necessary
distinctions are recovered together. No separate history tape or length
counter appears in the successor state. This result uses an admitted
relation, pairing, current cut and the stated static factorization target.

Every strict step increases the number of cut cells. All maximal
unsupported-distinction-free local repair chains reach the same least
closed cut. The total successor is noninjective whenever active, with
an explicit example of two different **active** predecessors of one cut.
A finite bijective underlying evolution cannot induce this autonomous
successor as a globally valid quotient. Even for one initially active
cut whose first fixed point occurs after d compositions, reproducing it
reversibly through horizon H>=d needs at least H-d+1 distinct full states
above the terminal cut, sharply.

## Exact separating controls

| Control | Result |
| --- | --- |
| R32/SH-1 negative versus flat orientation lift with a marked start | Cut ranks 2→3→4→5 versus 2→3→4. Both transport laws remain reciprocal. |
| Two connected graphs with the same entire current seam | Same first cut; final ranks 3 versus 2. Pure residual alone is not a sufficient state for all future generation. |
| Remove retention of the old readout | Same residue-defined rule admits a period-two cut cycle instead of the monotone completion. |
| Symmetric central cell | Unique full next cut, but no equivariant deterministic single-child selection. |
| Nonlinear versus linear response closure | Four cut classes, while the same linear response spans only two dimensions. |
| Reversible complete implementation | Global finite obstruction and sharp finite-horizon hidden-fiber lower bound. |

This develops a mathematically forced *adequate next recognition* and an
irreversible **recognition** successor; it does not prove that an
adequate cut must physically occur, that nature preserves all current
readouts or that a unique outcome is selected. RD5's hold-versus-commit
and OMP's event symmetry obstructions remain open at physical level.
A regular unmarked graph also has zero residue and supplies no
spontaneous first cut by this law.

## Exact verification record

Run from this directory with Python 3.12 and only the standard library:

```sh
python3.12 -IB verify.py --check
```

The fresh generation command was `python3.12 -IB verify.py > certificate.json`
(Python 3.12.16). [certificate.json](certificate.json) records
**1,546,922 exact checks in 36 groups**. The census covers every labeled
simple undirected binary relation on 1–5 roles and every reciprocal
off-diagonal {-1,0,1} relation on 1–4 roles, with all initial partitions
(1,859 relation instances, 65,330 relation/cut cases, including overlaps,
and 183,458 admitted strict local repair edges). It also records the exact
matrix controls, 256 signed-lift switching cases, all tested finite
permutation/observation pairs through five full states, and 91 sharp
finite-horizon dilation witnesses. Checks are overlapping/dependent
finite controls, not a formal proof assistant or experimental evidence.
The JSON binds the theorem, source audit and verifier by SHA-256.

The [claim ledger](CLAIM_LEDGER.json) distinguishes the two gates from the
physical commitment/selection problem. No archived certificate was
rerun; no previous count is included. No physical results are claimed.
