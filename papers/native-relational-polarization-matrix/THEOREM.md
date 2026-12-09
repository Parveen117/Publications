# QG-H141 — A relational polarization matrix beyond the area-only observer

9 December 2026. H136's exact transverse area determines positive
source intensity in H93's calibrated classical family, while H137
exhibits continuously different two-polarization Maxwell sources
with the same complete metric. H138 retains a paired-event dot/wedge
record, but has no physical instrument map. This packet constructs a
**classical gauge-field reading** between those levels: a positive
two-by-two matrix formed from both gauge-invariant Maxwell field
components. It is invariant under H87's longitudinal spatial
relabelings, distinguishes some H137 same-metric sources through its
determinant, and has an exact finite relation to the moving boundary
area. Its remaining signed-orientation blindness is explicit.

## 1. Admitted two-polarization chart and matrix

On H87's selected smooth positive x-reduced chart with \(A>0\), let
\(u_a=F_{xa}=\partial_x\alpha_a\), \(a=y,z\), and assume sufficient
compact matter support. The two transverse Maxwell components are
the independent gauge-invariant field-strength readings in this
polarization sector. Define

\[
 \boxed{\mathsf M_{ab}=\frac1{e^2}
        \int_{\mathbb R}\frac{u_a(x)u_b(x)}{\sqrt{A(x)}}\,dx,
 \quad a,b\in\{y,z\}.}                          \tag{H141.1}
\]

The transverse marked torus supplies a fixed equal-y/z physical
comparison frame. Under a simultaneous constant **orthogonal frame
change** of both source components, \(\mathsf M\mapsto
R\mathsf M R^T\); trace and determinant do not depend on that
common orientation. The finite coordinate chart is an admitted
Einstein–Maxwell comparison, not a native two-dimensional quantum
event carrier or a universal apparatus.

## 2. H141-T1: positive spatial and classical square properties

For any real column \(c\in\mathbb R^2\),

\[
 c^T\mathsf M c
 =\frac1{e^2}\int\frac{(c\cdot\boldsymbol u)^2}{\sqrt A}\,dx
 \ge0,
 \quad \det\mathsf M\ge0,
 \quad 0\le\frac{4\det\mathsf M}{(\operatorname{tr}\mathsf M)^2}
 \le1\quad(\operatorname{tr}\mathsf M>0).        \tag{H141.2}
\]

The final inequality is the elementary eigenvalue bound for a
positive two-by-two matrix; its normalized determinant is a declared
**observer contrast**, not a new universal information constant.

