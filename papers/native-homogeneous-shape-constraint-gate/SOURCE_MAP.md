# Source map and checks for QG-H180

## Internal dependencies

- H170, `papers/native-full-transverse-adm-spin-bridge/THEOREM.md`,
  equations H170.1–6: full transverse ADM chart and inherited classical
  Hamiltonian/momentum constraints. H180 takes its spatially homogeneous
  vacuum restriction and constant lapse only.
- H178, `papers/native-spd2-quantum-kinematics/THEOREM.md`, equations
  H178.1–11: full cone invariant measure and centerless finite-cell
  congruence kinematics. H180 selects a new, explicitly ordered
  homogeneous constraint; H178 alone never supplied it.

## Primary outside references and priority boundary

- Giovannetti and Montani, “Is Bianchi I a Bouncing Cosmology in the
  Wheeler–DeWitt picture?”, arXiv:2203.01062,
  <https://arxiv.org/abs/2203.01062>. Their vacuum Bianchi-I ADM
  minisuperspace has a timelike volume variable and a Klein–Gordon-like
  quantum equation. **These broad ideas are established prior art.**
  H180 makes a bounded bridge to H170/H178's full SPD2 transverse shape
  variables and tests the global marking dependence of a particular
  spectral threshold; it claims no fundamental novelty for Wheeler–DeWitt
  quantization or its positive-frequency construction.
- Borthwick, *Spectral Theory of Infinite-Area Hyperbolic Surfaces*,
  2nd edition, Birkhäuser, 2016, chapter “Spectral Theory for the
  Hyperbolic Plane,” <https://link.springer.com/book/10.1007/978-3-319-33877-4>.
  The explicitly treated unquotiented hyperbolic plane has absolutely
  continuous Laplacian spectrum starting at 1/4. H180.7 independently
  derives the lower bound; a Weyl-sequence argument gives sharpness.
- Chernoff, “Essential self-adjointness of powers of generators of
  hyperbolic equations,” *Journal of Functional Analysis* **12** (1973),
  401–414, <https://doi.org/10.1016/0022-1236(73)90003-7>.
  This supplies the complete-manifold Laplacian core background. The
  unitary half-wave H180.9 is the standard spectral-calculus exponential
  of the specified positive self-adjoint \(H\), not a new spectral result.
- The finite modular fundamental-domain area and zero constant mode are
  derived in H180.10 and do not need an external assertion. Their use is
  conditional on the optional large-re-marking quotient.

## Exact replay

`python3 verify_exact.py` checks the canonical coordinate change,
DeWitt kinetic diagonalization, the shape metric and cotangent factors,
the differential hyperbolic Laplacian, sharp coefficient 1/3, and the
modular area integral. It does not numerically certify full PDE
self-adjointness, independent cosmological dynamics, or a physical
quantum gravity state.
