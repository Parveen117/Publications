# QG-H79 — A nonempty quantum balance in the translation-invariant TT/volume sector

8 December 2026. H77 defines zero as a typed balance reading with a retained nonzero witness. H78 demonstrates a nonzero group-averaged ground shell in H61's fixed-cosine model. Here we **restore the sine partner and impose H62's compact translation constraint**, then calculate the curvature/volume contributions in that more symmetric physical sector. The integrated gravitational constraint vanishes on each group-averaged shell, while its transverse-traceless (TT) oscillator and compensating volume momentum have a strictly positive floor. The result uses the chosen rescaled tangent action, product ordering, and a single Fourier wave vector. It extends H78's selected quantum realization; it is not a universal vacuum selection law.

## 1. The admitted relational chart and its positive physical sector

Keep H62's unit marked flat three-torus, nonzero wave number \(k=2\pi n\), \(\kappa_g>0\), \(\Omega=|k|/(4\kappa_g)>0\), two TT phase pairs \((a_c,b_c),(a_s,b_s)\), and homogeneous volume pair \((Q_0,P_0)\). The *integrated order-two* constraint and the compact translation generator are

\[
C=-P_0^2+|\mathbf b|^2+\Omega^2|\mathbf a|^2,
\qquad D_x^{\rm glob}=-k(a_cb_s-a_sb_c).                    \tag{H79.1}
\]

H62 explicitly repairs the **classical** local constraint jet through order two when both of these global charges vanish. Quantize the *selected tangent model* at \(\hbar_{\rm eff}=1\), average compact translations, and use H62's radial \(m=0\) Hilbert space. In that space

\[
h_2=-\Delta_{\mathbf a}+\Omega^2|\mathbf a|^2,
\quad h_2\phi_j=\lambda_j\phi_j,
\quad \lambda_j=2\Omega(2j+1),\quad j=0,1,\ldots .        \tag{H79.2}
\]

The two physical clock branches are the weighted sequences \(A_j^\pm\), with norm \(\sum_j |A_j^\pm|^2/(2\sqrt{\lambda_j})\). H62's unitary map \(J\) divides each coefficient by \(\sqrt{2\sqrt{\lambda_j}}\), so ordinary oscillator expectations must be computed in \(JA^\pm\), never in the raw sequence. On the branch represented in the radial oscillator space, define the self-adjoint multiplication operators

\[
P_{0,\pm}=\pm\sqrt{h_2},\qquad
\beta_\pm=h_2-P_{0,\pm}^2=0,
\qquad \rho=h_2.                                          \tag{H79.3}
\]

The plus/minus notation labels the sign of volume momentum; positive ADM lapse makes the **negative** sign the expanding-volume branch. The equality in (H79.3) is an operator identity on \(D(h_2)\), transported to the weighted physical space by \(J\). It is the group-averaged integrated constraint, not all spatially smeared quantum Einstein constraints. The retained record comprises the TT radial state, the translation projection, and the branch sign. The value \(\beta=0\) alone does not determine any of these.

## 2. H79-T1: a sharp nonempty balance floor

In the **auxiliary full two-phase oscillator space**, for either Cartesian TT coordinate \(b_i=-i\partial_{a_i}\) and \([a_i,b_i]=i\). On full Schwartz functions let \(L_i=b_i-i\Omega a_i\). Direct multiplication gives

\[
L_i^*L_i=b_i^2+\Omega^2a_i^2-\Omega,
\qquad h_2=L_c^*L_c+L_s^*L_s+2\Omega I.                 \tag{H79.4}
\]

Each \(L_i\) can take a rotation-invariant state out of the \(m=0\) subspace. Nevertheless their summed squared norms are a well-defined quadratic form on radial Schwartz states, and the sum equals the radial restriction of \(h_2-2\Omega I\). The equality extends in form sense to the radial oscillator domain; it does **not** make the individual \(a_i,b_i,L_i\) Dirac operators on the projected physical space. Thus every normalized physical state with finite \(\rho\)-expectation satisfies

\[
\boxed{\langle\beta_\pm\rangle=0,
\qquad \langle\rho\rangle\ge 2\Omega>0,
\qquad \langle P_{0,\pm}^2\rangle=\langle\rho\rangle.}     \tag{H79.5}
\]

