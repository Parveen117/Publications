# QG-H6 — All-mode cotangent transport of the selected LMD parent

7 December 2026. Written continuation of QG-H4/H5. H5 transported the selected joint \((u,v_0)\) marginal. Here the entire **countable outcome parent** is transported as a chart-indexed family. This is an exact unitary/measure construction, not a new laboratory detector or a claim that one fixed apparatus has all-material-flow symmetry.

## 1. The field and dual-label types

Fix \(0<h<1/2\), a smooth orientation-preserving material diffeomorphism \(g\), and the LMD physical unitary \(P_g=T_{g^{-1}}\). Let \(L_gk=k\circ g\) on smooth Cameron–Martin shift directions. It is invertible there with \(L_g^{-1}k=k\circ g^{-1}\); LMD-T2 proves the needed \(H^{1/2}\) continuity. The active configuration transforms as \(s^g=F_g^{1+h/2}s\). The H4 outcome configuration transforms as \(u^g=F_g^{1+h}u\).

The old coherent reference law \(\kappa_h\) has independent Gaussian \(u,v\) blocks. For any smooth shift directions \(k,l\),
\[
\operatorname{Cov}_\kappa(u)=2hC,\qquad
\operatorname{Cov}_\kappa(v(k),v(l))
  =\frac h2\langle k,C^{-1}l\rangle,\qquad
\operatorname{Cov}_\kappa(u,v)=0.                        \tag{H6.1}
\]
Here \(v(k)=\sum_j k_jv_j\) denotes the \(L^2(\kappa)\) limit; the individual \(v_j\) have variance \(h/(2\lambda_j)\). This is a generalized dual Gaussian label, not a pointwise momentum field.

Define the full outcome map by
\[
\boxed{R_g(u,v)=(u^g,v^g),\quad
u^g=F_g^{1+h}u,\quad
v^g(k)=v(L_g^{-1}k).}                              \tag{H6.2}
\]
The \(v\) transformation is the cotangent pullback. In particular \(L_g^{-1}1=1\), so \(v^g(1)=v_0\), consistent with H5. Smooth composition acts continuously on the relevant test space; the countably many transformed Gaussian coordinates and their inverses are defined simultaneously on common full-measure sets. Thus \(R_g\) has a measurable inverse **modulo Gaussian null sets**. Every normal-state law of the selected parent is absolutely continuous with respect to its reference law, so this suffices for the POVM pushforward.

## 2. H6-T1: transported Gaussian calibration and full POVM family

Let \(C_g=L_g C L_g^*\) be the covariance of the pulled-back centered field. On smooth test directions, define its inverse quadratic form by
\[
\langle k,C_g^{-1}l\rangle
 :=\langle L_g^{-1}k,C^{-1}L_g^{-1}l\rangle.
\]
The pushforward reference law \(\kappa_g=(R_g)_*\kappa_h\) is Gaussian, with
\[
\begin{aligned}
\mathbb E_{\kappa_g}u^g&=(1+h)\log g',
 &\operatorname{Cov}_{\kappa_g}(u^g)&=2h C_g,\\
\mathbb E_{\kappa_g}v^g(k)&=0,
 &\operatorname{Cov}_{\kappa_g}(v^g(k),v^g(l))
   &=\frac h2\langle k,C_g^{-1}l\rangle,\\
\operatorname{Cov}_{\kappa_g}(u^g,v^g)&=0.
\end{aligned}                                        \tag{H6.3}
\]
The two blocks remain independent. Non-rigid \(g\) generally correlates the *old Fourier coordinates within each block*; \(\kappa_g\) is not asserted to be the original product reference law in those coordinates.

From the frozen countable common-parent POVM \(E\), define
\[
\boxed{E_g(B)=P_g E(R_g^{-1}B)P_g^*.}             \tag{H6.4}
\]
Let \(\mathcal U_g:L^2(\kappa_h)\to L^2(\kappa_g)\) be the unitary pushforward
\((\mathcal U_gF)(x_g)=F(R_g^{-1}x_g)\). The explicit isometry
\[
W_g=\mathcal U_g W P_g^*,\qquad
E_g(B)=W_g^*1_BW_g                                \tag{H6.5}
\]
proves positivity, normalization and countable additivity of the *full* transported parent. Its \((u^g,v_0)\) marginal is exactly QG-H5. This construction preserves finite-label consistency by pushing one countable law, rather than defining separately normalized detectors at each cutoff.
For the transported vacuum \(\psi_{\rm vac}^g=P_g1\),
\(W_g\psi_{\rm vac}^g=\mathcal U_g W1=1\), so \(\kappa_g\)
is precisely its detector reference/outcome law.

