# QG-H7 — Phase-blindness of density-only LMD apparatus

7 December 2026. Source-specific apparatus boundary after QG-H6. The general decomposability argument was already developed for the older smooth-covariance MPQ/MDD apparatus. Here it is applied to the *logarithmic LMD* source and the selected countable common parent, with an exact finite-\(h\) distinguishing witness. No general no-go beyond the declared interaction class is claimed.

## 1. The interaction contract

Fix \(0<h<1/2\) and \(H_h=L^2(\mu_h)\), \(\mu_h=N(0,hC)\). Every physical positive density source \(J_h(w)=M_h(s,w)\) is multiplication in the configuration field \(s\). Define a **density-only independent-probe protocol** as follows:

1. Probes start in a fixed state independent of the unknown system state.
2. Every system–probe unitary is decomposable in \(s\): \((V\Psi)(s)=V(s)\Psi(s)\), with \(V(s)\) a measurable probe unitary. This includes prescribed interactions \(\exp[-i\alpha J_h(w)\otimes\Pi/h]\), finite sequences of windows and probe momenta, and their unitary limits.
3. Arbitrary probe-only operations, readouts, classical processing and outcome-conditioned subsequent decomposable interactions are allowed. No initially encoded system–probe correlation or system \(D(k)\)-control is included.

The restriction is about the *actual coupling*. It does not prohibit constructing an abstract POVM or using a different noncommuting source interaction.

## 2. H7-T1: every such record is phase blind

For any event \(B\) in the complete protocol record, its system effect is a bounded configuration multiplier \(E_B=f_B(S)\), \(0\le f_B\le1\). Hence two normal states with the same \(|\psi(s)|^2\) have the **same full outcome law** under every density-only independent-probe protocol.

*Proof.* A fixed independent probe state and a decomposable \(V(s)\) make every probe matrix element of a readout effect a measurable scalar function of \(s\). Probe-only controls and products preserve decomposability. After one record branch, conditioning and an \(s\)-dependent subsequent probe unitary preserve the same property; integrate over branches to obtain a positive multiplier. The multiplication algebra \(L^\infty(\mu_h)\) is weak-operator closed, so weak limits and arbitrary countable-outcome coarse grainings retain it. Such probabilities depend only on \(|\psi|^2\). This repeats the logical mechanism of MDD-T1 in the LMD covariance and source domain. \(\square\)

## 3. H7-T2: the selected parent has an exact missing-information witness

Take the normalized vacuum \(\psi_0(s)=1\) and the phase-twisted state
\[
\psi_b(s)=e^{-ib s_0/h},\qquad b\in\mathbb R\setminus\{0\}.
\]
They satisfy \(|\psi_b|^2=|\psi_0|^2=1\). Every H7-T1 protocol therefore has identical records on them. But the selected common parent's total conjugate label \(v_0\) is the spectral \(D_0=i h\partial_{s_0}-i s_0/2\) law convolved with \(N(0,h/4)\). Multiplication by the phase shifts \(D_0\) by \(b\) and leaves its variance intact. Thus
\[
v_0\mid\psi_0\sim N(0,h/2),\qquad
v_0\mid\psi_b\sim N(b,h/2).                        \tag{H7.1}
\]
In particular the bounded characteristic reading has
\[
\mathbb E_{\psi_b}e^{ikv_0}
 -\mathbb E_{\psi_0}e^{ikv_0}
=e^{-hk^2/4}(e^{ikb}-1),                           \tag{H7.2}
\]
which is nonzero whenever \(kb\notin2\pi\mathbb Z\). The simple threshold \(v_0>b/2\), for \(b>0\), differs in probability by the exact amount
\[
2\Phi\!\left(\frac{b}{\sqrt{2h}}\right)-1>0.       \tag{H7.3}
\]
Here \(\Phi\) is the standard normal CDF. The equality follows from the two Gaussians in (H7.1), not a simulation. H7-T1 protocols give probability difference zero for **every** event. They therefore cannot realize the selected LMD parent, already on this one marginal.

*Proof.* \(D_0\psi_b=\psi_b(D_0+b)1\) in the Stone-generator sense, or directly on the Gaussian core. The vacuum \(D_0\) spectral variance is \(h/4\); the independent measurement noise adds \(h/4\). This proves (H7.1) and its characteristic. Two equal-variance Gaussian densities cross at \(b/2\), giving (H7.3). The phase blindness theorem supplies the contradictory zero difference for density-only probes. \(\square\)

## 4. H7-T3: a quantitative apparatus-error floor

Let \(B_b=\{v_0>b/2\}\) for \(b>0\), and let \(A_{B_b}\) be any effect
produced by a density-only independent-probe protocol as its proposed
approximation to the parent effect \(E(B_b)\). Set
\(\delta_h(b)=2\Phi(b/\sqrt{2h})-1\). Since the two H7-T1
probabilities of \(A_{B_b}\) are equal while those of \(E(B_b)\)
differ by \(\delta_h(b)\), the triangle inequality forces
\[
\boxed{\max_{j\in\{0,b\}}
 \left|\langle\psi_j,(E(B_b)-A_{B_b})\psi_j\rangle\right|
 \ge\frac{\delta_h(b)}2.}                         \tag{H7.4}
\]
This is a uniform two-preparation probability-error floor for the
declared apparatus class, not just failure of an exact identity.
For the dimensionless choice \(b=\sqrt{2h}\),
\(\delta_h(b)=2\Phi(1)-1=\operatorname{erf}(1/\sqrt2)\);
the bound is independent of \(h\) within the stated model range.
No measured error rate is being reported.

## 5. Covariance and apparatus requirement

Under the QG-H6 chart family use \(\psi_b^g=P_g\psi_b\) and \(\psi_0^g=P_g\psi_0\). The density-only phase-blindness class remains a multiplication algebra in the transported configuration because \(P_gL^\infty(S)P_g^*=L^\infty(S)\); the H6 \(v_0\) marginal is unchanged under \(g\). The witness (H7.1)–(H7.4) therefore survives every fixed smooth material chart when state, source windows and detector family are transported together.

An apparatus intended to reproduce this full selected parent must leave the density-only decomposable interaction class. A conjugate-sensitive system control, initial state-dependent resource, or another explicitly noncommuting mechanism is necessary; no particular \(D_0\) coupling is proved sufficient. The older MDD heterodyne source lift uses a **different smooth covariance and physical reduction**; its certificate and hardware interpretation are not transferred to LMD by this argument.

This is an information obstruction and a concrete design gate. It does not construct local hardware, guarantee joint arbitrary-mode sensing, derive a spacetime metric, or solve the autonomous 3+1 quantum-gravity problem.

## Dependencies and credit

- [MDD-1](../native-material-detector-dilation/THEOREM.md), T1: prior general phase-blindness argument in the smooth MPQ source. H7 is an LMD-specific application, not a new universal theorem.
- [LMD source](../native-logarithmic-material-density/THEOREM.md): positive source multiplication and \(D_0\) Stone generator.
- [LMD common parent](../native-lmd-common-parent/THEOREM.md): spectral-plus-Gaussian \(v_0\) marginal.
- [QG-H6](../native-lmd-all-mode-flow/THEOREM.md): transported full selected parent family.

Written analytic witness; no new numerical or hardware test is asserted.
