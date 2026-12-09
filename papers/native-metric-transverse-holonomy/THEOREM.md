# QG-H148 — Metric-induced transverse holonomy and its recognition kernel

9 December 2026. H147's event phases use a **supplied** oriented
two-plane connection. This chapter computes that connection from the
four-dimensional Levi-Civita connection in a stated block-metric
sector. Two independent changes of transverse *shape* create
nonzero transverse base curvature; an overall area change alone
does not. The exact circle phase has a nonzero small-loop response
but can return to unity on a large loop. These are classical
geometric results, not a new Einstein equation or a completed
quantization of gravity.

## 1. Typed metric and induced connection

Let \(U\) be an oriented simply connected \((t,x)\) patch, and
consider a smooth Lorentzian block metric on \(U\times T^2\),

\[
 g=g_{\mu\nu}(t,x)\,dx^\mu dx^\nu
      +G_{ab}(t,x)\,dy^a dy^b,\qquad
 (\mu,\nu=t,x),\ (a,b=y,z),\quad G=G^{\mathsf T}>0.
 \tag{H148.1}
\]

The transverse coordinates are marked, the metric is independent
of them, and there are no base/transverse cross terms. We compare
vectors *along paths in the base*; neither arbitrary four-dimensional
paths nor a dynamically selected observer are assumed. The mixed
Levi-Civita coefficients are

\[
 \Gamma^a_{\mu b}=\tfrac12(G^{-1}\partial_\mu G)^a{}_b,
 \qquad \Gamma^\nu_{\mu a}=0.                \tag{H148.2}
\]

Thus Levi-Civita transport along a base path preserves the
transverse two-plane and its metric and orientation. It is exactly
the type of SO(2) transport required in H147, now derived from a
stated spacetime metric. Write \(L_\mu=G^{-1}\partial_\mu G\) and
\(C_\mu=L_\mu/2\). With the convention
\(F_{tx}=\partial_tC_x-\partial_xC_t+[C_t,C_x]\), the
Maurer–Cartan identity gives the coordinate-fiber Riemann component

\[
 \boxed{F_{tx}=R^a{}_{btx}=-\tfrac14[L_t,L_x].}
                                                   \tag{H148.3}
\]

**Proof.** Differentiate \(G^{-1}G_\nu\):
\(\partial_tL_x-\partial_xL_t=-[L_t,L_x]\).
Substituting \(C=L/2\) yields \(-[L_t,L_x]/2+[L_t,L_x]/4\).
Equation (H148.2) makes this the restriction of the actual
four-dimensional Levi-Civita curvature to the transverse plane.
In an oriented orthonormal transverse frame \(E\),
\(E^{\mathsf T}GE=I\), the connection is
\(\Omega_\mu=E^{-1}(\partial_\mu+C_\mu)E\in\mathfrak{so}(2)\)
and \(F^{\rm orth}_{tx}=E^{-1}F_{tx}E\). \(\square\)

## 2. H148-T1: complementary shape variations

Parametrize a positive transverse metric by its size and two
marked shape components:

\[
 G=\rho(I+uK+vS),\quad \rho>0,\quad
 u^2+v^2<1,\quad
 K=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 \Delta=1-u^2-v^2.                         \tag{H148.4}
\]

Then (H148.3) reduces to the **exact** expression

\[
 \boxed{F_{tx}=
 \frac{u_t v_x-u_x v_t}{2\Delta^2}
   (J+uS-vK),\qquad
 F^{\rm orth}_{tx}=
 \frac{u_t v_x-u_x v_t}{2\Delta^{3/2}}J.}
                                                   \tag{H148.5}
\]

The orthonormal expression uses the positive orientation fixed by
\((y,z)\); a reversed orientation changes the signed coefficient.
The term \(d\log\rho\,I\) in \(G^{-1}dG\) commutes with every
shape term, so \(\rho\) drops out of this selected curvature.
For finite positive \(\Delta\), (H148.5) is nonzero precisely when
\(du\wedge dv\ne0\). Two independent changes of the shape,
rather than two copies of the same changing parameter, are needed.
The statement concerns **this SO(2) component**, not all
four-dimensional curvature.

An alternative invariant check uses \(P=G^{1/2}\) and
\(E=P^{-1}\). Directly from (H148.2), its orthonormal connection
is \(\Omega=\tfrac12[P^{-1},dP]\); the base two-form is
\(d\Omega\), since \(\mathfrak{so}(2)\) is abelian. In the
symmetric-root frame, if
\(P=R(\theta)\operatorname{diag}(a,b)R(\theta)^{\mathsf T}\)
with \(a,b>0\), then

\[
 \Omega=\omega J,\qquad
 \omega=\frac{(a-b)^2}{2ab}\,d\theta,\qquad
 d\omega=d\!\left(\frac{(a-b)^2}{2ab}\right)\wedge d\theta.
                                                   \tag{H148.6}
\]

The angle is a local chart away from an isotropic axis; (H148.5)
remains regular at isotropy. With \(\eta=ab=\sqrt{\det G}\),
\(a=\sqrt\eta e^\sigma\) and \(b=\sqrt\eta e^{-\sigma}\), this reads
\(\omega=(\cosh2\sigma-1)d\theta\) and
\(d\omega=2\sinh2\sigma\,d\sigma\wedge d\theta\).
A rotating axis at fixed anisotropy ratio is locally flat for
this component. Formula (H148.6) selects a frame gauge: an axes
frame can contain an extra exact \(d\theta\), with the same curvature.

## 3. H148-T2: rational metric, finite loop, and an alias

