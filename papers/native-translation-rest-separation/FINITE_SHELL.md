# FSR-1 — An exact finite phase shell and its bounded boost chart

9 December 2026. This note uses the **actual finite source** of
[R35.1–R35.4](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md),
with the compatible complete observer of
[R36](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md).
The mathematical chart constructed below is **chosen**, symmetric under
exchange of the two count axes, and invertible on the principal open phase
square. It is not an independently selected energy–momentum observable or
a symmetry of the sixteen-role source transport.

## 1. Exact source characteristic

R35's finite unitary Laurent symbol \(Z(q_x,q_y)\) has two source bands
of rank eight when the roots are distinct. On the principal phase square
\(|q_x|,|q_y|<\pi\), put

\[
u=\sin(q_x/2),\quad v=\sin(q_y/2),\quad
r=u^2,\quad s=v^2,\quad
\ell=2(r+s)-rs.
\tag{FSR.1}
\]

The source's exact quadratic relation gives
\[
\cos\omega=1-\ell/2,\qquad
\omega_\pm=\pm2\arcsin(\sqrt\ell/2),\qquad
0\le\ell\le3.
\tag{FSR.2}
\]
The two roots coalesce at zero phase. The maximum positive band turn is
\(2\pi/3\), attained at the corners of the closed phase square.
This is a finite *phase* range, not a physical ultraviolet energy.

## 2. A symmetric exact null chart

Define on a branch
\[
E=2\sin(\omega/2),\quad
P_x=\sqrt2\,u\sqrt{1-s/4},\quad
P_y=\sqrt2\,v\sqrt{1-r/4}.
\tag{FSR.3}
\]
Then the **scalar source characteristic** becomes exactly
\[
\boxed{E^2=P_x^2+P_y^2=\ell.}
\tag{FSR.4}
\]
Indeed, \(P_x^2=2r-rs/2\), \(P_y^2=2s-rs/2\), and
\(4\sin^2(\omega/2)=2(1-\cos\omega)=\ell\).
Near zero phase, \(P_i=q_i/\sqrt2+O(|q|^3)\) and
\(E=\omega+O(\omega^3)\). The exact null *form* is a nonlinear
relabeling of the already established R35 band equation. Other
factorizations of \(\ell\) exist; neither the chart nor the
interpretation of \(P_i\) as physical momentum follows uniquely.

The phase-to-\(P\) Jacobian is explicit:
\[
\det\frac{\partial(P_x,P_y)}{\partial(u,v)}
=
\frac{2[1-(r+s)/4]}
{\sqrt{(1-r/4)(1-s/4)}}>0.
\tag{FSR.5}
\]
Since \(dq_i/du_i=2/\cos(q_i/2)\), the chart is locally
invertible throughout the principal open phase square. It is also
globally injective there. To see this, define \(L=P_x^2+P_y^2\),
\(d=(P_x^2-P_y^2)/2\) and \(m=r+s\). Equations (FSR.3) give
\(d=r-s\), \(L=2m-(m^2-d^2)/4\), and hence the unique
\(0\le m<2\) branch
\[
m=4-\sqrt{16-4L+d^2},\qquad
r=(m+d)/2,\quad s=(m-d)/2,\quad
q_x=2\arcsin(\operatorname{sgn}(P_x)\sqrt r),\quad
q_y=2\arcsin(\operatorname{sgn}(P_y)\sqrt s).
\tag{FSR.6}
\]
At a zero component take \(\operatorname{sgn}(0)\sqrt0=0\).
The formula is an inverse for points in the image \(D\), not a claim
that every \(P\in\mathbb R^2\) is admitted. On the closed square
the edge labels \(q_i=\pm\pi\) are identical as torus phases
but have different displayed \(P_i\) signs. Thus (FSR.3) is a
principal chart, not a globally single-valued coordinate on the phase
torus.

## 3. Directional boundary and the boost obstruction

The image \(D\) is bounded and star-shaped. For a ray of first-quadrant
angle \(0\le\theta\le\pi/4\), the phase inverse has
\[
\tan^2\theta
=\frac{s(4-r)}{r(4-s)},\qquad
s(r)=\frac{4r\tan^2\theta}
{4+(\tan^2\theta-1)r}.
\tag{FSR.7}
\]
As \(r\) increases from zero to one, \(s(r)\) and
\(L=2(r+s)-rs\) increase strictly. The radial edge is therefore
\(r=1\) and
\[
\boxed{R_{\max}(\theta)^2
=2+\frac{4\tan^2\theta}{3+\tan^2\theta}.}
\tag{FSR.8}
\]
Reflection and axis exchange give the other sectors. The cap is
\(\sqrt2\) on the component axes and \(\sqrt3\) on the
diagonal. Its direction dependence is an exact finite-phase effect
despite the isotropic leading count cone. The phase-gradient speed,
which R35 separately bounds by \(1/\sqrt2\), and the faster
nonzero support corner of R35.7 must not be identified with this cap.

On any nonzero positive sheet point \((E,P)=(R,Rn)\) in this chart,
an **ordinary** boost along \(n\) acts as
\((E',P')=(e^\eta R,e^\eta Rn)\). For
\(\eta>\log[R_{\max}(n)/R]\), \(P'\notin D\).
Consequently the full noncompact ordinary boost group does not act
globally on the finite source shell **in the chart (FSR.3)**. A
pullback of an ordinary boost can be defined locally when the transformed
\(P'\) stays inside \(D\), by applying (FSR.6) and
\(\omega'=2\arcsin(E'/2)\) on the selected sheet. This is a
local symmetry of the *scalar characteristic equation in chosen
coordinates*. No source map intertwining
\(Z(q)\), its rank-eight eigenspaces, exact address support, or the
R36 detector readout has been constructed.

An unrelated nonlinear group action on the original phase torus has
not been ruled out. It would need its own source-derived composition law
and observer transport; repackaging a dispersion relation is not that
construction.

## 4. Translation and physical gates

The new coordinate \(P\) is not additive in the native translation
character. On \(q_y=0\), \(P_x(q)=\sqrt2\sin(q/2)\).
For \(q_1=q_2=\pi/3\), each contributes \(P_x=1/\sqrt2\), while
the product character has phase \(q_1+q_2=2\pi/3\) and chart value
\(P_x=\sqrt{3/2}\ne\sqrt2\). All three phases lie inside the
principal open chart. A proposed physical momentum must
specify its multi-source composition and show that the candidate frame
action respects it. This note supplies neither a tensor-product
particle law nor an energy calibration.

The rank-eight source bands, exact finite update, phase/current speed,
and apparatus selection remain separate. In particular (FSR.4) does
not derive a Lorentz-invariant particle, rest mass, physical speed,
gravity coupling or quantum-gravity theory. The earlier
[CGR-1 transport audit](../native-cut-gram-cone/THEOREM.md) supplies a
leading Clifford covariance and a counterexample to interpreting its
local Gram deficit as conserved particle mass.
