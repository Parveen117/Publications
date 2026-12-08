# QG-H126 — Cubic relation responses close the third null-wave time coefficient in the selected reduced chart

8 December 2026. H125 canceled the full $O(a\eta t^2)$ Hamiltonian–Hamiltonian cross along H93's exact classical null wave for arbitrary smooth local intensity. One order later, its reduced response has a nonzero functional involving five independent spatial gradients. Five densities cubic in transverse displacement $(B-1)$ cancel that **entire** $O(a\eta t^3)$ functional for every smooth local wave profile. They preserve the previously established flat, mixed $D$–$H$, first and second null-time, and first nonnull transverse gates at the stated perturbative orders. This is an exact formal calculation in H86/H87's selected x-reduced canonical chart, not a full quantum-gravity theory.

## 1. H126-T1: a third-depth energy–flux response basis

Use H125's smooth matter scalars $q=Q_m/A$ and $j=-\pi u/A$, positive $A,B,P$, selected transverse reference $B=1$, and proper-length scalar Laplacian $\Delta_A=A^{-1/2}\partial_x A^{-1/2}\partial_x$. For the chosen x orientation, define
\[
\boxed{
\begin{aligned}
U_0&=\sqrt A(B-1)^3q,\\
U_1&=(B-1)^3j',\\
U_2&=\sqrt A(B-1)^3\Delta_Aq,\\
U_3&=(B-1)^3(\Delta_Aj)',\\
U_4&=\sqrt A(B-1)^3\Delta_A^2q .
\end{aligned}}                                             \tag{H126.1}
\]
Each is a smooth spatial weight-one density under the admitted orientation-preserving x-diffeomorphisms. In particular these expressions never divide by the wave amplitude. On $B=1$, each density and its first normal variation vanish. Near H93's flat initial slice, the only potential $O(t^2)$ variation comes from $\delta_N(B-1)^3=3(B-1)^2\delta_NB$; it is pointwise lapse-proportional and cancels after antisymmetrization. Hence the five new channels first affect the H–H cross at $O(a\eta t^3)$. Their density weights preserve H123's exact **reduced classical mixed** $D$–$H$ identity.

## 2. H126-T2: exact arbitrary-profile third-time functional