Equality is attained **only** by the normalized zero-angular-momentum Gaussian \(\phi_0(\mathbf a)=\sqrt{\Omega/\pi}\exp(-\Omega|\mathbf a|^2/2)\), because the simultaneous kernel of \(L_c,L_s\) is one-dimensional. Its corresponding weighted physical coefficient is \(A_0=\sqrt{2\sqrt{2\Omega}}\), all others zero. This is the minimum for H62's selected ordering, wave number and action quantum. H77's classical balance cone has no least nonzero amplitude; the finite quantum floor follows from the declared canonical commutators and does not turn the classical cone into a discrete set.

## 3. H79-T2: curvature/normal-momentum balance at the minimum

H62.2 expresses the *integrated coefficient* of the ADM Hamiltonian as

\[
H_2=-3\kappa_gs^2+2\kappa_g|\mathbf b|^2
                  +\frac{k^2}{8\kappa_g}|\mathbf a|^2,
\qquad P_0=\sqrt{3/2}\,s .                                \tag{H79.6}
\]

Here the last term originates in H60's spatial-curvature gradient calculation. The first is the negative homogeneous volume-momentum contribution; it is not material fluid pressure. In the minimum physical Gaussian, elementary Gaussian integration in the auxiliary two-phase chart yields

\[
\langle|\mathbf a|^2\rangle_0=\Omega^{-1},\qquad
\langle|\mathbf b|^2\rangle_0=\Omega,
\quad \langle\mathbf a\rangle_0=\langle\mathbf b\rangle_0=0.
                                                               \tag{H79.7}
\]

The individual vector means in (H79.7) are auxiliary chart moments; \(|\mathbf a|^2\), \(|\mathbf b|^2\) and their expectation values are rotation invariant and descend to the projected sector. Consequently, **with all three terms expressed in the same H62 tangent normalization**,

\[
\boxed{3\kappa_g\langle s^2\rangle_0
       =\underbrace{2\kappa_g\langle|\mathbf b|^2\rangle_0}_{|k|/2}
        +\underbrace{\frac{k^2}{8\kappa_g}
                \langle|\mathbf a|^2\rangle_0}_{|k|/2}
       =|k|>0.}                                            \tag{H79.8}
\]

Thus the *constraint* reads zero while the selected quantum state has positive TT kinetic and spatial-gradient contributions and an equal compensating volume contribution. Equation (H79.8) is an expectation in a globally constrained, translation-invariant state. It does not apply H62's pointwise classical order-two repair to a quantum superposition, supply physical stress pressure, or assign the number \(|k|\) to measured vacuum energy.

Two exact controls locate the mechanism. Removing the normal-momentum leg gives \(C=h_2\ge2\Omega\) and cannot yield zero on a normalized state. Choosing the ground's opposite clock branch preserves its entire radial amplitude law and \(\rho=2\Omega\), but changes \(P_0\) from \(-\sqrt{2\Omega}\) to \(+\sqrt{2\Omega}\). An amplitude-only reading cannot distinguish the branches; a signed normal-rate or two-slice coframe reading would need H69's independently admitted clock, foliation and dynamics. The branch sign is a relational orientation in this chosen model, not calibrated seconds.

## 4. H79-T3: an exact finite-step exchange law inside zero

The ground shell in H79-T2 has a stationary radial probability law. A balanced **relation** need not be stationary. Let \(\psi\) be any normalized radial vector in the quadratic-form domain of \(h_2\), with its H62 weighted physical preimage on the expanding branch. Evolve it by the selected volume clock \(U(\tau)=\exp(-i\tau\sqrt{h_2})\), and define two rotation-invariant positive readings

\[
K(\tau)=\langle\psi_\tau,|\mathbf b|^2\psi_\tau\rangle,
\quad V(\tau)=\Omega^2\langle\psi_\tau,r^2\psi_\tau\rangle,
\quad S(\tau)=\langle\psi_\tau,P_0^2\psi_\tau\rangle,
\quad \psi_\tau=U(\tau)\psi .                            \tag{H79.9}
\]

