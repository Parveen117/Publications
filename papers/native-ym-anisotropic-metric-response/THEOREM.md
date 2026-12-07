# QG-H36 — Anisotropic metric coefficients activate a YM vacuum response

8 December 2026. H35's common energy rescaling leaves the selected SU(2) vacuum product. This packet changes **electric and magnetic lattice coefficients by a flat anisotropic metric**, keeps the internal Gauss symmetry, and proves a nonzero vacuum-response vector for a small pure plaquette coupling. A two-label geometry register then acquires ground-state entanglement at small anisotropy, with a finite-volume gap. This is a selected discretization motivated by canonical metric-density factors, not a derivation of dynamical gravity or a uniform coupled continuum theorem.

## 1. A metric-weighted finite-link family

Use YM82's periodic cubic SU(2) lattice of side L>=4 and its untruncated product-Haar link Hilbert space. Let L_e=-Delta_e be the positive electric link Casimir, and W_p=(1/2)Tr U_boundary(p). Write E_i for links in direction i and P_ij for plaquettes in plane ij. For a flat diagonal unit-volume spatial metric

\[
 q_t=\operatorname{diag}(e^{2t},e^{-2t},1),\qquad
 \sqrt{\det q_t}=1,                                   \tag{H36.1}
\]

choose electric coefficients a_i=q_ii/sqrt(det q) and magnetic coefficients b_ij=sqrt(det q) q^ii q^jj. Thus

\[
 (a_1,a_2,a_3)=(e^{2t},e^{-2t},1),\quad
 (b_{12},b_{13},b_{23})=(1,e^{-2t},e^{2t}).            \tag{H36.2}
\]

For 0<theta<1/8000, define the selected pure-linear YM82 subfamily

\[
 A_{t,\theta}=\sum_i a_i(t)\sum_{e\in E_i}L_e
       -\theta\sum_{ij}b_{ij}(t)\sum_{p\in P_{ij}}W_p,
 \qquad K_{t,\theta}=A_{t,\theta}-E_0(t,\theta)I.
                                                        \tag{H36.3}
\]

Each finite-volume A is self-adjoint with compact resolvent on the common electric-Laplacian domain: the principal coefficients are positive and the plaquette potential is bounded. It commutes with internal lattice gauge transformations. Positivity improvement gives a normalized unique positive ground h_{t,theta}; K is nonnegative. At t=0 this is exactly YM82's Phi_p(w)=theta w case, whose homogeneous influence parameter is s=4 theta<1/2000 and whose untruncated-link gap is volume-uniform. For t≠0, no volume-uniform extension of YM82's gap estimate is asserted here.

The canonical density factors motivate (H36.2), but the identification of link and plaquette coefficients with the metric, the time/lapse convention and theta are declared model choices. No gravitational metric momentum is present.

## 2. H36-T1: a nonzero anisotropic vacuum tangent

Let K_theta=K_{0,theta}, h_theta=h_{0,theta}, and dot K_theta=(d/dt)K_{t,theta}|_{t=0}. Direction exchange 1↔2 unitarily sends A_{t,theta} to A_{-t,theta}; hence E_0(t,theta) is even and its first derivative vanishes. Direct differentiation gives

\[
 \dot K_\theta=2\bigl(\sum_{E_1}L_e-\sum_{E_2}L_e\bigr)
       +2\theta\bigl(\sum_{P_{13}}W_p-\sum_{P_{23}}W_p\bigr).
                                                        \tag{H36.4}
\]

Here and below D denotes the plaquette difference sum_P13 W_p - sum_P23 W_p. YM82's analytic small-coupling expansion on each fixed lattice is

\[
 h_\theta=1+\frac\theta3\sum_p W_p+O_\Lambda(\theta^2)
 \quad\text{in the electric operator domain}.         \tag{H36.5}
\]

Each W_p has electric eigenvalue 3. Its two links in each in-plane direction contribute 3/2 to that eigenvalue. Therefore the electric derivative in (H36.4) acting on (H36.5) yields theta D to first order, while the magnetic derivative yields 2 theta D. Thus

\[
 \boxed{\dot K_\theta h_\theta
         =3\theta D+O_\Lambda(\theta^2)\ne0}
 \quad (0<\theta<\theta_\Lambda\text{ sufficiently small}).
                                                        \tag{H36.6}
\]

The nonzero assertion follows from Haar orthogonality of distinct plaquette traces: pairing D with any chosen P13 trace gives its strictly positive squared Haar norm, with all other terms zero. The ground-energy derivative identity gives <h_theta,dot K_theta h_theta>=0, so this vector is orthogonal to the vacuum. The threshold theta_Lambda is allowed to depend on volume; the YM82 inequality theta<1/8000 still gives a base volume-uniform gap.

*Proof details.* At theta zero the vacuum is constant. Analytic perturbation of its isolated free-Laplacian eigenvalue gives (H36.5), as also recorded in YM82. For W_12 the two directional electric contributions cancel; for W_13 and W_23 they are respectively +3 and -3 before multiplication by theta/3. The magnetic part contributes +2 theta D. Distinct traces have a private link under Haar integration, so D is nonzero. Symmetry makes E0'=0; alternatively differentiate K_t h_t=0 and take the h inner product. QED.

## 3. H36-T2: a finite-volume gapped, entangled geometry register

The q_t and q_-t torus metrics are isometric by exchanging the first two axes, so they would be a poor pair of distinct spatial geometries. Instead compare q_0=I with q_t. For any t≠0, the shortest squared length of a noncontractible torus geodesic under q_t is e^{-2|t|}<1, while it is 1 under q_0. They are therefore non-isometric, as in H24's flat-shape control. Keep the lattice directions tied to the same selected rod frame. With a fixed Omega>0, use

