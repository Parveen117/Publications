# QG-H11 — Before/after source laws conditioned on a finite detector record

7 December 2026. A vacuum conditional-source calculation for QG-H8/H10. The same configuration outcome \(u_N\) has two distinct meanings: it updates what is known about the **preinteraction** LMD source, and it labels the **postinteraction** source changed by the balanced probe. These are different positive Wick laws. No arbitrary-state posterior or physical state-update instrument is inferred.

## 1. Jointly readable objects and conditioning contract

Fix \(0<h<1/2\), a finite real Fourier family \(F_N\) including the zero mode and both modes through \(N\), and a source cutoff \(M\ge N\). Use the positive LMD orientation sector and the initial system/probe vacuum \(1\otimes1\). The balanced H8 readout has commuting labels
\[
u_N=s_N+a_N,\qquad v_N=D_N-B_N.                \tag{H11.1}
\]
Under this vacuum outcome law the selected \(u\) block is Gaussian with covariance \(2hK_N\), independent of the \(v\) block and of all higher source coordinates. The **preinteraction** source \(J_{h,M}(w;s)\) is a positive multiplication observable for \(w\ge0\) and commutes with \(u_N\); it does not generally commute with the full conjugate \(v_N\) record. Its conditional expectation below is therefore conditioned only on \(u_N\).

The **postinteraction** source is \(J_{h,M}^{\rm post}=U_{\pi/4,N}^*(J_{h,M}\otimes I)U_{\pi/4,N}\). It is a function of the output system configuration \(S_{\rm out}\), so it strongly commutes with the output \((\sqrt2 S_{\rm out},-\sqrt2 B_{\rm out})\) PVM on \(F_N\). Its conditional expectation on the complete finite \((u_N,v_N)\) record is an ordinary joint spectral-law conditional expectation. The unselected source modes stay unmeasured.

## 2. H11-T1: exact pre/post conditional positive source

Let \(K_N(z,z)=1+\sum_{n=1}^N n^{-1}\). For every bounded nonnegative window \(w\), the initial vacuum law gives
\[
\boxed{\mathbb E[J_{h,M}^{\rm pre}(w)\mid u_N]
 =\int_0^1 w(z)
   \exp\!\left[\frac{u_N(z)}2
             -\frac h4 K_N(z,z)\right]dz,}          \tag{H11.2}
\]
whereas the balanced postinteraction law gives
\[
\boxed{\mathbb E[J_{h,M}^{\rm post}(w)\mid u_N,v_N]
 =\int_0^1 w(z)
   \exp\!\left[\frac{u_N(z)}{\sqrt2}
             -\frac h2 K_N(z,z)\right]dz.}          \tag{H11.3}
\]
Both formulas are independent of the higher source cutoff \(M\), and therefore persist for the \(L^2\) continuum Wick source \(J_h(w)\). Each is separately vacuum-mean calibrated to \(\int w\). They are not samplewise equal: their pointwise density ratio is
\[
\exp\!\left[\left(\frac1{\sqrt2}-\frac12\right)u_N(z)
                       -\frac h4 K_N(z,z)\right].   \tag{H11.4}
\]
For the zero-mode-only reading, \(u_0\sim N(0,2h)\), this ratio directly distinguishes the two conditional total-mass estimates on an event of positive probability. The difference is the backreaction of the chosen balanced probe, not an extra source created from detector noise.

*Proof.* Under the product vacuum, Gaussian conditioning of independent \(s_N,a_N\sim N(0,hC_N)\) on their sum gives \(s_N\mid u_N\sim N(u_N/2,(h/2)C_N)\). The unselected \(s_M-s_N\) is independent. In the physical Wick exponent \(s_M-hK_M/2\), integrating its conditional fluctuations adds \(hK_N/4+h(K_M-K_N)/2\), leaving \(u_N/2-hK_N/4\). This is (H11.2).

At balance, H10's exact source feedback replaces the low field by \((s_N+a_N)/\sqrt2=u_N/\sqrt2\), with physical subtraction \(hK_M/2\). The unselected source tail is independent of the finite output \((u_N,v_N)\) in the vacuum and contributes \(+h(K_M-K_N)/2\) after Gaussian integration. This gives (H11.3). The source and output PVM commute as stated, so this calculation is a genuine joint-law conditional expectation. Wick \(L^2\) convergence and conditional-expectation contraction pass both identities to the continuum. Gaussian normalization of \(u_N\) proves each vacuum mean \(\int w\). \(\square\)

## 3. What the distinction resolves

H2's source-posterior factor \(u/2\) estimates the *earlier* source from noisy configuration data; H10's \(u_N/\sqrt2\) describes the *later* source after the specified balanced interaction. Reusing one as the other would erase real apparatus backreaction. The finite \(v_N\) label adds no information about this post-source under the vacuum, but it is still necessary for the selected joint phase-sensitive detector and for non-vacuum response experiments.

The result does not specify a normal state after a sharp continuous outcome, a unique instrument for the POVM, arbitrary-state conditioning, a physical local detector or 3+1 gravity dynamics. Its conditional source is a commuting positive observable in the declared vacuum and finite H8 output model.

## Dependencies and review

- [QG-H2](../native-lmd-joint-response/THEOREM.md): physical-source posterior given the noisy configuration outcome.
- [QG-H8](../native-lmd-probe-dilation/THEOREM.md): balanced commuting output PVM and Gaussian vacuum law.
- [QG-H10](../native-lmd-probe-source-feedback/THEOREM.md): exact postinteraction Wick-source feedback.
- [LMD source](../native-logarithmic-material-density/THEOREM.md): positive Wick source and \(L^2\) limit.

Check separately the pre-source \(u_N/2\) posterior variance and the post-source \(u_N/\sqrt2\) rotation. Conditioning the pre-source on the noncommuting full \(v_N\) record is not asserted.
