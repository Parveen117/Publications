# QG-H119 — A nonflat transverse mode defeats the four-term first-order H–H trial

8 December 2026. H117 passed the first-order H–H test on H93's flat null-wave initial slice; H118 found a conserved boundary reference for its exact classical evolution. Neither result proves closure after the spatial geometry becomes nonflat. Here a positive, smooth **reduced** ADM–Maxwell constraint family is constructed with a transverse metric mode. The four-term local response in H117.8 has a nonzero first-order H–H bracket on that constraint family. The leading coefficient is derived exactly. This is a scoped obstruction to the current correction, not a no-go for quantum gravity or for additional curvature/momentum terms.

## 1. H119-T1: a nonflat constraint-satisfying family

Use the H86/H87 reduced periodic x-chart as an **auxiliary local test** of H117's line-density formula; keep its unnormalized local Schwarzian \(\mathfrak S_{\mathbb R}\), not H104's circle-normalized projective response. Set
\[
\kappa_g=\frac1{10},\quad e^2=1,\quad
A=1,\quad B=1+\epsilon c,\quad
P=2+\frac34\epsilon c,\quad R=\frac34,\quad
c(x)=\cos(2x),\quad g=\frac1{10}.                  \tag{H119.1}
\]
For sufficiently small nonzero real \(\epsilon\), \(B>0\). With \(u=\alpha'=0\), define
\[
Q(\epsilon,x):=
-\kappa_g\left(\frac{P^2}{B}-4PR\right)
-\frac{B''}{\kappa_g}
+\frac{(B')^2}{4\kappa_g B},\qquad
\pi(x)=\sqrt{2Q(\epsilon,x)}.                       \tag{H119.2}
\]
At \(\epsilon=0\), \(Q=1/5>0\), so continuity makes \(\pi\) real, smooth and positive for all sufficiently small \(|\epsilon|\). The reduced constraints vanish **pointwise**:
\[
\mathcal H_0
=\kappa_g(P^2/B-4PR)
+\frac{B''}{\kappa_g}-\frac{(B')^2}{4\kappa_g B}+Q=0,
\quad
\mathcal D_0=-2P'+2RB'+\pi u=0,\quad
\mathrm{Gauss}=0.                                  \tag{H119.3}
\]
The momentum identity uses \(P'=(3/4)B'\). The first electric energy variation is
\[
Q(\epsilon,x)=\frac15+\frac{1613}{40}\epsilon\cos2x+O(\epsilon^2). \tag{H119.4}
\]
This **nonnull** Maxwell polarization is a constraint test of the reduced chart. H87.14 warns that its equality of the two transverse metric components need not be preserved by full four-dimensional evolution.

## 2. H119-T2: exact leading failure of the proposed correction

Let \(K[A,B,P,R]\) be the local correction density in H117.8 with the same four terms and \(g=1/10\) held fixed:
\[
K=A^{-1/2}\left(
-\mathfrak S_{\mathbb R}[A]
+bW_{1,\mathbb R}
+T_3
+c_{\rm tr}W_{{\rm tr},\mathbb R}\right),\qquad
b=-\frac2{3g},\quad c_{\rm tr}=\frac2{3g}.          \tag{H119.5}
\]
All four terms are well defined on (H119.1), and \(H_a[N]=H_0[N]+a\int NK\,dx\). For \(N=1\), \(M=c=\cos2x\), write \(\delta_NK=\{K,H_0[N]\}\). Direct expansion of the **full** H86/H87 canonical normal flow around \(\epsilon=0\) gives
\[
\boxed{\begin{aligned}
[\epsilon]\,\delta_1K&=-\frac{12}{5}\cos2x,\\
[\epsilon]\,\delta_cK&=\frac4{75}-\frac{733}{150}\cos4x.
\end{aligned}}                                      \tag{H119.6}
\]
The bracket correction is \(\int(N\delta_MK-M\delta_NK)dx\). Since the zeroth-order antisymmetric integral vanishes, (H119.6) yields
\[
\boxed{\{H_a[1],H_a[c]\}-D_0[c']
=\frac{188\pi}{75}\,a\epsilon
+O(a\epsilon^2)+O(a^2).}                            \tag{H119.7}
\]
At \(A=1\), the classical structure function is \(1/A=1\); the classical bracket is \(D_0[c']=0\) by (H119.3). Thus the proposed four-term first-order H–H trial is **not first class on this nonflat reduced constraint family**.

**Derivation of (H119.6).** Use the exact H86 curvature density \(-\mathcal C/(2\kappa_g)\) and H87 Maxwell \(Q/\sqrt A\). At arbitrary \(A,B\), the normal flow has
\[
\begin{aligned}
\delta_NA&=N\kappa_g(2A^{3/2}P/B-4\sqrt A R),\\
\delta_NB&=-2\kappa_gN\sqrt A P,\\
\delta_NP&=-N\kappa_g(3\sqrt A P^2/(2B)-2PR/\sqrt A)
+\frac{NQ}{2A^{3/2}}
-\frac{N(B')^2}{8\kappa_g A^{3/2}B}
-\frac{N'B'}{2\kappa_g A^{3/2}},\\
\delta_NR&=\frac{N\kappa_g A^{3/2}P^2}{2B^2}
-\frac12\left[
\left(\frac{N}{\kappa_g\sqrt A}\right)''
+\frac{N(B')^2}{4\kappa_g\sqrt A B^2}
+\left(\frac{NB'}{2\kappa_g\sqrt A B}\right)'
+\left(\frac{NA'}{2\kappa_g A^{3/2}}\right)'
\right].
\end{aligned}                                       \tag{H119.8}
\]
Insert (H119.1)–(H119.4) into (H119.8), then differentiate the explicit
\(\mathfrak S_{\mathbb R}[A]=A''/(2A)-5(A')^2/(8A^2)\),
\(W_{1,\mathbb R}=D\mathfrak S_{\mathbb R,A}[\Gamma]\),
\(T_3=A(\Gamma/A-g)^3/(24g)\), and
\(W_{{\rm tr},\mathbb R}=\mathfrak S_{\mathbb R}[A e^{-\kappa_gP\sqrt A(B-1)}]-\mathfrak S_{\mathbb R}[A]\).
Keep the coefficient linear in \(\epsilon\). The cubic \(T_3\) has zero contribution at this order because \(\Gamma/A-g=0\) at the homogeneous reference. Exact differentiation and trigonometric simplification give (H119.6). Finally \(\int_0^{2\pi}\cos^2(2x)dx=\pi\), while \(\cos4x\) averages to zero, so
\(\int([\epsilon]\delta_cK-c[\epsilon]\delta_1K)dx
=8\pi/75+12\pi/5=188\pi/75\). \(\square\)

## 3. The failure persists on a corrected constraint surface

At (H119.1), \(K\) is independent of \(\pi,\alpha\). For small enough formal \(|a|\), replace only the electric momentum by
\[
\boxed{\pi_a(x)=\sqrt{2[Q(\epsilon,x)-aK(\epsilon,x)]}.} \tag{H119.9}
\]
Then the **full trial** reduced constraints satisfy \(H_a=D_0=\mathrm{Gauss}=0\) exactly on this family: the positive electric term cancels \(aK\), and \(u=0\) keeps the momentum constraint independent of \(\pi_a\). The \(O(a)\) datum adjustment changes (H119.7) only at \(O(a^2)\). Thus the nonzero leading \(a\epsilon\) bracket cannot be dismissed as testing the wrong trial constraint surface.

An independent fourth-order finite-difference and complex-directional calculation finds \((\{H_a[1],H_a[c]\}-D[c'])/(a\epsilon)\to7.87492558\ldots=188\pi/75\) as \(\epsilon\to0\), while its sampled \(H_0,D_0\) residuals approach numerical zero. This is a verification of the analytic coefficient, not the source of the theorem. [Source and verification map](SOURCE_MAP.md).

## 4. Consequence for full quantum gravity

The H117/H118 boundary anchor resolves a reference problem but does **not** repair the geometry-dependent response. A viable next correction must cancel the transverse-curvature/momentum cross mode on a common constraint surface, retain the exact flat null-wave result and obey the mixed \(D\)–\(H\) anomaly condition. H93's actual \(t>0\) nonflat null-wave slice also gives a nonzero residual in an independent convergent numerical normal-flow probe; an analytic expression on that full four-dimensional sector remains a separate gate. Nothing here fixes the coupling \(a\), proves a positive quantum metric, higher orders, boundary charges or a physical state.
