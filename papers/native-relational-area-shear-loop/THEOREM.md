# QG-H152 — A relational area–shear loop in the on-shell vacuum

10 December 2026. H149's exact vacuum loop was first evaluated
using base coordinates \((t,x)\). The same solution supplies its
own two locally independent scalar labels: transverse area
and marked shear. They select the same loop and phase under
arbitrary changes of the longitudinal base coordinates.
Area is a **derived local timelike label** in this example.
This is neither a general two-scalar reconstruction theorem
nor a claim that time disappears from gravity.

## 1. Metric-derived labels and connection

For H148's positive transverse block \(G\), fix an ordered
and calibrated transverse Killing pair
\((Y,Z)=(\partial_y,\partial_z)\) and set

\[
 a:=\sqrt{\det G}>0,\quad
 q:=\frac{G(Y,Z)}{G(Y,Y)},\quad
 p:=\log\frac{G(Y,Y)}{a}.                  \tag{H152.1}
\]

These are scalars under **base** coordinate changes. They
depend on the marked Killing pair and its area unit; no
arbitrary transverse-basis invariance is claimed. The
Taub witness is spatially homogeneous: unmarked local
metric curvature scalars cannot distinguish its different
values of \(x\). The shear label \(q=x\) therefore requires
the declared marked Killing pair and is not a canonical
clock or position read from unmarked curvature alone. The
transverse metric is recovered algebraically:

\[
 \boxed{G=a
 \begin{pmatrix}
 e^p&e^p q\\
 e^p q&e^p q^2+e^{-p}
 \end{pmatrix}.}                          \tag{H152.2}
\]

In H148/H149's oriented Gram–Schmidt frame,

\[
 \boxed{\omega=\frac{e^p}{2}\,dq,\qquad
 d\omega=\frac{e^p}{2}\,dp\wedge dq.}    \tag{H152.3}
\]

**Proof.** Put \(A=G_{yy}=ae^p\),
\(B=G_{yz}=ae^p q\) and
\(\sqrt{\det G}=a\) in H149's exact expression
\(\omega=[dB-(B/A)dA]/(2a)\). Differentiate. \(\square\)
Area is absent from H152.3 until a shape law \(p=p(a,q)\)
is supplied. Independent area and shear changes alone
do not imply nonzero curvature.

## 2. H152-T1: the entire known vacuum in relational labels

For H149.1's exact Ricci-flat Bianchi II/Taub metric,

\[
 a=t,\quad q=x,\quad
 p=\log\frac{2}{1+a^2},\quad
 da\wedge dq=dt\wedge dx\ne0.           \tag{H152.4}
\]

Thus \((a,q)\) is a local scalar chart on this chosen base.
The same entire metric, not just its connection, reads

\[
 \boxed{g=\frac{1+a^2}{\sqrt a}(-da^2+dq^2)
 +a\left[
 \frac{2}{1+a^2}(dy+q\,dz)^2
 +\frac{1+a^2}{2}dz^2\right].}          \tag{H152.5}
\]

This is the pullback of the already verified H149 vacuum,
so \(R_{\mu\nu}=0\). The transverse connection and curvature
are expressed by scalar relations:

\[
 \boxed{\omega=\frac{dq}{1+a^2},\qquad
 d\omega=-\frac{2a}{(1+a^2)^2}\,da\wedge dq.}
                                             \tag{H152.6}
\]

Let \(C_{\rm rel}\) be the positively oriented boundary of
the metric-level region \(1\le a\le2,\ 0\le q\le1\).
Base reparametrization pulls back the same one-form and
loop; the integral does not depend on a coordinate named
time. In H147's transport sign convention,

\[
 \boxed{\oint_{C_{\rm rel}}\omega
 =\frac15-\frac12=-\frac3{10},\qquad
 \operatorname{Hol}_{H147}=e^{3\mathrm i/10}\ne1.}
                                             \tag{H152.7}
\]

As in H149, supply arbitrary nonzero geometric test vectors
at loop vertices to type the pair-phase product. The cycle
cancels those choices. Neither a physical detector nor a
source-generated polarization relation is asserted.

## 3. H152-T2: causal diagonals and a two-form gate

The induced base metric gives

\[
 g^{-1}(da,da)=-\frac{\sqrt a}{1+a^2}<0,\quad
 g^{-1}(dq,dq)=\frac{\sqrt a}{1+a^2}>0,\quad
 g^{-1}(da,dq)=0.                         \tag{H152.8}
\]

So \(a\) can be used as a local relational clock on this
vacuum solution. Put \(u=a-q,\ v=a+q\); these are null
coordinates, with

\[
 g_{\rm base}=-\frac{1+a^2}{\sqrt a}\,du\,dv,\quad
 da\wedge dq=\tfrac12\,du\wedge dv,\quad
 d\omega=-\frac{a}{(1+a^2)^2}\,du\wedge dv.
                                             \tag{H152.9}
\]

The wedge uses both null directions. If the entire
transverse shape is a function of one scalar null profile,
H148's one-parameter theorem instead gives zero selected
SO(2) base curvature. The 45-degree appearance of the
null directions in this conformal chart, or inserting
\(1/\sqrt2\) to normalize their coordinates, produces no
universal physical \(\sqrt2\) correction.

## 4. H152-T3: blindness and a finite phase margin

With a constant \(p\), but independent \(a,q\),
H152.3 gives \(\omega=(e^p/2)dq\) and \(d\omega=0\).
This comparison block metric is **not asserted on shell**.
On H137's actual sourced Einstein–Maxwell wave,
\(G=B I\) makes \(p=q=0\) and the \((a,q)\)
scalar chart degenerates despite \(R_{UU}>0\).
These are different failure controls.

On a scalar rectangle
\([a_0,a_1]\times[q_0,q_1]\), for a comparison form
\(\omega=f(a,q)dq\), direct integration of the two
\(q\)-varying edges gives the exact angle

\[
 \Theta=\oint\omega=
 \int_{q_0}^{q_1}[f(a_1,q)-f(a_0,q)]\,dq.
                                             \tag{H152.10}
\]

If the scalar loop remains well-defined and
\(|f-f_0|\le\varepsilon\) on both those edges,
with \(f_0=1/(1+a^2)\), then

\[
 |\Theta-\Theta_0|
 \le2\varepsilon(q_1-q_0),\quad
 |e^{-\mathrm i\Theta}
    -e^{-\mathrm i\Theta_0}|
 \le2\varepsilon(q_1-q_0).              \tag{H152.11}
\]

For H149's unit \(q\) width and \(\varepsilon=1/10\),
the phase error is at most \(1/5\). H149's exact
certificate gives
\(|e^{3\mathrm i/10}-1|
 \ge\sin(3/10)\ge591/2000>1/5\).
Thus every comparison form within that stated error
bound still has a nonunit loop. This is **connection-form
stability**, not a claim that each perturbed
metric also solves Einstein's equations.

## 5. Scope

The area scalar is a derived timelike clock within the
known vacuum family, and areal time already has substantial
GR prior art. The selected loop remains conditioned on a
marked, calibrated transverse Killing pair and on
\(da\wedge dq\ne0\). Generic scalar-chart existence,
apparatus, full native metric selection, source-to-shape
dynamics, coupled quantum constraints and states remain
open. [Source map](SOURCE_MAP.md).
