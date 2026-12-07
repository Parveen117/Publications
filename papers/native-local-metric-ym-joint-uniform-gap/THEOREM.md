# QG-H53 — A volume-uniform joint gap for the selected local metric–SU(2) model

8 December 2026. H52 shows why a uniform matter-fiber gap and a free geometry gap do not **by themselves** imply a uniform coupled gap. H51's **bare local** Hamiltonian has more structure: before magnetic coupling, the six metric coordinates and three outgoing SU(2) links at each vertex form one independent uniformly elliptic block. Each rooted magnetic term is a bounded interaction of four such blocks. An explicit one-block heat estimate and YM82's weighted all-source contraction yield a positive gap for the **joint** finite-link metric–matter Hamiltonian, uniform in finite lattice volume at fixed spacing and sufficiently small plaquette strength. This is a selected lattice quantum model, not a solution of the 3+1 gravitational constraints or the continuum Yang–Mills mass gap.

## 1. H53-T1: exact product-block decomposition

Keep H51's periodic cubic graph with \(N=L^3\), \(L\ge4\), six coordinates per vertex \(X_v\in\mathcal Q_v=[-r,r]^6\), and \(C_v=e^{X_v}\), with \(r,\alpha>0\). On the normalized uniform-coordinate and Haar measure, put

\[
 \mathcal B_v=L^2(\mathcal Q_v)\otimes L^2(SU(2)^3),
 \quad B_v=-\alpha\Delta^{\rm Neu}_{X_v}+L_{C_v(X_v)}^{(v)},
 \qquad \mathcal H=\bigotimes_v\mathcal B_v.
                                                        \tag{H53.1}
\]

The three outgoing links belong to \(v\), so **all** electric cross terms of H38 remain within \(B_v\). H51's unshifted joint operator is exactly

\[
 \mathsf H_{\rm bare}=\sum_v B_v+\sum_vF_v,
 \qquad F_v=\theta\,b_v^{\mathsf T}C_v(X_v)b_v\ge0.
                                                        \tag{H53.2}
\]

The free \(B_v\) act on disjoint blocks, preserve uniform-coordinate times Haar measure and have the constant \(1\) as unique ground. Each \(F_v\) depends only on blocks \(v,v+e_1,v+e_2,v+e_3\); each block participates in four rooted terms. With \(m=e^{-3r}\), \(M=e^{3r}\),

\[
 0\le F_v\le3\theta M,\qquad
 \omega_v=\tfrac12\operatorname{osc}F_v\le\tfrac32\theta M,
 \quad s:=\max_x\sum_{v:x\in\operatorname{supp}F_v}\omega_v
       \le6\theta M.
                                                        \tag{H53.3}
\]

Unlike H51's fiber-normalized model, (H53.2) contains **no** globally dependent multiplication term \(-E_0(X)\). Its vertex-block locality is the extra input missing from the inference ruled out by H52.

## 2. H53-T2: explicit one-block coarse heat floor

The quadratic form of \(B_v\) bounds the independent geometry-plus-link reference form below:

\[
 B_v\succeq-\alpha\Delta_{\mathcal Q_v}^{\rm Neu}+mL_0^{(v)},
 \qquad\kappa:=\min\!\left(\frac{\alpha\pi^2}{4r^2},
                            \frac{3m}{4}\right)>0.
                                                        \tag{H53.4}
\]

Both sides kill the common constant, so \(B_v\) has a nonconstant spectral gap at least \(\kappa\). A bounded diagonal heat-kernel certificate can also be given without truncating SU(2) representations. Define

\[
 z=e^{-\alpha\pi^2/(4r^2)},\quad q=e^{-m/2},\quad
 H_*:=\left(\frac{1+z}{1-z}\right)^6
      \left(\frac{1+q}{(1-q)^3}\right)^3<\infty,
 \quad\tau:=1+\frac{\log(20H_*)}{\kappa}.
                                                        \tag{H53.5}
\]

