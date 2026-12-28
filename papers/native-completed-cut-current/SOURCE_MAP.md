# QG-H208 sources and verification

| Source | Role in H208 |
| --- | --- |
| [R36.3, .5 and .6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Paired readings range over the eight-role plus-cut image, with inverse decoder; quadratic density/current and the leading channel generator. The additional skew coupling is supplied in H208. |
| [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md) | The directional phase probe uses a marked real component plane. H208 explicitly projects to that plane for its metric. |
| [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) | Conditional local Einstein–Maxwell patch, chosen incident data, mixed cut matrix and marked spin. |
| [H203](../native-information-current-exchange-gate/THEOREM.md) | Current divergence and its two derivatives, sharp exchange on H199, and impossibility of a smooth hidden field vanishing on both axes. |
| [H205](../native-complementary-cut-spin-current-area/THEOREM.md) | General incoming velocities fix the trace of the mixed cut, the projected current-derivative sum and the marked corner spin. |

The Publications inputs above are present at
[0bc45d3](https://github.com/Parveen117/Publications/tree/0bc45d319ef5de589cadf5cd226a942b3577d74b).

Run the exact controls with Python 3.12 and SymPy:

```sh
python3.12 papers/native-completed-cut-current/verify_exact.py
```

The script checks the full cone identity, characteristic current
balance, a nonconstant exact area-compatible example, the skew coupling,
the deficit surcharge, H199 equality and two negative controls.
Local positivity of the square roots and the inequalities in arbitrary
allowed dimension have written proofs. The examples and identities do
not certify the Einstein–Maxwell or quantum equations for the enlarged
role field or an independently selected source law.