Under a compact x-shift \(\xi\), H87.9 gives
\(\delta_\xi u_a=(\xi u_a)'\) and
\(\delta_\xi\sqrt A=(\xi\sqrt A)'\). Consequently
\(u_a u_b/\sqrt A\) is a spatial weight-one density:

\[
 \boxed{\delta_\xi\mathsf M_{ab}=0.}          \tag{H141.3}
\]

For the classical two-polarization extension of H87.13, the direct
Maxwell H–H brackets add over the independent \(a\) labels, their
cross-flavor brackets vanish, and the antisymmetrized local
gravity–matter brackets cancel by the same metric dependence as
H87. Thus the selected reduced classical normal-square is the
spatial generator with \(\beta(A)=(NM'-MN')/A\). In the convention
\(\delta_NF=\{F,H_0[N]\}\),

\[
 \boxed{[\delta_N,\delta_M]\mathsf M_{ab}
 =-\{\mathsf M_{ab},D_0[\beta(A)]\}=0.}      \tag{H141.4}
\]

The field-dependent-smearing term vanishes because this functional
depends on \(A,\boldsymbol\alpha\), but on no momentum conjugate to
\(A\), so \(\{\mathsf M_{ab},A(x)\}=0\).
This is a **classical reduced spatial/gauge-square test**, not
invariance under individual normal deformations. Its trace is
H135's positive null-wave energy extended to two polarizations and
generically changes under a single normal move.

## 3. H141-T2: equal exact metric, unequal frame-invariant determinant

Use H137.5's separated smooth compact packets with
\(\boldsymbol\alpha_0^{(\theta)}=(\phi+\cos\theta\,\psi,
\sin\theta\,\psi)\). On the initial \(A=1\) slice put
\(K_\phi=e^{-2}\int\phi'^2dx>0\) and
\(K_\psi=e^{-2}\int\psi'^2dx>0\), where
\(e^{-2}=1/e^2\) denotes the gauge coupling reciprocal.
Then

\[
 \boxed{\mathsf M_\theta(0)
 =K_\phi\begin{pmatrix}1&0\\0&0\end{pmatrix}
 +K_\psi\begin{pmatrix}
   \cos^2\theta&\cos\theta\sin\theta\\
   \cos\theta\sin\theta&\sin^2\theta
 \end{pmatrix},\quad
 \operatorname{tr}\mathsf M_\theta=K_\phi+K_\psi,\quad
 \det\mathsf M_\theta=K_\phi K_\psi\sin^2\theta.}
                                                        \tag{H141.5}
\]

**Proof.** The disjoint supports remove the \(\phi'\psi'\)
cross terms. Expand the two rank-one contributions and take the
two-by-two determinant. \(\square\)

For every \(\theta\), H137 proves the **same entire exact metric**:
area profile, curvature and H136's end ratio agree. The scalar
\(\operatorname{tr}\mathsf M\) also agrees. But the
frame-invariant determinant is zero at \(\theta=0\) and strictly
positive at \(\theta=\pi/2\); it detects a relation between the
two differently polarized packets. It still identifies
\(\theta\) and \(-\theta\), as well as other angles with the same
\(\sin^2\theta\); H138's oriented wedge plus a source event
selection retains information the symmetric matrix cannot.

## 4. H141-T3: finite matrix graph against a changing boundary area

On the positive H137/H93 slab, let
\(b=B_-(t)=1-2\kappa_gP_0t\) and
\(\Delta(b)=(1-b)/(\kappa_gP_0)=2t\). The exact solution has
\(\boldsymbol u(t,x)=\boldsymbol u_0(x-t)\) and H135.6's
longitudinal \(A(t,x)\), with \(P'= -|\boldsymbol u_0|^2/(2e^2)\).
Changing variable \(a=x-t\) in (H141.1) gives the **entire**
two-by-two finite relational graph

\[
 \boxed{\mathsf M_{ij}(b)=\frac1{e^2}
 \int_{\mathbb R}u_{0i}(a)u_{0j}(a)
 \sqrt{\frac{P(a)}{P(a+\Delta(b))}}
 \left[1-\kappa_g\int_a^{a+\Delta(b)}P(z)dz\right]^{1/4}
 da.}                                                 \tag{H141.6}
\]

For H137's separated packets, the common positive weight in
(H141.6) depends only on \(\phi'^2+\psi'^2\), so write its two
positive packet integrals as \(K_\phi(b),K_\psi(b)\). Exactly as
in (H141.5),

\[
 \boxed{\operatorname{tr}\mathsf M_\theta(b)
 =K_\phi(b)+K_\psi(b),\qquad
 \det\mathsf M_\theta(b)
 =K_\phi(b)K_\psi(b)\sin^2\theta.}          \tag{H141.7}
\]

Thus a finite chart relation eliminates \(t\) from the **displayed
matrix/area graph**, while its relative-polarization contrast remains
visible and all area/trace readings remain angle-blind. The proof
uses H137's exact chosen foliation, its fixed torus, boundary
normalization, source preparation and \(P_0\). Eliminating the label
does not establish refoliation-invariant Dirac observability or a
physical clock. No detector noise or quantum matrix operator is
addressed.

## 5. Native and quantum obligation

H138's cut/record predicts that a retained intensity cut can lose
the paired orientation. H141 supplies a **classical Maxwell-field
matrix** that recovers part of it without relying on an absolute
transverse frame; its determinant is a proposed extra measurement
target, not the missing universal gravitational action. A full
native lambda/compass construction would have to select the
source windows, transport the signed and complementary records,
derive its metric correspondence and match the selected matrix
after zero specialization. H139/H140 show that adding both
polarizations also changes the quantum mixed-constraint target;
the positive classical matrix does not close that algebra or
construct a physical quantum state. [Source and review map](SOURCE_MAP.md).
