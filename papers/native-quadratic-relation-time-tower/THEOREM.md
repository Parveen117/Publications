# QG-H125 — A quadratic relation tower repairs the next null-wave time curl for every smooth profile

8 December 2026. H124 showed that H123's compensated reduced Hamiltonian leaves a nonzero second physical-time curl on an exact classical null wave. Its quadratic profile exhibited two gradients; an unrestricted smooth profile exposes a fourth derivative as well. Four **quadratic transverse-displacement** densities now cancel the entire $O(a\eta t^2)$ curl for *arbitrary smooth local null-wave intensity*, while leaving the earlier flat, first-time and first-transverse tests untouched at their stated orders. This is a selected formal **reduced canonical** response tower, not a four-dimensional action or completed quantum gravity.

## 1. H125-T1: the second-depth response channels

Work in H86/H87's positive, x-oriented chart with $A,B,P>0$, $e^2,\kappa_g>0$, and use H122's two regular matter scalars
\[
q=\frac{e^2\pi^2+e^{-2}u^2}{2A},
\qquad j=-\frac{\pi u}{A},\qquad u=\alpha'.            \tag{H125.1}
\]
On H93's $\sigma=-1$ balanced null branch, $q=j=u^2/(e^2A)$ **and** $\delta_Nq=\delta_Nj$ for the uncorrected canonical normal flow. On H120's nonnull purely electric datum $u=0$, $j=0$ but its normal derivative is not frozen. Let $\Delta_A f=A^{-1/2}\partial_x(A^{-1/2}f')$ be the scalar proper-length Laplacian. Define four spatial weight-one densities on the selected $B=1$ transverse reference:
\[
\boxed{
\begin{aligned}
V_E&=\sqrt A(B-1)^2q,\\
V_J&=(B-1)^2j',\\
V_2&=\sqrt A(B-1)^2\Delta_A q,\\
V_3&=(B-1)^2(\Delta_A j)'.
\end{aligned}}                                             \tag{H125.2}
\]
The oriented derivatives in $V_J,V_3$ use the selected null propagation direction. These expressions divide by positive metric data, never by the wave amplitude, and stay smooth at a compact wave's zeros. As $B-1=0$ on a flat reference slice, every $V_i$ and its first normal response vanish there. For any $B=1$ datum, they preserve H117's flat first-order H–H identity. Each has the standard density transformation $\delta_f V_i=(fV_i)'$, preserving H123's exact **reduced** mixed $D$–$H$ identity.

## 2. H125-T2: all-profile next-time identity

Use H93's exact classical development and H124.2's relations with $\kappa_g=e^2=P_0=1$. Locally let $u_0^2=2\eta v(x)$ with *arbitrary positive smooth* $v$ and $\bar P(x)=1+\eta p(x)$, $p'=-v$. The left boundary invariant is $g=1+\eta d$. Let $N,M$ be compact lapses, with $N=1$ near $\operatorname{supp}M$. Start from H123's compensated density with $c_E^{\rm cov}=-(4g+33)/24$, $c_J=-1/(6g)$ and any held-fixed finite $\lambda$ multiplying $K_\perp$. Add
\[
K_{125}=K_{123}
  +\mu_E V_E+\mu_J V_J+\mu_2 V_2+\mu_3 V_3.          \tag{H125.3}
\]
The new terms have **zero** antisymmetric response at $O(\eta t)$: their $O(t)$ first normal change comes only from $\delta_N(B-1)^2=2(B-1)\delta_NB$, proportional to the lapse and symmetric under $N\leftrightarrow M$. Their genuine response starts at $O(\eta t^2)$.

The exact next-time cross coefficient, after integration by parts against arbitrary compact $M$, is
\[
\boxed{
\begin{aligned}
[\eta t^2]\mathcal F_{125}(N,M)=\int M\,\Big\{&
  \left(-4\lambda-\frac{110}{3}+16\mu_E+8\mu_J\right)v'\\
 &+\left(-4\lambda-6+8\mu_J+12\mu_2\right)v''\\
 &+(8\mu_2+16\mu_3)v'''
  +(-1+8\mu_3)v''''\Big\}\,dx .
\end{aligned}}                                               \tag{H125.4}
\]
Here $\mathcal F=\int(N\delta_MK-M\delta_NK)$ is the first-order-in-$a$ correction to the H–H bracket. The first-order boundary shift $d$ cancels. The unaugmented $\mu_i=0$ expression extends H124's quadratic-profile calculation by exposing the additional $-v''''$ response on arbitrary smooth profiles.

For every fixed finite branch $\lambda$, the **unique coefficient solution within the displayed four-density basis** is
\[
\boxed{
\mu_E=\frac{83}{48},\qquad
\mu_J=\frac{\lambda}{2}+\frac98,\qquad
\mu_2=-\frac14,\qquad
\mu_3=\frac18 .
}                                                           \tag{H125.5}
\]
Substitution makes the whole functional (H125.4) identically zero for arbitrary smooth $v,M$, hence the selected first-order null-wave H–H defect begins at $O(a\eta t^3)+O(a\eta^2t)+O(a^2)$ near the flat H93 slice. This does **not** claim an exact finite-time identity or a full off-shell constraint algebra.

**Proof.** [SECOND_TIME_CHECK.py](SECOND_TIME_CHECK.py) constructs H93's exact time jets from $B=1-\int_{x-t}^{x+t}\bar P(s)ds$, $A=[\bar P(x+t)/\bar P(x-t)]B^{-1/2}$, the exact canonical momenta and $Q_m=2\eta v(x-t)$. It keeps $A$ to $t^3$ before taking its time derivative in $R$. Its twelve-slot formal jet retains independent wave-intensity, physical-time and canonical-normal directions through $\eta^1t^2s^1$. Insert H119's entire metric and momentum normal flow, plus H87's Maxwell normal flow, into H123 and all four (H125.2) terms; on the balanced null branch use $j=q$ and $\delta_Nj=\delta_Nq$. For arbitrary symbolic $p(x)$ with $v=-p'$, the exact post-integration coefficient in $p$ derivatives is
\[
\begin{aligned}
 &(4\lambda-16\mu_E-8\mu_J+\tfrac{110}{3})p''
 +(4\lambda-12\mu_2-8\mu_J+6)p'''\\
 &\qquad+(-8\mu_2-16\mu_3)p''''
 +(1-8\mu_3)p''''' .
\end{aligned}                                               \tag{H125.6}
\]
As $p^{(n+1)}=-v^{(n)}$, this is (H125.4). The script asserts (H125.5) gives *exactly zero* as a symbolic functional identity and asserts independence of $d$. The four independent smooth local wave jets determine (H125.5) within this basis. $\square$

## 3. Preserve the earlier two branch gates

At $B=1$ all four new terms and their first normal variations vanish identically, so H123's flat first-order H–H gate and co-moving mixed identity remain. On H120's pure-electric nonnull transverse family $B-1=\epsilon c$, $V_E$ is ultralocal in the lapse under normal variation because $\delta_NQ_m=0$ at $u=0$; its antisymmetric response is zero. The other three terms contribute only $O(\epsilon^2)$ or higher to the first normal cross because the explicit $(B-1)^2$ suppresses their lapse-derivative response. Thus H123.9's **all-smear $O(a\epsilon)$ transverse cancellation** remains valid with the same $\lambda_{\rm cov}$ on that positive branch. H123's $O(a\eta t)$ cancellation also remains valid, so the selected lower gates are compatible with (H125.5).

On H93's null data, H121.7's local smooth first-order momentum-adjustment ODE applies with the new density, yielding $H_a=D_0=0$ through $O(a)$ locally. The first-order bracket result is therefore not merely a statement on the uncorrected constraint surface. On H120's nonnull test, the new energy density adds matter dependence and $V_2$ introduces derivatives of that matter energy at higher $\epsilon$ orders; H122.9's **exact algebraic** positive-electric adjustment no longer applies unchanged. A first-order-in-$a$ smooth adjustment exists formally by using the positive background $\pi$ to absorb the evaluated correction; exact finite-$a$ nonnull solvability is a separate gate.

## 4. Meaning and limits

The relation tower has a concrete use: quadratic displacement makes higher spatial responses activate one time layer later, while the dynamic null balance $q=j$ aligns energy and directed flux channels. At this layer, the four independent wave gradients $v',v'',v''',v''''$ select four coefficients. This finite-order relation is a **candidate design rule**, not a universal law. The full arbitrary-nonflat H–H bracket, $O(a\eta t^3)$ and $O(a^2)$, field-dependent branch selection, full four-dimensional action/ADM extension, boundary generators, ordered positive metric operators and physical Dirac states remain unresolved. [Source and verification map](SOURCE_MAP.md).
