# Observer and the quantum measurement problem

**Status (9 December 2026): research start, OMP-1 and OMP-2.** The aim is a physical
account of how an observer obtains a definite, shareable record from a native
relational process. The first result is an exact finite quantum-adapter gate:
which distinctions a pointer observer loses, how two phase settings recover
the missing coherence, and how a persistent second record limits that recovery.
It also proves a native symmetry gate: a label-free deterministic rule cannot
select one of two outcomes from a completely symmetric balanced relation.
The next result connects Extra Ideas' native record-writing interaction to
that adapter and proves that retained record identity can affect a future
readout despite identical present reduced records. Neither packet selects an
individual outcome or solves the full measurement problem.

- [OMP-1 statement and proof](THEOREM.md)
- [OMP-2 native record and memory bridge](NATIVE_RECORD_BRIDGE.md)
- [OMP-1 exact finite controls](verify_exact.py)
- [OMP-2 exact finite controls](verify_native_bridge.py): run both scripts with
  Python 3.12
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
5. [Extra Ideas R13, R20 and R23](SOURCE_MAP.md) supply conditional norm
   weighting, a native reversible writing gate, and future-response
   equivalence. OMP-2 connects the gate to OMP-1 under a separately declared
   quantum adapter and gives a fixed-continuation memory witness.

## Decision ledger

| Question | Current verdict |
| --- | --- |
| Can one observer's diagonal pointer record decide whether global coherence disappeared? | No. The trace over an inaccessible record and an actual dephasing channel give the same accessible density operator in the declared two-branch sector. |
| Can an enlarged observer recover the missing complex coherence? | Yes, with two calibrated phase settings on the system-plus-pointer branch space, if a nonzero coherence reaches that observer. |
| Can a perfectly distinct, inaccessible second record coexist with local interference on the first observer's system-plus-pointer sector? | No in this ideal pure-record model; the exact overlap gate makes that interference zero. |
| Is a unique realized outcome, its probability law, or the pointer basis derived from an uncut relation? | Open. The adapter assumes a Hilbert representation, apparatus coupling and quantum effects after a cut. |
| Can a symmetric balance select one label under a deterministic relabelling-covariant law? | No, by OMP-T3. A complete symmetry-breaking source, stochastic event law or different outcome ontology must be specified. |
| Does the native record-writing gate realize OMP-1's rational overlap control? | Yes, conditionally: R20's record mu=(e0+3e1)/sqrt(10) gives kappa=3/5, and OMP-1's declared quantum adapter reads visibility 3/5. Native pairing alone has no Born interpretation. |
| Can the same present record-unresolved pair predict every future response under a fixed native continuation? | No. OMP-N2 exhibits two equal present pairs with currents 1/2 and 0 after the same next gate because a second retained record differs. |

**Next step:** specify the source preparation, event/record law, admissible
cuts, dynamics and physical readout; test the resulting predictions against
OMP-1's two-setting control, OMP-2's memory witness, nested-observer
consistency and held-out experimental data. Standard quantum predictions
alone cannot validate a distinct physical interpretation.
