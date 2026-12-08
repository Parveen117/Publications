# QG-H112 — A momentum-sourced frame matches the H–H Fourier gate on one branch

8 December 2026. H111 proved that a smooth intrinsic metric-only tensor cannot cancel H110's entire \((1-m^2)\) Hamiltonian-bracket spectrum on its constraint family. The admitted ADM cotangent dynamics supplies a different ingredient: the **normal response** of the longitudinal metric, which depends on gravitational momenta and transforms as a spatial tensor. This packet constructs a second positive frame from that response, derives its first projective contrast, and finds an exact first-order bracket match across all Fourier indices of the H110 family. The coefficient depends on a nonzero reference normal rate and the cancellation is restricted to that family and first order in a formal correction coefficient. It is a constructive local branch test, not full quantum constraint closure or a new physical law.

## 1. H112-T1: the source-derived normal frame and its next response

In H86/H87's diagonal ADM–Maxwell chart, the longitudinal metric obeys
\[
\boxed{\{A,H_0[N]\}=N\Gamma,\qquad
\Gamma=\kappa_g\left(\frac{2A^{3/2}\Pi}{B}
-4\sqrt A\,\mathcal R\right).}                    \tag{H112.1}
\]
Here \(\Gamma\) is the normal **metric-rate tensor** per unit lapse, not H86's thermo source \(v_x\). Under an x-shift, \(A\) has spatial weight two, \(B\) is a scalar, \(\Pi\) has weight minus one and \(\mathcal R\) weight plus one. Both terms in (H112.1) therefore have weight two:
\[
\delta_f\Gamma=f\Gamma'+2f'\Gamma.                  \tag{H112.2}
\]
This is sourced by the admitted ADM action/cotangent geometry; no extra scalar or momentum pair is introduced.

On H111's smooth flat constrained family,
\[
A=B=1,\quad \Pi=P_*,\quad
\Gamma=\gamma=\gamma_0+\epsilon\cos(mx),\quad
\mathcal R=(2P_*-\gamma/\kappa_g)/4,\quad
u=0,\quad
e^2(\pi^y)^2/2=P_*(\kappa_gP_*-\gamma),
\]
the full classical Hamiltonian flow gives
\[
\delta_N A=N\gamma,\qquad
\delta_N B=-2\kappa_g NP_*,\qquad
\delta_N\Pi=-NP_*\gamma,\qquad
\delta_N\mathcal R
=\frac{\kappa_g NP_*^2}{2}-\frac{N''}{2\kappa_g}.
                                                            \tag{H112.3}
\]
Substitution into (H112.1) yields the **exact** normal-response reading on this datum:
\[
\boxed{\delta_N\Gamma
=2N''+N\left(\frac{\gamma^2}{2}
+2\kappa_g^2P_*^2\right).}                         \tag{H112.4}
\]
The \(2N''\) term comes from the ADM spatial-curvature variation in \(\delta_N\mathcal R\); an intrinsic metric-only tensor at the flat frame lacks this independent momentum channel.

**Proof.** Differentiate H86's gravitational kinetic density
\(\kappa_g(A^{3/2}\Pi^2/B-4\sqrt A\Pi\mathcal R)\)
with respect to \(\Pi\) to obtain (H112.1).
At \(A=B=1\), H86's curvature term has linear \(+B''/\kappa_g\); its \(B\)-variation contributes \(N''/\kappa_g\) to \(\delta H/\delta B\). The Maxwell Hamiltonian is independent of \(B\), while its \(A\)-variation combines with the pointwise constraint to give \(\delta_N\Pi=-NP_*\gamma\). The one-form has \(\{B,\mathcal R\}=1/2\), giving the last rate in (H112.3). Differentiate (H112.1) and simplify. \(\square\)

## 2. H112-T2: a momentum-sensitive homogeneous projective contrast

