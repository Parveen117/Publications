# QG-H153 — Polarized electrovac source and transverse holonomy

10 December 2026. H148 derives a transverse SO(2) connection from a
block metric, and H149 puts a nonzero connection curvature on a vacuum
Einstein solution. Here a known **exact Einstein–Maxwell solution**
supplies an on-shell matter bridge: two colliding electromagnetic waves
with relative cross polarization give a nonzero transverse/base
Levi-Civita curvature and a nonunit H147 loop phase. The Maxwell field,
full Ricci equation, loop sign, and aligned-polarization control are
specified below. This is a classical source-conditioned example, not
a new Einstein–Maxwell family or a quantization of gravity.

## 1. Metric, domain, and typed transverse plane

Use signature \((-+++)\) and coordinates \((\tau,\sigma,x,y)\).
Write \(q\in[0,1]\), \(s=\sqrt{1+q^2}\),
\(A=(s+1)/2\), \(B=(s-1)/2\), and

\[
 F=A+B\sigma^2,
 \qquad \Delta=1-\tau^2,\qquad \delta=1-\sigma^2,
 \qquad A-B=1,\qquad 4AB=q^2.                 \tag{H153.1}
\]

The cross-polarized Bell–Szekeres (CPBS) metric is the overall
sign reversal of the conventional \((+---)\) presentation:

\[
 \boxed{g=F\left(-\frac{d\tau^2}{\Delta}
                         +\frac{d\sigma^2}{\delta}\right)
       +\Delta F\,dy^2
       +\frac{\delta}{F}(dx-q\tau\,dy)^2.}       \tag{H153.2}
\]

The overall sign reversal leaves its Levi-Civita connection and
Ricci tensor unchanged; the electromagnetic stress convention in
Section 2 corresponds to the displayed signature. In the incoming
null coordinates, put

\[
 w=au+bv,\qquad z=au-bv,\qquad
 \tau=\sin w,\quad\sigma=\sin z,\quad a,b>0.
                                                        \tag{H153.3}
\]

We work locally in the smooth interaction region
\(0<w<\pi/2\), \(|z|<w\) and \(|z|<\pi/2\), so \(u,v>0\),
\(\Delta,\delta,F>0\), and the coordinate change is regular.
The marked transverse plane is spanned by \(\partial_x,\partial_y\).
Its positive metric block is

\[
 G=\begin{pmatrix}
       \delta/F&-q\tau\delta/F\\
       -q\tau\delta/F&\Delta F+q^2\tau^2\delta/F
    \end{pmatrix},\qquad
 G_{xx}=\delta/F>0,\qquad\det G=\delta\Delta>0.
                                                        \tag{H153.4}
\]

The construction therefore has H148's oriented Euclidean
two-plane and base-path Levi-Civita transport; it does not assign
holonomy to an arbitrary four-dimensional observer path.

## 2. H153-T1: explicit Maxwell field and full on-shell check

Define a Maxwell potential and its two-form by

\[
 \boxed{\mathcal A=f(\sigma)\,dx+\tau h(\sigma)\,dy,\qquad
 f=\frac{q\sigma^2}{(s+1)F},\qquad
 h=\frac{A-B\sigma^2}{F}=1-qf,}
                                                        \tag{H153.5}
\]
\[
 \boxed{\mathcal F=d\mathcal A
 =h\,d\tau\wedge dy
  +\frac{q\sigma}{F^2}\,d\sigma\wedge(dx-q\tau\,dy).}
                                                        \tag{H153.6}
\]

