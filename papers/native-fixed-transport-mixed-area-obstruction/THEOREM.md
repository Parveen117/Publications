# QG-H200 — A source-degree obstruction to deriving mixed electrovac feedback from fixed native transport

## Statement and scope

R35's finite envelope continuation \(Z\), and R36's complete observer
\(\mathcal O\), decoder \(\mathcal D\), and observed continuation
\(\mathcal M=\mathcal O Z\mathcal D\), are fixed linear maps on their stated
source spaces. Consequently any fixed linear sampling of an affine family
of native initial sources is affine in the independent source amplitudes
after **every finite number of steps**. The same holds for the controlled
one-dimensional leading flow of R36. Neither a mixed *spatial shift*
coefficient of \(Z\) nor its finite phase dispersion changes this fact.

For H199's incoming matrix traces, let \(a,b\) independently vary over
an open rectangle with \(0<|a|,|b|<1/2\). **Assume the entire prepared
native initial state**, not merely its incoming boundary readings, has
the affine form \(E_{a,b}=E_{00}+aE_1+bE_2\). Fix the native frame,
probe, spacetime labels \(u,v\), and a source-independent linear
sampling, including any smooth interpolation needed to define \(u,v\)
derivatives, into a real \(2\times2\) cut matrix. Suppose that, for
each admitted \(a,b\), the sampled field has the incoming traces
\[
 C(u,0)=\begin{pmatrix}1+a\sin u&0\\0&1\end{pmatrix},\qquad
 C(0,v)=\begin{pmatrix}1&b\sin v\\0&1+b\sin v\end{pmatrix}.
 \tag{H200.1}
\]
Then **no such fixed linear continuation**, evaluated at all four nearby
amplitude settings, can obey the real transverse Einstein–Maxwell area
equation \(\partial_u\partial_v\det C=0\) on a neighborhood of the corner.
This is a source-degree obstruction within the stated H195/H199 adapter,
not a no-go theorem for native nonlinear dynamics or other readout maps.
Since \(C(0,0)=I\), its determinant is positive in a small neighborhood
of each fixed amplitude setting. There H195's area
\(\rho=\sqrt{\det(C^{\mathsf T}C)}=|\det C|\) equals \(\det C\).

## Four-setting proof

By linearity of the native continuation and the chosen sampling, the
entire family can be written
\[
 C(a,b;u,v)=C_{00}(u,v)+aF(u,v)+bH(u,v).
 \tag{H200.2}
\]
The traces fix \(C_{00}(0,0)=I\), \(F(0,0)=H(0,0)=0\), and the first jets
\[
F_u(0,0)=\begin{pmatrix}1&0\\0&0\end{pmatrix}=:A,
\quad F_v(0,0)=0,
\quad H_u(0,0)=0,
\quad H_v(0,0)=\begin{pmatrix}0&1\\0&1\end{pmatrix}=:B.
 \tag{H200.3}
\]
Interior mixed jets \(C_{00,uv},F_{uv},H_{uv}\) are unrestricted. They
may contain finite dispersion or mixed **coordinate** contributions.

At the corner, the determinant identity for a real \(2\times2\) matrix
gives
\[
(\det C)_{uv}
 =\operatorname{tr}C_{uv}
  +\operatorname{tr}C_u\operatorname{tr}C_v
  -\operatorname{tr}(C_uC_v)
 =\operatorname{tr}C_{00,uv}
  +a\operatorname{tr}F_{uv}+b\operatorname{tr}H_{uv}+ab.
 \tag{H200.4}
\]
Here \(\operatorname{tr}A=1\), \(\operatorname{tr}B=1\), and
\(\operatorname{tr}(AB)=0\). The mixed amplitude coefficient of the area
equation is therefore **exactly one**. An affine expression in \(a,b\)
cannot cancel \(ab\) throughout an open rectangle. Take four distinct
admitted settings \(a_0,a_1,b_0,b_1\) in that rectangle. Its rectangular
four-setting contrast is
\[
 \Delta R:=R(a_1,b_1)-R(a_1,b_0)-R(a_0,b_1)+R(a_0,b_0)
     =(a_1-a_0)(b_1-b_0),
 \tag{H200.5}
\]
where \(R=(\det C)_{uv}(0,0)\). An area-equation solution at all four
settings would give contrast zero, a contradiction.
This proof needs only the corner traces, not a specific formula for
the finite native mixed-shift coefficient.