On a positive branch with \(A+\tau\Gamma>0\) for a sufficiently small chosen \(\tau\), both \(A\) and \(C_\tau=A+\tau\Gamma\) have spatial weight two. Their H104 projective responses share the same inhomogeneous term. Thus
\(\mathfrak S[C_\tau]-\mathfrak S[A]\) is a weight-two spatial tensor, and so is its first \(\tau\)-response:
\[
\boxed{W_1[A,\Gamma]
:=\left.\frac{d}{d\tau}
\big(\mathfrak S[A+\tau\Gamma]-\mathfrak S[A]\big)
\right|_{\tau=0}
=D\mathfrak S_A[\Gamma].}                          \tag{H112.5}
\]
It contains **canonical momentum** through \(\Gamma\) and escapes H111's intrinsic-only assumptions. With \(\bar r=(2\pi)^{-1}\int\sqrt A\,dx\), the closed source formula is
\[
\boxed{\begin{aligned}
W_1={}&\frac{\Gamma''}{2A}
-\frac{A''\Gamma}{2A^2}
-\frac{5A'\Gamma'}{4A^2}
+\frac{5(A')^2\Gamma}{4A^3}\\
&+\frac{\Gamma}{2\bar r^2}
-\frac{A}{2\bar r^3}
\left\langle\frac{\Gamma}{\sqrt A}\right\rangle .
\end{aligned}}                                     \tag{H112.6}
\]
At the marked flat metric,
\[
W_1[1,\gamma]=\frac12(\gamma''+\gamma-\bar\gamma)
=\frac{\epsilon}{2}(1-m^2)\cos(mx).                \tag{H112.7}
\]
The tensor has a nonzero value on this nonconstant momentum datum even though the intrinsic projective frame \(\mathfrak S[1]\) is zero.

## 3. H112-T3: exact mode-spectrum matching at first correction order

Let \(L[z]=\tfrac12(z''+z-\langle z\rangle)\), the H110 linearized projective response at \(A=1\). Varying (H112.5) along the admitted Hamiltonian flow gives
\[
\delta_N W_1
=D^2\mathfrak S_1[N\gamma,\gamma]
+L\!\left[2N''+N\left(\frac{\gamma^2}{2}
+2\kappa_g^2P_*^2\right)\right].                  \tag{H112.8}
\]
The second variation is an explicit symmetric bilinear form:
\[
\begin{aligned}
D^2\mathfrak S_1[h,k]
={}&-\tfrac12(h''k+k''h)-\tfrac54h'k'
+\tfrac14\langle hk\rangle
+\tfrac34\langle h\rangle\langle k\rangle\\
&-\tfrac12\big(h\langle k\rangle
+k\langle h\rangle\big).
\end{aligned}                                      \tag{H112.9}
\]
For the constrained \(\gamma=\gamma_0+\epsilon\cos(mx)\), \(N=1\), \(M=\cos(mx)\), direct periodic integration of (H112.8) yields
\[
\boxed{\mathcal E_{W_1}(1,\cos mx)
:=\int[M\delta_NW_1-N\delta_MW_1]dx
=\frac{3\pi\gamma_0\epsilon}{4}(m^2-1).}           \tag{H112.10}
\]
This identity is exact in \(\epsilon\) on the displayed family; quadratic terms drop out of this Fourier pairing. H111's unwanted intrinsic projective cross term is
\[
\mathcal E_{\gamma_m}(1,\cos mx)
=-\frac{\pi\epsilon}{2}(m^2-1).
\]
On a **fixed nonzero-rate branch** \(\gamma_0\ne0\), the chosen coefficient
\[
\boxed{b=-\frac{2}{3\gamma_0}}                      \tag{H112.11}
\]
makes \(\mathcal E_{\gamma_m}-b\mathcal E_{W_1}=0\) for **every integer \(m\ge2\)**. Thus the formal Hamiltonian trial
\[
H_{\rm trial}[N]=H_0[N]
-a\int N A^{-1/2}\mathfrak S[A]dx
+ab\int N A^{-1/2}W_1[A,\Gamma]dx                 \tag{H112.12}
\]
passes precisely this first-order \(H\)-\(H\) mode pairing. Since \(W_1\) transforms homogeneously, the added term does not reintroduce an inhomogeneous spatial transformation in H109's declared mixed test.

**Proof.** Differentiate H104.3 with respect to the metric to obtain (H112.6). A second differentiation at \(A=1\) gives (H112.9); inserting (H112.3)–(H112.4) gives (H112.8). Periodic Fourier orthogonality reduces the antisymmetric pairing to (H112.10). In (H112.12) the correction–correction bracket is of order \(a^2\); the first-order cross term is \(a(\mathcal E_{\gamma_m}-b\mathcal E_{W_1})\), which vanishes with (H112.11). \(\square\)

## 4. Exact scope of the progress

The flat datum used in H110/H111 had \(H_0=D_0=\mathrm{Gauss}=0\). Since \(W_1[1,\gamma]\ne0\), (H112.12) changes its Hamiltonian value at order \(a\). An explicit adjusted electric momentum satisfies
\[
\frac{e^2(\pi^y_a)^2}{2}
=P_*(\kappa_gP_*-\gamma)-abW_1[1,\gamma].          \tag{H112.13}
\]
It restores \(H_{\rm trial}=0\) while retaining \(D=\mathrm{Gauss}=0\), provided \(|a|\) is sufficiently small for the radicand to stay positive. Such a change alters the bracket result only at order \(a^2\). This is a perturbative branch check, not a physical quantum state.

The coefficient \(b\) is tied to a **chosen reference** \(\gamma_0\) and is singular at \(\gamma_0=0\). Neither it nor \(a\) is derived as a universal coupling. The result tests only the constant/cosine lapse pairs on one constrained periodic family, not arbitrary smears, off-shell points, finite-order \(a^2\), full operator ordering, positive metric states, Gauss, or H93's nonperiodic exact wave. A complete theory must obtain the momentum-sensitive connection from a joint action or quantum representation and close **all** local brackets on one domain. The exact match across the entire Fourier family shows where such a construction can begin; it is not yet quantum gravity solved. [Sources and verification](SOURCE_MAP.md).
