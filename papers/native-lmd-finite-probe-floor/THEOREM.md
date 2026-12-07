# QG-H9 — A finite-mode information floor for the raw LMD shape

7 December 2026. An analytic finite-resource continuation of QG-H8. This is a statement about the selected common-parent **vacuum output law**, its unnormalized raw Wick harmonic and finite mode records. It is not a bound for the normalized shape ratio or for all input states.

## Setup

Fix \(0<h<1/2\) and an integer \(N\ge1\). Under the selected vacuum outcome law \(\kappa_h\), let \(u\) have covariance \(2hK\), with independent dual label \(v\). Write \(u_N\) for its zero, cosine and sine modes through \(N\), and
\[
L_N=\int_0^1 e^{2\pi iz}
   \exp[u_N(z)-hK_N(z,z)]\,dz,\qquad
L=\lim_{M\to\infty}L_M\quad\hbox{in }L^2(\kappa_h).
                                                        \tag{H9.1}
\]
The existence of the raw measure and \(L\) is the inherited LMD common-parent \(2h<1\) result. Let \(\mathcal F_N\) be the complete finite ideal H8 probe record \((u_0,v_0,u_n^c,u_n^s,v_n^c,v_n^s:1\le n\le N)\). The labels above \(N\) are independent of this record under \(\kappa_h\).

## H9-T1: an irreducible harmonic reconstruction error

For every square-integrable complex estimator \(T_N\) measurable with respect to \(\mathcal F_N\),
\[
\boxed{\mathbb E_{\kappa_h}|L-T_N|^2
      \ge \mathbb E_{\kappa_h}|L-L_N|^2
      \ge \frac{h^2}{N}.}                              \tag{H9.2}
\]
The first inequality is in fact the projection identity
\[
\mathbb E|L-T_N|^2
 =\mathbb E|L-L_N|^2+\mathbb E|L_N-T_N|^2.  \tag{H9.3}
\]
Thus RMS accuracy \(\epsilon\) for this unnormalized harmonic necessarily requires \(N\ge h^2/\epsilon^2\). This condition is necessary, not sufficient. The full ideal countable detector has no such fixed finite-mode information floor.

*Proof.* Wick independence and the martingale limit give \(\mathbb E[L\mid\mathcal F_N]=L_N\); the extra finite \(v\) readings are independent of all \(u\) under the vacuum reference. Orthogonal projection proves (H9.3).

For the explicit floor, write the real cosine/sine field with complex Fourier coefficients
\[
u(z)=u_0+\sum_{n\ge1}
  \bigl(U_ne^{2\pi inz}+\overline U_ne^{-2\pi inz}\bigr),
\quad U_n=(u_n^c-i u_n^s)/\sqrt2,
\quad \mathbb E|U_n|^2=h/n.                            \tag{H9.4}
\]
The second homogeneous Wick chaos of \(L\) contains \(U_n\overline U_{n+1}\) with coefficient **one** for every \(n\ge1\): the two permutations in \(u^2/2\) cancel the factorial, and their spatial frequency is \(-1\). For \(n\ge N\), at least \(U_{n+1}\) lies beyond \(\mathcal F_N\), including the boundary pair \(U_N\overline U_{N+1}\). These products are mutually orthogonal and orthogonal to all other Wick chaoses; each has conditional mean zero given \(\mathcal F_N\). Their squared norms sum to
\[
\sum_{n=N}^{\infty}
 \frac{h^2}{n(n+1)}=\frac{h^2}{N}.       \tag{H9.5}
\]
Projecting \(L-L_N\) onto this second-chaos subspace proves (H9.2). \(\square\)

## H9-T2: exact selected-probe coordinate-variance bookkeeping

H8's matched probe has \(\operatorname{Var}(B_j)=h/(4\lambda_j)\) in its prepared vacuum. Over the zero mode and \(N\) sine/cosine pairs, its summed conjugate coordinate variance is
\[
\sum_{j\in F_N}\operatorname{Var}(B_j)
 =\frac h4+\frac h2N(N+1).                          \tag{H9.6}
\]
The full vacuum **output** conjugate-label variance sum is twice this value,
\[
\sum_{j\in F_N}\operatorname{Var}(v_j)
 =\frac h2+hN(N+1).                                 \tag{H9.7}
\]
These exact coordinate variances expose the increasing high-mode spread in this matched-probe representation. They are **not** an energy consumption, a lower bound for every possible apparatus, a dimensionful noise metric, or a hardware feasibility estimate; no physical Hamiltonian or reset model was supplied.

## Scope and next gate

The raw unnormalized first harmonic is a natural calibration target, but H1's bounded normalized shape \(Z=L/J\) is a different nonlinear statistic. The lower bound (H9.2) cannot be inserted into its error without a separate denominator argument. Nor does a vacuum-law floor cover non-vacuum states, adaptive apparatus using other couplings, or a continuum measurement that actually resolves all modes.

H9 makes the finite-probe versus continuum-density boundary quantitative. A physical prototype still needs a finite source-coupling lift, a specified observable accuracy, cost/energy account and independent experimental calibration. No spacetime dynamics or 3+1 gravity theorem follows.

## Dependencies

- [Selected LMD common parent](../native-lmd-common-parent/THEOREM.md), sections 1–2: \(\kappa_h\), independent \(u,v\), Wick measure at covariance \(2hK\).
- [QG-H1](../native-lmd-harmonic-readout/THEOREM.md): raw unnormalized harmonic and normalized ratio as distinct readings.
- [QG-H8](../native-lmd-probe-dilation/THEOREM.md): exact finite matched-probe mode record and countable limit.

Written Gaussian-chaos projection argument; no finite numerical regression is needed for its proof.
