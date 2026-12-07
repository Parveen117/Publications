# QG-H10 — Exact finite-probe feedback on the LMD Wick source

7 December 2026. This packet joins the ideal finite matched-probe interaction of QG-H8 to the **existing** LMD positive density source. It checks what actually happens to the source under the interaction. The classical finite first-class lift is credited to MDD-1 on the unchanged smooth source chart; no countable unreduced quantum constraint construction is inferred from it.

## 1. Source and finite apparatus contract

Fix the positive LMD orientation sector, \(0<h<1/2\), and the matched independent probe \(H_s\otimes H_a=L^2(\mu_h)\otimes L^2(\mu_h)\). At source cutoff \(M\) let
\[
J_{h,M}(w)=\int_0^1 w(z)
   \exp[s_M(z)-\tfrac h2K_M(z,z)]\,dz,\quad
K_M(z,z)=1+\sum_{n=1}^M n^{-1}.                  \tag{H10.1}
\]
For real bounded \(w\), \(J_h(w)\) is the LMD Wick-GMC limit. For \(w\ge0\) it is a positive multiplication operator with its natural form domain. In the negative orientation sector multiply the density by its fixed sign. Let \(F_N\) denote the zero mode and both real modes at \(1\le n\le N\), and let \(U_{\theta,N}\) be H8's matched-probe rotation, acting as identity on higher modes. Put \(c=\cos\theta\), \(t=\sin\theta\), and \(M\ge N\).

## 2. H10-T1: exact source backreaction at finite probe size

On the joint source–probe Hilbert space,
\[
\boxed{U_{\theta,N}^*(J_h(w)\otimes I)U_{\theta,N}
      =J_h^{(N,\theta)}(w),}                       \tag{H10.2}
\]
where the right side is the multiplication operator obtained as the \(L^2\) Wick limit of
\[
J_{h,M}^{(N,\theta)}(w)=\int_0^1w(z)
  \exp\!\left[c s_N(z)+t a_N(z)
       +(s_M-s_N)(z)-\tfrac h2K_M(z,z)\right]dz.
                                                       \tag{H10.3}
\]
For \(w\ge0\), (H10.2) is equality of positive operators and their inherited form domains. The field in (H10.3) has exactly the original covariance \(hK_M\) under the *joint vacuum*: the matched probe and \(c^2+t^2=1\) preserve each selected mode variance. Thus the subtraction in (H10.3) is the **physical source** Wick subtraction. It is not the raw detector's \(2h\)-covariance subtraction.

*Proof.* H8's Heisenberg rotation gives \(U_{\theta,N}^*S_jU_{\theta,N}=cS_j+tA_j\) for \(j\in F_N\) and fixes other system coordinates. Conjugating the finite-cutoff multiplication operators on their natural domains gives (H10.3). The equal-covariance product Gaussian is rotation invariant; hence the right side has the same \(L^2\) convergence for \(0<h<1\) as the original LMD source. Passing to the limit in \(L^2\) and almost surely along subsequences identifies the multiplication operator with the unitary conjugate. Its self-adjoint/domain statement is inherited from that conjugate, not from a formal infinite exponential. \(\square\)

At the balanced H8 readout, \(c=t=1/\sqrt2\) and the measured low configuration is \(u_N=s_N+a_N\). The postinteraction source low field in (H10.3) is \(u_N/\sqrt2\), while all high source modes remain present. In particular substituting the raw detector Wick measure for the *postinteraction physical source* would use the wrong normalization and omit its tail.

## 3. H10-T2: probe-averaged source feedback

Prepare the probe in its matched Gaussian vacuum \(\Omega_a=1\). Conditional expectation of the **positive** source in (H10.3), for \(w\ge0\), integrates the low probe modes exactly:
\[
\mathbb E_a[J_{h,M}^{(N,\theta)}(w)\mid s]
 =\int_0^1 w(z)
   \exp\!\left[c s_N(z)+(s_M-s_N)(z)
       -\tfrac h2\{c^2K_N(z,z)+K_M(z,z)-K_N(z,z)\}\right]dz.
                                                       \tag{H10.4}
\]
The limit is a positive Wick measure of the attenuated first \(N\) modes, with unchanged high modes. Equality extends by \(L^2\) convergence for bounded real \(w\), and by positivity/Tonelli for nonnegative tests on the natural form domain. It equals the original \(J_h(w)\) at \(\theta=0\); generically the probe interaction changes the system source, so the detector is **not** a passive reading of a fixed configuration.

