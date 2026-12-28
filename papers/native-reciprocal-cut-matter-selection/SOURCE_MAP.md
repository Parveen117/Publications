# QG-H216 sources and exact controls

| Source | Use |
| --- | --- |
| [R36.5–6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) and [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md) | Free sine incident channels and the declared directional Gram adapter. |
| [H166](../native-duality-invariant-stress-shape-response/THEOREM.md) | Transverse Maxwell stress and invariance under constant electromagnetic duality rotation. H216 checks the Hodge signs in its specified null/role orientation. |
| [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) | Physical null assignment, relative-frame Einstein–Maxwell interaction, analytic development, base reconstruction and null constraint propagation. H216 changes the incident cut axes and both focusing constraints are recomputed. |
| [H201](../native-interaction-sector-selector-gap/THEOREM.md) | Distinct vacuum/electrovac developments and the residual product family of the earlier asymmetric configuration. |
| [H205](../native-complementary-cut-spin-current-area/THEOREM.md) | Corner spin and area trace identities for general one-way incoming velocities. |

Publications sources are present at
[0bc45d3](https://github.com/Parveen117/Publications/tree/0bc45d319ef5de589cadf5cd226a942b3577d74b).

Run the symbolic controls with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-reciprocal-cut-matter-selection/verify_exact.py
~~~

The script checks both full null-axis equations, the mixed lifted system
and spin commutator, general-vector Gram probes, the normalized Maxwell stress, Hodge signs and duality action, exchange covariance
on a nontrivial first jet, separate control families for the two
requirements, and the higher-order response at \(\alpha=\pm1\).
Existence, uniqueness and metric-exchange sufficiency use the
characteristic proof. The two selection requirements and the classical
field law remain inputs.
