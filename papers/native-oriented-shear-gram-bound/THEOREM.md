# QG-H176 — Oriented shear Gram determinant and the complementary-cut bound

10 December 2026. H148's transverse spin curvature is a commutator of
two metric changes. H170 supplies a full transverse ADM chart and an
exactly constrained pair whose spin signs differ. This note identifies
the exact **oriented area** carried by those two changes. Their
quadratic Gram record fixes the magnitude of one selected curvature
component, while an orientation bit fixes its sign. Orthogonal
tracefree changes saturate a sharp bound; in the transverse physical
plane their principal axes are separated by 45 degrees. These are
identities within a supplied metric and foliation, not a universal
\(\sqrt2\) correction or a native cut-to-metric law.

## 1. The selected normal and spatial responses

Use H148's block metric with positive transverse \(G_{ab}\) and,
locally, an ADM base metric with \(N>0\), \(A>0\) and longitudinal
shift \(\xi\):

\[
 g_{\rm base}=-N^2dt^2+A(dx+\xi dt)^2,\qquad
 n=N^{-1}(\partial_t-\xi\partial_x),\quad
 s=A^{-1/2}\partial_x.                                  \tag{H176.1}
\]

The future normal and proper spatial directions \(n,s\) are
orthonormal and ordered. Let

\[
 V_n=G^{-1}n(G),\quad V_s=G^{-1}s(G),\qquad
 W_i=V_i-\tfrac12\operatorname{tr}(V_i)I_2
 \quad(i=n,s).                                           \tag{H176.2}
\]

Each \(V_i\) is selfadjoint for the positive \(G\)-inner product.
At a marked event choose an oriented transverse orthonormal frame
\(E^{\mathsf T}GE=I\). Write

\[
 E^{-1}W_nE=aK+bL,\qquad E^{-1}W_sE=cK+dL,
 \quad K=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\
 L=\begin{pmatrix}0&1\\1&0\end{pmatrix},\
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.                 \tag{H176.3}
\]

Define the two shear strengths and their symmetric Gram pairing by

\[
 \sigma_n^2=\tfrac12\operatorname{tr}(W_n^2)=a^2+b^2,\quad
 \sigma_s^2=\tfrac12\operatorname{tr}(W_s^2)=c^2+d^2,\quad
 m=\tfrac12\operatorname{tr}(W_nW_s)=ac+bd.              \tag{H176.4}
\]

They are real and are independent of an oriented orthonormal-frame
rotation. The marked transverse orientation determines the sign of
the Levi-Civita curvature coefficient \(f\) by
\(F^{\rm orth}(n,s)=fJ\).

### H176-T1: exact Gram determinant and sharp bound

On every H148 block metric for which (H176.1) is defined,

\[
 \boxed{f=\tfrac12(ad-bc),\qquad
        4f^2=\sigma_n^2\sigma_s^2-m^2
        =\det\begin{pmatrix}\sigma_n^2&m\\m&\sigma_s^2\end{pmatrix},
        \qquad |f|\le\tfrac12\sigma_n\sigma_s.}           \tag{H176.5}
\]

When both strengths are nonzero, equality in the last bound holds
exactly when \(m=0\): the two shear-response vectors \((a,b)\)
and \((c,d)\) are orthogonal. Each nonzero tracefree symmetric
matrix has an unoriented principal axis \(\theta\) with coefficient
direction \((\cos2\theta,\sin2\theta)\). Hence equality means a
**45-degree principal-axis separation modulo 90 degrees**.
Equal response magnitudes, an equal energy split, or a universal
axis rescaling do not follow.

**Proof.** H148.3 evaluated on \(n,s\) gives
\(F(n,s)=-[V_n,V_s]/4\). Scalar trace parts commute. Since
\([K,L]=-2J\), conjugation by \(E\) gives
\(F^{\rm orth}(n,s)=(ad-bc)J/2\). The two-dimensional
Lagrange identity
\((ad-bc)^2=(a^2+b^2)(c^2+d^2)-(ac+bd)^2\)
proves the determinant and bound. Under \(E\mapsto ER(\varphi)\),
both coefficient vectors rotate through the same angle \(-2\varphi\)
for the convention \(R(\varphi)=\exp(\varphi J)\);
their norm, dot product and signed determinant stay fixed.
Reflection reverses the declared orientation and the sign of \(f\).
\(\square\)

