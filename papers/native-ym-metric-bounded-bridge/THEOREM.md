# QG-H32 — A selected gapped Yang–Mills/metric-register bridge

8 December 2026. H31 showed that YM82's finite-spacing matter gap does not fix a metric-sector gap without a separate transition rate. Here a concrete bounded, internally gauge-invariant coupling to a two-level metric register is selected. Standard spectral perturbation theory then gives a volume-uniform combined gap in an explicit parameter window. This is a positive finite-lattice counterpoint to H31, with every new dynamical choice visible; it is not Einstein–Yang–Mills gravity or a continuum mass-gap proof.

## 1. Selected interaction on the untruncated link Hilbert space

Retain YM82's finite periodic three-dimensional SU(2) lattice Lambda and normalized Hamiltonian K_Lambda with unique vacuum and
\[
g_\Lambda\ge\delta_{\rm YM}
=\frac{\log(57/50)}{50}>\delta_0:=\frac7{2675}.
                                                        \tag{H32.1}
\]
Each plaquette trace W_p lies in [-1,1] and is invariant under the lattice's internal SU(2) gauge transformations. Average all plaquettes:
\[
F_\Lambda=\frac1{|\mathcal P_\Lambda|}
 \sum_{p\in\mathcal P_\Lambda}W_p,\qquad
F_\Lambda=F_\Lambda^*,\quad \|F_\Lambda\|\le1.
                                                        \tag{H32.2}
\]
This bounded multiplication operator is internally gauge invariant and respects lattice translations. Let sigma_x,z be two-level metric-register Pauli matrices. Choose independent parameters Omega>0 and real epsilon and form
\[
\mathsf H_{\Lambda,\Omega,\epsilon}
=K_\Lambda\otimes I_2
 +\Omega I\otimes(I_2-\sigma_x)
 +\epsilon F_\Lambda\otimes\sigma_z.
                                                        \tag{H32.3}
\]
The last term is a genuine configuration-dependent coupling between the Yang–Mills link field and the selected two-level metric label. It is bounded by |epsilon| uniformly in volume, so the sum is self-adjoint on the original product domain. It preserves the internal gauge-invariant subspace. Neither Omega nor epsilon is derived from gravity, YM82 or a spatial constraint algebra.

## 2. H32-T1: explicit uniform combined gap

For every Lambda and Omega>0, if
\[
2|\epsilon|<\min\{\delta_{\rm YM},2\Omega\},
                                                        \tag{H32.4}
\]
the coupled operator has a unique ground state and
\[
\boxed{\operatorname{gap}\mathsf H_{\Lambda,\Omega,\epsilon}
\ge\min\{\delta_{\rm YM},2\Omega\}-2|\epsilon|>0.}
                                                        \tag{H32.5}
\]
The bound is uniform in lattice volume on the full untruncated link Hilbert space and after gauge-invariant restriction. For an entirely rational displayed window, set Omega=delta_0/2 and |epsilon|<=delta_0/8. Then
\[
\boxed{\operatorname{gap}\mathsf H_{\Lambda,\Omega,\epsilon}
\ge\frac34\delta_0=\frac{21}{10700}>0.}          \tag{H32.6}
\]
This is a selected finite-spacing interacting model with a robust spectral gap, not a derivation that the physical metric transition rate must be that value.

*Proof.* At epsilon=0, H31 gives the unique ground and gap
\(g_0=\min(g_\Lambda,2\Omega)\). The bounded perturbation
\(\epsilon F_\Lambda\otimes\sigma_z\) has norm at most |epsilon|. The min–max principle shifts each of the two lowest eigenvalues by at most |epsilon|, so their separation is at least \(g_0-2|\epsilon|\). YM82's finite compact-link elliptic Hamiltonian has discrete low spectrum, and (H32.4) prevents a crossing with the ground. The same argument applies in the gauge-invariant subspace. Substituting the explicit parameters and \(g_\Lambda>\delta_0=2\Omega\) yields (H32.6). \(\square\)

The sufficient inequality is deliberately conservative: failure of (H32.4) does not show that the actual gap closes. If Omega tends to zero under a refinement, this bound cannot remain uniformly positive at a fixed nonzero epsilon, consistent with H31. A physical energy scaling kappa(a) multiplies the YM gap input and must be included separately.

## 3. What this bridge does and does not do

The interaction uses a bounded gauge-invariant plaquette average, not a derived stress-energy tensor, local Einstein equation or canonical gravitational constraint. The two metric levels can label H18/H24's flat and curved rod-frame geometries, but a two-level register is an extra reduction and no full spatial-diffeomorphism generator acts on the lattice model here. H29's conformal Gaussian inter-sector comparison and H30's source mismatch are separate; (H32.3) selects its own simple metric matrices rather than claiming to inherit those operators.

YM82 proves a lattice gap at fixed spatial spacing, not the four-dimensional continuum Yang–Mills mass gap. A bound uniform in lattice volume is not automatically uniform under spacing refinement, physical energy rescaling or a dynamical metric continuum limit. This result makes the additional rate/coupling assumptions quantitative and reviewable.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): actual selected nonlinear finite-lattice gap and plaquette normalization.
- [H31](../native-ym-gravity-gap-transfer/THEOREM.md): exact uncoupled metric-register gap and non-transfer control.
- [H18](../native-two-geometry-source-sectors/THEOREM.md), [H24](../native-relational-rod-observables/THEOREM.md): spatial metric labels and rod-frame boundary.

Review plaquette norm, gauge invariance, min–max factor two, uniqueness condition and fixed-spacing limitation. Analytic bounded-perturbation theorem with finite matrix checks.
