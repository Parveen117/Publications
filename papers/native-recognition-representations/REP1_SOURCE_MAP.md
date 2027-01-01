# REP-1 — dependency and non-duplication audit

Monty · 1 January 2027. Source snapshot:
[Publications 1aacf3c4ad54dba79ca6676dc6df02095e906ad7](https://github.com/Monty-Dabas/Publications/tree/1aacf3c4ad54dba79ca6676dc6df02095e906ad7)
and [RKF c04496f559a95fb9aac2548182050733fb48f705](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/c04496f559a95fb9aac2548182050733fb48f705).
Historical REP-0 proof and its source map remain unchanged. The
following are reviewed source texts, not claims of re-execution or
independent peer review of the cited theorems.

## What exists; what is not repeated

| Source | Audit finding / use |
|---|---|
| [REP0-T1–T5, pinned](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/native-recognition-representations/THEOREM.md) | Prepared reachability, minimal observable quotient, Hankel rank, exact equivalence, typed zero-specialization, returning memory. T1/2 of REP-1 formulate the intermediate quotient and port-substitution consequence; T3/4 extend the return contract to multiple ordered labels. |
| [RIP v0.1, PR #62](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c04496f559a95fb9aac2548182050733fb48f705/applications/recognition_unified/REPRESENTATION_INTEROPERABILITY.md) | Already implemented task fibre/rank sufficiency, mutual equivalence, join, typed linear composition, geometric, temporal, network, flow, spectral and uncertainty views. Do not recreate it. REP-1 adds explicit prepared port and ordered hidden-return admission gates, not a competing universal adapter. |
| [URRC-1–7, draft-chain pin](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/93e2b6934827b4631c0955089db5e0eff5a3442c/calculus/00-recognition-residue/UNIVERSAL_REPRESENTATION_CLOSURE.md) and [RHT-1–8](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/93e2b6934827b4631c0955089db5e0eff5a3442c/calculus/00-recognition-residue/REPRESENTATION_HORIZON.md) | General contextual congruence and typed future closure already developed. No separate universal quotient or new common multiplication is postulated here. REP-1 restricts to prepared finite labelled systems and explicitly admits feedback as a newly declared action/wiring. |
| [JRSR-1–6, draft PR #13](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5f07511033f7028775628b4341694d176a79dc83/calculus/00-recognition-residue/JOINT_STRUCTURAL_RECONSTRUCTION.md) and [MPRC-1–7, draft PR #14](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/93e2b6934827b4631c0955089db5e0eff5a3442c/calculus/00-recognition-residue/MEANING_PRESERVING_REPRESENTATION_COST.md) | Joint same-source gluing, higher-order compatibility and minimum task-preserving coordinate cost exist. These are not assumed merged. They motivate the distinction between multiple views of the same carrier and separately prepared components coupled through explicit ports. |
| [NGRE–NRLE bridge PR #61](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/pull/61), [NGRE experiment PR #54](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/pull/54) | Existing implementation branches have distinct scoped purposes. Neither branch is modified or merged by this theoretical work. |
| [GE4](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/generalized-euler-evolution/GE4_MINIMAL_OBSERVER_MEMORY.md), [CID-D2](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/native-cut-transport-feedback/THEOREM.md), [SQ-1–3](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/emk-cut-feedback/THEOREM.md) | Respectively a positive single-generator moment test, a selected moving-cut/transport feedback model, and a signed-square recurrence model. These different contracts are not retitled as a general prepared port theorem. |

## Native dependencies used with actual hypotheses

- [N01–N06](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c04496f559a95fb9aac2548182050733fb48f705/operator_foundation/theory/01_NATIVE_ALGEBRA.md):
  exact cut-complex field, associative labelled path composition,
  N03 future-complete state observation and N06 compression defect.
  State quotients and algebra ideals remain distinct.
- [EMK/UGD algebra](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/emk-ugd-algebra/README.md):
  genuine R,K matrix relations. REP1-T4 computes the returning
  cut rank on these very blocks; no identification of strict carry
  and matrix multiplication.
- [IMC-1–9](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c04496f559a95fb9aac2548182050733fb48f705/calculus/04-emk-connection/INTRINSIC_MEMORY_CALCULUS.md):
  one-generator corner recurrence and minimal delayed memory;
  REP1-T3/T4 extend the algebraic argument to arbitrary ordered
  labelled operators and a declared full-visible preparation and
  response. No CRF positivity or special polynomial-bank dimensions
  are assumed for arbitrary finite carriers.
- [AEG-1–6](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c04496f559a95fb9aac2548182050733fb48f705/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md):
  positive-fibre least-cut repair has its own pairing and adjoint
  assumptions. It is an optional next repair when those hypotheses
  hold, not a primitive in REP-1. N03/MR-05 algebraic closure suffices
  for the general linear interface condition.
- [LTN-1–3](https://github.com/Monty-Dabas/Publications/blob/1aacf3c4ad54dba79ca6676dc6df02095e906ad7/papers/lambda-tower-necessity/THEOREM.md):
  inherited reciprocal cuts, actual cyclic word-radius dimension and
  zero algebraic radical. REP1-T5 derives the exact all-future
  observation-rank obstruction; it is conditional on those stated
  source results, not a new independent RH argument. The rational
  exception remains. N07–N11's completion and positivity conditions
  are not imported into the finite proof.

## Evidence and next gate

REP1-T1–T5: written exact scoped derivations, using standard
linear realization, modular feedback invariance, direct-sum
and block elimination arguments. The synthesis is not a
claim of priority over systems/control theory, behavioral
realization, automata composition or ordinary linear algebra.
REP1-T6 translates the proofs to a typed admission checklist.
The new finite certificate verifies the exact finite algebra
controls independently; previous numerical certificates,
theorems and archived evidence are not regenerated or modified.
URRL adapters and actual cross-domain end-to-end performance,
physical models, infinite completions and empirical claims remain
outside this packet. Any further representation-aware execution
work should reference these results rather than create another
parallel representation calculus.
