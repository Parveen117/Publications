# QG-H49 — A volume-uniform diagonal-anisotropic SU(2) matter gap

8 December 2026. H38's direct form comparison gives only a volume-dependent off-isotropic gap window. For a **spatially constant diagonal** positive metric tensor, however, its electric form remains a product of independent SU(2) link heat semigroups and its magnetic potential remains a weighted sum of ordinary plaquette traces. Repeating YM82's weighted block argument with the slowest link rate yields an explicit positive gap **uniform in finite lattice volume** at fixed spacing and sufficiently small effective plaquette coupling. This closes the diagonal flat-shape matter-gap gate in a definite window; non-diagonal/local metric tensors, coupled geometry dynamics and the continuum remain open.

## 1. H49-T1: exact weighted-link reduction and sufficient window

Use H38's periodic cubic SU(2) lattice of side \(L\ge4\), original untruncated \(L^2(SU(2)^E)\), and a constant diagonal coefficient

\[
 C=\operatorname{diag}(a_1,a_2,a_3),\quad a_i>0,
 \qquad m=\min_i a_i,\quad M=\max_i a_i,
 \qquad \rho=M/m.                                    \tag{H49.1}
\]

H38.1–H38.3 reduce exactly to

\[
 A_C=\sum_{e\parallel i}a_i L_e
   +\theta\sum_{p\perp k}a_k(1-W_p^2),
 \qquad K_C=A_C-E_0(C)I,\quad\theta\ge0.          \tag{H49.2}
\]

Subtract the scalar \(\theta\sum_{p\perp k}a_k\) and divide by \(m\). The resulting vacuum-normalized operator is \(K_C/m=\widetilde A-\widetilde E_0\), where

\[
 \widetilde A=\sum_{e\parallel i}r_iL_e
        -\sum_{p\perp k}\Phi_p(W_p),
 \quad r_i=a_i/m\in[1,\rho],\quad
 \Phi_p(w)=\frac{\theta a_k}{m}w^2.              \tag{H49.3}
\]

Each plaquette half-oscillation is \(\omega_p=\theta a_k/(2m)\). A link in direction \(i\) touches exactly two plaquettes of each of the two planes containing that direction, whose complementary weights are \(a_j,a_k\). Thus YM82's local influence parameter is **exactly**

\[
 s_C=\max_e\sum_{p\ni e}\omega_p
    =\frac\theta m\max_i(a_j+a_k)
    =\frac\theta m\left(a_1+a_2+a_3-m\right).
                                                        \tag{H49.4}
\]

If \(s_C<1/2000\), define \(\bar\alpha=1/2+1000s_C\) and \(R=(1+\bar\alpha^{-1})/2>1\). Then

\[
 \boxed{K_C\succeq
  m\frac{\log R}{50}(I-P_C),\qquad
 \operatorname{gap}K_C\ge
 m\frac{\log R}{50}>0.}
                                                        \tag{H49.5}
\]

The constants depend on \(C,\theta\), but **not** on the finite lattice side \(L\). The same inequality holds after restriction to the internally gauge-invariant Hilbert space, since the positive ground \(h_C\) is gauge invariant. At \(C=I\), \(m=1,s_C=2\theta\), and (H49.5) is precisely H38/YM82's pure-quadratic window \(0\le\theta<1/4000\) and gap formula.

## 2. H49-T2: why YM82's proof transfers

This is a proof for the weighted product-link operator (H49.3), not a form comparison against an extensive unshifted energy. Here are the analytic gates in YM82 T1, with the changed free heat made explicit.

1. **Uniform free endpoint coupling.** The free semigroup is the product of linkwise \(SU(2)\) heat kernels at times \(r_i u\). For a scaled time row \(0<h\le1\), set \(r=\lceil9/h\rceil\), so \(9\le hr<10\). Since every \(r_i\ge1\), each link's \(r\)-row kernel is at least as mixed as the ordinary SU(2) kernel at time nine. YM53-T1's character-series bound gives its pointwise floor/ceiling \(19/20\le k_{r_ihr}\le21/20\), and hence the same free endpoint-overlap minorization \(\epsilon=4/5\) used in YM82. Upper electric rates improve coarse mixing; no \(L\)-dependent kernel floor is needed because links are coupled one at a time.
2. **Identical local interaction budget.** Center every \(\Phi_p\) at its range midpoint. A target link's temporal log-tilt sees at most \(s_C\), and changing an exterior link on one row costs the same sum \(\sum_{p\ni e,f}\omega_p\) as YM82. Plaquettes still have four links and each link four plaquettes. With block length \(\ell=Jr\), YM82's estimates carry over as \(D(k)\le r/\epsilon+4h s_Ck^2\) and \(\alpha_{\rm block}\le2/(\epsilon J)+200s_CJ\). Taking \(J=5\) yields \(\alpha_{\rm block}\le\bar\alpha<1\), and \(R\bar\alpha=(1+\bar\alpha)/2<1\). The same temporal-weight proof gives rate \((\log R)/50\) in scaled time, independent of \(L\).
3. **Nonlinear insertion refinement.** Each \(W_p\) is still an eigenfunction of the weighted free generator, with eigenvalue \(\lambda_p=(3/4)\sum_{e\in p}r_e\le3\rho\). YM53-T4's carré-du-champ/increment argument gives \(\sup_U\mathbb E_U|W_p(X_u)-W_p(U)|^2\le2\lambda_p u\le6\rho u\). For \(B=\sum_p(\Phi_p(W_p)-c_p)\), \(D=\sum_p\operatorname{Lip}(\Phi_p)<\infty\) at fixed \(L\), so \(\|[K_u^{\rm free},M_B]\|\le D\sqrt{6\rho u}\). YM82's ordered insertion packets therefore converge in operator norm for every fixed finite graph; their refinement prefactor may grow with \(L\) but the block contraction rate does not.
4. **Full-source spectral extraction.** Bounded centered row readouts remain dense in the weighted positive ground complement. The same even-moment argument and \(X^*X/XX^*\) nonzero-spectrum transfer as YM82 T1 carry the block contraction from conditional bridges to the entire vacuum complement; the operator-norm refinement carries it to \(\widetilde A\). Product heat with positive coarse kernels and bounded interaction has a unique positive ground. Restoring the time scale \(m\) proves (H49.5).

