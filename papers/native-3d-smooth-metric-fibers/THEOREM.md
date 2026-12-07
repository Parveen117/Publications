# QG-H15 — Gaussian field fibers over smooth 3D metrics

8 December 2026. Extend QG-H12's flat-metric \(SL(3,\mathbb Z)\) family to smooth, nonconstant unit-volume metrics and **all smooth orientation-preserving diffeomorphisms** of the three-torus. The construction is spectral and exact across fibers. The metric is still an external label; no local gravitational constraints or metric quantum state are derived.

## 1. Spectral Gaussian distribution over a smooth metric

Let \(M=\mathbb T^3\), and let \(\mathcal G\) be the smooth Riemannian metrics \(q\) with total volume \(\operatorname{Vol}_q(M)=1\). Put \(L_q^2=L^2(M,dV_q)\) and
\[
C_q=(1-\Delta_q)^{-3/2}.                       \tag{H15.1}
\]
The constant mode has eigenvalue one. For \(h>0\), define the centered Gaussian generalized scalar field \(s_q\) with covariance \(hC_q\). In an orthonormal real Laplace eigenbasis \(\phi_j\), with \(-\Delta_q\phi_j=\Lambda_j\phi_j\), this means
\[
s_q=\sum_{j\ge0}\sqrt h\,(1+\Lambda_j)^{-3/4}
                    \xi_j\phi_j,\quad \xi_j\sim N(0,1)
\quad\hbox{independently}.                             \tag{H15.2}
\]
Its law \(\mu_{q,h}\) is independent of eigenbasis choices within degenerate eigenspaces. For every \(\delta>0\), it is a countably additive Gaussian probability law on \(H_q^{-\delta}\), the spectral Sobolev distribution space:
\[
\mathbb E\|s_q\|_{H_q^{-\delta}}^2
 =h\operatorname{Tr}(1-\Delta_q)^{-3/2-\delta}<\infty.
                                                        \tag{H15.3}
\]
For clarity, the trace finiteness follows directly from the compact three-dimensional short-time heat-trace estimate \(\operatorname{Tr}e^{t\Delta_q}=O_q(t^{-3/2})\): the Gamma representation of the trace has near-zero integrand \(O(t^{\delta-1})\). No pointwise field is asserted.

## 2. H15-T1: exact smooth-diffeomorphism fiber covariance

