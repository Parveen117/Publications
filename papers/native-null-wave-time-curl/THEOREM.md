# QG-H121 — The evolving exact null wave has a nonzero analytic H–H time curl

8 December 2026. H119's nonflat obstruction used a reduced **nonnull** Maxwell family; H120 canceled its leading transverse-shape curl on a fixed branch, but did not test the actual four-dimensional null-wave development. Here H93's smooth compact Maxwell wave and exact Einstein–Maxwell spacetime supply an **on-background** test of the H86/H87 reduced canonical trial. A local weak-wave expansion yields an explicit, generally nonzero first-order H–H curl for H117's four-term projective trial **after the flat initial slice evolves**. The boundary reference is H118's conserved rate–area reading, so the defect is not H116's moving-mean mistake. The correction has no specified full four-dimensional off-shell extension; this is a scoped reduced-bracket failure along a real classical null solution, not a full four-dimensional bracket no-go or a completed quantum theory.

## 1. H121-T1: a smooth local patch inside H93's exact solution

Work in the selected dimensionless chart with \(\kappa_g=e^2=1\). Let \(\eta>0\) be a small **wave-intensity** parameter. On an open interval \(J\), choose a positive smooth function \(v(x)\) and a compactly supported smooth \(\alpha_0\) whose derivative \(u_0=\alpha_0'\) obeys
\[
u_0(x)^2=2\eta v(x)\quad(x\in J).                  \tag{H121.1}
\]
Such data exist: on a smaller interval prescribe \(u_0=\sqrt{2\eta v}\), taper it smoothly outside, and add a disjoint smooth lobe with opposite integral so that \(\int_{\mathbb R}u_0=0\), making \(\alpha_0\) compactly supported. Choose H93's positive initial \(P_-\) so that at one marked point \(x=0\in J\), \(P(0)=1\). Locally
\[
P(x)=1+\eta p(x),\qquad p'(x)=-v(x),\qquad
R(x)=\frac{P}{4}+\frac{\eta v}{2P},\qquad
\pi=-u_0.                                           \tag{H121.2}
\]
The relation \(P'=-u_0^2/2\) is H93.1's momentum constraint; H93 proves the **full** Einstein–Maxwell constraints and exact short-time development. H118's left-end invariant is \(g:=I_-=P_-=1+\eta d\) for some constant \(d\), and is unchanged by compact-support normal variations. The local result below does not depend on \(d\).

Choose smooth compactly supported lapses \(M,N\) inside \(J\), with \(M\not\equiv0\) and \(N=1\) on a neighborhood of \(\operatorname{supp}M\). All integrations below are local and have no end terms; H117's line Schwarzian is used.

## 2. H121-T2: the exact mixed intensity–time coefficient

Let \(t=0\) be H93's flat initial slice in its equal-clock gauge, and write \(Q_m=(\pi^2+u^2)/2\). The first H93 time jets obtained from its exact metric and Maxwell wave, keeping only the needed terms in \(\eta\), are
\[
\begin{aligned}
A&=1+t[1+\eta(p-2v)]+O(t^2,\eta^2t),\\
B&=1-2t(1+\eta p)+O(t^2),\\
\Pi&=1+\eta p-t[1+\eta(2p-2v)]+O(t^2,\eta^2),\\
\mathcal R&=\frac14+\eta\left(\frac p4+\frac v2\right)
+t\left(\frac12+\eta p\right)+O(t^2,\eta^2),\\
Q_m&=2\eta[v-tv']+O(\eta t^2).
\end{aligned}                                       \tag{H121.3}
\]
The \(\eta\)-zero homogeneous end rate evolves, but \(g=I_-\) stays fixed as in H118. Insert (H121.3) into H119.8's **full canonical normal flow** and differentiate the H117 four-term local correction density \(K\), including the metric, momentum, cubic and transverse frames. Define
\[
\mathcal F_t(N,M)
:=\int_{\mathbb R}\bigl[N\delta_MK-M\delta_NK\bigr]dx.
\]
H117 gives \(\mathcal F_0=0\) on the flat constraint datum. The exact mixed formal coefficient is
\[
\boxed{[\eta t]\,\mathcal F_t(N,M)
=-\int_{\mathbb R}M(x)
\left[11v'(x)+\frac23v''(x)\right]dx,}
\quad N=1\text{ near }\operatorname{supp}M.          \tag{H121.4}
\]
No moving-reference term is omitted: the result remains the same for an arbitrary first-order boundary shift \(g=1+\eta d\).

**Derivation.** Encode independent wave-intensity, physical-time and normal-variation directions as formal bits \((\eta,t,s)\), retaining the eight square-free coefficients through \(\eta t s\). Form \(K(A+s\delta_NA,B+s\delta_NB,\Pi+s\delta_N\Pi,\mathcal R+s\delta_N\mathcal R)\) from H117.8, with the normal variations in H119.8 and \(Q_m=2\eta(v-tv')\). For a general test lapse \(M\), the coefficient of \(\eta t s\) has the form \(\sum_{j=0}^4 a_j(x)M^{(j)}(x)\). Integrate by parts and subtract the corresponding \(N=1\) response; the local functional density is
\[
\sum_{j=0}^4(-\partial_x)^j a_j-[\eta t]\delta_1K
=-\frac{33v'+2v''}{3},                              \tag{H121.5}
\]
after using only \(p'=-v\). All dependence on \(p\) without derivatives and on the boundary label shift \(d\) cancels. [An exact symbolic reproduction](SYMBOLIC_CHECK.py) asserts (H121.5) with arbitrary symbolic functions \(p(x),v(x)\) and arbitrary \(d\); the result follows by finite algebra and compact-support integration by parts. \(\square\)

## 3. H121-T3: a definite nonzero physical-wave witness

Take \(v(x)=1+x\) on a small interval around zero, where it is positive, extend \(u_0\) as in Section 1, and choose \(M\ge0\) nonzero with compact support inside that interval. Then \(v'=1,v''=0\) on its support, and H93's full exact solution gives
\[
\boxed{\{H_a[N],H_a[M]\}-D_0[(NM'-MN')/A]
=-11\,a\eta t\int M\,dx
+O(a\eta^2t)+O(a\eta t^2)+O(a^2).}                 \tag{H121.6}
\]
For sufficiently small positive \(\eta,t\) and nonzero formal \(a\), this leading term is nonzero even though H93's uncorrected \(H_0=D_0=\mathrm{Gauss}=0\) at **every** event. This is an obstruction to first-order closure of the **specific reduced H117 four-term trial evaluated along the evolved exact null-wave sector**.

A nearby trial constraint surface exists locally to first order in \(a\), so the defect is not only a mismatch on the uncorrected surface. Keep the positive metric and null Maxwell data fixed, and adjust \(\Pi\mapsto\Pi+a\,\delta P\), \(\mathcal R\mapsto\mathcal R+a\,\delta R\). At any smooth H93 slice the linear trial Hamiltonian and momentum constraints require
\[
\Gamma\,\delta P-4\sqrt A\,P\,\delta R+K=0,\qquad
-2A\,\delta P'-A'\delta P+2B'\delta R=0.            \tag{H121.7}
\]
Since \(A,P>0\), eliminate \(\delta R=(\Gamma\delta P+K)/(4\sqrt A P)\); the second equation is a linear first-order ODE with smooth coefficients and has a local smooth solution for any initial value of \(\delta P\). The adjusted data satisfy \(H_a=D_0=0\) through \(O(a)\) locally while retaining the null Maxwell relation; their \(O(a)\) shift changes (H121.6) only at \(O(a^2)\). This asserts local perturbative constraint consistency, not a globally selected state or a new exact spacetime.

An independent compact smooth-wave finite-difference probe with \(\eta=0.001,t=0.0025\) gives the ratio of the measured defect to \(-11\eta t\int M\) as \(1.0005\) at 4096 spatial points; halving time improves the agreement. The exact symbolic coefficient is the proof. [Source and verification map](SOURCE_MAP.md).

## 4. Consequence and still-open gate

H118's conserved two-end rate–area relation solves the reference drift, and H120's transverse Laplacian term solves one **reduced nonnull linear shape** problem. Neither by itself supplies H117 with refoliation consistency on the evolving *physical null wave*. Equation (H121.4) identifies the missing **gradient-of-wave-intensity response** within the declared reduced canonical chart: a viable next term must cancel the \(v',v''\) functional while preserving H117's flat gate and H120's transverse result. The correction must first be extended to the full four-dimensional ADM phase space, then pass arbitrary-smear, nonflat, mixed \(D\)–\(H\), higher-order and actual ordered-operator tests on one positive domain. No unique term, coefficient, four-dimensional action or physical Dirac state is established here.
