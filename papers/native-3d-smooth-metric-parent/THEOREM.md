# QG-H17 — Coherent source and conjugate parent on smooth 3D metrics

8 December 2026. Carry H14's credited countable coherent detector through the smooth and intrinsically curved metric family of H15/H16. The result uses spectral frames only as coordinates: transported frames and any orthogonal changes within degenerate eigenspaces give the same underlying chart-indexed POVM after relabelling. Its noisy Wick output has H16's positive source as its first-moment form. This is a selected mathematical detector, not a local apparatus or a 3+1 quantum-gravity dynamics.

## 1. Spectral common parent and generalized conjugate

Let \(q\) be any smooth unit-volume metric on \(M=\mathbb T^3\), \(0<h<1/2\), and choose a real orthonormal basis \(\phi_j\) of \(L^2(dV_q)\) with \(-\Delta_q\phi_j=\Lambda_j\phi_j\). Set \(\lambda_j=(1+\Lambda_j)^{-3/2}\); the physical field is \(s=\sum_j s_j\phi_j\) with independent \(s_j\sim N(0,h\lambda_j)\). On the finite Hermite cylinder core of \(\mathcal H_{q,h}=L^2(\mu_{q,h})\), the Cameron–Martin shifts give Stone generators
\[
D_j=i h\partial_{s_j}-\frac{i s_j}{2\lambda_j},
\quad S_j=s_j.                                      \tag{H17.1}
\]
The closed \(D(k)\) for a smooth real \(k\) is defined by the shift group, not by an unproved infinite sum on a common operator domain. Its quadratic form scale is \(\langle k,C_q^{-1}k\rangle_{L_q^2}<\infty\).

Let \(\kappa_{q,h}\) be the product law of independent
\[
u_j\sim N(0,2h\lambda_j),\quad
v_j\sim N(0,h/(2\lambda_j)),\quad
\zeta_j=\frac{u_j}{2\sqrt{h\lambda_j}}
          +i\sqrt{\frac{\lambda_j}{h}}v_j.       \tag{H17.2}
\]
The \(\zeta_j\) are standard circular complex Gaussians. For normalized finite-multi-index Hermites \(H_\alpha\), define
\[
W_qH_\alpha=\prod_j\frac{\zeta_j^{\alpha_j}}{\sqrt{\alpha_j!}},
\qquad E_q(A)=W_q^*1_AW_q.                         \tag{H17.3}
\]

**H17-T1.** \(W_q\) extends isometrically, and \(E_q\) is a normalized countably additive POVM on the countable \((u,v)\) outcome cylinder sigma algebra. Every finite-dimensional marginal is H14's coherent parent in that spectral frame. On an arbitrary normal input, the configuration marginal can be coupled as \(u=s+\xi\), \(\xi\sim\mu_{q,h}\) independent of the input configuration law. For each smooth \(k\), the generalized conjugate marginal \(v(k)\) is the spectral distribution of \(D(k)\) convolved with \(N(0,\frac h4\langle k,C_q^{-1}k\rangle)\). The \(v\) labels define a random distribution on smooth tests; they are not a pointwise tensor momentum.

*Proof.* The finite Hermite-to-complex-Gaussian map is H14's coherent construction, whose circular moments make (H17.3) an isometry. Finite marginals are consistent under integrating unused coordinates. Their countable isometry yields a POVM by compression of a multiplication PVM. The one-mode physical convolution formulas tensorize for finite collections. A smooth \(k\) has \(\sum_j k_j^2/\lambda_j<\infty\), so the dual Gaussian variance is finite; spectral shift groups provide the closed generator and the cylinder characteristic functions extend to \(k\). No point evaluation of \(v\) is used. \(\square\)

## 2. H17-T2: curved source first-moment calibration

The vacuum configuration outcome has covariance \(2hC_q\). With the **variable** diagonal \(K_{q,\epsilon}(x,x)\) of H16, set
\[
\widehat M_{q,h,\epsilon}(u,dx)
 =\exp\!\left[u_\epsilon(x)-hK_{q,\epsilon}(x,x)\right]dV_q(x).
                                                        \tag{H17.4}
\]
H16's logarithmic bound at parameter \(2h\) shows its bounded continuous windows converge in \(L^2(\kappa_{q,h})\) to a finite positive raw measure \(\widehat M_{q,h}\). For the configuration coupling \(u=s+\xi\), independent \(\xi\) has variance \(hK_{q,\epsilon}(x,x)\); therefore
\[
\mathbb E_\xi[\widehat M_{q,h,\epsilon}(s+\xi,dx)\mid s]
 =e^{s_\epsilon(x)-\frac h2K_{q,\epsilon}(x,x)}dV_q(x)
 =M_{q,h,\epsilon}(s,dx).                         \tag{H17.5}
\]
Conditional-expectation contraction gives the limit identity
\[
\boxed{\mathbb E_\xi[\widehat M_{q,h}(s,w)\mid s]
       =M_{q,h}(s,w).}                            \tag{H17.6}
\]
For \(w\ge0\), every normal input \(\psi\) satisfies equality of positive first-moment forms (possibly infinite):
\[
\int\widehat M_{q,h}(u,w)|W_q\psi(u,v)|^2d\kappa_{q,h}
 =\int M_{q,h}(s,w)|\psi(s)|^2d\mu_{q,h}.
                                                        \tag{H17.7}
\]
Consequently the outcome mean form is precisely H16's maximal positive multiplication source \(J_{q,h}(w)\). The noisy outcome measure is not its sharp PVM.

