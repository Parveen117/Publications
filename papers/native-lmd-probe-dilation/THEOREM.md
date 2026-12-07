# QG-H8 — Balanced probe dilation of the selected LMD detector

7 December 2026. Written apparatus continuation after QG-H7. The balanced Gaussian heterodyne construction and its countable limit were proved for the older smooth MPQ source in MDD-1. This packet checks the same *reduced Hilbert-space measurement mechanism* on the logarithmic LMD covariance and identifies the precise selected common-parent POVM. The MDD classical source lift, local constraints and certificates are **not** transferred.

## 1. Matched probe resource and finite rotation

Let \(H_h=L^2(\mu_h)\), with LMD covariance eigenvalues \(\lambda_0=1\), \(\lambda_{n,c/s}=1/(2n)\), and \(0<h<1/2\). The physical operators on a real mode are
\[
S_j=s_j,\qquad D_j=i h\partial_{s_j}-i s_j/(2\lambda_j).
\]
Prepare an independent matched probe copy \(H_a=L^2(\mu_h)\) in its Gaussian vacuum \(\Omega_a=1\), with
\[
A_j=a_j,\qquad B_j=i h\partial_{a_j}-i a_j/(2\lambda_j).
\]
Work in either LMD orientation sector; the same construction extends
diagonally to their direct sum and never mixes them.
For a finite Fourier family \(F_N\), rotate the selected system/probe coordinates by
\[
(U_{\theta,N}\Psi)(s,a)
=\Psi(\cos\theta\,s-\sin\theta\,a,\
      \sin\theta\,s+\cos\theta\,a)_{F_N},          \tag{H8.1}
\]
and act as the identity on unselected coordinates. The two Gaussian factors have equal covariance mode by mode, so (H8.1) is unitary. Its Stone generator on finite Hermite polynomials is
\[
G_N=\sum_{j\in F_N}(S_jB_j-D_jA_j)
    =i h\sum_{j\in F_N}(s_j\partial_{a_j}-a_j\partial_{s_j}).
                                                       \tag{H8.2}
\]
The Gaussian score terms cancel, so no unrenormalized infinite trace appears in the finite rotation.

## 2. H8-T1: a commuting output PVM realizes the parent finite marginals

At balance \(\theta=\pi/4\), measure the commuting output quadratures
\(\sqrt2 S_j\) on the system factor and \(-\sqrt2 B_j\) on the probe
factor. Their preinteraction pullbacks are
\[
U_j=S_j+A_j,\qquad V_j=D_j-B_j.                   \tag{H8.3}
\]
They strongly commute because they are conjugates of a joint output
PVM. The formal cancellation
\([S_j,D_k]-[A_j,B_k]=0\) is a useful sign check, not the sole proof
of strong commutation.

Compress the joint output PVM by the prepared probe and rotation:
\[
E_N(B)=V^*U_{\pi/4,N}^*P_{{\rm out},N}(B)
             U_{\pi/4,N}V,\qquad V\psi=\psi\otimes1. \tag{H8.4}
\]
For every finite \(F_N\), \(E_N\) is **exactly** the corresponding
finite marginal of the selected LMD common-parent \(E=W^*1_BW\).
The vacuum outcome law has independent
\[
u_j\sim N(0,2h\lambda_j),\qquad
v_j\sim N(0,h/(2\lambda_j)),                       \tag{H8.5}
\]
and the one-mode coherent overlap has
\(\zeta_j=u_j/(2\sqrt{h\lambda_j})
       +i\sqrt{\lambda_j/h}\,v_j\), matching the
parent's sign and normalization. The physical \(u_j\) marginal
adds \(N(0,h\lambda_j)\) configuration noise; the \(v_j\) marginal
adds \(N(0,h/(4\lambda_j))\) to the spectral \(D_j\) law.

*Proof.* The unitary rotation preserves the product Gaussian measure.
Direct Heisenberg conjugation of the output operators gives (H8.3).
In Lebesgue coordinates the one-mode prepared probe wavefunction is
\(\eta_\lambda(a)=(2\pi h\lambda)^{-1/4}
e^{-a^2/(4h\lambda)}\). Changing variables in the balanced
output amplitude gives the coherent kernel
\(\eta_\lambda(x-u)e^{-ivx/h}\), with outcome measure
\(du\,dv/(2\pi h)\), exactly the parent's finite-mode coherent
vector. Tensor products and the identity on unused modes give
(H8.4). Equation (H8.5) follows by adding the independent system
and matched probe Gaussian variances. This is MDD-T3's Gaussian
calculation with **LMD's** \(\lambda_j\), not MPQ's smooth
\((1+n^2)^{-4}\). \(\square\)

## 3. H8-T2: one ideal countable apparatus, with finite approximants

