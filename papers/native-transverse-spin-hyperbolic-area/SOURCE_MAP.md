# QG-H187 — source and verification map

## Internal dependencies

- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  derives the exact selected transverse Levi-Civita curvature
  \(F(X,Y)=-[G^{-1}X(G),G^{-1}Y(G)]/4\) on an admitted block metric.
  H187 identifies its real spin coefficient with a shape-target
  area form.
- [H176](../native-oriented-shear-gram-bound/THEOREM.md)
  proves the pointwise oriented shear Gram identity and its sharp
  bound. H187 integrates the same determinant as a target-space
  two-form and gives a finite signed-area formula.
- [H180](../native-homogeneous-shape-constraint-gate/THEOREM.md)
  fixes the determinant-one SPD₂ shape metric and proves its
  curvature-\(-1\) upper-half-plane realization. Its quantum
  minisuperspace operator is a separate construction.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  fixes the parallel-vector loop sign \(\Theta=-\int d\omega\).
- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  supplies exactly constrained opposite-spin data and the
  \(\pm1/8\) selected curvature control. H179/H183 separately
  address local field selection of a loop.

## Established geometry and priority boundary

Determinant-one positive \(2\times2\) matrices realize the hyperbolic
plane; this symmetric-space geometry and signed-area holonomy are
established mathematics. See Valkó and Virág, “The Sine\(_\beta\)
operator,” *Inventiones Mathematicae* **209** (2017), §2.2,
<https://arxiv.org/abs/1604.04381>, for an explicit SPD₂
determinant-one realization of the upper half-plane. H187 derives
its particular factor \(1/2\) by combining the admitted transverse
Levi-Civita connection with H180's chosen metric normalization.
It does not claim novelty for hyperbolic geometry or Gauss–Bonnet.

## Exact replay

`python3 verify_exact.py` checks the upper-half-plane
shape metric and oriented area at a nonidentity matrix, the exact
commutator identity \(F=J_S/(2v^2)\), conformal-scale cancellation,
the finite rectangle sign/factor, and H170's opposite-spin
normal/spatial shape jets. The general two-form equality and Stokes
are written analytic proofs; the script does not certify Einstein
field equations, a native source law, quantum constraints, or a
physical detector.
