# QG-H14 — One noisy parent for the flat 3D source and conjugate labels

8 December 2026. A countable coherent POVM on QG-H12/H13's selected flat three-torus Hilbert fibers. The coherent-state construction is established and credited to the earlier LMD common parent; here its covariance, Wick calibration and shear orientation are checked for the three-dimensional metric-indexed source. This is a mathematical joint detector, not a local gravitational apparatus.

## 1. One parent per metric fiber

Fix a constant unit-volume metric \(q\), \(0<h<1/2\), and H12's real Fourier modes \(j=0,(k,c),(k,s)\) with \(k\) in a positive half-lattice. Let \(\lambda_j=\lambda_q(k)\) for each sine/cosine pair and \(\lambda_0=1\). On \(\mathcal H_{q,h}=L^2(\mu_{q,h})\) write \(S_j=s_j\) and let \(D_j=i h\partial_{s_j}-i s_j/(2\lambda_j)\) be the Cameron–Martin Stone generator on its finite Hermite core. Its closed realization is specified by the shift unitary group.

Define the countable product reference law \(\kappa_{q,h}\) by independent real labels
\[
u_j\sim N(0,2h\lambda_j),\qquad
v_j\sim N(0,h/(2\lambda_j)),\qquad
\zeta_j=\frac{u_j}{2\sqrt{h\lambda_j}}
       +i\sqrt{\frac{\lambda_j}{h}}v_j.             \tag{H14.1}
\]
The \(\zeta_j\) are independent standard circular complex Gaussians. For normalized finite-multi-index Hermites \(H_\alpha\), set
\[
W_qH_\alpha=\prod_j\zeta_j^{\alpha_j}/\sqrt{\alpha_j!},
\qquad E_q(A)=W_q^*1_AW_q.                         \tag{H14.2}
\]

**H14-T1 (one countable selected parent).** \(W_q\) extends to an isometry and \(E_q\) is a normalized countably additive POVM. Every finite set of outcome modes has exactly its tensor coherent marginal, with identity on unselected system modes. Under the vacuum its full reference/outcome law is \(\kappa_{q,h}\). The \(u\) marginal on an arbitrary normal state has a coupling \(u=s+\xi\), where \(s\) has the state's configuration law and \(\xi\sim\mu_{q,h}\) independently. For each smooth Cameron–Martin direction \(k\), the \(v(k)\) marginal is the physical Stone \(D_q(k)\) spectral law convolved with independent
\[
N\!\left(0,\frac h4\langle k,C_q^{-1}k\rangle\right).
                                                        \tag{H14.3}
\]
The outcome \(v\) is a generalized dual Gaussian distribution, not a pointwise momentum field.

*Proof.* Circular Gaussian moments give \(\mathbb E_{\kappa}\zeta^\alpha\overline\zeta^{\beta}=\delta_{\alpha\beta}\alpha!\), hence isometry and the POVM properties. Integrating unused reference coordinates gives consistent finite coherent marginals. In one mode the configuration marginal is sharp \(S_j\) plus \(N(0,h\lambda_j)\), and the conjugate marginal is spectral \(D_j\) plus \(N(0,h/(4\lambda_j))\), by the same coherent overlap calculation as the credited LMD parent. Tensoring and uniqueness of countable cylinder laws give the full claims. Smooth \(k\) lies in the Cameron–Martin space of \(C_q\), so the dual covariance sum in (H14.3) is finite. \(\square\)

## 2. H14-T2: calibrated 3D density first moment

Under \(\kappa_{q,h}\), the noisy configuration \(u\) has covariance \(2hC_q\). Smooth by \(u_\epsilon=e^{\epsilon\Delta_q/2}u\), and define
\[
\widehat M_{q,h,\epsilon}(u,dx)
 =\exp[u_\epsilon(x)-hK_{q,\epsilon}(0)]dV_q(x).
                                                        \tag{H14.4}
\]
H13's heat bound with parameter \(2h\) gives a finite positive \(L^2(\kappa_{q,h})\) limit \(\widehat M_{q,h}\) for \(0<h<1/2\). Every normal-state outcome law is absolutely continuous with respect to \(\kappa_{q,h}\), so this measure exists almost surely for its outcomes, though reference \(L^2\) moments do not automatically transfer to every state.

