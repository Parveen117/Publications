# QG-H20 — Metric-sector Gaussian affinity and ideal field posterior

8 December 2026. Quantify H19's conformal equivalence and anisotropic singularity as a full-field statistical comparison. An explicit finite-cylinder likelihood martingale yields a positive convergent Hellinger affinity between conformal Gaussian metric sectors. The same two-sector prior from H18 has a strictly interior posterior for equivalent metrics, while singular nonconformal sectors admit ideal full-field discrimination. H17's vacuum noisy configuration law has the **same** affinity because both metric laws are scaled by the same factor two. This is an idealized infinite-record theorem, not a finite detector or gravitational dynamics.

## 1. H20-T1: likelihood and positive conformal overlap

Fix two smooth conformal unit-volume metrics \(q,q'\) on \(M=\mathbb T^3\), the same \(h>0\), and H19's common scalar-distribution identification. Choose \(\delta>0\) and identify the laws on the separable Hilbert space \(H^{-\delta}\). After whitening the \(q\) covariance, H19 gives a positive bounded invertible relative covariance
\[
T=B_q^{-1/2}B_{q'}B_q^{-1/2}=I+K,
\qquad K=K^*\in\mathcal S_2.                \tag{H20.1}
\]
The Sobolev embedding conjugations are implicit here. Explicitly, if \(J=(1-\Delta_I)^{-\delta/2}\) and \(C_q=JB_qJ\) is the trace-class covariance on \(L^2(dx)\) **without the common factor \(h\)**, the polar factor \(C_q^{-1/2}JB_q^{1/2}\) extends to a unitary. It conjugates the relative covariance on the embedded Hilbert space to \(T\), so its spectrum and Hilbert–Schmidt class are the same. Let \(\lambda_j>0\) be the eigenvalues of \(T\) on an orthonormal basis of the nontrivial compact perturbation, adding \(\lambda_j=1\) on its kernel. Thus \(\sum_j(\lambda_j-1)^2<\infty\) and \(0<c\le\lambda_j\le C\). The whitened cylinder coordinates \(Z_j\) are independent \(N(0,1)\) under \(\mu_{q,h}\), and independent \(N(0,\lambda_j)\) under \(\mu_{q',h}\). For their first \(N\) records, the likelihood of \(q'\) relative to \(q\) is
\[
L_N(Z)=\prod_{j=1}^N \lambda_j^{-1/2}
   \exp\!\left[\frac12(1-\lambda_j^{-1})Z_j^2\right].
                                                        \tag{H20.2}
\]

**H20-T1.** The \(L_N\) form a mean-one positive martingale and converge in \(L^1(\mu_{q,h})\) to \(L=d\mu_{q',h}/d\mu_{q,h}>0\) almost surely. Their Hellinger affinities converge to the strictly positive value
\[
\boxed{\mathcal A(q,q')
 =\int\sqrt{d\mu_{q,h}\,d\mu_{q',h}}
 =\prod_{j=1}^\infty
    \left(\frac{2\sqrt{\lambda_j}}{1+\lambda_j}\right)^{1/2}>0.}
                                                        \tag{H20.3}
\]
The product is independent of the whitening basis and of the common scale \(h\). It equals \(1\) only if the Gaussian laws coincide.

*Proof.* One-dimensional Gaussian density division gives (H20.2), with \(\mathbb E_qL_N=1\) and martingale consistency. Choose \(p>1\) sufficiently close to one so that \(1-p(1-1/\lambda_j)>0\) uniformly for all \(j\). Then
\[
\mathbb E_q L_N^p
 =\prod_{j=1}^N\lambda_j^{-p/2}
    [1-p(1-\lambda_j^{-1})]^{-1/2}.              \tag{H20.4}
\]
The logarithm of each factor has no linear term at \(\lambda_j=1\) and is \(O_p((\lambda_j-1)^2)\). Its sum is bounded by the Hilbert–Schmidt condition, so the martingale is uniformly integrable and converges in \(L^1\). The inverse comparison is identical with eigenvalues \(1/\lambda_j\), hence the limit is positive and identifies the full Gaussian RN density from its cylinders. Integrating \(\sqrt{L_N}\) in each mode gives the factors in (H20.3); \(L^1\) convergence gives \(\sqrt{L_N}\to\sqrt L\) in \(L^2\). The product is positive because its logarithmic terms are \(O((\lambda_j-1)^2)\), and each factor is at most one, with equality only at \(\lambda_j=1\). \(\square\)

## 2. H20-T2: metric posterior and the singular boundary

Give \(q\) prior weight \(1-p\) and \(q'\) weight \(p\), \(0<p<1\), as in H18. Given an ideal complete scalar-field configuration \(s\), Bayes' rule and (H20.2) give the finite and limiting posteriors
\[
\pi_N(q'\mid Z_1,\ldots,Z_N)
 =\frac{pL_N}{1-p+pL_N},
\qquad
\boxed{\pi(q'\mid s)=\frac{pL(s)}{1-p+pL(s)}\in(0,1)}
                                                        \tag{H20.5}
\]
almost surely under the mixed law for conformal metrics. There is no zero-error one-sample classification of these two equivalent probability laws, even from the ideal entire field.

For smooth **nonconformal** metrics, H19 gives \(\mu_{q,h}\perp\mu_{q',h}\). A measurable set \(A\) then has \(\mu_{q,h}(A)=1\), \(\mu_{q',h}(A)=0\). Its indicator separates the two ideal complete-field laws with zero error and the posterior is almost surely \(0\) or \(1\). Every finite collection of nondegenerate linear Gaussian probes still has equivalent finite-dimensional laws; the perfect distinction belongs to the infinite record, not a finite local device.

*Proof.* The joint law is H18's two-sector prior. Divide its two likelihood terms to obtain (H20.5); equivalence makes \(0<L<\infty\) almost surely. Orthogonality supplies \(A\) in the nonconformal case. Positive finite covariance matrices make finite-dimensional Gaussian laws mutually absolutely continuous, including repeated or redundant probes after restriction to their common linear span. \(\square\)

## 3. H20-T3: what H17's selected noisy configuration changes

Under each **vacuum** metric fiber, H17's full configuration outcome \(u=s+\xi\) has centered law \(\widehat\mu_{q,h}=N(0,2hC_q)\). Its relative covariance for any two metric labels is still \(T\), since the common factor two cancels. The invertible rescaling \(u\mapsto u/\sqrt2\) transports both vacuum outcome laws simultaneously to the corresponding physical Gaussian laws. Consequently
\[
\boxed{\mathcal A(\widehat\mu_{q,h},\widehat\mu_{q',h})
       =\mathcal A(\mu_{q,h},\mu_{q',h}),}       \tag{H20.6}
\]
and the conformal versus nonconformal classification persists for the complete noisy configuration record. This equality concerns the chosen metric-matched Gaussian vacuum noise and the full configuration law; it says nothing about finite resources, nonvacuum states, the joint \(v\) record or physical measurement backreaction.

## 4. Boundary and credit

H20 makes H19's probability seam quantitative and operational in an ideal complete-field comparison. It does not turn conformal changes into gauge equivalence, select H18's cross-sector Hamiltonian, or construct metric momentum, stress-energy and 3+1 constraints. The RN density is a statistical comparison, not a gravitational amplitude or a measured likelihood from hardware.

- [QG-H19](../native-3d-conformal-gaussian-sectors/THEOREM.md): equivalence/singularity classification and relative Hilbert–Schmidt operator.
- [QG-H18](../native-two-geometry-source-sectors/THEOREM.md): two-sector metric prior and source observable.
- [QG-H17](../native-3d-smooth-metric-parent/THEOREM.md): selected vacuum noisy configuration law.
- [Bolin and Kirchner, *Equivalence of measures and asymptotically optimal linear prediction*](https://repository.kaust.edu.sa/server/api/core/bitstreams/f4058dc8-042a-42f7-9dd0-574049b1f445/content): credited Gaussian equivalence and Feldman–Hájek setting.

Review the infinite-dimensional whitening cylinders, \(L^p\) bound, product normalization and distinction between a complete field record and finite probes. Written probabilistic deduction, not a hardware result.
