# QG-H228 sources and verification

| Source | Use |
| --- | --- |
| [R35](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) and [R36.2–6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Ordered response products, native quarter-turn, paired cut channels, finite-wave dispersion and signed-block comparison. |
| [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md), [H203](../native-information-current-exchange-gate/THEOREM.md) and [H205](../native-complementary-cut-spin-current-area/THEOREM.md) | Directional cut-to-phase calibration, native current divergence and the marked area/spin tests for one-way axes. |
| [H211](../native-transverse-current-trace-extension/THEOREM.md) | Native polarization sign convention and finite two-dimensional propagating waves. H228 uses a single fixed packet rather than fitting a prescribed trace. |
| [H218](../native-finite-block-cut-trace-approximation/THEOREM.md), [H219](../native-exact-block-information-current/THEOREM.md) and [H220](../native-weak-transverse-flux-recovery/THEOREM.md) | Exact finite support, mode-to-block error, signed routed face current and convergence of its tangential derivatives with sufficient initial precision. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-ordered-pulse-area-feedback/verify_exact.py
~~~

The symbolic script checks the two ordered readings, every fixed
torus mode and its coefficient norm, the incoming axes, the two
current-exchange signs, the determinant through third derivatives and
the nonzero terminal Fourier coefficient. The R35 finite-spacing
claim invokes the earlier proved block estimate. No target field
solver or matter calibration is used in this source prescription.
