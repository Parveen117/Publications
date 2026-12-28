# QG-H218 sources and verification

| Source | Use |
| --- | --- |
| [R35.0–3 and R35.12](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) | Signed sixteen-role Laurent block, support in the nine component offsets, exact phase identity and long-scale modewise error bound. |
| [R17 role tags](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/04-operator-evolution/R17_NATIVE_INPUT.json) and [R35 reference implementation](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/04-operator-evolution/native_signed_envelope.cjs) | Origin of the parity and exchange matrices and the parity/source/record grouping used in the finite phase control. |
| [R36.3 and R36.5–6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Pairing-isometric observer/decoder, current generators and equivalent observed finite-product bound. |
| [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md), [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) and [H205](../native-complementary-cut-spin-current-area/THEOREM.md) | Real two-plane directional readout, declared classical trace and marked corner spin. These inputs were present at [0bc45d3](https://github.com/Parveen117/Publications/tree/0bc45d319ef5de589cadf5cd226a942b3577d74b). |
| [H211.5 and H211.7–8](../native-transverse-current-trace-extension/THEOREM.md) | Two-polarization finite-wave lift for positive mixed modes, exact seed axes and local geometric trace approximation. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-finite-block-cut-trace-approximation/verify_exact.py
~~~

The verifier constructs a parity-cell R35 block from its signed
source matrices, checks unitarity and a three-block trace at a
nonzero rational unit phase, and checks the polarization sum,
coefficient growth, rational resource choices and finite stencil
geometry. The uniform approximation theorem is proved using the
upstream modewise bound. This is not a numerical simulation of a
selected H199 collision at the full resolution of the general budget.
