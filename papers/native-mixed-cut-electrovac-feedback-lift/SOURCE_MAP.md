# QG-H199 — Sources and verification

- R36 gives the signed paired cuts, constant leading generator and
  finite-mode flow. H195 selects the fixed real two-plane, oriented
  characteristic basis and source-dependent directional probe
  \(G=C^{\mathsf T}C\). They supply the seed and Gram readout in
  H199.1. [R36](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) ·
  [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md)
- H198 proves the obstruction for the original separable column flow.
  H199 changes that evolution by an interaction first seen in the
  mixed derivative of the cut matrix.
  [H198](../native-paired-cut-electrovac-obstruction/THEOREM.md)
- H155.4–5 give the reduced characteristic Einstein–Maxwell equations
  and the constraint propagation argument. H199 uses the normalized
  potential \(\sqrt{\kappa/e^2}\,\alpha\) so its transverse Maxwell
  coefficient is one. H148 fixes the commutator sign. H194 derives
  the corresponding area and shape equations.
  [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md) ·
  [H148](../native-metric-transverse-holonomy/THEOREM.md) ·
  [H194](../native-sourced-shape-current-balance/THEOREM.md)
- G. A. Alekseev and J. B. Griffiths treat the characteristic
  initial-value problem for interacting gravitational and
  electromagnetic plane waves. The local holomorphic contraction
  and the particular lifted cut dynamics used here are given in
  the theorem. [Physical Review Letters 87, 221101 (2001)](https://doi.org/10.1103/PhysRevLett.87.221101) ·
  [Detailed treatment](https://arxiv.org/abs/gr-qc/0410047)

The new result is the explicit cut evolution, the finite-mode incident
example, its sharp corner calibration and signed spin under that
evolution. The lifted system projects to ordinary reduced classical
Einstein–Maxwell for the same incoming traces. The projection supplies
no independent bulk selection. The incoming polarizations and the
interaction law are hypotheses additional to R36.

The symbolic verifier checks the two constraints on the entire axial
profiles, the relative norm decomposition at a nondiagonal point and
the corner mixed matrix for arbitrary real \(a,b,p,q\). An independent
four-dimensional Christoffel-jet calculation checks all sixteen Einstein
residuals and the Maxwell density divergence in all four directions at
the corner. It also checks the spin sign, the sharp calibration and the
area difference. The open-patch result follows from the characteristic
existence proof and constraint propagation, rather than extrapolation
from those jet evaluations. [Verifier](verify_exact.py)
