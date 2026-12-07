# QG-H29 — A conformal metric-sector coherence algebra

8 December 2026. H18's two-sector metric state has a relative phase that its sector-diagonal source/field observables cannot read. Within H19's conformal same-field equivalence class, the positive Radon–Nikodym comparison supplies a distinguished mathematical inter-sector unitary. It builds bounded Pauli-like sector observables whose vacuum interference contrast is exactly H20's Gaussian Hellinger affinity. This is a selected quantum kinematic coherence witness, not an implemented gravitational interferometer or a metric transition Hamiltonian.

## 1. Positive same-field comparison and the sector algebra

Take H18's flat \(q_0=I\) and genuinely curved conformal \(q_\kappa\), with common 0<h<1/2 and sufficiently small nonzero kappa. Their H15 Gaussian scalar laws \(\mu_0,\mu_\kappa\) are equivalent by H19. Let
\[
\mathcal H_0=L^2(\mu_0),\quad
\mathcal H_\kappa=L^2(\mu_\kappa),\quad
\mathcal H=\mathcal H_0\oplus\mathcal H_\kappa,
\quad
(V\psi)(s)
=\sqrt{\frac{d\mu_0}{d\mu_\kappa}(s)}\,\psi(s).
                                                        \tag{H29.1}
\]
The positive same-field comparison V is unitary from \(\mathcal H_0\) to \(\mathcal H_\kappa\). Its vacuum overlap is
\[
\mathcal A_\kappa
=\langle1_\kappa,V1_0\rangle
=\int\sqrt{d\mu_0\,d\mu_\kappa}\in(0,1).
                                                        \tag{H29.2}
\]
The integral is the H20 Hellinger affinity. Strict positivity is H19/H20; strict inequality for all sufficiently small nonzero kappa follows from H21's positive conformal Fisher coefficient:
\[
-\log\mathcal A_\kappa
=\frac{\kappa^2}{8}g_{\rm info}(0)+o(\kappa^2),
\qquad g_{\rm info}(0)>0.                       \tag{H29.3}
\]

On the direct sum define bounded operators
\[
\Sigma_x=\begin{pmatrix}0&V^*\\V&0\end{pmatrix},\quad
\Sigma_y=\begin{pmatrix}0&-iV^*\\iV&0\end{pmatrix},\quad
\Sigma_z=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
                                                        \tag{H29.4}
\]
They are self-adjoint involutions and satisfy
\(\Sigma_x\Sigma_y=i\Sigma_z\) and
\([\Sigma_x,\Sigma_y]=2i\Sigma_z\). Their spectral projections
\((I\pm\Sigma_a)/2\) are valid projective measurements on this selected direct-sum Hilbert space. The metric register is \(Q=(I-\Sigma_z)/2\). Nothing in the Gaussian laws requires the off-diagonal measurements to be physically available.

## 2. H29-T1: exact vacuum coherence contrast

For 0<p<1 and a sector phase phi, let
\[
\Psi_{p,\phi}=\sqrt{1-p}\,1_0\oplus
                         e^{i\phi}\sqrt p\,1_\kappa.
                                                        \tag{H29.5}
\]
Then
\[
\boxed{\langle\Sigma_x\rangle_{\Psi}
=2\sqrt{p(1-p)}\,\mathcal A_\kappa\cos\phi,\quad
\langle\Sigma_y\rangle_{\Psi}
=2\sqrt{p(1-p)}\,\mathcal A_\kappa\sin\phi,\quad
\langle\Sigma_z\rangle_{\Psi}=1-2p.}            \tag{H29.6}
\]
The sector-diagonal observables from H18 have the same statistics for all phi. A dephased mixture of the two vacua gives zero x and y expectations, while the coherent state has a two-quadrature visibility \(2\sqrt{p(1-p)}\,\mathcal A_\kappa\). For the selected equal-weight state it is \(\mathcal A_\kappa\), strictly between zero and one for sufficiently small nonzero kappa. The gap from one comes from the Gaussian field-vacuum overlap, not a loss of Hilbert-space unitarity.

*Proof.* V*V=VV*=I gives the Pauli algebra by block multiplication. The off-diagonal matrix element between the two normalized vacua is the real positive integral (H29.2). Expanding the quadratic form in (H29.5) gives (H29.6). Sector-diagonal operators have no cross term and erase phi. \(\square\)

## 3. H29-T2: passive spatial covariance and the nonconformal boundary

For a smooth orientation-preserving spatial diffeomorphism f, H15 supplies unitaries \(U_0^f,U_\kappa^f\) to the pulled metric fibers. Radon–Nikodym densities transform by composition under the common field pullback, hence the positive comparison for the pulled pair is
\[
V^f=U_\kappa^f V(U_0^f)^*.
                                                        \tag{H29.7}
\]
The three sector operators transform by conjugation with
\(U_0^f\oplus U_\kappa^f\), so (H29.6) is unchanged. In H24's rod formulation the rod fields move with f and the two relational metrics stay fixed. This is a spatially covariant kinematic comparison, not a Hamiltonian or temporal constraint statement.

For a nonconformal pair, H19 gives singular same-field Gaussian laws, so the positive Radon–Nikodym unitary (H29.1) does not exist. The same-field Hellinger affinity is zero, but this does **not** prove that a physical geometry interferometer must have zero visibility. Abstract infinite-dimensional Hilbert fibers admit unitaries W mapping the first vacuum to any unit vector in the second fiber. Its overlap with the second vacuum can be any chosen value in [0,1], and replacing V by W in (H29.4) makes the contrast arbitrary. An inter-sector physical comparison is additional structure outside the conformal positive-likelihood seam, as H18's dynamics countermodel already emphasizes.

## 4. Scope and dependencies

The positive V is distinguished only by the selected identity of scalar-field configurations and positivity within an equivalent-law conformal class. The direct-sum metric sectors, their relative phase and the off-diagonal projectors are mathematical choices. No gravitational sector preparation, phase reference, detector coupling, local apparatus, stress-energy dynamics, first-class constraint algebra or 3+1 metric quantization is supplied. This result should not be conflated with QTH-1's qubit SLD metric or with a new universal quantum-gravity interference law.

- [H18](../native-two-geometry-source-sectors/THEOREM.md): two-sector state, diagonal source and underdetermined transition rate.
- [H19](../native-3d-conformal-gaussian-sectors/THEOREM.md): positive Radon–Nikodym comparison within conformal sectors.
- [H20](../native-conformal-metric-affinity/THEOREM.md), [H21](../native-conformal-information-metric/THEOREM.md): Hellinger overlap and nonzero small-kappa cost.
- [H24](../native-relational-rod-observables/THEOREM.md): spatial rod-frame covariance.

Review V orientation, vacuum affinity, x/y phase signs, domain of the RN comparison and the distinction between a valid selected Hilbert observable and a physical measurement. Written analytic kinematic result with finite regression.