*Proof.* Formula (H6.3) is the affine Gaussian pushforward of the original independent blocks in (H6.1). The dual covariance follows directly from \(v^g(k)=v(L_g^{-1}k)\). Each transformed Fourier coordinate is an \(L^2\) Gaussian series; choose a common full-measure version over their countable index set and do the same for the inverse transformation. Unitarity of \(\mathcal U_g\) and \(P_g\) gives (H6.5), and the POVM properties follow from the inherited \(E\). \(\square\)

## 3. H6-T2: the physical conjugate marginal tracks the cotangent rule

The physical LMD \(D(k)\) is the Stone generator of Cameron–Martin shifts \(s\mapsto s+\tau k\). The affine material map obeys
\[
F_g^{1+h/2}(s+\tau k)
 =F_g^{1+h/2}s+\tau L_gk.
\]
The *genuine* positive half-density unitary representation in LMD-T2 therefore conjugates the shift groups, with no extra projective phase:
\[
\boxed{P_gD(L_g^{-1}k)P_g^*=D(k)}
                                                            \tag{H6.6}
\]
as equality of their Stone generators and spectral calculi for every smooth \(k\). The frozen common parent reads \(v(k)\) as the spectral \(D(k)\) law convolved with independent \(N(0,\frac h4\langle k,C^{-1}k\rangle)\). Consequently the \(v^g(k)\) marginal of (H6.4) is the spectral \(D(k)\) law with *transported* added noise
\[
N\!\left(0,\frac h4\langle k,C_g^{-1}k\rangle\right).
                                                            \tag{H6.7}
\]
For \(k=1\), \(L_g^{-1}1=1\) and \(D_0\) commutes strongly with \(P_g\), recovering the unchanged H5 zero label. For nonzero modes the covariance (H6.7) is generally non-diagonal in the original Fourier basis. The original centred, fixed-\(C\) conjugate-noise calibration cannot be silently reused in the new chart.

*Proof.* Apply the affine identity above to the Cameron–Martin shift group and use the Radon–Nikodym chain rule of its positive unitaries. Conjugate the bounded Weyl groups, then invoke uniqueness of Stone generators; no formal multiplication of unbounded operators is needed. Conjugating the physical spectral marginal of \(E\) and pushing its independent scalar Gaussian by (H6.2) gives (H6.7). \(\square\)

## 4. Source pulse and scope

For a transported source window \(w^g=w\circ g\), the physical multiplication pulse obeys the already established H5 intertwining \(P_gU_t(w)P_g^*=U_t(w^g)\). For any bounded Borel function \(F\) of the **full** outcome (or a finite cylinder),
\[
\mathbb E_{P_g U_t(w)\psi,E_g}[F(u^g,v^g)]
 =\mathbb E_{U_t(w)\psi,E}[F(R_g(u,v))].            \tag{H6.8}
\]
This exact transport identity retains the same source dynamics, and its \(v_0\) specialization reproduces H5's \(teh/8\) posterior response. It does **not** evaluate new nonzero-mode pulse characteristics or solve a nonlinear gravitational equation. In particular, an all-mode outcome relabelling plus a material unitary does not itself supply a source-independent detector apparatus.

H6 closes a mathematically consistent, chart-indexed *full countable POVM family* with the physical Gaussian shift marginals and their transported detector noise. It does not identify the family with one immutable device, eliminate the fixed-\(h\) coframe/length domain, derive local hardware coupling, spacetime curvature or autonomous 3+1 gravity. These remain the next physical gates.

## Dependencies and review

- [LMD material unitaries](../native-logarithmic-material-density/THEOREM.md), T2/T4: \(F_g\), quasi-invariance, shift generators, source pullback.
- [Countable common parent](../native-lmd-common-parent/THEOREM.md), sections 1–2: \(W,E,\kappa_h\), configuration and conjugate Gaussian marginals.
- [QG-H4](../native-lmd-material-calibration/THEOREM.md): transformed physical/noise coupling and Wick calibration.
- [QG-H5](../native-lmd-joint-flow/THEOREM.md): active orientation, \(v_0\) and physical pulse transport.

Review the dual-label test-space pairing, the orientation of (H6.6) and the distinction between \(\kappa_g\) and the original Fourier product law. Written analytic construction only; no new numerical or experimental certification.
