# QG-H81 — Sharp Sobolev gate and a quantum-form bound for the local bracket defect

8 December 2026. H70 computes a nonzero next-order ADM normal–normal bracket defect under plain finite Fourier projection. H75 finds one such witness at every cutoff; H76 proves that the pair of regularities \(s_t+s_P>2\) is **necessary** for uniform disappearance on its \(u=R=0\) slice, but leaves sufficiency and the other canonical pairs open. Here the full four-field defect has an exact if-and-only-if threshold on *fixed low-lapse-band, moving high-field-band unit balls*. Its Weyl operator also obeys the corresponding finite-chart expectation estimate on states with explicitly bounded Sobolev moments. This supplies a continuum-regulator gate, not a quantum Einstein constraint solution.

## 1. Setting and edge-support lemma

Keep H68/H70's unit torus, \(\kappa_g>0\), \(\Lambda=0\), fields \(u,t,P,R\in\mathcal E_K\), tangent brackets \(\{u,P\}_K=\Pi_K\), \(\{t,R\}_K=\Pi_K/2\), and H70's next-coefficient defect \(\mathcal A_K^{(2)}(N,M)\). For a fixed integer \(j\ge2\) take real lapses \(N,M\in\mathcal E_j\), with \(K>j\). H70's four gradient factors are

