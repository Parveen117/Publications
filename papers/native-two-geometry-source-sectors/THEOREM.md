# QG-H18 — Two curved/flat metric sectors and source underdetermination

8 December 2026. Assemble H15–H17 into a minimal joint metric–field kinematic system with one flat and one intrinsically curved three-geometry. Its positive source has an exact metric–reading correlation. A separate two-sector Hamiltonian control proves that all preceding fiber covariance and detector calibration still leave the metric transition law unselected. This is a deliberately finite metric register, not a derivation of Einstein dynamics or 3+1 constraints.

## 1. A non-isometric metric pair and joint state

On \(M=\mathbb T^3\), take \(q_0=I\), and for a selected \(\kappa>0\) let
\[
u_\kappa(x)=\kappa\cos(2\pi x_1),\quad
V_\kappa=\int_M e^{3u_\kappa}dx,\quad
q_\kappa=V_\kappa^{-2/3}e^{2u_\kappa}I.
                                                        \tag{H18.1}
\]
Both metrics have total volume one. H15's curvature formula gives \(R(q_\kappa)(0)>0\) and \(R(q_\kappa)(1/2)<0\), whereas \(R(q_0)=0\), so they are not related by a diffeomorphism. Let \(\mathcal H_j=L^2(\mu_{q_j,h})\), \(0<h<1/2\), and form
\[
\mathcal H=\mathcal H_0\oplus\mathcal H_\kappa,
\quad Q=0\oplus I,
\quad \Psi_p=\sqrt{1-p}\,1_0\oplus\sqrt p\,1_\kappa,
\quad 0<p<1.                                        \tag{H18.2}
\]
This is a normalized direct-sum state with a two-valued metric register. On the algebra of sector-diagonal observables, it induces the explicit joint probability
\[
\Pi_p(dq,ds)=(1-p)\delta_{q_0}(dq)\mu_{q_0,h}(ds)
                  +p\delta_{q_\kappa}(dq)\mu_{q_\kappa,h}(ds).
                                                        \tag{H18.3}
\]
H16's positive source is \(J(w)=J_{q_0,h}(w)\oplus J_{q_\kappa,h}(w)\). H17's parent is the sector-diagonal POVM \(E(A_0,A_\kappa)=E_{q_0}(A_0)\oplus E_{q_\kappa}(A_\kappa)\), including a metric-label outcome if desired. These are well defined as direct sums; no identification of singular or inequivalent field measures is assumed.

## 2. H18-T1: an exact curved-metric source correlation

Use the nonnegative window \(w(x)=1+\cos(2\pi x_1)\). The H16 source and H17 raw calibrated reading have equal first moments in each vacuum sector:
\[
m_0=\int_Mw\,dV_{q_0}=1,
\quad m_\kappa=\int_Mw\,dV_{q_\kappa}=1+d_\kappa,
\quad d_\kappa=\frac{\int_0^1\cos(2\pi x)e^{3\kappa\cos(2\pi x)}dx}
                      {\int_0^1e^{3\kappa\cos(2\pi x)}dx}>0.
                                                        \tag{H18.4}
\]
The strict inequality follows by pairing \(x\) with \(x+1/2\): the paired numerator is \(2\cos(2\pi x)\sinh(3\kappa\cos(2\pi x))\ge0\), positive off its zero set. With \(\Psi_p\),
\[
\boxed{\operatorname{Cov}_{\Psi_p}(Q,J(w))
       =p(1-p)d_\kappa>0.}                         \tag{H18.5}
\]
The same covariance holds for the joint metric-label and H17 noisy source outcome, because its conditional first moment is \(J(w)\). Here covariance uses the finite second moment of each source; the metric projector is bounded. This is a specified kinematic metric–source correlation, not measured evidence or a gravitational field equation. For small \(\kappa\), \(d_\kappa=3\kappa/2+O(\kappa^3)\).