All three are finite on that domain. Functional calculus gives \([U(\tau),h_2]=0\), and the physical branch identifies \(P_0^2=h_2=|\mathbf b|^2+\Omega^2r^2\) in quadratic-form sense. Thus **for any two finite relational clock labels** \(\tau_1,\tau_2\),

\[
\boxed{S(\tau_1)=S(\tau_2)=K(\tau_a)+V(\tau_a)>0,
\qquad K(\tau_2)-K(\tau_1)=-[V(\tau_2)-V(\tau_1)] .}   \tag{H79.10}
\]

The symbol \(\tau_a\) in (H79.10) means either \(\tau_1\) or \(\tau_2\). This finite-step identity needs no derivative or infinitesimal clock. It is oscillator conservation **within H62's selected physical model**, interpreted as a relational exchange under an exact zero integrated constraint. It does not select its generator from the primitive cut carrier.

To prove that the exchange need not vanish, choose the normalized physical sequence with only \(j=0,1\) and coefficients \(A_j=\sqrt{2\sqrt{\lambda_j}}/\sqrt2\). H62's unitary weighted-space map sends it to \(\psi=(\phi_0+\phi_1)/\sqrt2\). For \(\phi_1(r)=\sqrt{\Omega/\pi}e^{-\Omega r^2/2}(1-\Omega r^2)\), the normalized Laguerre integral (equivalently its three-term recurrence) gives

\[
\langle\phi_0,r^2\phi_0\rangle=\Omega^{-1},\quad
\langle\phi_1,r^2\phi_1\rangle=3\Omega^{-1},\quad
\langle\phi_0,r^2\phi_1\rangle=-\Omega^{-1}.          \tag{H79.11}
\]

Put \(\delta=\sqrt{6\Omega}-\sqrt{2\Omega}>0\). The two shell phases in H62.11 and (H79.11) yield **exactly**

\[
\boxed{\begin{aligned}
S(\tau)&=4\Omega,\\
V(\tau)&=\Omega[2-\cos(\delta\tau)],\\
K(\tau)&=\Omega[2+\cos(\delta\tau)],\\
-S(\tau)+K(\tau)+V(\tau)&=0\quad\text{for every }\tau.
\end{aligned}}                                             \tag{H79.12}
\]

At \(\tau=0\) and \(\tau=\pi/\delta\), the radial-size expectations are respectively \(\Omega^{-1}\) and \(3\Omega^{-1}\), while the zero constraint and total retained magnitude are identical. In H62's integrated ADM normalization the TT kinetic and gradient contributions are \(|k|[1+\cos(\delta\tau)/2]\) and \(|k|[1-\cos(\delta\tau)/2]\); the volume-momentum compensation is fixed at \(2|k|\). This is a **nonstationary balanced physical state** with a distinguishable phase-invariant radius. H66's selected finite-resolution radial measurement has different outcome laws at those labels: the log-radius distributions differ, and convolution by its Gaussian readout kernel is injective. It is an in-model observable distinction, not a measured gravitational oscillation or a claim that \(\delta\) is an SI frequency.

## 5. H79-T4: the native recognition obligation

H77's typed full-\(\lambda\) balance/return record can target the triple \((\beta_\pm,\rho,\operatorname{sgn}P_0)\) only if a source-derived map identifies a native retained relation with these **selected** physical operators and respects the appropriate source/target zero-specialization. In particular, it must preserve both the positive witness in (H79.5) and the branch distinction despite identical radial metric statistics. H69 gives a conditional coframe-to-normal-momentum comparison; it does not supply this operator intertwiner. H72–H76 further show that plain finite Fourier erasure loses canonical return directions even when a padded datum balances at one order. No native full-\(\lambda\) gravity action, all-mode common operator domain, local physical quotient, continuum limit or physical apparatus follows from (H79.5)–(H79.8).

The testable mathematical next gate is to construct a typed native map into the two global physical branches and check the branch sign, H79.10's finite exchange, and the H70 high-mode bracket defect. A map that only reproduces \(\langle C\rangle=0\), or only a same-slice metric law, fails the stated recognition target. [Source and scope](SOURCE_MAP.md).