For a smooth orientation-preserving diffeomorphism \(f:M\to M\), let \(q'=f^*q\). On smooth scalar functions write \(P_f\phi=\phi\circ f\), and extend this pullback by duality to distributions. Then
\[
P_f:L_q^2\longrightarrow L_{q'}^2\quad\hbox{is unitary},
\qquad
\Delta_{q'}P_f=P_f\Delta_q.                       \tag{H15.4}
\]
It follows by spectral functional calculus that \(C_{q'}P_f=P_fC_q\), and \(P_f\) extends unitarily between the corresponding \(H^{-\delta}\) spaces. Consequently
\[
\boxed{(P_f)_*\mu_{q,h}=\mu_{f^*q,h}.}          \tag{H15.5}
\]
The induced map
\[
(\mathcal U_f^q\psi)(s')=\psi(P_f^{-1}s'),
\quad \mathcal U_f^q:L^2(\mu_{q,h})
             \longrightarrow L^2(\mu_{f^*q,h})       \tag{H15.6}
\]
is unitary. If \(g\) acts next, the arrows compose without a cocycle:
\[
\mathcal U_g^{f^*q}\mathcal U_f^q
 =\mathcal U_{f\circ g}^q,
\quad g^*(f^*q)=(f\circ g)^*q.                    \tag{H15.7}
\]

*Proof.* The volume identity \(dV_{f^*q}=f^*dV_q\) proves the first unitarity in (H15.4). The Laplace–Beltrami operator is natural under an isometry \(f:(M,f^*q)\to(M,q)\), giving the intertwining on smooth functions and then on closed domains. Functional calculus and (H15.3) carry it to distributions. Every finite Gaussian linear-functional law transforms with covariance \(hC_{q'}\); Gaussian uniqueness gives (H15.5). Change variables in the field probability law for (H15.6); the pullback and metric composition identities prove (H15.7). \(\square\)

## 3. H15-T2: a connected nonlinear shear leaves the constant-coefficient chart

The continuous family
\[
f_\tau(x_1,x_2,x_3)
 =(x_1+\tau\sin(2\pi x_2),x_2,x_3)\pmod1,
\qquad \tau\in\mathbb R                          \tag{H15.8}
\]
is a smooth volume-preserving diffeomorphism isotopic to the identity. Starting at the flat metric \(I\), the pulled metric \(q_\tau=f_\tau^*I\) is nonconstant for \(\tau\ne0\), with
\[
a(x_2)=2\pi\tau\cos(2\pi x_2),\qquad
q_\tau=\begin{pmatrix}1&a&0\\a&1+a^2&0\\0&0&1\end{pmatrix},
\quad\det q_\tau=1.                              \tag{H15.9}
\]
For the selected test \(\phi(y)=e^{2\pi i y_1}\), set \(\psi=\phi\circ f_\tau\). An explicit check of (H15.4) is
\[
q_\tau^{-1}\nabla\psi
 =2\pi i\psi(1,0,0),\qquad
\Delta_{q_\tau}\psi
 =-(2\pi)^2\psi
 =(\Delta_I\phi)\circ f_\tau.                 \tag{H15.10}
\]
Thus the family handles nonconstant metric **components** reached by a *continuous* material flow, which H12's discrete constant-coefficient lattice-orbit statement did not cover. The metric \(q_\tau\) remains intrinsically flat because it is a pullback of \(I\); varying components alone do not establish curvature. It is still an inter-fiber law; no Stone generator on one fixed Gaussian Hilbert space follows.

For an intrinsically curved seed, take \(\kappa>0\), \(u_\kappa(x)=\kappa\cos(2\pi x_1)\), \(V_\kappa=\int_M e^{3u_\kappa}dx\), and
\[
q_\kappa=V_\kappa^{-2/3}e^{2u_\kappa}I,
\qquad \operatorname{Vol}_{q_\kappa}(M)=1.       \tag{H15.11}
\]
The three-dimensional conformal scalar-curvature identity gives
\[
R(q_\kappa)=V_\kappa^{2/3}e^{-2u_\kappa}
\left[-4\Delta_Iu_\kappa-2|\nabla_Iu_\kappa|^2\right].
                                                        \tag{H15.12}
\]
At \(x_1=0\) this is positive and at \(x_1=1/2\) negative, so the metric is genuinely curved. The same \(f_\tau\) produces \(f_\tau^*q_\kappa\), and (H15.5) holds for this curved, continuously transported family as well. Pullback preserves its curvature as a scalar composition and does not generate a new dynamics.

## 4. Boundary and next obligation

H15 closes an exact smooth-diffeomorphism **Gaussian Hilbert-field family** on all smooth unit-volume metrics. It does not identify metrics at distinct fibers as one background, put a probability measure on \(\mathcal G\), define a quantum metric momentum, source, stress-energy or gravitational constraint on a joint metric–field space. H13/H14's positive source and detector are proved only for constant flat metrics; their extension to nonconstant \(q\) requires heat-kernel normalization, measure convergence and domain checks rather than an automatic claim here.

The next concrete gate is to carry the positive Wick source and its first-moment detector calibration through the smooth metric family, then supply metric dynamics/constraints independently.

## Dependencies and credit

- [QG-H12](../native-3d-metric-gaussian-fibers/THEOREM.md): flat metric Gaussian fibers and fixed-fiber singularity distinction.
- [QG-H13](../native-3d-metric-wick-source/THEOREM.md) and [QG-H14](../native-3d-metric-common-parent/THEOREM.md): flat source and detector, not imported to nonconstant metrics.
- Zachary A. Gelbaum, [*Fractional Brownian Fields over Manifolds*](https://doi.org/10.1090/S0002-9947-2014-06106-0), Trans. Amer. Math. Soc. 366 (2014): primary spectral/heat-kernel Gaussian-field precedent. H15's covariance groupoid and nonlinear shear check are explicit.

Review the pullback orientation and composition, volume measure in the Laplacian, trace bound at \(\delta>0\), and the distinction between a smooth metric label and a quantum gravitational degree of freedom. Written analytic result.
