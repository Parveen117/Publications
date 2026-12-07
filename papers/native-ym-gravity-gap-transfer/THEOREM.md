# QG-H31 — A Yang–Mills gap does not select a metric-sector gap

8 December 2026. The repository's YM82 theorem gives a positive volume-uniform spectral gap for a selected nonlinear finite-spacing SU(2) lattice Hamiltonian, without proving the continuum Yang–Mills mass gap. H18/H29 show that quantum geometry sector transitions require additional structure. An exact tensor-product countermodel separates these questions: even with the YM82 lattice gap intact, an independently chosen small metric transition rate makes the combined unique-vacuum gap arbitrarily small. This is a non-transfer theorem, not a proposed coupling.

## 1. Certified input and selected metric register

For each finite periodic three-dimensional lattice Lambda in YM82's stated family, write its normalized, ground-energy-subtracted untruncated-link Hamiltonian as K_Lambda. Its normalized positive vacuum is unique and YM82's selected mixed nonlinear cell proves
\[
g_\Lambda:=\operatorname{gap}K_\Lambda
\ge\delta_{\rm YM}
=\frac{\log(57/50)}{50}>\frac7{2675}
\quad\text{uniformly in lattice volume}.
                                                        \tag{H31.1}
\]
This is a fixed-spacing lattice result. The physical energy normalization can multiply K_Lambda by a separate positive kappa, as YM82 records.

Let C^2 carry two abstract metric-sector labels, for example H18's flat and intrinsically curved rod-frame labels. Write sigma_x for the usual off-diagonal involution. For an independently **selected** rate Omega>0 define on the natural product domain
\[
\mathsf H_{\Lambda,\Omega}
=K_\Lambda\otimes I_2
 +\Omega I\otimes(I_2-\sigma_x).
                                                        \tag{H31.2}
\]
The second summand is positive and bounded. It is a metric-register control, not a gravitational Hamiltonian obtained from YM82 or H29's positive RN adapter.

## 2. H31-T1: exact combined spectral gap

The two summands commute strongly. The metric term has eigenvalues 0 and 2Omega, with symmetric and antisymmetric sector vectors. The unique total ground state is the YM vacuum tensored with the symmetric vector. Consequently
\[
\boxed{\operatorname{gap}\mathsf H_{\Lambda,\Omega}
=\min\{g_\Lambda,\,2\Omega\},\qquad
\min\{\delta_{\rm YM},2\Omega\}
\le\operatorname{gap}\mathsf H_{\Lambda,\Omega}
\le2\Omega.}                                    \tag{H31.3}
\]
If Omega is fixed positive independently of Lambda, the lower bound remains uniform in lattice volume. But the YM result fixes no positive lower bound on Omega. A family Omega(a)>0 tending to zero with a refinement parameter a has
\[
\operatorname{gap}\mathsf H_{\Lambda(a),\Omega(a)}
\le2\Omega(a)\longrightarrow0
                                                        \tag{H31.4}
\]
even if the YM lattice gaps remain uniformly above delta_YM. For a physical scaling kappa(a)K_Lambda, replace g_Lambda in (H31.3) by kappa(a)g_Lambda; the same metric-rate obstruction remains.

*Proof.* The spectrum of a tensor sum of a self-adjoint K_Lambda and a bounded two-level operator is the union of spectrum(K_Lambda) and spectrum(K_Lambda)+2Omega. The YM ground is unique. The lowest positive candidate is therefore either its metric-antisymmetric partner at 2Omega or the first YM excitation at g_Lambda. This proves the equality and bounds. \(\square\)

At Omega=0 the two metric labels give a degenerate ground sector; a positive gap **above that entire subspace** can still exist, but a unique-vacuum metric transition gap is not selected. Equation (H31.4) uses Omega>0 so its unique ground and gap statement is unambiguous.

## 3. Relation to the geometry and gauge programmes

H24's rod frame can distinguish a flat and a genuinely curved metric label in a spatially diffeomorphism-invariant kinematic description. Choosing sigma_x between their two abstract register states remains a new off-diagonal input. H29's conformal same-field positive comparison is a particular bounded Hilbert adapter, but it still does not determine Omega, a metric action or a Yang–Mills backreaction term. H30 shows that even source operators do not automatically intertwine under that Gaussian comparison.

No Yang–Mills continuum field construction, continuum mass gap, graviton gap, first-class coupled constraint algebra, physical vacuum or 3+1 Einstein–Yang–Mills dynamics is obtained. The exact countermodel says that a finite-spacing matter gap cannot by itself certify a coupled quantum-gravity gap; the metric-sector dynamics and its scaling must be established independently.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): actual selected finite-spacing nonlinear SU(2) gap and its explicit continuum limits.
- [H18](../native-two-geometry-source-sectors/THEOREM.md), [H24](../native-relational-rod-observables/THEOREM.md): metric-sector register and rod-frame distinction.
- [H29](../native-conformal-metric-coherence/THEOREM.md), [H30](../native-conformal-source-comparison/THEOREM.md): selected sector comparison and source mismatch.

Review the vacuum uniqueness, energy normalization, spectrum of the tensor sum, Omega(a) scaling, and the difference between a lattice gap and continuum Yang–Mills mass gap. Analytic countermodel with finite matrix checks.