Take \(g_{\rm base}=-dt^2+dx^2\) and

\[
 G(t,x)=\begin{pmatrix}1+t&x\\x&1-t\end{pmatrix},
 \qquad t^2+x^2<1,\qquad \Delta=1-t^2-x^2.
                                                   \tag{H148.7}
\]

Its eigenvalues are \(1\pm\sqrt{t^2+x^2}>0\). The exact
coordinate-fiber and oriented-frame curvatures are

\[
 F_{tx}=\frac{J+tS-xK}{2\Delta^2},\qquad
 (F_{tx})^2=-\frac{I}{4\Delta^3},\qquad
 F_{tx}^{\mathsf T}G+GF_{tx}=0,\qquad
 F^{\rm orth}_{tx}=\frac{J}{2\Delta^{3/2}}.
                                                   \tag{H148.8}
\]

A positively oriented Gram–Schmidt frame with columns

\[
 E=\begin{pmatrix}
 (1+t)^{-1/2}&-x/\sqrt{(1+t)\Delta}\\
 0&\sqrt{(1+t)/\Delta}
 \end{pmatrix}
                                                   \tag{H148.9}
\]

obeys \(E^{\mathsf T}GE=I\) and yields

\[
 \Omega=\omega J,\qquad
 \omega=-\frac{x}{2(1+t)\sqrt\Delta}\,dt
             +\frac1{2\sqrt\Delta}\,dx,
 \qquad d\omega=\frac{dt\wedge dx}{2\Delta^{3/2}}.
                                                   \tag{H148.10}
\]

**Transport sign.** Components of a parallel vector in this frame
satisfy \(dc=-\Omega(\dot\gamma)c\). H147 fixes
\(u_{ij}=\exp(i\int a)\), so its phase one-form here is
\(a=-\omega\). For the counterclockwise circle \(t^2+x^2=r^2<1\)
and its positively oriented disk, Stokes gives

\[
 \int_{D_r}d\omega
 =\int_0^{2\pi}\!\int_0^r
     \frac{s}{2(1-s^2)^{3/2}}\,ds\,d\varphi
 =\pi\big((1-r^2)^{-1/2}-1\big),
 \quad
 \boxed{\operatorname{Hol}_{H147}(r)
 =e^{-i\pi((1-r^2)^{-1/2}-1)}.}             \tag{H148.11}
\]

The small-area response is
\((\operatorname{Hol}(r)-1)/(\pi r^2)\to-i/2\).
But at \(r^2=8/9\), the integrated frame angle is exactly
\(2\pi\) and \(\operatorname{Hol}_{H147}=1\), even though the
local frame curvature on that circle is \((27/2)J\).
One unit large-loop phase therefore cannot establish flatness.
The family of small loops has a genuine nonzero infinitesimal
response, while the finite phase records curvature modulo \(2\pi\).

## 4. H148-T3: a finite analytic return certificate

Write \(s=r^2\) and
\(f(s)=(1-s)^{-1/2}-1\). For \(0\le s<1\),

\[
 f(s)=\sum_{n=1}^{\infty}c_ns^n,\qquad
 c_n=\binom{2n}{n}4^{-n}\in(0,1],\qquad
 f_N(s)=\sum_{n=1}^{N}c_ns^n,
 \quad 0\le f(s)-f_N(s)\le\frac{s^{N+1}}{1-s}.
                                                   \tag{H148.12}
\]

Set \(H_N=e^{-i\pi f_N}\). By the unit-circle chord bound,

\[
 \boxed{|\operatorname{Hol}_{H147}(r)-H_N(r^2)|
       \le\pi\frac{r^{2N+2}}{1-r^2}.}       \tag{H148.13}
\]

For rational \(s,N\), \(f_N\) and the tail bound are rational;
one may use \(\pi<22/7\) for an outward rational upper bound.
This is an analytic finite-response certificate for this **model
loop**, not a proof of an unobserved universal convergence law.
For \(0<s\le1/4\), the bound \(0<f(s)\le s/(1-s)\le1/3\)
also proves that the exact loop phase is not unity, while the
separate \(s=8/9\) control shows the finite alias.

## 5. Exact negative controls and physical boundary

If \(G=B(t,x)I\), if it is diagonal in a fixed transverse basis,
or if \(G=\widehat G(q(t,x))\) depends on one scalar parameter,
then \([L_t,L_x]=0\) and the induced SO(2) base curvature vanishes.
In particular, an arbitrary one-direction traveling null-wave
shape \(\widehat G(t-x)\) has zero contractible base-loop
holonomy, even if its instantaneous principal axes rotate.

The equal-scale negative control has a **physical** example:
H137's exact Einstein–Maxwell wave has \(G=QI\) and
\(R_{UU}=\kappa_g T_{UU}>0\) wherever its electromagnetic packet
is active, yet H146's base SO(2) connection is zero. Therefore
the H147 loop is an observer of a selected transverse rotation
component, not a complete observer of gravitational curvature.
The metric (H148.7) is a smooth Lorentzian geometric witness;
no Einstein or Einstein–Maxwell field equation for it is proved.

Finally, H147's three-edge product cancels every endpoint source
vector exactly. Pair edges can retain source angles, but the loop
alone cannot prove that those source angles *generated* its
curvature. Establishing that implication requires a field-equation
solution coupling the source to two independent shape variations,
plus a calibrated observer map. H139/H140's coupled quantum
constraint anomaly, operator domains, physical states and native
full-carrier metric lift remain open. [Source and review map](SOURCE_MAP.md).
