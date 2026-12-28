# QG-H176 — source and audit map

- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  derives \(F=-[G^{-1}G_t,G^{-1}G_x]/4\) from the supplied block
  metric. H176 applies this exact formula to normal and proper
  spatial directions; its Gram identity is elementary
  two-dimensional matrix algebra.
- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  gives the full transverse ADM–Maxwell chart and the exactly
  constrained \(P_\pm\) pair. H176 shows this pair saturates the
  pointwise bound with opposite signs.
- [H165](../native-covariant-rate-two-branch-completion/THEOREM.md)
  defines the diagonal-sector scalar \(d\) and its properly
  normalized spatial derivative. H176.7 is an exact algebraic
  reduction; it does not extend H165's counterterm or closure
  claim to off-diagonal \(G\).
- [H168](../native-cut-metric-lift-gate/THEOREM.md)
  proves conformal blindness of the induced spin connection.
  H176's tracefree rates share this blindness.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  fixes the parallel-vector phase sign for a contractible loop.

The exact verifier computes the commutator and Gram determinant
with independent symbolic coefficients, repeats them in an
arbitrary nonidentity positive transverse metric using a genuine
orthonormal frame, checks the H170 constrained pair and the H86
isotropic reduction. It also checks that the physical principal
axes of \(K\) and \(L\) differ by 45 degrees. The loop inequality
follows analytically from the pointwise identity and Stokes;
the verifier does not substitute for a field-equation proof.

**Closed:** one oriented spin-curvature Gram identity, its sharp
pointwise strength bound, an ADM rate-scalar extension that reduces
to H165, and an exactly constrained sign-blindness/saturation
control. **Open:** a native source-to-metric law, global loop
measurement, full-phase-space counterterm selection, quantum
constraints and physical states.
