# Refinement-recognition proof (RRP-1–3)

[Foundation, theorems, examples and open obligations](FOUNDATION.md).

[Coherent path transport and conditional completion](COHERENCE_THEOREM.md) prove a path-independent claim for typed diagrams with lawful memory labels; the full-carrier construction is open.

[RH proof gate](RH_PROOF_GATE.md) translates the actual arithmetic all-width positivity target into explicit universal certificates and adversarial controls. It is a conditional proof target, not a proof of RH.

[Typed proof rules and a conditional soundness theorem](PROOF_RULES.md) give exact algebra, tail, sign, path, zero-adapter and domain-coverage inference gates.

A proof-bearing refinement is a finite rule for all admitted stages, together with a sound enclosure and a declared tail bound. Rational intervals provide an exact scalar model; cross-path identity additionally requires common refinement. On the framework carrier, recovered middle identity and memory/coherence must close before a projected scalar agreement can count as native agreement.

The paper proves an exact scalar enclosure lemma, explains the conditional Pythagorean relation in a positive quadratic representation, and gives two-order convergence and untransported-metric counterexamples. It does not claim a new construction of the real numbers or a completed full lambda/compass proof calculus.

Status: written algebraic/analysis proofs under stated assumptions. Native full-carrier bridge and target-faithful completion remain open; no external review or formal proof assistant certificate.
## Verification

Run the exact selected-instance contract with Python 3.12:

    python3.12 papers/refinement-recognition-proof/verify.py --check

The read-only checker compares deterministic rational fixtures with [the committed finite certificate](CERTIFICATE.json). It tests bracket and square-residual bounds for sqrt(2), a symmetric Pythagorean reading and a deliberately asymmetric counterexample, co-transport of a sheared metric, cocycle versus inconsistent chosen memory labels, distinct memory behind equal shadows, order-dependent nested limits, and a toy finite moment-prefix trap. The certificate status is COMPUTATIONALLY_CALIBRATED for those finite instances. The universal categorical and completion statements have written proofs under their stated assumptions; the full native construction and all-width arithmetic sign remain INCOMPLETE. CI passing is not formal-assistant verification or an RH proof.