\[
 \mathsf H(t)=K_{0,\theta}\otimes|0\rangle\langle0|
              +K_{t,\theta}\otimes|1\rangle\langle1|
              +\Omega I\otimes(I-\sigma_x).            \tag{H36.7}
\]

At t=0 its unique product vacuum is h_theta tensor |+>, with gap min(g_theta,2 Omega)>0. The positive electric coefficients and common operator domain make H(t) an analytic self-adjoint family near zero for each finite lattice. Its isolated ground and positive gap therefore persist for sufficiently small |t| at that finite lattice. Since P_1|+>=(|+>-|->)/2 and eta=dot K_theta h_theta is orthogonal to h_theta, the normalized ground derivative in an orthogonal phase convention is

\[
 -\frac12 K_\theta^{-1,\perp}\eta\otimes|+>
 +\frac12\bigl(K_\theta+2\Omega\bigr)^{-1}
       \eta\otimes|->.
                                                        \tag{H36.8}
\]

The first term is a common matter-state correction; the second is the entangling branch amplitude. Because (H36.6) is nonzero, the ground-state linear entropy obeys

\[
 \boxed{S_L^{gs}(t)=\frac{t^2}{2}
   \left\|\bigl(K_\theta+2\Omega\bigr)^{-1}
                    \dot K_\theta h_\theta\right\|^2
      +o_{\Lambda,\theta}(t^2)>0}
                                                        \tag{H36.9}
\]

for sufficiently small nonzero t and sufficiently small nonzero theta at each fixed lattice. At theta=0, every K_{t,0} annihilates the constant Haar vacuum, and H(t) has an exact product ground: this is the required zero-source control. Unlike H32's bounded plaquette average, the anisotropic electric derivative is unbounded, so H32's norm perturbation window cannot establish a volume-uniform coupled gap here. A many-body estimate for weighted kinetic operators is an explicit next gate.

## 4. H36-T3: exact mixed-response volume coefficient

At theta=0 the free electric Laplacian sends every W_p to 3W_p. Under product Haar measure, each W_p has norm squared 1/4, and distinct plaquettes are orthogonal by integration over a private link. There are L³ plaquettes of each orientation, so

\[
 \|D\|_{L^2(\mathrm{Haar})}^2
   =\tfrac14(|P_{13}|+|P_{23}|)=\frac{L^3}{2}.
                                                        \tag{H36.10}
\]

Combining (H36.6), (H36.9) and the free resolvent gives the **ordered fixed-volume** limit

\[
 \boxed{\lim_{\theta\downarrow0}\lim_{t\to0}
     \frac{S_L^{gs}(t;\theta)}{t^2\theta^2}
     =\frac{9L^3}{4(3+2\Omega)^2}.}              \tag{H36.11}
\]

This is an extensive leading susceptibility of a **single global metric register** exposed to an anisotropic change across the entire lattice. The expansion radius and higher-order remainders may depend on L; (H36.11) cannot be used at fixed theta and t as L tends to infinity, nor as a prediction of a physical gravitational coupling. The same volume growth points to why a local geometry register and a thermodynamic stability estimate are separate tasks.

## 5. H36-T4: passive rod-frame covariance

The torus graph and its direction labels can be anchored to H24's selected invertible classical rod map X:M→R. Put the fixed cubic graph in the rod torus R, and evaluate (H36.2) on the relational metric qbar=(X^{-1})*q. A continuum connection A supplies each rod-edge variable U_e=Hol_A(X^{-1}e) wherever those holonomies are defined. Under a simultaneous smooth spatial coordinate change f, set q'=f*q, X'=X∘f and A'=f*A. H24 gives qbar'=qbar, while

\[
 \operatorname{Hol}_{A'}(X'^{-1}e)
 =\operatorname{Hol}_{f^*A}(f^{-1}X^{-1}e)
 =\operatorname{Hol}_{A}(X^{-1}e).             \tag{H36.12}
\]

Thus the rod-link configuration, Haar link space, metric coefficients and the selected Hamiltonian are the same in both passive descriptions. The gap and the register entropy calculated from it are unchanged. This is covariance of **classical selected rods and transported graph data**; it is not a quantum rod field, a continuum connection representation on the link Hilbert space, or a solution of a spatial diffeomorphism constraint. Independent changes of X define different relational experiments.

## 6. Physical boundary and review

This construction changes link and plaquette coefficients in response to a selected spatial metric; it is closer to a canonical matter-energy variation than the bounded plaquette average alone. It still uses an external two-state geometry register and transition rate. It has no metric kinetic action, first-class spatial or Hamiltonian constraints, local covariant stress tensor, derived lapse, continuum Yang–Mills mass gap, or Einstein–Yang–Mills evolution. Geometry–matter entanglement itself has independent antecedents, including Hamiltonian-constraint constructions; H36 claims only its specified SU(2) finite-link response. The base YM82 gap is volume-uniform at t=0; the coupled anisotropic gap and entanglement statement are presently **fixed finite volume**.

- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): pure-linear gap region, L_E W_p=3W_p, Haar orthogonality and vacuum perturbation.
- [H35](../native-ym-metric-scale-control/THEOREM.md): pure scale control with product ground.
- [H34](../native-ym-metric-ground-entanglement/THEOREM.md): bounded plaquette-coupling entanglement with a volume-uniform gap.
- [H24](../native-relational-rod-observables/THEOREM.md): non-isometric flat torus shapes and the fixed relational rod-frame qualification.

Review the non-isometric metric pair and rod choice, factor one-half from the single changed branch, metric coefficient placement, normalized ground shift, private-edge orthogonality, operator-domain perturbation and volume dependence of theta_Lambda and t_Lambda. The finite model is a concrete response experiment, not a 3+1 quantum-gravity closure.
