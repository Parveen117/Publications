# Source and review map — QG-H34

| Input | Use | Status |
| --- | --- | --- |
| [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md) | Positive finite-lattice SU(2) vacuum and fixed-spacing gap | Repository theorem input; continuum limit remains open |
| [H32](../native-ym-metric-bounded-bridge/THEOREM.md) | Selected bounded gauge-invariant plaquette average, metric qubit and explicit coupled gap | Selected model, no derived gravitational constraint |
| [H33](../native-gapped-ym-metric-entanglement/THEOREM.md) | Distinct short-time quench fluctuation | Prior derivation |
| [Mityagin, *The Zero Set of a Real Analytic Function*](https://arxiv.org/abs/1512.07276) | Nonconstant analytic level sets have zero measure in connected charts | Standard theorem applied to finite SU(2) link manifold |
| Analytic simple-eigenvalue perturbation theorem (Rellich–Kato) | Normalized ground branch and first-order resolvent | Standard spectral theorem; H32's gap supplies isolation |

Check especially the periodic lattice side at least four, absence of plaquette-average multiplication eigenvectors, and the factor two in the linear entropy. The Python finite-matrix regression tests are not a continuum or untruncated-link proof.
