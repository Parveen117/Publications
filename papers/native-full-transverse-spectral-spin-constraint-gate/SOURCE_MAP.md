# QG-H196 — source map and reproduction

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  supplies the full smooth transverse Einstein–Maxwell ADM densities,
  canonical structure, exact continuum brackets, and spin matrix.
- [H190](../native-two-site-constraint-spin-gate/THEOREM.md) and H191
  establish earlier **Maxwell-only** finite-site obstruction gates.
  H196 instead puts full positive \(G,P\), gravitational curvature,
  Maxwell couplings, global translation, and spin on one spectral
  chart/core.
- Bonzom and Dittrich, *Dirac's discrete hypersurface deformation
  algebras*, arXiv:1304.5983,
  https://arxiv.org/abs/1304.5983, gives selected positive discrete
  gravity algebras. H196's obstruction is limited to its declared
  Fourier restriction.
- Thiemann, *Non-degenerate metrics, hypersurface deformation algebra,
  non-anomalous representations and density weights in quantum
  gravity*, arXiv:2207.08299,
  https://arxiv.org/abs/2207.08299, motivates explicit care with
  nondegenerate metric domains in quantum constraint questions.
- Steinwachs and van der Wild, *Quantum gravitational corrections from
  the Wheeler-DeWitt equation for scalar-tensor theories*,
  arXiv:1712.08543, https://arxiv.org/abs/1712.08543,
  discusses factor-ordering ambiguity in canonical gravitational
  differential operators. H196 proves its own principal-symbol
  invariance under lower-order choices for this finite regulator.
- Fourier–Galerkin translation preservation and projection leakage
  are standard numerical-analysis mechanisms. H196 proves their
  effect for this particular H170 reduction and ordering; it does
  not claim either general mechanism as new mathematics.

`verify_exact.py` checks the orthonormal degree-one projector,
translation matrix, exact Maxwell normal-bracket defect (including
the \(-\pi\) sign), the nonzero positive-SPD spin matrix,
the \(3+2=5\) gravitational momentum-block coefficient,
the \(-5\pi\kappa^2\lambda^3/4\) cubic bracket, and the
separate \(-2\pi\lambda\) curvature/shift terms. The
full global symmetry and operator covariance follow analytically
from translation of the **whole** H170 density, exact integration,
orthogonal coefficient action, and invariant divergence ordering;
they are not inferred from numerical sampling.

**Closed:** coupled global translation and spin covariance on a
common core; two specified finite-mode local classical bracket
defects, including a nonzero-spin neighborhood; and a third-order
principal-symbol quantum local obstruction for the declared
ordering class. **Open:** a closed local quantum ADM–Maxwell
constraint algebra, Hamiltonian operator extensions, physical
kernels, and sourced-loop detector meaning.