*Proof.* H16-T1 applies to \(2h<1\), which is safely within its \(L^2\) range. The Gaussian moment at each \(x\) proves (H17.5); the two \(L^2\) limits and conditional-expectation contraction prove (H17.6) under the vacuum product. The coherent configuration marginal of H17-T1 supplies the same conditional identity under every input law absolutely continuous with respect to the reference outcome law. Positivity and Tonelli extend it to the first-moment form, including unbounded values and the maximal form domain. \(\square\)

## 3. H17-T3: smooth chart transport and spectral-frame independence

Let \(f:M\to M\) be a smooth orientation-preserving diffeomorphism, \(q'=f^*q\), and \(P_f\) the H15 scalar pullback. On smooth test functions define the dual outcome map by
\[
R_f(u,v)=(P_fu,v'),\qquad v'(k')=v(P_f^{-1}k').
                                                        \tag{H17.8}
\]
Choose the transported eigenframe \(\phi'_j=P_f\phi_j\). It has the same eigenvalues and mode normalizations, so the Gaussian reference law and coherent isometry intertwine. In particular,
\[
(R_f)_*\kappa_{q,h}=\kappa_{q',h},\qquad
\boxed{E_{q'}(A)=\mathcal U_f^q
 E_q(R_f^{-1}A)(\mathcal U_f^q)^*.}              \tag{H17.9}
\]
If one independently picks another real eigenframe in the target, it differs within each finite-dimensional eigenspace by an orthogonal transformation. The corresponding outcome relabelling acts on \(u\) and \(v\) with the same orthogonal block; the coherent map is equivariant on the symmetric Hermite chaoses, so (H17.9) is independent of this coordinate choice. This is a **family of equivalent charts**, not one invariant physical detector.

Heat operators commute with \(P_f\), and both \(K_{q,\epsilon}(x,x)\) and \(dV_q\) pull back. Thus the raw source outcomes satisfy
\[
\widehat M_{q',h}(w;P_fu)
 =\widehat M_{q,h}(w\circ f^{-1};u),             \tag{H17.10}
\]
and (H17.7) transports together with H16's physical source. The exact identity covers connected nonlinear shears and intrinsically curved seeds. It does not imply that the metric has quantum motion.

*Proof.* The smooth isometry \(f:(M,q')\to(M,q)\) carries the real Laplace spectral decomposition and the configuration and conjugate covariance scales. The finite coherent maps intertwine in transported frames; continuity and countable cylinder density extend the identity. For another eigenframe, orthogonal invariance of real Gaussian reference laws and the Hermite generating functions proves the blockwise equivariance, then the countable limit. The pullback identities in H16-T2 prove (H17.10) first at finite heat cutoff and then in \(L^2\). \(\square\)

## 4. Boundary and next obligation

H15–H17 give a smooth metric-labelled Gaussian field, positive scalar source and one source-calibrated conjugate detector with exact passive diffeomorphism covariance. They do not construct a quantum state over metrics, a metric momentum, stress-energy, local matter–geometry backreaction, a finite resource apparatus or Hamiltonian/momentum constraints in 3+1 dimensions. The next decisive gate is a **joint metric–field state and a nontrivial constraint/source law**, with domain and anomaly control; passive coordinate covariance alone cannot select it.

## Dependencies and credit

- [QG-H15](../native-3d-smooth-metric-fibers/THEOREM.md) and [H16](../native-3d-smooth-wick-source/THEOREM.md): smooth Gaussian family, positive source and heat-kernel pullback.
- [QG-H14](../native-3d-metric-common-parent/THEOREM.md): credited coherent construction and flat metric calibration.
- [LMD common parent](../native-lmd-common-parent/THEOREM.md): original countable coherent-POVM method in the repository.

Review the dual-label test space, frame rotation in degenerate eigenspaces, variable Wick diagonal and source first-moment domain. This is a written analytic extension with finite checks, not experimental quantum gravity.