\[
A_N=N't',\quad B_N=N(2P-4R),\qquad
C_N=(Nt')'-(N'u)',\quad D_N=NP,                         \tag{H81.1}
\]

and \(\mathcal A_K^{(2)}\) is the exact signed sum of high-frequency pairings

\[
\begin{split}
\mathcal A_K^{(2)}={}&-\tfrac12\langle Q_KA_N,Q_KB_M\rangle
                    +\tfrac12\langle Q_KA_M,Q_KB_N\rangle\\
                   &+\langle Q_KC_N,Q_KD_M\rangle
                    -\langle Q_KC_M,Q_KD_N\rangle ,
\qquad Q_K=I-\Pi_K.                                    \tag{H81.2}
\end{split}
\]

As in H76, write \(w_n=1+(2\pi n)^2\) and
\(\|f\|_{H^s}^2=\sum_nw_n^s|\hat f(n)|^2\). All fields here are *finite trigonometric polynomials*, even when an index \(s\) is negative.

**Edge lemma.** For real \(f\in\mathcal E_K\), \(L\in\mathcal E_j\) and fixed finite \(s\), the only input Fourier modes of \(f\) contributing to \(Q_K(Lf)\) have \(|n|\ge K-j+1\). Their output lies in \(K<|n|\le K+j\). Derivatives change frequencies by multiplication and preserve this support. For \(K\ge2j+1\), Fourier convolution and Cauchy–Schwarz consequently give, with constants independent of \(K\),

\[
\begin{aligned}
\|Q_K(Lf)\|_2&\le C_{j,s}\|L\|_2(1+K)^{-s}\|f\|_{H^s},\\
\|Q_K(L'f')\|_2&\le C_{j,s}\|L\|_2(1+K)^{1-s}\|f\|_{H^s},\\
\|Q_K[(Lf')']\|_2+\|Q_K[(L'f')']\|_2
 &\le C_{j,s}\|L\|_2(1+K)^{2-s}\|f\|_{H^s}.          \tag{H81.3}
\end{aligned}
\]

To justify the constant for arbitrary finite \(s\), \(|n|\) for contributing input and output is between \(K-j+1\) and \(K+j\), hence comparable to \(1+K\) uniformly at fixed \(j\); the finite sum \(\sum_{|\ell|\le j}|\hat L(\ell)|\) is bounded by \(\sqrt{2j+1}\|L\|_2\). Each stated derivative contributes at most one corresponding \(O(K)\) factor. These observations prove (H81.3) directly, without a continuum limit or an assumed product estimate on negative-Sobolev spaces.

## 2. H81-T1: uniform upper bound for all four fields

Put \(F=(u,t,P,R)\), let \(s_u,s_t,s_P,s_R\) be any fixed finite real numbers, and suppose \(\|N\|_2,\|M\|_2\le1\). Apply (H81.3) to each entry of (H81.1), then ordinary Cauchy–Schwarz to the four pairings (H81.2). For every \(K\ge2j+1\) there is a constant depending on \(j\) and the four indices, but **not** on the data or \(K\), such that

\[
\boxed{\begin{split}
|\mathcal A_K^{(2)}(N,M)|\le C\big[&
(1+K)^{2-s_t-s_P}\|t\|_{H^{s_t}}\|P\|_{H^{s_P}}\\
&+(1+K)^{2-s_u-s_P}\|u\|_{H^{s_u}}\|P\|_{H^{s_P}}\\
&+(1+K)^{1-s_t-s_R}\|t\|_{H^{s_t}}\|R\|_{H^{s_R}}\big].
\end{split}}                                                \tag{H81.4}
\]

The \(A/B\) pairing also produces a \(t,P\) term with exponent \(1-s_t-s_P\); for \(K\ge1\) it is bounded by the displayed \(2-s_t-s_P\) term. No \(u,R\) term occurs in H70.7. Thus the three strict inequalities

\[
\boxed{s_t+s_P>2,\qquad s_u+s_P>2,\qquad s_t+s_R>1}        \tag{H81.5}
\]

are **sufficient** for the defect to vanish uniformly on the product of the four unit \(H^{s_f}\) balls in \(\mathcal E_K\), and uniformly over unit-\(L^2\) lapses in the fixed band \(\mathcal E_j\). The statement is about the next perturbative coefficient and a base datum in \(\mathcal E_K\). It does not say the whole nonlinear constraint or the finite-\(K\) identity closes.

## 3. H81-T2: three independent sharp high-frequency controls

The bounds are jointly **necessary** for that uniform-on-balls statement. The following data use two nonzero fields at a time; set all unlisted fields to zero, let \(K\ge3\), and put \(\omega=2\pi\). Each named trigonometric field has the amplitude shown below, and every displayed lapse has \(L^2\) norm \(1/\sqrt2\le1\).

| Active pair | Fixed lapses \(N,M\) | High fields | Exact \(\mathcal A_K^{(2)}\) |
| --- | --- | --- | --- |
| \(t,P\) | \(\cos\omega x,\ \sin\omega x\) | \(t=T\cos K\omega x,\ P=S\sin K\omega x\) | \(\pi^2K^2TS\) |
| \(u,P\) | \(\cos2\omega x,\ \cos\omega x\) | \(u=U\cos(K-1)\omega x,\ P=S\sin K\omega x\) | \(-2\pi^3(K^2-1)US\) |
| \(t,R\) | \(\cos\omega x,\ \sin\omega x\) | \(t=T\cos K\omega x,\ R=S\sin K\omega x\) | \(2\pi^2KTS\) |

The first line is H75.3 with \(j=1\). To verify the **new** second line directly, only the \((K+1)\omega\) mode survives the \(Q_K C_N,Q_KD_M\) pairing:

\[
Q_KC_N=-(K^2-1)\omega^3U\sin[(K+1)\omega x],
\qquad Q_KD_M=\tfrac S2\sin[(K+1)\omega x].               \tag{H81.6}
\]

\(Q_KC_M=0\) at that datum, and \(\langle\sin^2[(K+1)\omega x]\rangle=1/2\), proving the stated \(-2\pi^3(K^2-1)US\). In the third line only the \(A/B\) return remains; its omitted sum-frequency cosine and sine contractions each give \(+\pi^2KTS\). This proves \(2\pi^2KTS\). The normalizations of \(R\) and the factor \(1/2\) in (H81.2) are retained.

For each field \(f=a\cos(2\pi n x)\) or \(a\sin(2\pi n x)\), choosing \(a=\sqrt2\,w_n^{-s_f/2}\) makes its \(H^{s_f}\) norm **exactly one**. Apply this independently to the two active fields in each row. Their defects then have magnitudes, up to nonzero fixed constants,

\[
(1+K)^{2-s_t-s_P},\qquad
(1+K)^{2-s_u-s_P},\qquad
(1+K)^{1-s_t-s_R},                                  \tag{H81.7}
\]

respectively. The \(K-1\) weight in the middle row is comparable to \(K\) for every fixed finite \(s_u\). At equality in any one of (H81.5), its isolated unit-ball witness stays bounded away from zero; below it, that witness diverges. Combining H81-T1 and these three rows proves the exact fixed-lapse-band criterion:

\[
\boxed{
\sup_{\substack{N,M\in\mathcal E_j,\ \|N\|_2,\|M\|_2\le1\\
u,t,P,R\in\mathcal E_K,\ \|f\|_{H^{s_f}}\le1}}
|\mathcal A_K^{(2)}(N,M)|\longrightarrow0
\quad\Longleftrightarrow\quad
s_t+s_P>2,\ s_u+s_P>2,\ s_t+s_R>1,
\quad j\ge2\text{ fixed}.}                               \tag{H81.8}
\]

The arrow in (H81.8) describes a family of finite-cutoff estimates; it is not the framework's primitive evolution or a physical clock. The proof of the implication at every \(K\) is (H81.4), and the failure controls are exact at every \(K\ge3\). At a single special lapse pair some terms can cancel; the criterion is for the **entire fixed low-band lapse catalogue**.

## 4. H81-T3: corresponding finite-chart quantum-form estimate

Weyl order H70's quadratic coefficient defect on its finite-mode common Schwartz space \(\mathcal S_K\) with \(\hbar_{\rm eff}>0\). Denote the resulting operator by \(\widehat{\mathcal A}_K^{(2)}=\operatorname{Op}_{\rm W}(\mathcal A_K^{(2)})\). For a normalized \(\psi\in\mathcal S_K\), define the *finite-chart* Sobolev second moment of each canonical field by

\[
\mathcal M_{f,s}(\psi)^2
=\sum_{|n|\le K} w_n^s\|\widehat f_n\psi\|^2,\qquad
f\in\{u,t,P,R\}.                                      \tag{H81.9}
\]

The real Fourier operator fields and their derivatives are symmetric on Schwartz, and each positive sum in (H81.9) is well-defined there. For any two real *linear* field expressions \(F,G\), the Weyl-ordered pairing obeys on this domain

\[
\big\langle\psi,\operatorname{Op}_{\rm W}\langle F,G\rangle\psi\big\rangle
=\operatorname{Re}\int_0^1\langle F(x)\psi,G(x)\psi\rangle_{\mathcal K_K}\,dx.
                                                               \tag{H81.10}
\]

The same Fourier edge proof as H81.3 applies to the Hilbert-valued coefficients \(\hat f_n\psi\); Hilbert-space Cauchy–Schwarz in (H81.10) therefore yields

\[
\boxed{\begin{split}
|\langle\psi,\widehat{\mathcal A}_K^{(2)}\psi\rangle|
\le C\big[&
(1+K)^{2-s_t-s_P}\mathcal M_{t,s_t}(\psi)\mathcal M_{P,s_P}(\psi)\\
&+(1+K)^{2-s_u-s_P}\mathcal M_{u,s_u}(\psi)\mathcal M_{P,s_P}(\psi)\\
&+(1+K)^{1-s_t-s_R}\mathcal M_{t,s_t}(\psi)\mathcal M_{R,s_R}(\psi)\big].
\end{split}}                                                \tag{H81.11}
\]

This works even when the two factors are conjugate canonical fields: Weyl symmetrization makes the expectation the real Hilbert-space pairing, without pretending they commute. If a chosen sequence of finite-chart states had **uniformly bounded** four moments in (H81.9), (H81.5) would make these anomaly-*coefficient* expectations vanish uniformly for unit low-band lapses. H70-T4 gives an exact \(i\hbar_{\rm eff}\) commutator-symbol relation for this coefficient. However, at fixed nonzero \(\hbar_{\rm eff}\) such a state sequence is excluded by the next theorem; the estimate is a conditional finite-domain diagnostic, not itself a quantum convergence proof.

## 5. H81-T4: a fixed-action uncertainty obstruction to raw moment control

Choose H68's real orthonormal Fourier basis \(e_0=1\), \(e_{n,c}=\sqrt2\cos(2\pi nx)\), \(e_{n,s}=\sqrt2\sin(2\pi nx)\) for \(1\le n\le K\). Then (H81.9) is exactly the weighted sum of \(\|\hat f_a\psi\|^2\) over these real modes, with \(w_{n(a)}\). On the same Schwartz domain the canonical commutators are

\[
[\hat u_a,\hat P_a]=i\hbar_{\rm eff}I,\qquad
[\hat t_a,\hat R_a]=\tfrac{i\hbar_{\rm eff}}2I .          \tag{H81.12}
\]

For each normalized \(\psi\), Cauchy–Schwarz and the commutator expectation imply
\(\|\hat u_a\psi\|\|\hat P_a\psi\|\ge\hbar_{\rm eff}/2\), and
\(\|\hat t_a\psi\|\|\hat R_a\psi\|\ge\hbar_{\rm eff}/4\).
Apply weighted Cauchy–Schwarz across **all** \(2K+1\) modes. With
\(W_K(\sigma)=\sum_{n=-K}^{K}w_n^{\sigma/2}\), this proves the exact finite-chart lower bounds

\[
\boxed{\begin{aligned}
\mathcal M_{u,s_u}(\psi)\mathcal M_{P,s_P}(\psi)
 &\ge \tfrac{\hbar_{\rm eff}}2 W_K(s_u+s_P),\\
\mathcal M_{t,s_t}(\psi)\mathcal M_{R,s_R}(\psi)
 &\ge \tfrac{\hbar_{\rm eff}}4 W_K(s_t+s_R).
\end{aligned}}                                               \tag{H81.13}
\]

Both bounds are **sharp at each finite \(K\)**: in every real canonical mode choose a centered squeezed Gaussian saturating its two-operator uncertainty relation, with position/momentum variances proportional to \(w_n^{(s_{\rm momentum}-s_{\rm position})/2}\) and its reciprocal. The tensor product over the independent \(u,P\) and \(t,R\) pairs then also saturates the weighted Cauchy–Schwarz step. It is a finite-mode Schwartz preparation, not a compatible all-mode vacuum.

At H81.5's required \(s_u+s_P>2\) and \(s_t+s_R>1\), the two sums grow at least as positive constants times \(K^{s_u+s_P+1}\) and \(K^{s_t+s_R+1}\), respectively. Hence at any **fixed** \(\hbar_{\rm eff}>0\) no normalized finite-mode state family can have *all four unrenormalized moments* in (H81.9) uniformly bounded while meeting H81.5. This is a no-go for that particular direct route from the classical Sobolev estimate to a quantum all-mode vacuum, not an anomaly theorem for the full constraint algebra.

If one insists on a common raw bound \(\mathcal M_{f,s_f}\le M\) at each cutoff, (H81.13) gives the explicit **necessary** action-quantum scaling

\[
\hbar_{\rm eff}(K)\le
\min\left\{\frac{2M^2}{W_K(s_u+s_P)},
           \frac{4M^2}{W_K(s_t+s_R)}\right\}.             \tag{H81.14}
\]

Such a scaling is a semiclassical choice and does not keep a fixed quantum theory. A vacuum-subtracted covariance, compatible Hilbert-space embeddings, or a different state topology might evade the *raw-moment premise*, but each would need a new positive pairing, operator-domain and local-bracket calculation. Neither (H81.11) nor (H81.14) licenses subtracting the complementary return by fiat. There is no \(K\)-independent physical state space, operator-norm bound, full Hamiltonian commutator limit, Dirac quotient, or all-mode observable in this packet.

## 6. H81-T5: a Gaussian vacuum-value subtraction does not remove the return

The raw-moment obstruction does not, by itself, exclude a more refined Fock or renormalized state contract. Test a particularly simple one **exactly**, still in the finite H70 chart. Fix \(N=\cos(2\pi x)\), \(M=\sin(2\pi x)\). Because a lapse has only frequencies \(\pm1\), every \(Q_K\) pairing in H81.2 can only involve the top field frequency \(K\) when \(K\ge2\). Write its real field coefficients as

\[
\begin{split}
u_K&=u_c\cos(2\pi Kx)+u_s\sin(2\pi Kx),&
t_K&=t_c\cos(2\pi Kx)+t_s\sin(2\pi Kx),\\
P_K&=p_c\cos(2\pi Kx)+p_s\sin(2\pi Kx),&
R_K&=r_c\cos(2\pi Kx)+r_s\sin(2\pi Kx).
\end{split}                                                \tag{H81.15}
\]

Substitution into the **complete** H70.7 defect, including both \(A/B\) and \(C/D\) terms, gives the exact polynomial on the entire \(\mathcal E_K\) phase space

\[
\boxed{\begin{aligned}
\mathcal A_K^{(2)}={}&\pi^2K^2(t_cp_s-t_sp_c)
  +2\pi^2K(t_cr_s-t_sr_c)\\
 &-2\pi^3K(K+1)(u_cp_c+u_sp_s).
\end{aligned}}                                             \tag{H81.16}
\]

The last term is easy to miss by testing only \(u=\cos K\omega x,\ P=\sin K\omega x\), which makes its dot product zero. The formula is a finite Fourier identity for this **single fixed lapse pair**, not a statement about arbitrary lapses. The raw cosine/sine coefficients have \([\hat u_c,\hat p_c]=[\hat u_s,\hat p_s]=2i\hbar_{\rm eff}\) and \([\hat t_c,\hat r_c]=[\hat t_s,\hat r_s]=i\hbar_{\rm eff}\), by H68's orthonormal basis and its \(1/2\) transverse bracket. Weyl quantization replaces \(u_ap_a\) by \((\hat u_a\hat p_a+\hat p_a\hat u_a)/2\); the other displayed cross-channel products commute.

In each finite chart choose the centered **product Gaussian** \(\Omega_K\) for all \(u,t\) real modes, with equal cosine/sine widths within each species and independent canonical pairs. Tensoring with the new Gaussian modes gives a specified reference-vector embedding when \(K\) grows. Let \(\hat D_u\) be the Weyl-ordered sum of \(u_cp_c+u_sp_s\). For any positive Gaussian width, the one-mode symmetric dilation with commutator \(2i\hbar_{\rm eff}\) has zero vacuum mean and squared vacuum norm \(2\hbar_{\rm eff}^2\). The two modes create orthogonal second-excitation vectors; therefore

\[
\langle\Omega_K,\hat D_u\Omega_K\rangle=0,\qquad
\|\hat D_u\Omega_K\|=2\hbar_{\rm eff}.                   \tag{H81.17}
\]

The \(t,R\) angular expression in H81.16 annihilates the equal-width \(t\) Gaussian. The \(t,P\) term creates a vector with one \(t\) excitation and one \(u\) excitation; it is orthogonal to \(\hat D_u\Omega_K\), which has no \(t\) excitation. Hence for **every** \(K\ge2\), irrespective of the positive widths,

\[
\boxed{\langle\Omega_K,\widehat{\mathcal A}_K^{(2)}\Omega_K\rangle=0,\qquad
\|\widehat{\mathcal A}_K^{(2)}\Omega_K\|
\ge4\pi^3\hbar_{\rm eff}K(K+1).}                      \tag{H81.18}
\]

The two nonzero creation channels have zero vacuum contractions, and the symmetric dilation has no scalar contraction. Subtracting a vacuum expectation or normally ordering this quadratic expression therefore cannot remove (H81.18). At fixed \(\hbar_{\rm eff}>0\) the defect does **not** approach zero strongly on this explicitly chosen product-Gaussian reference vector under those tensor embeddings. This rules out a **naive Gaussian vacuum-value subtraction for the sharp cutoff and chosen tangent ordering**. It does not exclude an interacting/entangled physical state, a soft regulator, a counterterm justified by a source action, or a different representation. In particular, a vanishing scalar expectation is not an operator closure test.

## 7. H81-T6: optimal \(K+j\) canonical padding at low-band base data

There is also a constructive **finite-order** repair to pair with the sharp-cutoff obstruction. Let all four base fields lie in \(\mathcal E_K\), all lapses in \(\mathcal E_j\), and \(K\ge j\ge1\). Embed the base data by zero-padding their higher coordinates into a canonical chart \(\mathcal E_L\). Take Poisson brackets using *all* canonical \(\mathcal E_L\) directions **before** evaluating at the padded base. Every H70 gradient in H81.1 has support at most \(K+j\): each is a product of one low lapse (or its derivative) and one base field (or its derivative). The \(H_1\)-\(H_3\) contraction already has no projection defect for \(L\ge j\). Therefore H70.7 vanishes term by term whenever \(L\ge K+j\), and H70.5–6 give, for **every** such base datum and lapse pair,

\[
\boxed{\mathcal B_L^{(2)}(N,M)\big|_{\mathcal E_K\text{ base}}
=\langle (NM'-MN')(-Pu'+2Rt')\rangle
=[\epsilon^2]D[q^{xx}(NM'-MN')],
\quad L\ge K+j.}                                      \tag{H81.19}
\]

This extends H71's \(K=j\) doubled-band repair to a **fixed low lapse band** with only \(j\) additional frequencies beyond an arbitrary field cutoff \(K\). It is sharp among contiguous canonical pads. For \(K>j\), H75's datum \(N=\cos(2\pi jx)\), \(M=\sin(2\pi jx)\), \(t=T\cos(2\pi Kx)\), \(P=S\sin(2\pi Kx)\), \(u=R=0\) has its indispensable sum-frequency contraction at \(K+j\). Every \(K\le L<K+j\) omits it and gives the exact defect \((2\pi K)^2TS/4\ne0\). At \(K=j\), H71's top-frequency \(u,P\) control requires \(2j=K+j\). Hence no smaller contiguous pad works uniformly for all the stated data:

\[
\boxed{L_{\rm least}=K+j\quad
\text{for this coefficient, base band and lapse catalogue}.} \tag{H81.20}
\]

At every \(K\), (H81.19) is a classical bracket **evaluated at padded base data**. The padded high canonical coordinates cannot be set to zero *as operators* in a CCR representation, and the \(\mathcal E_{K+j}\) phase space itself fails at its own top data until more directions are added. Thus (H81.19) does not cancel the Gaussian quantum action (H81.18), produce a finite exact Dirac algebra, or build a continuum limit. It instead specifies the least complementary channel count that an order-by-order, source-compatible regulator must retain at this gate.

## 8. Recognition and source obligation

H80 shows that a cut can keep an exact zero balance while returning information through a complementary channel. H81 places a quantitative constraint on doing that in H70's *local* canonical Fourier chart: at fixed low lapses, dropping high canonical directions is uniformly harmless for this **classical** next bracket coefficient on precisely the regularity region (H81.5), and not on weaker full product balls; \(K+j\) retained canonical directions repair it **exactly at every base datum** by (H81.19). The fixed-action raw quantum moments required to apply the sufficient bound cannot stay uniformly finite by (H81.13), and the specified product Gaussian still has a growing **operator** return by (H81.18) despite zero mean. This does not identify H80's radial \(\phi_N\) return with the ADM Fourier return. A source-derived EMK/coframe map would have to transport its cut, pairing and retained histories to \(u,t,P,R\), satisfy the same zero-specialization contract, and construct a viable quantum state/renormalization contract before the finite-form estimate could support physical quantum gravity. The active prime-cut choices in H80 supply neither these budgets nor a new gravitational energy law. [Source and review map](SOURCE_MAP.md).