In H124–H125's selected units $\kappa_g=e^2=P_0=1$, choose an arbitrary positive smooth local wave intensity $u_0^2=2\eta v(x)$, $v=-p'$, and H93's exact classical development. Let $g=1+\eta d$ be the held-fixed left-end rate–area invariant; $d$ is left arbitrary. Keep H125's already fixed coefficients
\[
\mu_E=\frac{83}{48},\qquad
\mu_J=\frac{\lambda}{2}+\frac98,\qquad
\mu_2=-\frac14,\qquad
\mu_3=\frac18
                                                               \tag{H126.2}
\]
with any held-fixed finite branch value $\lambda$ multiplying H120's $K_\perp$. Add $\sum_{i=0}^4\nu_iU_i$ to H125's correction. For compact lapses $M,N$ with $N=1$ near $\operatorname{supp}M$, the first-order-in-$a$ third-time cross is
\[
\boxed{
\begin{aligned}
[\eta t^3]\mathcal F(N,M)=\int M\Big[
 &(2\lambda+32\nu_0+16\nu_1+\tfrac{903}{8})p''\\
 &+(6\lambda+16\nu_1+24\nu_2+\tfrac{94}{3})p'''\\
 &+(\tfrac{8\lambda}{3}+16\nu_2+32\nu_3+\tfrac73)p''''\\
 &+(16\nu_3+40\nu_4+\tfrac32)p'''''
 +(16\nu_4+1)p''''''\Big]dx .
\end{aligned}}                                               \tag{H126.3}
\]
The first-order boundary shift $d$ cancels. With $\nu_i=0$, this exhibits the next obstruction of the H125 density, including a fifth derivative of $v$ since $p''''''=-v^{(5)}$.

The five independent smooth local wave jets yield a **unique solution within the displayed five-density basis** for each fixed $\lambda$:
\[
\boxed{
\nu_0=-\frac{2113}{768},\qquad
\nu_1=-\frac{\lambda}{8}-\frac{149}{96},\qquad
\nu_2=-\frac{\lambda}{6}-\frac{13}{48},\qquad
\nu_3=\frac1{16},\qquad
\nu_4=-\frac1{16}.}                                  \tag{H126.4}
\]
Substitution makes (H126.3) zero as a functional identity for **every** smooth local $p$, positive local $v=-p'$, and compact $M$. The selected first-order null-wave H–H defect therefore starts, in this formal time/intensity expansion, at $O(a\eta t^4)+O(a\eta^2t)+O(a^2)$.

**Proof.** [CUBIC_RESPONSE_CHECK.py](CUBIC_RESPONSE_CHECK.py) expands H93's closed $A,B,P,R,Q_m$ expressions, retaining $A$ through time degree four before differentiating it to construct $R$ through degree three. A sixteen-slot jet keeps independent wave intensity $\eta^1$, physical time $t^3$, and canonical normal direction $s^1$. It inserts the complete H119.8 metric/momentum normal flow and H87.7's Maxwell variation into H125 plus (H126.1). On the preserved null branch, $q=j$ and $\delta_Nq=\delta_Nj$, so their common normal jet is valid for this test. Extract $\eta t^3s$ and integrate by parts against an arbitrary symbolic lapse $M$; exact simplification gives (H126.3). The script solves the five linear coefficients symbolically, asserts (H126.4) and the zero functional, and verifies independence of $d$. No finite-grid or fitted-profile calculation enters the identity. $\square$

## 3. Lower gate compatibility and limit

The cubic factor makes $U_i$ flat-silent and their first nonzero antisymmetric null time contribution $O(\eta t^3)$, so H123's compensated mixed bracket and H125's lower null-time identities retain their scopes. On H120's positive-electric reduced nonnull family $u=0,B-1=\epsilon c$, $U_0$ has ultralocal normal response, while $U_1$–$U_4$ first enter the shape cross at $O(\epsilon^3)$ or later. Hence H123.9's arbitrary-smear $O(a\epsilon)$ transverse cancellation is unchanged. On H93's exact classical background, H121.7's local first-order corrected-constraint ODE still applies because the new density is smooth at positive $A,B,P$.

The pattern suggests a **finite-depth response hierarchy**: powers of transverse displacement can delay the activation of higher matter-gradient channels. The first three time orders do not determine a convergent infinite tower, a unique coupling or a universal all-branch law. General nonflat H–H closure, $O(a\eta t^4)$, $O(a\eta^2t)$, $O(a^2)$, a four-dimensional covariant action and off-shell ADM extension, boundary generators, positive operator domain and a nonzero physical Dirac state remain open. [Source and verification map](SOURCE_MAP.md).

## 4. 9 December 2026 scope clarification: clock-free origin and the 4D test

The framework's proposed native starting point is a typed cut/recognition relation with ordered composition, retained source and complementary history, and a balance condition. An elapsed-time coordinate and a spacetime dimension are **not** native assumptions. H80 provides a selected finite algebraic example of an active zero: separate positive readings exchange under ordered turns while their signed balance vanishes, before a physical clock is calibrated. It is a model example, not a derivation of the full gravitational law.

In H93 and H121–H126, `t` belongs to a separately admitted **classical Einstein–Maxwell solution** in a selected chart. The coefficients of `t`, `t^2` and `t^3` are tests of how this reduced ADM ansatz responds along that classical solution. They do not assign elapsed seconds to a lambda-tower depth, a prime rotation or a native recognition step. The displayed time expansions use the calculus of this chosen comparison chart; no construction of that chart from a clock-free primitive follows from the calculation.

The full four-dimensional covariant action and off-shell ADM algebra are an **open correspondence gate when claiming recovery of general relativity/Einstein–Maxwell dynamics**. They are not prerequisites for defining a native relation-based gravity theory. Conversely, the reduced H–H cancellations here do not establish a native clock-free gravity law merely by dropping `t`: the map from native histories and balances to the ADM fields, lapse/shift, observables and calibrated clocks has not been built.

Two independent research obligations therefore remain. First, formulate a native, finite-composition transition/constraint rule on typed relational histories, show its balance is stable under all admitted compositions and observer changes, and define invariant physical readings without presupposing a clock. Its minimum may depend on the declared observer and history; H80's moving-minimum constructions illustrate this dependence without selecting a gravitational constant. Second, construct and test an explicit adapter from that rule to the observed classical spacetime regime. If the claim is Einstein–Maxwell recovery, the adapter must also reproduce the relevant four-dimensional covariance and constraint consistency. Quantum physical states, calibration and falsifiable readings are open in either route.

Read with [RKF's native construction rule](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/main/AGENTS.md), [AI research guide](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/main/AI_RESEARCH_GUIDE.md), and [H80's clock-free example](../native-clockfree-recognition-return/THEOREM.md). This section corrects the interpretation of the gate; it makes no change to H126.1–H126.4 or their stated reduced calculation.
