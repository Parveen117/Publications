# QG-H178 — source, measure and operator-domain map

## Inputs and prior art

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  supplies the full transverse \(G_{ab},P^{ab}\) ADM symplectic
  pair and the positive metric cone. H178 restricts to one
  finite marked transverse cell; it does not quantize H170's
  Hamiltonian, spatial derivative, Maxwell field or constraints.
- [H174's canonical spin curvature](../native-canonical-spin-dirac-gate/THEOREM.md)
  uses both \(G_x\) and \(P\).
  A one-cell Hilbert space does not carry \(G_x\), so H178 makes
  no spin-curvature operator claim. H148's
  [metric connection](../native-metric-transverse-holonomy/THEOREM.md)
  is also downstream of a supplied metric.
- The positive symmetric cone and its \(GL(n)\)-invariant
  determinant measure are established homogeneous-space
  mathematics. For an explicit research source using
  \(d\mu_n(G)=|\det G|^{-(n+1)/2}\prod_{i\le j}dG_{ij}\),
  see [N. A. Shah, arXiv:math/0002179](https://arxiv.org/abs/math/0002179).
  Neretin's [arXiv:math/9905045](https://arxiv.org/abs/math/9905045)
  discusses matrix cones as \(GL(n)/O(n)\) models.
  H178 derives its \(n=2\) measure and generator directly;
  it does not claim priority for cone representations.

## Independent exact replay

Run python3.12 verify_exact.py from this folder. It checks
the canonical bracket \(\{b,r\}=1/2\) and exact sign
\(\{J_{E_{12}},J_{E_{21}}\}=-J_K\);
the differential generators on each independent \(G\) entry;
the congruence Jacobian \((\det R)^3\), determinant law,
and vanishing invariant-measure divergence; the
flat-Lebesgue half-divergence; the area commutator;
and a finite two-cell direct-sum control.

The exact finite algebra check does not prove essential
self-adjointness. The theorem proves that point by the
complete unitary flow and a compact-support core argument.

**Closed:** an honest, centerless finite-cell quantum
\(\mathfrak{gl}(2)\) kinematics for H170's transverse shape.
**Open:** a source-derived metric, continuum field measure,
regularized Hamiltonian and spatial diffeomorphisms, a
quantized spin/loop observable, coupled constraint algebra,
and a physical inner product.