The selected spin at the corner is **not** a discriminator for this
question. Both the free affine matrix \(C_0\) and the interacting H199
matrix have the same first jets (H200.3), and H148's marked spin is
\(-[G_u,G_v]/4=abJ/2\) there. The area balance uses a second mixed
jet and distinguishes the two evolutions even when that spin agrees.

More generally, every cut evolution smooth in source amplitudes and
coordinates, with the traces (H200.1) and the area equation, must obey
\(\operatorname{tr}C_{uv}(a,b;0,0)=-ab\). Its mixed source-amplitude
Hessian therefore has the necessary value
\(\operatorname{tr}(\partial_a\partial_b C_{uv})=-1\).
This is a specific target for any future source-derived nonlinear
interaction; it does not determine its traceless part or Maxwell data.

For H199's conditional Einstein–Maxwell lift, hold the calibration
\(p,q\) fixed across the four settings. The corresponding
contrast of the **cut acceleration** is
\[
 \Delta C_{uv}(0,0)
   =-\frac{(a_1-a_0)(b_1-b_0)}{2}
       \left[I+\left(\frac12+pq\right)L\right],
 \qquad L=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
 \tag{H200.6}
\]
Its trace is \(-(a_1-a_0)(b_1-b_0)\), cancelling (H200.5).
At any single setting with \(pq=-1/2\), the mixed correction is
isotropic, \(-ab I/2\). Thus the H199 branch
needs a source-amplitude degree-two term in its cut evolution. A fixed
native linear source step cannot produce this term; an amplitude-dependent
source law, nonlinear frame/readout evolution, or other additional
interface must be supplied and independently tested.

## The native mixed phase term has a different type

R35.2 and R36.1 give the exact, source-independent scalar response
\[
 \mathcal I(q_x,q_y;w)=2(r+s)-rs,
 \quad r=\frac{1-\operatorname{Cos}_{\Sigma}q_x}{2},\quad
 s=\frac{1-\operatorname{Cos}_{\Sigma}q_y}{2}
 \tag{H200.7}
\]
for every nonzero source coefficient \(w\). Its mixed phase Taylor term
is \(-q_x^2q_y^2/16\); hence
\[
 \partial_{q_x}\partial_{q_y}\mathcal I(0,0;w)=0,
 \qquad
 \partial_{q_x}^2\partial_{q_y}^2\mathcal I(0,0;w)=-\frac14.
 \tag{H200.8}
\]
This is a genuine retained two-direction response interaction in phase
**readings**. At fixed \(q_x,q_y\), the cost is independent of \(w\)
and hence the source amplitudes; it is not a cut-matrix acceleration,
a physical Maxwell polarization, or an Einstein equation. H195's
probe \(q_w(z)=\sqrt2\,C(w)z\) is itself source-dependent: composing
this probe with the exact finite cost can make a new scalar cost
amplitude-dependent. Such a composition still does not evolve \(C\)
or supply \(C_{uv}\).
Likewise a mixed \(q_xq_y\) coefficient of the fixed Laurent operator
acts linearly on the input coefficient. Its existence cannot supply
the required \(ab\) term. The nonlinear Gram readout itself already
contains \(ab\), but its free area has precisely the uncancelled
H200.4 term.

The obstruction assumes no hidden \(ab\) term in the *prepared source*
and a fixed linear adapter. Boundary readings alone do not imply that
assumption: a hidden source component proportional to \(ab\) could
vanish on both axes and supply a nonlinear interior correction.
R36.7's simultaneous role-frame transport preserves the native
reading; a source-dependent frame or probe used without simultaneous
transport changes the adapter and leaves this theorem's class.
The obstruction does not assert that the specific H199 axial sine
traces arise from exact finite \(Z\) at two independent physical null
axes. That is an additional premise of this comparison. R36's leading
finite-mode flow does supply their one-direction characteristic form.
The finite source has count shifts; it does not itself supply a
smooth physical \(C_{uv}\). The asserted derivatives belong to the
explicitly assumed smooth adapter.
It also does not rule out a nonlinear *source-derived* law; it pinpoints
the amplitude interaction such a law must implement.

[Sources and exact verification](SOURCE_MAP.md).
