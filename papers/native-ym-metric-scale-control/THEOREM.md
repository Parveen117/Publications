# QG-H35 — Metric-dependent energy without vacuum entanglement

8 December 2026. H34 proves that the stationary vacuum of H32's **plaquette-dependent** coupling is entangled. Here a second, exact geometry-dependent model is a countercontrol: two metric labels rescale the same Yang–Mills Hamiltonian by distinct positive energy factors. The coupled Hamiltonian still has a volume-uniform gap, but its ground state is exactly a product for every allowed scale contrast. Thus metric dependence alone does not force vacuum entanglement. The distinction is the matter operator selected by the geometry change.

## 1. H35-T1: exact spectrum and product ground state

Let K_Lambda be YM82's nonnegative fixed-spacing SU(2) link Hamiltonian with unique vacuum h_Lambda and first gap g_Lambda>=delta_YM>0. Let kappa_0,kappa_1>0 be **selected** energy scales for two geometry labels; write kappa_bar=(kappa_0+kappa_1)/2 and kappa_diff=(kappa_0-kappa_1)/2. A transverse transition rate Omega>0 gives

\[
 H_{\rm scale}=K_\Lambda\otimes
   (\bar\kappa I+\Delta\kappa\,\sigma_z)
   +\Omega I\otimes(I-\sigma_x).                 \tag{H35.1}
\]

The matrix multiplying K has eigenvalues kappa_0 and kappa_1, so this unbounded tensor operator is self-adjoint and nonnegative on the common domain of K in both metric components. It preserves internal gauge invariance. Since both terms are nonnegative and the kernel of K is span(h),

\[
 \boxed{\Psi_{\rm gs}=h_\Lambda\otimes|+\rangle,
 \quad E_{\rm gs}=0,
 \quad S_L^{\rm gs}=0.}                            \tag{H35.2}
\]

This ground state is unique. For any YM eigenvalue k>=g_Lambda, the two metric energies are

\[
 e_\pm(k)=\Omega+\bar\kappa k
       \pm\sqrt{\Omega^2+(\Delta\kappa)^2k^2}.     \tag{H35.3}
\]

The k=0 metric excitation has energy 2 Omega. The lower function is strictly increasing on k>=0 because

\[
 e_-'(k)=\bar\kappa-
 \frac{(\Delta\kappa)^2k}{\sqrt{\Omega^2+(\Delta\kappa)^2k^2}}
 \ge \bar\kappa-|\Delta\kappa|=\min(\kappa_0,\kappa_1)>0.
                                                        \tag{H35.4}
\]

On either the full link Hilbert space or its gauge-invariant subspace containing h, write g_{Lambda,S} for the first matter gap in that sector. It is at least the full-space g_Lambda. Consequently,

\[
 \boxed{\operatorname{gap} H_{\rm scale}
 =\min\{2\Omega,\ e_-(g_{\Lambda,S})\}
 \ge \min\{2\Omega,\ e_-(\delta_{\rm YM})\}>0.}
                                                        \tag{H35.5}
\]

The gauge-invariant restriction may have a larger first matter gap than the full space. The uniform lower bound presumes kappa_0,kappa_1 and Omega remain positive independently of lattice volume. It says nothing by itself under spacing refinement.

*Proof.* K commutes with H_scale. In each K eigenspace the metric part is a two-by-two matrix and diagonalization gives (H35.3). The spectral theorem gives the same conclusion without requiring a finite link basis. Formula (H35.4) locates the first excited matter block, and positivity yields (H35.2). QED.

## 2. H35-T2: the bounded plaquette coupling is a different geometry rule

If kappa_0 differs from kappa_1, the two diagonal matter Hamiltonians in H35 differ by (kappa_0-kappa_1)K. This is an **unbounded** operator on the original untruncated link Hilbert space: the electric link Laplacian has arbitrarily large SU(2) representation Casimirs, while YM82's plaquette potential is bounded at fixed finite lattice. By contrast, H32's two diagonal matter Hamiltonians differ by 2 epsilon F with norm at most 2|epsilon|. Hence for any nonzero scale contrast,

\[
  (\kappa_0-\kappa_1)K_\Lambda\ne2\epsilon F_\Lambda
  \quad\text{as operators on the full link Hilbert space}.
                                                        \tag{H35.6}
\]

This is an exact model-identification obstruction, not a ban on metric-dependent quantum entanglement. H34's plaquette coupling changes the matter vacuum; a common positive scale of K keeps its zero-mode h fixed and leaves the ground state product. This is consistent with the earlier GCP-T5 scalar-lapse sector factorization principle, but here the untruncated YM link spectrum also gives a quantitative gap and operator contrast. One may choose a scale law kappa(a) for spatial lattice spacing a, as YM82's physical-energy note requires; the choice kappa proportional to 1/a parallels the usual 3+1-dimensional Kogut–Susskind lattice Hamiltonian at fixed bare coupling and time normalization. This parallel **does not derive** metric dynamics or fix how lapse, bare coupling or physical refinement must transform.

## 3. Next gate

A geometry-to-YM map must specify which electric and magnetic coefficients change, the time/lapse convention, and the operator domain. Only then can a metric-sector coupling be compared with a stress-energy variation. H35 is a two-label energy-scale control, not a local spatial metric or a first-class gravitational constraint. It keeps the SU(2) lattice at fixed spacing; the continuum Yang–Mills mass gap and coupled 3+1 gravity remain open.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): selected positive vacuum, fixed-spacing gap, kinetic Laplacian and physical energy factor.
- [H32](../native-ym-metric-bounded-bridge/THEOREM.md): bounded plaquette-dependent coupling.
- [H34](../native-ym-metric-ground-entanglement/THEOREM.md): entangled stationary vacuum for that other coupling.
- [GCP-T5](../native-geometry-controlled-propagation/THEOREM.md): prior scalar-geometry factorization boundary in a separate propagation model.

Review the sector gap qualification in (H35.5), positivity of both scales, unboundedness of K on the original link space and the distinction between a chosen scale law and a derived metric variation. The finite-matrix regression checks only illustrate the exact spectral formulas and contrasting matter operator.