The area rate \(\operatorname{tr}V_i/2\) drops out of this selected
commutator. Under a positive transverse conformal change
\(G\mapsto e^{2\chi}G\), the rates gain
\(2i(\chi)I\), so \(W_n,W_s\) and their Gram determinant are
unchanged. This is H168's metric-lift ambiguity in differential
form: these shear records do not determine transverse area.

## 2. H176-T2: a proper-rate scalar misses orientation

On H170's canonical chart, the normal metric flow has no lapse
gradient, so \(n(G)=\{G,H_0[1]\}\) when evaluated with unit lapse
and zero shift. Define the foliation-relative scalar

\[
 \boxed{d_{\rm full}
  =\tfrac14\bigl(\operatorname{tr}(V_n^2)
                  -\operatorname{tr}(V_s^2)\bigr).}      \tag{H176.6}
\]

It is invariant under transverse frame rotations and admitted
longitudinal spatial diffeomorphisms. For H86's isotropic transverse
sector \(G=B I_2\), let
\(t=\{B,H_0[1]\}/B=-2\kappa\sqrt A\,\Pi/B\) and
\(u=D_s\log B\). Then \(V_n=tI_2\), \(V_s=uI_2\), and

\[
 \boxed{d_{\rm full}=(t^2-u^2)/2=d_{\rm H165}.}          \tag{H176.7}
\]

This is a **canonical scalar extension**, not a claim that H165's
counterterm or its normal bracket extends to the full chart.
The scalar \(d_{\rm full}\), even supplemented by the unsigned
Gram matrix in (H176.5), cannot select the sign of \(f\).

H170's exactly constrained opposite-spin pair makes this sharp.
With \(\kappa=e^2=A=1\), \(\beta=\eta=1/4\),
\(\sigma(x)=\eta\sin x\), \(G=e^{\sigma L}\) and
\(P_\pm=G^{-1/2}(I\pm\beta K)G^{-1/2}\), its symmetric-root
orthonormal frame gives

\[
 E^{-1}V_nE=-6I_2\pm4\beta K,\qquad
 E^{-1}V_sE=\sigma'(x)L,\qquad
 d_{\rm full}=18+8\beta^2-\frac{\sigma'(x)^2}{2},
 \quad f_\pm(x)=\pm2\beta\sigma'(x).                    \tag{H176.8}
\]

Thus the two positive-energy constrained data have identical
\(G\), Maxwell data, \(d_{\rm full}\), the squared strengths
\(\sigma_n^2,\sigma_s^2\), their smooth spatial derivatives, and
\(m=0\) on the displayed slice, while
the oriented curvature signs differ. At \(x=0\),
\(\sigma_n=1,\ \sigma_s=1/4,\ f_\pm=\pm1/8\);
both saturate the bound \(|f|=\sigma_n\sigma_s/2\).
When \(\beta=0\) the normal shear vanishes and \(f=0\),
although the common area normal rate and electric energy can
remain nonzero. These controls concern the stated classical
Einstein–Maxwell chart; no quantum cut carrier follows.

## 3. Finite-loop inequality and scope

On an oriented contractible base disk \(D\) on which H148's
transverse frame is smooth, the signed H147 parallel-vector
angle is \(\Theta=-\int_Dd\omega\). Since
\(d\omega=fN\sqrt A\,dt\wedge dx\), H176.5 gives

\[
 \boxed{|\Theta|
  \le\tfrac12\int_D \sigma_n\sigma_s\,N\sqrt A\,dt\,dx,
  \qquad |e^{i\Theta}-1|\le|\Theta|.}                    \tag{H176.9}
\]

The first inequality is sharp pointwise. Integrated equality
requires pointwise saturation almost everywhere and a common
curvature sign wherever the curvature is nonzero. A proper
orthochronous Lorentz boost of \((n,s)\) preserves \(f\), since
the ordered base area is invariant. It also preserves
\(d_{\rm full}\), the negative Lorentz contraction of the
matrix one-form \(G^{-1}dG\) with itself under the trace, divided
by four. The separate strengths and the bound's integrand can
depend on the boost. Selection of a spacetime region for a
physical measurement needs additional data.

H148 already derived the spin commutator; H176 is its elementary
two-dimensional Gram and norm reformulation with H170's exact
constrained saturation control. It neither changes Einstein's
equations nor proves a new physical information invariant.
The missing gates are a native source law for \(G\) and its two
shear modes, a common bracket/holonomy completion on full
phase space, and physical quantum constraints and states.
[Sources and exact controls](SOURCE_MAP.md).
