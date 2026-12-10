# QG-H220 sources and verification

| Source | Use |
| --- | --- |
| [R35](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) and [R36](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Nine-coefficient signed source stencil, pairing-preserving operator, coefficient moment bound 88, constant-field first jets and native leading currents. |
| [H203](../native-information-current-exchange-gate/THEOREM.md) | Projected exchange \(K_t(0)=-2ab\) under H199's declared evolution, native labels and current readout. |
| [H211](../native-transverse-current-trace-extension/THEOREM.md) and [H218](../native-finite-block-cut-trace-approximation/THEOREM.md) | Analytic transverse trace identity and actual finite signed realizations of the prescribed cut trace with explicit amplitude, mesh and support budgets. |
| [H219](../native-exact-block-information-current/THEOREM.md) | Exact directed edge current for the original finite block and its symmetric two-order route to signed face currents. |

Run with Python 3.12 using the standard library:

~~~sh
python3.12 papers/native-weak-transverse-flux-recovery/verify_exact.py
~~~

The verifier checks symmetric routing of arbitrary signed transfers,
the constant-transfer first moment, cell balance, the directional
summation-by-parts signs, and the positive time-derivative and scale
limits on rational controls. It also checks ordered noncommuting multiplier
telescopes, the shifted time and space product rules and the tighter
precision budget for single-cell derivatives. The routing examples test identities;
they do not simulate an H199 collision. H218 tests a nontrivial
sixteen-role source block and H219 supplies the exact source-edge
algebra. Weak convergence, localization and pointwise derivative control
have written proofs.
