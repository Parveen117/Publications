# Observer and the quantum measurement problem

**Status (9 December 2026): research start, OMP-1.** The aim is a physical
account of how an observer obtains a definite, shareable record from a native
relational process. The first result is an exact finite quantum-adapter gate:
which distinctions a pointer observer loses, how two phase settings recover
the missing coherence, and how a persistent second record limits that recovery.
It also proves a native symmetry gate: a label-free deterministic rule cannot
select one of two outcomes from a completely symmetric balanced relation.
It does **not** select an individual outcome or solve the full measurement
problem.

- [OMP-1 statement and proof](THEOREM.md)
- [Exact finite controls](verify_exact.py): run `python3.12 -B verify_exact.py`
- [Source map and prior-work boundary](SOURCE_MAP.md)

## Reading route

1. [Information Invariance PDF](../information-invariance-corrected/paper/information_invariance_v2.pdf)
   and its [ledger](../information-invariance-corrected/LEDGER.md): a coarse
   null signal need not imply a reversible microscopic source, and information
   invariance alone chooses no dynamics. This paper supplies a *faithfulness
   question*, not a quantum outcome law.
2. [Physics from Cuts](../uncut-cut-measurement/README.md),
   especially [QB-1–3](../uncut-cut-measurement/QUANTUM_CLASSICAL_BRIDGE.md)
   and [CW-1–4](../uncut-cut-measurement/MEASUREMENT_CUT_WITNESS.md):
   a declared finite quantum adapter, Born-form detector assumptions and the
   difference between a shortened description and physical dephasing.
3. [RPM-1](../native-relational-pointer-measurement/THEOREM.md):
   an explicit ideal clock, pointer and instrument on an already reduced
   physical sector. Its apparatus, coupling and outcome interpretation are
   additional inputs.
4. OMP-1 asks what happens when an observer *retains* a record and a second
   observer attempts to test phase across the system and pointer.

## Decision ledger

| Question | OMP-1 verdict |
| --- | --- |
| Can one observer's diagonal pointer record decide whether global coherence disappeared? | No. The trace over an inaccessible record and an actual dephasing channel give the same accessible density operator in the declared two-branch sector. |
| Can an enlarged observer recover the missing complex coherence? | Yes, with two calibrated phase settings on the system-plus-pointer branch space, if a nonzero coherence reaches that observer. |
| Can a perfectly distinct, inaccessible second record coexist with local interference on the first observer's system-plus-pointer sector? | No in this ideal pure-record model; the exact overlap gate makes that interference zero. |
| Is a unique realized outcome, its probability law, or the pointer basis derived from an uncut relation? | Open. The adapter assumes a Hilbert representation, apparatus coupling and quantum effects after a cut. |
| Can a symmetric balance select one label under a deterministic relabelling-covariant law? | No, by OMP-T3. A complete symmetry-breaking source, stochastic event law or different outcome ontology must be specified. |

**Next step:** propose a native event/record law with independently specified
source, admissible cuts and dynamics; test it against OMP-1's two-setting and
record-overlap controls, then against nested-observer consistency and held-out
experimental data. Standard quantum predictions alone cannot validate a
distinct physical interpretation.