Let \(b_t(Z,Z')\) be the free one-block heat kernel relative to normalized uniform-coordinate times Haar measure. The one-dimensional Neumann cube heat at time one has supremum at most \(1+2\sum_{n\ge1}z^{n^2}\le(1+z)/(1-z)\) in each coordinate. In the SU(2) Peter–Weyl sector \((n_1,n_2,n_3)\), the matrix-valued electric potential \(L_{C(X)}\) is bounded below by \(m\sum_i n_i(n_i+2)/4\). Time-slicing the matrix heat with reflecting coordinate diffusion bounds its kernel norm by the scalar cube heat times \(\exp[-m t\sum_i n_i(n_i+2)/4]\). Summing the untruncated sector dimensions gives

\[
 \sup_Z b_1(Z,Z)\le
 \left(1+2\sum_{n\ge1}z^{n^2}\right)^6
 \left[\sum_{n\ge0}(n+1)^2e^{-mn(n+2)/4}\right]^3
 \le H_*.
                                                        \tag{H53.6}
\]

The last bound uses \(n(n+2)/4\ge n/2\), as in H50. Split the heat at half-time, a middle interval and half-time, and use the nonconstant gap \(\kappa\). Since \(\|b_{1/2}(Z,\cdot)-1\|_2^2=b_1(Z,Z)-1\),

\[
 |b_u(Z,Z')-1|\le(H_*-1)e^{-\kappa(u-1)}<\frac1{20}
 \quad (u\ge\tau),\quad
 \frac{19}{20}\le b_u\le\frac{21}{20},\quad
 \epsilon=\frac45\le\left(\frac{19}{21}\right)^2.
                                                        \tag{H53.7}
\]

The constants \(H_*,\tau,\kappa\) depend on the fixed local coordinate size and kinetic coefficient, never on \(N\). The estimate uses every SU(2) representation and the *coupled* metric/electric free block, rather than multiplying a separate metric heat kernel by an unjustified fixed-coefficient link kernel.

## 3. H53-T3: weighted bridge contraction and full joint gap

For a time row \(0<h\le1\), choose \(r_h=\lceil\tau/h\rceil\), \(\ell=5r_h\), so \(\tau\le hr_h<\tau+1\). Center each \(F_v\) at its range midpoint. Exactly as in YM82-T1, a changed block sees at most \(s\) local half-oscillation, and each four-block hyperedge has three other blocks. The endpoint budget \(D(k)\le r_h/\epsilon+4hsk^2\), temporal contributions \(2r_h/(\epsilon\ell)+8sh\ell\), and spatial row sum \(12sh\ell\) give

\[
 \alpha_{\rm block}
   \le\frac{2}{\epsilon\cdot5}+20sh\ell
   <\frac12+100(\tau+1)s
   \le\bar\alpha:=\frac12+600(\tau+1)\theta M.
                                                        \tag{H53.8}
\]

If

\[
 \boxed{0\le\theta M<\frac1{1200(\tau+1)}},
 \qquad R=\frac{1+\bar\alpha^{-1}}2>1,
                                                        \tag{H53.9}
\]

then \(\bar\alpha<1\) and the weighted temporal contraction has \(R\bar\alpha<1\). Write \(E_{\rm bare}\) for the actual joint ground energy and \(P_{\rm joint}\) for its ground projection. The all-source even-moment and \(X^*X/XX^*\) extraction of YM82 gives the spectral claim

\[
 \boxed{\mathsf H_{\rm bare}-E_{\rm bare}I
       \succeq\gamma_{r,\alpha,\theta}(I-P_{\rm joint}),
 \quad\gamma_{r,\alpha,\theta}=
    \frac1{5(\tau+1)}\log\!\left(\frac{1+\bar\alpha^{-1}}2\right)>0.}
                                                        \tag{H53.10}
\]

Here is the continuous-time gate. Each \(F_v\) is smooth on the finite block product. For the centered sum \(F\), the free block diffusion has \(\|\sqrt{\Gamma_{\sum B_v}F}\|_\infty<\infty\) at every fixed volume. The form-commutator/spectral-calculus estimate of YM82-T2 therefore gives \(\|[e^{-u\sum B_v},M_F]\|\le C_{N,r,\alpha,\theta}\sqrt u\). Ordered insertion packets converge in operator norm at fixed \(N\); the refinement prefactor may depend on volume, while the contraction rate (H53.10) does not. Positive block kernels and bounded interactions give a unique positive ground. Dense centered full-row sources transfer the bridge rate to the entire ground complement. As the positive ground and Hamiltonian are internally gauge invariant, (H53.10) also holds on the Gauss-invariant sector.

At \(\theta=0\), the exact free joint gap is at least \(\kappa\). At small nonzero \(\theta\), H51's varying-vacuum argument separately makes the fixed-volume bare ground entangled; (H53.10) now supplies a **uniform-in-volume joint excitation-gap bound** in the explicit window. The entanglement amount and any fixed nonzero-\(\theta\) uniformity of that entanglement are not claimed. H52's nonlocal projector example does not satisfy the vertex-block/hyperedge hypotheses.

**Later local response.** [H54](../native-local-metric-histories-response/THEOREM.md) combines this gap with free-block energy positivity to show uniform nonzero local metric variance, bounded positive local source susceptibility and nonconstant stationary infinite-volume metric histories in a smaller coupling window.

## 4. Boundary and review obligations

The theorem is for H51's chosen **bare**, finite-spacing, bounded-coordinate, positive local metric kinetic plus H38 finite-link SU(2) form. The shape-dependent fiber-normalized subtraction \(-E_0(X)\) is generally nonlocal, so (H53.10) is **not** asserted for that distinct Hamiltonian. Neither an arbitrary local metric kinetic, a lapse/shift constraint, diffeomorphism reduction, physical 3+1 time, measured gravitational backreaction, a continuum limit nor the Clay Yang–Mills mass-gap problem is solved. As in H50, the selected small-plaquette window does not automatically survive physical weak-coupling scaling.

**Independent prior theorem.** [Yarotsky's Theorem 1](https://arxiv.org/abs/math-ph/0412040) gives a qualitative stability gap for sufficiently weak bounded finite-range perturbations of gapped product sites, explicitly allowing infinite-dimensional site spaces. H53 supplies model-specific heat-block constants. [H56](../native-local-metric-spatial-clustering/THEOREM.md) maps the same local blocks to Yarotsky's spatial-clustering conclusion in a possibly smaller, nonnumerical coupling window; the thresholds must not be conflated.

- [H51](../native-local-spd-quantum-metric-field/THEOREM.md): exact local SPD coordinates and bare/normalized joint forms.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): positive gauge-invariant full-SPD electric/magnetic link terms.
- [H50](../native-full-spd-local-ym-uniform-gap/THEOREM.md): all-representation block heat bound and rooted magnetic incidence for matter fibers.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): weighted hyperedge bridge contraction, norm refinement and all-source gap extraction.
- [H52](../native-joint-gap-overlap-control/THEOREM.md): nonlocal logical control explaining why locality must be used.

Review the exact vertex product decomposition, Neumann cube heat normalization, matrix-valued SU(2) sector domination, coarse heat time, \(20s\) influence coefficient, operator-norm refinement and nonlocality of fiber subtraction. Finite fixtures check constants and a small variable-coefficient block; the original untruncated joint gap rests on the written analytic transfer.