*Proof.* Curvature and volume follow from H15. H16's mean formula gives (H18.4). Equation (H18.3) yields \(\mathbb E Q=p\), \(\mathbb E J(w)=1+pd_\kappa\), \(\mathbb E QJ(w)=p(1+d_\kappa)\); subtraction proves (H18.5). H17's first-moment form applies in each sector and preserves the same joint first moment. The Taylor expansion follows by expanding numerator and denominator, using \(\int_0^1\cos^2(2\pi x)dx=1/2\) and oddness of the next numerator term. \(\square\)

## 3. H18-T2: identical kinematics permit incompatible metric transition laws

The Hilbert spaces \(\mathcal H_0\) and \(\mathcal H_\kappa\) are separable infinite-dimensional. Choose **an additional arbitrary** unitary \(W:\mathcal H_0\to\mathcal H_\kappa\) with \(W1_0=1_\kappa\). For any \(\Omega\ge0\), define the bounded self-adjoint operator
\[
H_\Omega=\Omega\begin{pmatrix}0&W^*\\W&0\end{pmatrix},
\qquad H_\Omega^2=\Omega^2 I.                     \tag{H18.6}
\]
From \(\Psi_0=1_0\oplus0\), its unitary evolution gives
\[
e^{-itH_\Omega}\Psi_0
 =\cos(\Omega t)1_0\oplus[-i\sin(\Omega t)1_\kappa],
\quad \mathbb P(Q=1;t)=\sin^2(\Omega t),
\quad \langle J(w)\rangle_t=1+d_\kappa\sin^2(\Omega t).
                                                        \tag{H18.7}
\]
The choice \(H_0=0\) keeps both readings constant, while every \(\Omega>0\) generates a different exact response. All choices share H15's Gaussian fibers, H16's source and H17's calibrated detector. Under a simultaneous smooth chart change \(f\), each choice remains covariant by defining \(H_\Omega^{f}=(\mathcal U_f^{q_0}\oplus\mathcal U_f^{q_\kappa})H_\Omega(\mathcal U_f^{q_0}\oplus\mathcal U_f^{q_\kappa})^*\) between the pulled metric sectors. Passive diffeomorphism covariance therefore does not select \(\Omega\). The **vacuum-preserving** inter-sector unitary \(W\) and rate \(\Omega\) are additional choices. The \(H_\Omega\) family is a countermodel to the inference that fiber covariance plus source calibration already determines gravitational dynamics, not a proposed physical Hamiltonian.

*Proof.* A unitary mapping the normalized vacua exists by extending orthonormal bases of their orthogonal complements. The displayed block matrix is bounded self-adjoint and squares to \(\Omega^2 I\), so its exponential is \(\cos(\Omega t)I-i\sin(\Omega t)H_\Omega/\Omega\). Apply it to \(\Psi_0\). The source expectation is finite on the two vacua by H16 and has no cross-sector terms, giving (H18.7). \(\square\)

## 4. Boundary and next obligation

H18 adds a joint *two-sector kinematic* metric–field state with non-isometric support and one exact source/metric correlation. Its sector algebra cannot observe the relative phase in \(\Psi_p\), so the same diagonal readings also admit the classical mixture (H18.3). Off-diagonal metric motion in (H18.6) requires the arbitrary \(W\) and \(\Omega\). To turn this into physical quantum gravity, derive an inter-metric comparison, a matter/geometry action with stress-energy source, a first-class constraint algebra with controlled domains/anomalies, and an empirical discriminator. No such derivation is claimed here.

## Dependencies and credit

- [QG-H15](../native-3d-smooth-metric-fibers/THEOREM.md): curved conformal seed and Gaussian fibers.
- [QG-H16](../native-3d-smooth-wick-source/THEOREM.md): positive source and mean/second moment.
- [QG-H17](../native-3d-smooth-metric-parent/THEOREM.md): exact source-calibrated detector.

Review that the curved seed is not a coordinate pullback of the flat seed, that the source window is nonnegative, and that the two transition laws differ only after an extra metric-sector coupling is selected. Written analytic control, not a physical quantum-gravity observation.