Each of these steps is insensitive to a different **positive scalar** link heat rate; none asserts the result for H38's off-diagonal electric cross terms or rooted cross-plaquette magnetic Gram potential. The bound applies at fixed spacing to the actual untruncated-link operator, with no representation cutoff. It is a small-interaction sufficient window, not a claim about physical weak-coupling continuum scaling.

## 3. H49-T3: uniform window along the non-isometric shape path

For H40's marked flat-torus path \(C_t=\operatorname{diag}(e^{2t},e^{-2t},1)\), \(0\le t\le T\), (H49.4) becomes

\[
 m_t=e^{-2t},\qquad
 s_t=\theta(e^{4t}+e^{2t}),
 \quad\boxed{\theta(e^{4T}+e^{2T})<1/2000.}     \tag{H49.6}
\]

Define \(s_T=\theta(e^{4T}+e^{2T})\), \(\bar\alpha_T=1/2+1000s_T\), and \(R_T=(1+\bar\alpha_T^{-1})/2\). Then, **simultaneously for every finite \(L\) and \(t\in[0,T]\)**,

\[
 \boxed{\operatorname{gap}K_{C_t}
 \ge\delta_T:=e^{-2T}\frac{\log R_T}{50}>0.}
                                                        \tag{H49.7}
\]

This replaces the volume-dependent H38.14 input in H41's continuous-shape matter fibers by one volume-uniform fixed-spacing input. It also permits H48's one-rate **relative** metric interval at any such shape fiber with \(\delta_T\), provided the corresponding two-label perturbative entropy scan is separately defined there. It does **not** make H40's joint shape-plus-matter gap, ground energy, entanglement or stress variance uniform in \(L\): those need additional estimates.

## 4. Boundary and sources

The theorem is for constant **diagonal** positive \(C\) in H38's chosen lattice model and small plaquette strength. The broader full-SPD H38 operator has correlated outgoing-link electric cross terms and rooted cross-orientation magnetic products, so the product-link/one-plaquette proof does not apply directly. Local metric variation, gravitational constraints, physical time, continuum spacing limit and real Yang–Mills mass gap remain open. In particular, no fixed positive \(\theta\) window here survives automatically along the physical YM76 weak-coupling trajectory \(\theta(a)\to\infty\).

**Later extension.** [H50](../native-full-spd-local-ym-uniform-gap/THEOREM.md) treats full-SPD and vertex-dependent \(C(v)\) by three-link vertex heat blocks and four-block magnetic interactions, with a smaller sufficient small-coupling window. This does not alter H49's sharper diagonal constants or close the continuum/joint-gravity gates.

- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): exact diagonal electric and magnetic coefficients and earlier volume-dependent form comparison.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): weighted plaquette oscillation/block contraction, nonlinear norm refinement and full-source gap extraction.
- [YM53](../yang-mills-certified-benchmark/YM53_ANISOTROPIC_INTERACTING_GAP.md): positive anisotropic SU(2) heat coarse minorization and weighted-heat increment/norm-refinement template in a distinct chain carrier.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md) / [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): continuous-shape matter fibers and overlap-energy bound.
- [H48](../native-finite-entanglement-rate-bounds/THEOREM.md): one-rate relative metric certificate, now with an anisotropic fiber-gap input in the H49 window.

Review the four plaquettes touching a link, complementary orientation weights in (H49.4), scaled-time free heat floor at rate \(r_i\ge1\), \(6\rho u\) insertion increment, all-source extraction and the distinction between fiber gap and coupled geometry gap. Numerical fixtures check coefficients and finite truncations only; the untruncated claim rests on the written weighted transfer proof.