At \(q=0\) these formulas have the regular limit
\(\mathcal A=\tau\,dy\). Since \(f'=q\sigma/F^2\) and
\(h'=-qf'\), \(d\mathcal F=0\) is immediate. Also
\(\sqrt{|\det g|}=F\); the two nontrivial source-free Maxwell
divergences reduce to

\[
 \partial_\sigma\!\left[\frac{\delta}{F}(qf'+h')\right]=0,
 \qquad (Ff')'=\frac{qh}{F}.                       \tag{H153.7}
\]

Both hold identically by (H153.1) and (H153.5), so
\(\nabla_\mu\mathcal F^{\mu\nu}=0\). The Ricci tensor calculated
from (H153.2), with \(R_{\mu\nu}
=\partial_\lambda\Gamma^\lambda_{\mu\nu}
-\partial_\nu\Gamma^\lambda_{\mu\lambda}+\cdots\),
has the following nonzero components:

\[
 \begin{aligned}
 R_{\tau\tau}&=\frac1{F\Delta},&
 R_{\sigma\sigma}&=\frac1{F\delta},\\
 R_{xx}&=\frac{\delta}{F^3},&
 R_{xy}&=-\frac{q\tau\delta}{F^3},&
 R_{yy}&=-\frac{\Delta}{F}
               +\frac{q^2\tau^2\delta}{F^3}.
 \end{aligned}                                      \tag{H153.8}
\]

All omitted components vanish. Direct substitution of (H153.6)
into the right side proves the **full** Einstein–Maxwell identity
in the stated normalization,

\[
 \boxed{R_{\mu\nu}=2\left(
    \mathcal F_{\mu\lambda}\mathcal F_\nu{}^\lambda
    -\tfrac14g_{\mu\nu}
       \mathcal F_{\alpha\beta}\mathcal F^{\alpha\beta}
                         \right),\qquad R=0.}       \tag{H153.9}
\]

This is independently checked from all four-dimensional
Christoffels and all Maxwell divergences in `verify_exact.py` for
the rational member \(q=3/4\); the identities (H153.1),
(H153.5)–(H153.8) give the analytic parameter-family check.
The source is genuinely active:
\(R_{uu}=2a^2/F\), \(R_{vv}=2b^2/F\), \(R_{uv}=0\), and
\(R_{\mu\nu}R^{\mu\nu}=4/F^4>0\) in the smooth interaction
region. The two null Ricci channels remain nonzero in the
aligned \(q=0\) member.

## 3. H153-T2: induced SO(2) curvature and exact loop

Use the \((x,y)\) orientation and H149's positive
Gram–Schmidt frame. Its SO(2) generator is
\(J=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}\).
H148's mixed Levi-Civita coefficients
\(\Gamma^a_{\mu b}=\tfrac12(G^{-1}\partial_\mu G)^a{}_b\)
give \(\Omega=\omega J\), where

\[
 \boxed{\omega=\frac{G_{xx}}{2\sqrt{\det G}}
                  d\!\left(\frac{G_{xy}}{G_{xx}}\right)
       =-\frac{q\sqrt\delta}{2F\sqrt\Delta}\,d\tau,}
                                                        \tag{H153.10}
\]
\[
 \boxed{d\omega=\frac{q}{2\sqrt\Delta}
       \partial_\sigma\!\left(\frac{\sqrt\delta}{F}\right)
       d\tau\wedge d\sigma.}                         \tag{H153.11}
\]

Thus the shape gradients in \(\tau\) and \(\sigma\) are
independent when \(q\ne0\) away from the symmetry line
\(\sigma=0\). H148.3 identifies \(d\omega J\) with the actual
transverse/base Riemann component in an orthonormal frame.

For a fully rational local witness choose \(q=3/4\), so
\(F=(9+\sigma^2)/8\). Then

\[
 d\omega=-\frac{3\sigma(11-\sigma^2)}
 {\sqrt\Delta\sqrt\delta(9+\sigma^2)^2}
 d\tau\wedge d\sigma.
                                                        \tag{H153.12}
\]

At \((\tau,\sigma)=(1/2,1/4)\), which lies in \(u,v>0\)
for \(a=b=1\), its coefficient is
\(-224/(841\sqrt5)\). Equivalently, transforming the same
two-form to the physical null coordinates gives the **rational**
\((d\omega)_{uv}=168/841>0\).

For a finite exact H147 loop, take \(a=b=1\) and the
counterclockwise rectangle in the \((w,z)\) plane

\[
 \frac\pi4\le w\le\frac\pi3,\qquad
 0\le z\le\frac\pi6.                              \tag{H153.13}
\]

Every point has \(u=(w+z)/2>0\) and \(v=(w-z)/2>0\).
Along this rectangle,
\(\omega=-3\cos z\,(9+\sin^2z)^{-1}dw\); therefore

\[
 \boxed{\oint_{\partial D}\omega
 =\frac\pi4\left(\frac{2\sqrt3}{37}-\frac19\right)
 \in(-\pi/36,0).}                                 \tag{H153.14}
\]

At each vertex a nonzero **Maxwell-derived** transverse
vector is available: restrict
\(\iota_{\partial_\tau}\mathcal F=h\,dy\) to the transverse
plane and raise its index with \(G^{-1}\). Here \(h>0\) and
\(G>0\), so all four vectors are nonzero. This is a declared
coordinate-based source extraction, not a dynamically chosen
detector. Number its positively oriented vertices
\(p_0=(\pi/4,0)\), \(p_1=(\pi/3,0)\),
\(p_2=(\pi/3,\pi/6)\), \(p_3=(\pi/4,\pi/6)\).
The four-edge version of H147.3 cancels each normalized endpoint
factor \(z_i\overline z_i=1\); parallel vector components obey
\(dc+\Omega c=0\), giving

\[
 \boxed{\chi_{p_1p_0}\chi_{p_2p_1}
        \chi_{p_3p_2}\chi_{p_0p_3}
   =e^{-i\oint_{\partial D}\omega}\ne1.}         \tag{H153.15}
\]

The strict bound in (H153.14) certifies nonunit phase without
numerical evaluation. Reversing orientation conjugates it.

## 4. Controls and physical interpretation

The \(q=0\) Bell–Szekeres member remains an exact electrovac
solution with active Ricci, while \(G=\operatorname{diag}(\delta,
\Delta)\), \(\omega=0\), and all contractible selected SO(2)
base loops are trivial. Conversely H149 has nonzero selected
holonomy with \(R_{\mu\nu}=0\). Therefore matter stress alone
neither forces nor uniquely identifies this spin curvature.
The cross polarization and two independent transverse shape
variations make it nonzero **within this exact sourced family**.

Indeed the selected all-lowered component
\(R_{ab\tau\sigma}\), for transverse \(a,b\), equals
\(C_{ab\tau\sigma}\): every Ricci and scalar trace term in the
Weyl decomposition contains a zero base/transverse metric entry.
The nonzero H153 loop reads a mixed Weyl component generated in an
electrovac interaction; it is not a local algebraic readout of
\(T_{\mu\nu}\). The loop is a mathematical base-path transport
cycle, not one future-directed observer trajectory.
Varying \(q\) also changes the incoming characteristic metric;
this family comparison does not hold gravitational boundary data
fixed. H155 supplies that separate fixed-data test.

H153 closes the **classical on-shell source-to-metric example**
left open by H148/H149. It does not derive these incoming wave
conditions from H145's native cut carriers, select a physical
instrument, identify a unique metric from information data, or
resolve H139/H140's joint quantum constraint and state problems.
[Source and review map](SOURCE_MAP.md).