Rotate *all* modes by (H8.1) to define \(U_\theta\) on the two
independent LMD Gaussian distribution fields. On a cylinder function
depending only on \(F_M\), \(U_{\theta,N}=U_\theta\) for all \(N\ge M\).
The finite rotations therefore converge strongly to \(U_\theta\),
uniformly for \(\theta\) in compact intervals; density of cylinders
extends the statement to every vector. Strong continuity gives a
self-adjoint Stone generator \(G\). The finite Hermite rotation
spaces form a graph core, and \(G_N\to G\) in strong resolvent sense.
No pointwise infinite sum of \(S_jB_j-D_jA_j\) is asserted on an
arbitrary state.

The countable output PVM is the joint configuration spectral measure
on one factor and the commuting probe \(B_j\) spectral measure on the
other. Its compressed \(E_\infty\) has the finite marginals \(E_N\).
Since finite cylinder sets determine every scalar matrix-element
measure, the exact equality is
\[
\boxed{E_\infty=E_{\rm LMD\ common\ parent}}
                                                       \tag{H8.6}
\]
on every normal LMD state. Thus the abstract selected parent has an
explicit ideal matched-probe dilation at the reduced Hilbert-space
level. The configuration Wick calibration, H2 joint response and H6
chart-family mathematics follow for this ideal apparatus by equality
of POVMs; this is not a fresh experimental verification.

## 4. H8-T3: transported apparatus family

The H6 material-chart family has an explicit *family of ideal probe
constructions*. For each smooth chart \(g\), let \(P_g\) be the LMD
material unitary and \(R_g\) the H6 map of the full outcome labels.
Write \(Q_g=P_g\otimes P_g\) on the system and the matched probe,
\(V_g=Q_g V P_g^*\), and
\[
U_\theta^g=Q_gU_\theta Q_g^*,\qquad
P_{\rm out}^g(B)=Q_gP_{\rm out}(R_g^{-1}B)Q_g^*.
                                                        \tag{H8.7}
\]
In particular \(V_g\psi=\psi\otimes P_g1\), so the *probe
preparation* changes with the chart. Compressing the transported output
PVM gives
\[
V_g^*(U_{\pi/4}^g)^*P_{\rm out}^g(B)
             U_{\pi/4}^gV_g
 =P_gE(R_g^{-1}B)P_g^*=E_g(B).             \tag{H8.8}
\]
This is exact unitary conjugation and outcome relabelling, with the
dual-label noise covariance of H6. It does not make one fixed
apparatus invariant under all material charts or give an independent
physical procedure for implementing \(Q_g\).

## 5. What the apparatus does, and what remains physical work

QG-H7 showed that density-only \(J_h(w)\)-probe couplings cannot read
\(v_0\). The balanced interaction in (H8.2) leaves that class because
it mixes both \(S_j\) and \(D_j\) with probe variables. This supplies
a *sufficient ideal reduced-Hilbert measurement mechanism* for the
selected POVM, without claiming an implementable local gravitational
interaction.
For the H7 pair \(\psi_0=1\),
\(\psi_b=e^{-ibs_0/h}\), the zero-mode output in this apparatus is
respectively \(N(0,h/2)\) and \(N(b,h/2)\). Its event
\(v_0>b/2\) achieves H7's exact separation
\(2\Phi(b/\sqrt{2h})-1\); the earlier error floor is therefore
specific to the density-only interaction class, as it must be.

For a finite prototype retaining the zero, first cosine and first
sine modes, three matched probe pairs give their exact joint parent
marginal. A raw Wick first-harmonic of the full log field still
depends on higher modes; using this finite prototype for QG-H2/H3
requires the source and ratio cutoff bounds there, not a claim of
exact continuum geometry with only three modes.

The countable ideal probe requires infinitely many prepared degrees
of freedom. No unreduced LMD first-class source lift, local
gravitating matter coupling, energy/reset budget, full fixed-\(h\)
nonlinear coframe domain, source-independent physical calibration,
spacetime curvature or autonomous 3+1 quantum-gravity dynamics
is established. MDD-1 has a different smooth covariance and source
reduction; its classical lift is a guide for an LMD derivation, not
evidence that this gate is already closed.

## Dependencies and review

- [MDD-1](../native-material-detector-dilation/THEOREM.md), T3: credited balanced heterodyne proof and countable rotation on the older MPQ covariance.
- [LMD source](../native-logarithmic-material-density/THEOREM.md): logarithmic covariance, mode basis and physical \(D_j\).
- [Selected LMD common parent](../native-lmd-common-parent/THEOREM.md), section 1: exact coherent vectors and countable POVM to be realized.
- [QG-H7](../native-lmd-phase-blindness/THEOREM.md): density-only apparatus obstruction.
- [QG-H6](../native-lmd-all-mode-flow/THEOREM.md): material unitary, outcome map and transported full POVM family.

Review the \(-B_j\) sign, output scaling \(\sqrt2\), Gaussian probe preparation, and strong countable limit separately from the unreduced source-lift obligation. Written analytic adaptation, not a hardware run.
