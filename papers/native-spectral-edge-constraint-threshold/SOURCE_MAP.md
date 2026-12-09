# QG-H202 — source map and reproduction

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md),
  *Full transverse ADM chart and a constrained spin-shape separation*:
  the admitted classical Einstein–Maxwell Hamiltonian,
  canonical shift, positive transverse metric chart, and continuum
  hypersurface-deformation identity. H202 uses exactly these
  densities and conventions, without deriving them from a cut.
- [H196](../native-full-transverse-spectral-spin-constraint-gate/THEOREM.md),
  *A full-transverse spectral shift with spin, and its local constraint
  defect*: degree-one exact Fourier restriction, complete
  kinetic-density derivatives at the flat positive metric, symmetric
  Hamiltonian ordering, and a common compact-support quantum core.
  H202 extends its two witnesses to arbitrary finite cutoff and
  identifies the sharp double-frequency threshold for those witnesses.
- Bonzom and Dittrich, *Dirac's discrete hypersurface deformation
  algebras*, arXiv:1304.5983,
  [arXiv:1304.5983](https://arxiv.org/abs/1304.5983): context showing that selected
  discrete gravitational algebras can be realized. H202 diagnoses
  a defect only in its declared hard Galerkin restriction/orderings.
- Dittrich and Höhn, *From covariant to canonical formulations of
  discrete gravity*, arXiv:0912.1817,
  [arXiv:0912.1817](https://arxiv.org/abs/0912.1817): context for broken symmetries and
  pseudo constraints at nonlinear order in another discrete setting.
  Its result is different from H202's exact spectral witness.
- Claudio Meringolo and Sergio Servidio, *Aliasing Instabilities in
  the Numerical Evolution of the Einstein Field Equations*,
  arXiv:2108.00786,
  [arXiv:2108.00786](https://arxiv.org/abs/2108.00786): context for spectral high-mode
  interaction and aliasing in numerical relativity. H202 uses
  exact integration and orthogonal projection, so its lost-mode
  defect is not a grid-collocation aliasing error.

`verify_exact.py` implements Fourier dictionaries with exact SymPy
coefficients. It independently differentiates H170's complete
gravitational kinetic density at the flat test datum, projects the
Maxwell functional gradients, calculates the two kinetic wedge
products and spatial shifts, independently linearizes H170.3's
three-dimensional curvature including a varying longitudinal metric,
and asserts the two exact regimes for all 120 pairs
\(1\le r\le L\le15\). The proof in `THEOREM.md`
establishes the formula for every integer \(L\) and \(r\); finite
checking alone is not used to infer the universal quantifier.

**Scope:** the one-point/lapse family at any finite cutoff and the
order-three principal-symbol obstruction for H196's ordering class.
**Open:** local quantum constraint closure by a different regulator,
common-domain physical states and observables, native source/action
selection, and experimental sourcing.