*Proof.* Under the probe vacuum, \(a_N(z)\) is centered with variance \(hK_N(z,z)\). The factor \(\mathbb E_a e^{t a_N(z)}=e^{t^2hK_N/2}\) changes the exponent's low-mode subtraction from \(hK_N/2\) to \(hc^2K_N/2\). This is (H10.4). The Gaussian Wick convergence and the \(L^2\) contraction of conditional expectation pass to the limit. \(\square\)

## 4. H10-T3: a nonselective source-transfer rule

For \(0\le c\le1\), set \(t=\sqrt{1-c^2}\) and define the
finite-mode Gaussian noise operation on a system observable \(F\) by
\[
(\mathcal T_c^{(N)}F)(s)
 :=\mathbb E_a F(c s_N+t a_N+s_{>N}).                 \tag{H10.5}
\]
The probe-averaged source in (H10.4) is
\(\mathcal T_c^{(N)}J_h(w)\). With a fresh independent matched probe
on each use, the transfer operations obey the exact composition law
\[
\boxed{\mathcal T_c^{(N)}\mathcal T_d^{(N)}
      =\mathcal T_{cd}^{(N)},\qquad 0\le c,d\le1.}   \tag{H10.6}
\]
This is the standard finite Gaussian noise/Mehler structure in the
selected LMD low modes. It is a positive, vacuum-mean-preserving
contraction on \(L^2(\mu_h)\); the high modes are fixed. For the
Wick source it simply multiplies the selected mode field by \(cd\)
and changes its Wick subtraction to \(h(cd)^2K_N/2\). The law concerns
**nonselective** probe averaging; conditioning on the joint H8
readout is a different instrument problem.

*Proof.* Applying \(\mathcal T_c^{(N)}\mathcal T_d^{(N)}\) gives
\(cd\,s_N+d\sqrt{1-c^2}\,a_N^{(1)}
       +\sqrt{1-d^2}\,a_N^{(2)}\), with probe covariance
\(h[\,d^2(1-c^2)+(1-d^2)\,]K_N
   =h(1-c^2d^2)K_N\). It has the same Gaussian law as a single
replacement at \(cd\). Conditional expectation is an \(L^2\)
contraction and preserves positivity and vacuum means. The Wick
formula follows from (H10.4). \(\square\)

## 5. Finite source lift and the remaining gate

On smooth classical source profiles, the underlying \((s,d)\) chart and MRF constraints remain the ones used in MDD-1. For each finite \(F_N\), MDD-T2 already supplies the first-class regular-chart extension with canonical probe pairs and clock:
\[
G_N=\sum_{j\in F_N}(s_jb_j-d_ja_j),\qquad
C_T=E+g(T)G_N.                                  \tag{H10.7}
\]
Its reduced classical rotation is exactly the one quantized by H8's finite \(U_{\theta,N}\). H10's new source statement is (H10.2)–(H10.4) **in the selected LMD logarithmic covariance**, not an independent proof of the MDD classical constraint result. In particular the finite classical lift does not identify a quantum ordering for every unreduced source composite, reconstruct pointwise geometry from LMD rough fields or define an infinite classical sum \(G_\infty\).

H10 closes a finite-mode source-feedback identity, an explicit
probe-averaged source law and its repeated nonselective transfer rule.
Implementable local matter coupling, a countable constraint/source
lift, measured detector cost and autonomous 3+1 spacetime dynamics
remain open.

## Dependencies and review

- [MDD-1](../native-material-detector-dilation/THEOREM.md), T2–T3: credited smooth finite first-class source lift and balanced heterodyne rotation.
- [LMD source](../native-logarithmic-material-density/THEOREM.md), T3/T4: positive Wick density, domains and logarithmic covariance.
- [QG-H8](../native-lmd-probe-dilation/THEOREM.md): the matched finite rotation and ideal parent output.
- [LMD common parent](../native-lmd-common-parent/THEOREM.md): raw detector covariance \(2hK\) and physical-source first-moment calibration; these distinct Wick subtractions must not be confused.

Review the \(U^*SU=cS+tA\) orientation, preservation of \(hK\) in the rotated physical source, and conditional low-mode subtraction \(hc^2K_N/2\). Written analytic adaptation only; no local device or fresh certificate is asserted.
