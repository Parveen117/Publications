# QG-H168 — The transverse cut needs a metric lift

10 December 2026. H148 computes an SO(2) connection **after** a spacetime
metric is supplied. H86's canonical calculations use a smaller metric chart,
with two identical transverse scale factors. This chapter locates the exact
gap between those calculations and H155's sourced, nonunit transverse loop.
It also gives a minimal conditional reconstruction interface for a *marked*
transverse metric. No native cut-to-Einstein action or general spacetime
metric is derived here.

## 1. The two admitted geometric sectors

H86.2 takes the spatial metric and canonical momentum in its local
thermo-ADM cotangent chart to be

\[
 q_{ij}=\operatorname{diag}(A,B,B),\qquad
 \pi^{ij}=\operatorname{diag}(\Pi,\mathcal R,\mathcal R),
 \quad A,B>0.                                         \tag{H168.1}
\]

Here the marked transverse two-plane has Gram matrix \(G=B I_2\). Its
admitted normal and shift deformations remain in that symmetric subspace.
H154–H162 test normal-bracket repairs in this chart. In contrast, H148's
block spacetime permits a general positive \(2\times2\) transverse
\(G_{ab}\), and H155's analytic electrovac characteristic family has
\(G_{uv}^{\rm tf}=-2prK\) and
\(G_{uuv}^{\rm tf}=-2pr\lambda L\), with
\(K=\operatorname{diag}(1,-1)\),
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
For \(\lambda\ne0\), its interaction metric develops an off-diagonal
component at order \(u^2v\) and lies outside (H168.1).

### H168-T1: spin blindness of the diagonal transverse chart

For every smooth spacetime extension of (H168.1) retaining the
\(y,z\)-symmetric block form \(G=B(t,x)I_2\), H148's induced
transverse SO(2) connection is zero in the marked normalized frame
\(E=B^{-1/2}I_2\). Consequently its selected spin curvature and every
contractible H147 loop holonomy are zero and one, respectively:

\[
 \boxed{\Omega=0,\qquad d\omega=0,\qquad
              H_\Delta=1.}                         \tag{H168.2}
\]

**Proof.** H148.2 gives
\(C_\mu=\tfrac12G^{-1}\partial_\mu G
=\tfrac12(\partial_\mu\log B)I_2\).
Then \(E^{-1}(\partial_\mu+C_\mu)E=0\). Equivalently
\([G^{-1}G_t,G^{-1}G_x]=0\) in H148.3. This says nothing about the
full four-dimensional Riemann tensor, the intrinsic three-curvature,
or a normal-constraint bracket. \(\square\)

For a direct **on-constraint** control, take H162.5 with
\(\kappa=g=e^2=1\), \(P_*=3\), and
\(w(x)=1+\eta\cos2x\), \(B=w^2\), \(\eta=40/401\).
Its electric momentum has positive energy everywhere, and the
Hamiltonian, spatial and Gauss constraints vanish pointwise. Both it
and the \(\eta=0\) datum have zero selected spin connection on the
spatial slice; their H86-isotropic spacetime extensions obey H168.2.
The slice data alone do not constrain arbitrary extensions with new
transverse shear. Nevertheless the first datum has
intrinsic three-scalar curvature
\[
 {}^{(3)}R(x=0)=\frac{16\eta}{1+\eta}=\frac{640}{441}\ne0,
\quad
 [a]\{H_{\rm rep}[1],H_{\rm rep}[\cos2x]\}
 =\frac{55148473}{12963510}\pi>0,                 \tag{H168.3}
\]
while the flat \(\eta=0\) datum has zero first-order bracket in
H157's tested family. The two data have different full electric and
metric records; (H168.3) proves only that the selected spin channel
cannot read their curvature or bracket obstruction on its own.

### H168-T2: exact conformal blindness and an on-shell vacuum witness

