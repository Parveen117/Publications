# QG-H40 — A continuous spatial-shape register entangled with SU(2) links

8 December 2026. H38 coupled a selected two-level geometry label to an untruncated finite SU(2) lattice. This packet replaces that label by one **continuous flat-torus shape coordinate** and selects its kinetic term from H25's renormalized information metric. The resulting joint elliptic Hamiltonian has a unique positive, entangled ground and a strictly positive fixed-volume excitation gap for sufficiently small nonzero plaquette strength. Its ground energy is strictly positive even though each matter fiber is vacuum-normalized to zero. The kinetic choice, finite interval and boundary condition are new assumptions; this is not the gravitational Hamiltonian constraint.

## 1. H40-T1: selected shape kinetic and joint operator

Fix one YM82 periodic SU(2) lattice Lambda of side L>=4 and H38's full-tensor family K_{C_t} with pure-quadratic plaquette strength theta. Take the marked flat-torus path

\[
 q_t=\operatorname{diag}(e^{2t},e^{-2t},1),\quad
 C_t=q_t,\qquad 0\le t\le T,
                                                        \tag{H40.1}
\]

where T>0 is finite. The shortest squared length of a noncontractible loop is e^{-2t}, so distinct t values are non-isometric in this marked rod-frame family. H25's renormalized information form restricts to the **constant** coefficient

\[
 G_{tt}=\frac\pi5
 \operatorname{tr}(q_t^{-1}\dot q_tq_t^{-1}\dot q_t)
 =\frac{8\pi}{5}.                                   \tag{H40.2}
\]

Select an independent positive inertia M and, in units with its quantum action scale set to one, define the geometry kinetic coefficient alpha=(2M G_tt)^(-1)=5/(16 pi M). On

\[
 \mathcal H_T=L^2([0,T],dt)\otimes
       L^2(SU(2)^{E_\Lambda},d\mathrm{Haar}),
\]

take Neumann boundary conditions in t and the closed form

\[
 \mathfrak h_T[\Psi]
 =\alpha\int_0^T\|\partial_t\Psi_t\|^2dt
  +\int_0^T\langle\Psi_t,K_{C_t}\Psi_t\rangle dt,
 \qquad \mathsf H_T=-\alpha\partial_t^2+K_{C_t}.
                                                        \tag{H40.3}
\]

The form domain is H¹ in t intersected with the direct integral of the common electric H¹ form domain. On the compact interval and finite compact-link product, C_t has positive upper/lower eigenvalue bounds and H38's potential is bounded. The form is closed and uniformly elliptic, with compact resolvent. Its positivity-improving heat semigroup gives a unique normalized strictly positive ground vector, and the first excited spectral value is separated by a **strictly positive gap** at every fixed finite lattice. Internal SU(2) gauge invariance is preserved. No uniformity in L, theta refinement, T or M is claimed.

The coefficient G_tt is H25's kinematic Fisher density, a familiar positive affine metric on flat shapes. Using it as an inverse kinetic mass is a declared **model choice**; it is not the indefinite DeWitt supermetric or a derivation of Einstein time. The reflecting boundaries at t=0,T are also selected.

## 2. H40-T2: strict geometric frustration energy and ground entanglement

Let h_t be K_{C_t}'s normalized unique positive matter vacuum. For each fixed Lambda, H38-T4 gives a threshold theta_Lambda>0 such that for 0<theta<min(1/4000,theta_Lambda), its derivative at zero is nonzero: dot K_0 h_0=3 theta D_Y+O_Lambda(theta²)≠0. Differentiating K_{C_t}h_t=0 then gives

\[
 K_I\dot h_0=-\dot K_0h_0\ne0,
 \qquad h_t\text{ is not constant on }[0,T].    \tag{H40.4}
\]

**Claim.** In this parameter window the joint ground energy E_joint is strictly positive and its normalized ground vector is not a product of a shape wavefunction and one SU(2) link state.

*Positive energy proof.* Both summands in (H40.3) are nonnegative. If a zero-energy state existed, its geometry derivative would vanish and it would equal a constant link vector phi almost everywhere in t; the second term would require K_{C_t}phi=0 almost everywhere. Each kernel is span(h_t), which is not a common line by (H40.4). No such state exists. Compact resolvent therefore makes the lowest energy strictly positive. This is the cost of a varying matter vacuum under the **selected fiber-wise zero-energy convention**, even though every isolated K_{C_t} has ground energy zero. Subtracting E_0(C_t) separately in each fiber also selects a t-dependent geometry potential; the positive number is not an invariant physical cosmological energy prediction.

