# QG-H191 — sources and reproduction

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  provides the admitted continuum transverse ADM–Maxwell chart,
  including the smooth hypersurface-deformation relations.
- [H190](../native-two-site-constraint-spin-gate/THEOREM.md)
  explicitly finds a failed constant-shift bracket for one
  two-site forward regulator. H191 changes the derivative and
  independently tests global and local brackets.
- Bonzom and Dittrich, *Dirac's discrete hypersurface
  deformation algebras*, arXiv:1304.5983,
  https://arxiv.org/abs/1304.5983, constructs discrete algebras
  in selected gravity sectors. Its positive results are one
  reason H191's obstruction is confined to H191.1.
- Kato, Sakamoto and So, *Leibniz rule, locality and
  supersymmetry on lattice*, arXiv:1212.1533,
  https://arxiv.org/abs/1212.1533, studies finite-volume
  product/difference compatibility. H191 uses a direct
  canonical argument for its own specified densities; it
  does not invoke that paper's no-go theorem.

The skew matrix, pointwise local Maxwell densities, Weyl
ordering, and common Schwartz domain are stated assumptions,
not derived by the native cut framework. `verify_exact.py`
checks every site pair symbolically at the 3-site
centered stencil, the explicit point with all shifts zero,
the new mixed-momentum nested bracket and its linear
independence, and direct differential-operator commutators on a symbolic
test function. Section 2 also proves the any-n obstruction
without a finite enumeration.

**Closed:** exact restricted global shift symmetry,
normal–normal obstruction into the chosen diagonal local
shift densities, and an algebraically closed enlarged
quadratic envelope. **Open:** regulator with all local
coupled constraints closed, physical quantum state,
spin-loop Dirac observable, and native source/action.