More generally, for **any** positive transverse \(G\) in H148's
block metric, rescale just that metric by a smooth real function
\(\sigma\) on the base:
\(G'=e^{2\sigma}G\). If \(E^{\mathsf T}GE=I\), use
\(E'=e^{-\sigma}E\). The H148 coordinate connection changes by
\(C'_\mu=C_\mu+(\partial_\mu\sigma)I\), whereas

\[
 \boxed{E'^{-1}(\partial_\mu+C'_\mu)E'
       =E^{-1}(\partial_\mu+C_\mu)E.}        \tag{H168.4}
\]

Thus the entire induced SO(2) connection, all its loops, and the
\(G\)-orthogonal projector onto a fixed marked line are unchanged
by the transverse conformal factor. Normalized directions of fixed
nonzero coordinate vectors retain their angles as well. The
transverse area, however, changes by
\(\sqrt{\det G'}=e^{2\sigma}\sqrt{\det G}\).
Equation (H168.4) is a kinematic ambiguity; an arbitrary transverse
rescaling of an on-shell field is not asserted to stay on shell.

There is also an **exact on-shell** ambiguity. On a small open patch
\(|ku|<\pi/2\) with \(k\ne0\), compare

\[
 g_0=-2du\,dv+dx^2+dy^2,
 \qquad
 g_k=-2du\,dv+\cos^2(ku)dx^2+\cosh^2(ku)dy^2.
                                                        \tag{H168.5}
\]

Both have two transverse Killing directions, are Ricci flat, have
the same projectors onto the two **declared coordinate-axis** cuts and the same identically zero
transverse SO(2) connection. At \(u=0\), even their transverse
metric and its full first derivative agree: \(G_0=G_k=I_2\),
\(\partial_uG_0=\partial_uG_k=0\). Yet

\[
 (R_{uxux},R_{uyuy})_{g_0}=(0,0),\qquad
 (R_{uxux},R_{uyuy})_{g_k}|_{u=0}=(k^2,-k^2).
                                                        \tag{H168.6}
\]

For \(g=-2du\,dv+a(u)^2dx^2+b(u)^2dy^2\), direct Christoffel
variation yields
\(R_{uu}=-a''/a-b''/b\),
\(R_{uxux}=-aa''\), \(R_{uyuy}=-bb''\), with all other
Ricci components zero. The choices \(a=\cos ku\),
\(b=\cosh ku\) give \(-k^2+k^2=0\) in the Ricci
condition and the nonzero tidal components above. Thus the two
vacuum geometries are not locally isometric, despite identical
**coordinate-axis** cut projectors and spin holonomy. A projector
onto a generic diagonal line can distinguish these two metrics away
from \(u=0\); this example alone does not identify every possible
cut. The H145 Maxwell
source-event adapter is undefined for these source-free vacua; no
claim about a physically prepared Maxwell event follows from this
witness.

The conformal ambiguity (H168.4) has a stronger **on-shell** example
for *all* fixed marked lines. For any fixed nonzero real \(s\),
choose a sufficiently small open interval about \(u=0\) with
\(u>-1\) and \(f(u)=1+s\log(1+u)>0\), and define
\[
 \widetilde g_0=-2du\,dv+(1+u)^2dx^2+dy^2,
 \qquad
 \widetilde g_s=-2du\,dv+f(u)^2[(1+u)^2dx^2+dy^2].
                                                        \tag{H168.6a}
\]
The first metric is flat. For the second set
\(a=(1+u)f\), \(b=f\): one has
\(a''/a=s/[(1+u)^2f]\) and
\(b''/b=-s/[(1+u)^2f]\), so it too is exactly Ricci flat.
At \(u=0\), its tidal components are
\((R_{uxux},R_{uyuy})=(-s,+s)\). As
\(\widetilde G_s=f^2\widetilde G_0\), equation (H168.4)
shows that their induced spin connections, angular records and
\(G\)-orthogonal projectors onto **every fixed marked line** agree
throughout the patch, while their curvature tensors differ. Their
full first metric derivatives at the corner do differ; (H168.5)
is the separate equal-first-jet control.

## 2. A conditional three-relation lift of a marked transverse metric

Suppose a native source law actually supplies a positive symmetric
bilinear Gram response \(Q(X,Y)\) on one marked two-plane, with a
common calibration and unit, and with stable marked independent
directions \(e_1,e_2\). Three scalar response probes are

\[
 r_1=Q(e_1,e_1),\quad r_2=Q(e_2,e_2),\quad
 r_3=Q(e_1+e_2,e_1+e_2).                  \tag{H168.7}
\]

### H168-T3: sufficient and minimal among linear Gram probes

On this **declared marked bilinear domain**, the three values
reconstruct the transverse metric uniquely:

\[
 \boxed{G=\begin{pmatrix}
 r_1&(r_3-r_1-r_2)/2\\
 (r_3-r_1-r_2)/2&r_2
 \end{pmatrix},\qquad
 r_1>0,\quad4r_1r_2>(r_3-r_1-r_2)^2.}       \tag{H168.8}
\]

The inequalities are exactly the positive-definiteness conditions.
No collection of at most two **linear quadratic Gram probes** of a
general marked \(G\in\operatorname{Sym}^+_2\) can be injective:
their linear map from the three-dimensional symmetric-matrix
space has a nonzero kernel \(K\), so the distinct positive metrics
\(I\pm\epsilon K\), for sufficiently small \(\epsilon>0\), return
the same probe values. This is a target-relative minimum; nonlinear
history-dependent encodings and special lower-dimensional metric
families are outside its claim.

R36's already derived positive phase-probe form
\(\gamma(v,w)=\tfrac12v\cdot w\) can host a **conditional** version:
if a native source independently constructs two linearly independent,
calibrated response vectors \(v_1,v_2\) in that target, then
\(G_{ab}=\gamma(v_a,v_b)\) is positive and its three entries are
the probes above. Algebraically any prescribed positive \(G\)
has such a factorization, for instance columns of
\(\sqrt2\,G^{1/2}\); this reverse factorization does not derive
the response vectors from the native source. It merely displays
exactly which missing map would give R36's metric a spacetime role.

Once \(G\) is actually reconstructed over a base with differentiable
calibration, H148.2–3 derive its transverse connection and curvature.
The probes do not provide the base metric, lapse and shift, a
matter action, or canonical momenta. In particular they do not
extend H86.3's cotangent lift, H86.5's Hamiltonian, or its normal
bracket to general off-diagonal \(G_{ab}\). The required **next gate**
is a source-derived three-probe (or equivalent) law that covers the
H155 shape jets and a full transverse ADM cotangent/action chart,
then tests the same Hamiltonian and holonomy on one common sector.

## 3. Source and claim boundary

The Atomic-model generalized-Euler state explicitly separates
visible phase from seam, sheet, winding and memory; its constructor
does not derive geometry from atomic labels. The sectoral p/v/s/t
mass balance is an imposed internal-unit identity. R36 derives a
response metric on *phase-probe directions* and distinguishes it from
a spacetime metric. RT-03 proves that terminal U(1) phase forgets an
integer lift. These are useful typed warnings, not the missing
variable spacetime Gram response in H168.7. A winding ledger can
distinguish phase returns, but without a source law mapping it to
\(r_1,r_2,r_3\), it does not resolve H168.4–6.

H168 closes a limited representation obstruction and a conditional
linear reconstruction lemma. It does not rule out other native
metric laws or quantize their dynamics. [Sources and exact check](SOURCE_MAP.md).
