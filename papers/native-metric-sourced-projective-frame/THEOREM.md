# QG-H104 — The moving projective frame is an ADM metric coordinate

8 December 2026. H103 identified a candidate circle projective response for the selected chiral stress, but left its moving coordinate \(X\) unconstructed. H86's positive longitudinal ADM metric already supplies it: normalized cumulative proper length. This packet derives the frame, its finite diffeomorphism law, and a cotangent rechart of the admitted ADM phase space. No new propagating field is added. This resolves a **kinematic origin** of the frame on a selected joint circle regulator; it does not cancel the Virasoro extension or solve the local quantum constraints.

## 1. H104-T1: construct the frame from the metric

Use a dimensionless spatial circle \(x\sim x+2\pi\) with H86's positive longitudinal metric \(A(x)=a(v_x(x))>0\). This is a **new joint periodic kinematic regulator** for metric and H97's matter current. H93's nonperiodic two-end exact evolution is not identified with a periodic solution. Define
\[
r(x)=\sqrt{A(x)},\qquad
\bar r=\frac1{2\pi}\int_0^{2\pi}r(s)\,ds,\qquad
\boxed{X_A(x)=\frac1{\bar r}\int_0^x r(s)\,ds.}       \tag{H104.1}
\]
Then \(X_A(0)=0\), \(X_A(x+2\pi)=X_A(x)+2\pi\), and \(X_A'=r/\bar r>0\). Conversely
\[
\boxed{A=\bar r^2(X_A')^2.}                         \tag{H104.2}
\]
Thus \((\bar r,X_A)\) is an invertible rechart of positive longitudinal metrics. The basepoint anchors the additive constant. \(\bar r\) retains the global length scale; \(X_A\) records its spatial distribution. H103's projective response has the explicit metric form
\[
\boxed{\mathfrak S[A]
=\frac{A''}{2A}-\frac{5(A')^2}{8A^2}
+\frac{A}{2\bar r^2}-\frac12.}                       \tag{H104.3}
\]
At \(A=1\), \(X_A=x\) and \(\mathfrak S[A]=0\). Every constant positive \(A\) also has \(X_A=x\) and zero response; its scale remains in \(\bar r\).

**Proof.** Positivity gives winding and monotonicity, and (H104.2) gives the inverse. Insert \(X'=r/\bar r\), \(X''=r'/\bar r\), and \(X'''=r''/\bar r\) in H103.1, then differentiate \(r=\sqrt A\). \(\square\)

## 2. H104-T2: exact finite covariance, including the basepoint

For an orientation-preserving circle diffeomorphism lift \(\varphi(x+2\pi)=\varphi(x)+2\pi\), the active metric transformation inherited from H86 is
\[
A^\varphi(x)=(\varphi'(x))^2A(\varphi(x)).            \tag{H104.4}
\]
Changing variables in the length integral gives \(\bar r[A^\varphi]=\bar r[A]\) and the **exact** relation
\[
\boxed{X_{A^\varphi}(x)
=X_A(\varphi(x))-X_A(\varphi(0)).}                  \tag{H104.5}
\]
H103's projective response is unchanged by a constant shift of \(X\). Its composition law is now **sourced by the ADM metric**:
\[
\boxed{\mathfrak S[A^\varphi]
=(\varphi')^2\mathfrak S[A]\circ\varphi
+\mathfrak S[\varphi].}                             \tag{H104.6}
\]
Infinitesimally H86.8 gives \(\delta_f A=fA'+2Af'\); on the same periodic chart,
\[
\boxed{\delta_f X_A=fX_A'-f(0)X_A'(0),\qquad
\delta_f\mathfrak S[A]
=f\mathfrak S'[A]+2f'\mathfrak S[A]+f'''+f'.}       \tag{H104.7}
\]
The anchor term preserves \(X_A(0)=0\), but drops out of the projective response. At \(A=1\), its value is zero while its variation is \(f'''+f'\). For \(A=(1+\epsilon\cos 2x)^2\), \(|\epsilon|<1\), one has \(\bar r=1\), \(X_A=x+(\epsilon/2)\sin 2x\), and
\[
\mathfrak S[A]=-3\epsilon\cos 2x+O(\epsilon^2).      \tag{H104.8}
\]
This is the \(m=2\) projective mode corresponding to H97's first nonzero current-stress return. Symbolic differentiation of (H104.3) with arbitrary smooth \(A,f\) gives zero residual in (H104.7), without a small-amplitude assumption.

## 3. H104-T3: its canonical partner is already in ADM

Write H86's restricted one-form on the circle as \(\Theta=\int(\Pi\,\delta A+p_\perp\,\delta v_\perp)dx\). Set \(p_r=2r\Pi\). Since \(r=\bar r X_A'\), integration by parts with \(\delta X_A(0)=\delta X_A(2\pi)=0\) yields
\[
\boxed{\Theta=P_{\bar r}\,\delta\bar r
+\int_0^{2\pi}p_X\,\delta X_A\,dx
+\int_0^{2\pi}p_\perp\,\delta v_\perp\,dx,}
\quad
P_{\bar r}=\int_0^{2\pi}p_r X_A' dx,\quad
p_X=-\bar r\,p_r'.                                  \tag{H104.9}
\]
Here \(\int p_Xdx=0\). Conversely \(p_X\) fixes periodic \(p_r\) up to a constant; \(P_{\bar r}\) fixes that constant. This is a cotangent rechart rather than a second physical scalar. The anchored/zero-mean bracket must be respected when quantizing.

The longitudinal part of H86's shift generator becomes
\[
\boxed{D_g[f]=\int_0^{2\pi}
f\bigl(p_X X_A'+p_\perp v_\perp'\bigr)dx.}         \tag{H104.10}
\]
The zero integral of \(p_X\) makes its contraction with the anchored variation (H104.7) equal to (H104.10). This supplies the **classical generator action** missing in H103 from the admitted ADM action and symplectic form.

**Proof.** Substitute \(\delta A=2r\delta r\) and \(\delta r=X_A'\delta\bar r+\bar r\delta X_A'\) in \(\Theta\). The boundary term vanishes. H86's longitudinal generator is
\(\int f(\Pi A'+2\Pi A f')dx
=\int p_r(fr)'dx
=-\int fr p_r'dx
=\int fp_X X_A'dx\). \(\square\)

## 4. The quantum gate that remains

Under the **declared joint generator action**, H103's \(T_m-a_{\rm mat}\mathfrak S[A]\) is a metric-sourced spatial transformation tensor. This pairs an exact classical frame response with a conditional quantum stress law; it is not an anomaly-free Dirac constraint.

On a naive tensor-product ADM-coordinate/matter domain, equal-time \(A(x)\)'s commute with one another and with matter currents. Adding only the multiplicative \(-a_{\rm mat}\mathfrak S[A]\) to the matter stress does **not** alter the matter-stress self-commutator:
\[
[T_m[f]-a\mathfrak S[A][f],
 T_m[g]-a\mathfrak S[A][g]]=[T_m[f],T_m[g]].          \tag{H104.11}
\]
H97's central term persists in this simplified bracket. The full \(D_g\) contains \(p_X\), so mixed brackets with the connection must be included. A source-derived joint ordering and the \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\), and Gauss tests on one domain remain open. No operator-positive metric or common physical state follows from this classical rechart. The circle regulator does not replace H93's nonperiodic two-end solution; no continuum identification is claimed. [Sources and verification](SOURCE_MAP.md).