For the configuration marginal coupling \(u=s+\xi\), independent \(\xi\sim\mu_{q,h}\) obeys
\[
\mathbb E_\xi\widehat M_{q,h,\epsilon}(s+\xi,dx)
 =\exp[s_\epsilon(x)-\tfrac h2K_{q,\epsilon}(0)]dV_q(x)
 =M_{q,h,\epsilon}(s,dx).                         \tag{H14.5}
\]
Conditional-expectation contraction and H13's \(L^2\) limit give the exact positive-source calibration
\[
\boxed{\mathbb E_\xi[\widehat M_{q,h}(s,w)\mid s]
         =M_{q,h}(s,w).}                            \tag{H14.6}
\]
For bounded \(w\ge0\) and any normal input \(\psi\), positivity and Tonelli extend this to equality of positive first-moment forms, allowing infinite values:
\[
\int\widehat M_{q,h}(w)|W_q\psi|^2d\kappa_{q,h}
 =\int M_{q,h}(w)|\psi|^2d\mu_{q,h}.
                                                        \tag{H14.7}
\]
Thus the mean operator of the noisy source outcome is H13's actual \(J_{q,h}(w)\), on the corresponding positive form domain. The noisy density POVM is not the sharp spectral measure of \(J_{q,h}\).

*Proof.* At finite \(\epsilon\), the probe field \(\xi_\epsilon(x)\) has variance \(hK_{q,\epsilon}(0)\). Its Gaussian exponential moment cancels half the subtraction in (H14.4), proving (H14.5). Both physical and raw smeared measures converge in \(L^2\) for the declared range. Conditional expectation is an \(L^2\) contraction, yielding (H14.6) first under the product vacuum. The configuration-marginal coupling gives (H14.7) for arbitrary state weights by positivity/Tonelli and the almost-sure conditional identity. \(\square\)

## 3. H14-T3: shear covariance of the full parent and source

For \(B\in SL(3,\mathbb Z)\), put \(q'=B^TqB\) and use H12's field unitary \(\mathcal U_B^q\). Define on the whole outcome
\[
R_B(u,v)=(P_Bu,v^B),\qquad
v^B(k)=v(P_B^{-1}k).                             \tag{H14.8}
\]
The reference law obeys \((R_B)_*\kappa_{q,h}=\kappa_{q',h}\): the Fourier map permutes real mode pairs and their covariance eigenvalues exactly, with a possible sine sign flip when the selected positive half-lattice orientation reverses. The coherent isometries intertwine with this relabelling, so
\[
\boxed{E_{q'}(A)=\mathcal U_B^q
    E_q(R_B^{-1}A)(\mathcal U_B^q)^*.}            \tag{H14.9}
\]
The source outcome also transports as \(\widehat M_{q',h}(w;P_Bu)
=\widehat M_{q,h}(w\circ f_B^{-1};u)\), with the same orientation as H13. The conjugate noise covariance uses \(C_{q'}^{-1}\), and (H14.7) remains source-calibrated in every fiber. This is a chart-indexed *family* of parents, not invariance of one fixed detector.

*Proof.* For \(k'=B^Tk\), \(\lambda_{q'}(k')=\lambda_q(k)\). The chosen real Fourier bases transform by signed permutations (a reversed half-lattice orientation changes the sine sign), preserving their Gaussian normalizations. The same signed permutation acts on the conjugate labels, so the Hermite-to-\(\zeta\) isometry intertwines on cylinders and then by density, proving (H14.9). The dual covariance is the inverse quadratic form under \(P_B\). Apply H13's heat/source transport with parameter \(2h\) to the raw measure and with \(h\) to the physical source. \(\square\)

## 4. Physical boundary

The selected 3D source and detector coexist in one mathematical countable parent and have exact first-moment calibration across flat metric fibers. This does not supply an unreduced first-class gravitational system, a quantum metric, stress-energy law, local matter coupling, finite physical apparatus, clock, or autonomous 3+1 dynamics. The analogue of H8's matched-probe ideal dilation can be written modewise, but no local 3D hardware follows from the POVM construction.

## Dependencies and credit

- [QG-H12](../native-3d-metric-gaussian-fibers/THEOREM.md): metric-indexed Gaussian field fibers and Fourier shear orientation.
- [QG-H13](../native-3d-metric-wick-source/THEOREM.md): positive source, heat-kernel bound and source transport.
- [LMD common parent](../native-lmd-common-parent/THEOREM.md): credited coherent isometry, spectral-plus-Gaussian marginals and conditional Wick calibration in one spatial dimension.

Review the dual-label test space, \(v\) covariance, raw \(2h\) versus physical \(h\) Wick subtraction, and the inverse-window transport. Written analytic adaptation, not experimental certification.