*Entanglement proof.* Suppose the strictly positive joint ground factored as f(t)phi(U). Choose the factors positive; elliptic regularity and the eigenvalue equation give, wherever f(t)>0,

\[
 K_{C_t}\phi=
 \left(E_{\rm joint}+\alpha\frac{f''(t)}{f(t)}\right)\phi.
                                                        \tag{H40.5}
\]

The same strictly positive phi would then be an eigenfunction of each K_{C_t}. Positivity improvement and ground-state uniqueness force it to be proportional to h_t, with eigenvalue zero, for every interior t. This contradicts (H40.4). Hence the pure joint ground has strictly positive shape–link entanglement (its reduced state is not rank one). The argument applies equally to the gauge-invariant sector, because the full positive ground is gauge invariant and belongs to it. QED.

At theta=0, the Haar constant is the common vacuum of all electric K_{C_t}; the joint ground is T^(-1/2) tensor 1 with zero energy and no shape–link entanglement. This negative control isolates the nontrivial vacuum variation from the mere presence of a geometry kinetic term.

## 3. H40-T3: the vacuum-bundle geometric term

Restrict the joint form to normalized trial states of the form Psi_t=f(t)h_t with f in H¹([0,T]). Since h_t can be chosen real, strictly positive and normalized, <h_t,dot h_t>=0. Direct differentiation gives the exact **restricted variational form**

\[
 \mathfrak h_T[f h]
 =\alpha\int_0^T\left(|f'(t)|^2
        +|f(t)|^2\|\dot h_t\|^2\right)dt.
                                                        \tag{H40.6}
\]

The positive term alpha ||dot h_t||² is the familiar diagonal Born–Huang/quantum-metric correction for a varying fast-sector vacuum. Here it is computed for the **selected YM82/H38 family**, not proposed as a new universal geometric force. The true joint ground can also use excited matter components, so (H40.6) gives a variational **upper** bound on E_joint, not an exact effective Hamiltonian or a lower bound.

At t=0, H38's quadratic plaquette mode D_Y has free electric eigenvalue 8 and Haar norm squared L³/8. Differentiating the fiber ground equation and using its small-theta expansion gives

\[
 \dot h_0=-K_I^{-1,\perp}\dot K_0h_0
          =-\frac{3\theta}{8}D_Y+O_\Lambda(\theta^2),
\quad
\boxed{\|\dot h_0\|^2
 =\frac{9\theta^2L^3}{512}+O_\Lambda(\theta^3).}
                                                        \tag{H40.7}
\]

This is an ordered fixed-volume susceptibility, not a claim at fixed theta as L grows. The shape coordinate has information-metric kinetic mass by selection, while (H40.7) is the independent matter-vacuum quantum metric it samples. Confusing these two metrics would double-count assumptions.

## 4. Boundary and next obligation

This is a continuous **one-coordinate** spatial-shape quantum model. It has no field of local metric momenta, lapse/shift, Hamiltonian or momentum constraint algebra, dynamical classical rods, physical 3+1 time, derived matter backreaction, continuum Yang–Mills mass gap or measured entanglement witness. The ground entanglement theorem uses positivity and a noncommon vacuum; it supplies no uniform lower entanglement amount or volume-uniform joint gap. The positive joint energy depends on the selected fiber subtraction, Neumann interval and inertia. Changing these choices requires a new analysis.

- [H25](../native-flat-moduli-information/THEOREM.md): standard affine shape information metric and its selected normalization.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): full-tensor SU(2) family, isotropic gap and nonzero quadratic vacuum tangent.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): pure-quadratic base gap and positive vacuum.
- [H24](../native-relational-rod-observables/THEOREM.md): classical rod-frame spatial interpretation.
- [Born–Huang/quantum-metric comparison](https://arxiv.org/abs/2608.08668): prior art for the diagonal adiabatic geometric correction; H40 uses only its direct variational identity.

Review the H25 tangent factor 8 pi/5, common form domain, reflecting-boundary positivity, lack of a common h_t, factor 9/512 in the matter-vacuum metric, and use of positivity to exclude a product **ground**. Finite-grid tests are only structural witnesses; the analytic conclusion concerns the original untruncated finite-link Hilbert space.
