# QG-H182 — The normal constraint acts on the two transverse metric rates by a local boost

10 December 2026. On H170's entire classical symmetry-reduced
Einstein–Maxwell phase space, derivatives of the lapse mix the normal
and spatial transverse metric rates in a specified way. This mixing
cancels identically from H174's proper-area spin curvature and
H176's proper-rate scalar. The unit-lapse bracket itself can be nonzero.
The two H170 constrained data give exact examples.

## 1. Full-chart lapse derivative identities

Let \(H[N]\) denote the **undeformed** H170 ADM–Maxwell Hamiltonian.
Take smooth periodic fields, \(A>0,\ G=G^{\mathsf T}>0\),
\(\rho=\sqrt{\det G}\), and \(D_s=A^{-1/2}\partial_x\). In the marked
transverse Killing basis define
\[
 V_n=\frac{4\kappa}{\sqrt A\,\rho}
       \left(PG-\frac{A\Pi+\operatorname{tr}(GP)}2 I\right),
 \qquad V_s=\frac{1}{\sqrt A}G^{-1}G'.
                                                               \tag{H182.1}
\]
For a canonical field \(B(x)\), write the pointwise lapse derivative
remainder as
\(\mathcal E_N B(x)=\{B(x),H[N]\}-N(x)\{B(x),H[1]\}\).
For every smooth real lapse, without imposing a constraint,
\[
 \boxed{\mathcal E_N V_n=(D_sN)V_s,\qquad
        \mathcal E_N V_s=(D_sN)V_n.}                          \tag{H182.2}
\]
This is the infinitesimal Lorentz boost of the ordered pair of rates.
Here the statement concerns the derivatives of the smearing lapse
in a Hamiltonian vector field, for arbitrary canonical data.

**Proof.** The lapse appears without derivatives in \(\dot A,\dot G\).
In \(\dot V_s\) only the spatial derivative of the velocity
\(\dot G=NGV_n\) contributes an \(N'\) term. It gives the second
identity immediately.

For the first identity put \(q=A\,dx^2+G_{ab}dX^a dX^b\) and
\(h_{ij}=\nabla_i\nabla_jN\) for its spatial metric connection.
In the canonical gravitational momentum velocity, all lapse derivatives
come from the scalar-curvature potential. With the H170 sign,
\[
 \mathcal E_N\pi^{ij}_{G}
      =\frac{\sqrt A\,\rho}{2\kappa}
         (h^{ij}-q^{ij}\operatorname{tr}_q h),\qquad
 \pi_G^{xx}=\Pi,\quad \pi_G^{ab}=P^{ab}.                     \tag{H182.3}
\]
The Maxwell energy has algebraic dependence on \(A,G\), even when
both polarizations and spatial Maxwell gradients are present. It gives
no lapse derivatives in (H182.3). The only nonzero Hessian blocks are
\[
 h_{xx}=N''-\frac{A'}{2A}N',\qquad h_{ab}=\frac{G'_{ab}}{2A}N'.
                                                               \tag{H182.4}
\]
In three spatial dimensions the trace of (H182.3) is
\(-(\sqrt A\,\rho/\kappa)\operatorname{tr}_q h\). Consequently
the term \(-\tfrac12(A\Pi+\operatorname{tr}(GP))I\) in (H182.1)
cancels the entire Laplacian contribution to \(\mathcal E_N(PG)\).
This includes every \(N''\) term, even in the trace of \(V_n\).
Multiplying the surviving Hessian by the coefficient in (H182.1)
gives \(2G^{-1}(h_{ab})=(N'/A)G^{-1}G'\), proving (H182.2).

There is a direct reduced-Hamiltonian check of (H182.3). H170's
spatial curvature
\(R^{(3)}=-2D_s k-k^2-\operatorname{tr}(K_s^2)\), with
\(K_s=G^{-1}D_sG/2\), \(k=\operatorname{tr}K_s\), yields after
one periodic integration by parts
\[
 H_{\rm curv}[N]=
 \int dx\,\left[-\frac{N'\rho'}{\kappa\sqrt A}
                -\frac{N\,\det G'}{4\kappa\sqrt A\,\rho}\right].
                                                               \tag{H182.5}
\]
The two-dimensional matrix identity
\(\operatorname{tr}(M^2)-(\operatorname{tr}M)^2=-2\det M\)
gives the second term. Independent Euler derivatives in
\(A,G_{11},G_{12},G_{22}\), with symplectic momentum \(2P^{12}\)
conjugate to \(G_{12}\), reproduce (H182.3–4). The verifier
compares the two expressions for arbitrary metric and lapse jets.

## 2. Spin and proper-rate trace under both constraints

Write \(\mathcal R=-[V_n,V_s]/4\), let \(J_G\) be the positive
transverse quarter-turn, and set
\[
 \widehat f=-\tfrac12\operatorname{tr}(J_G\mathcal R),\qquad
 d_{\rm full}=\tfrac14\operatorname{tr}(V_n^2-V_s^2).
\]
These agree with H174 and H176. Equation (H182.2) gives
\(\mathcal E_N[V_n,V_s]=0\), since both commutators with an
identical factor vanish. The two trace variations in \(d_{\rm full}\)
are equal by cyclicity. The quarter-turn depends only on \(G\);
it contributes no lapse derivatives. Thus, everywhere on the chart,
\[
 \boxed{\{B(x),H[N]+D[\xi]\}
       =N(x)\{B(x),H[1]\}+\xi(x)B'(x),
       \qquad B=\widehat f,\ d_{\rm full}.}                   \tag{H182.6}
\]
The shift part follows because \(V_n,V_s\) are both longitudinal
spatial scalars in the marked transverse basis. In contrast, H174's
coordinate density \(f_1=\sqrt A\,\widehat f\) has
\(\{f_1,D[\xi]\}=(\xi f_1)'\). Its normal transformation also has
no lapse derivatives, since \(\{A,H[N]\}=N\{A,H[1]\}\).
For \(f_L=L f_1\) with an external lapse label \(L\) held fixed,
\(\{f_L,D[\xi]\}=(\xi f_L)'-\xi L' f_1\).

**H182-T2 (local clock compensation).** On any solution germ where
H179's two scalar labels \(T=\rho\) and \(S=F_{\mu\nu}F^{\mu\nu}\)
have an invertible response matrix, put
\[
 \mathsf J=\begin{pmatrix}
   \{T,H[1]\}&T'\\
   \{S,H[1]\}&S'
 \end{pmatrix},\qquad
 \delta F:=\{F,H[N]+D[\xi]\}.
\]
Equations H179.2 and H182.6 give the exact pointwise identity
\[
 \boxed{\delta\widehat f
  -(\{\widehat f,H[1]\},\widehat f')
      \mathsf J^{-1}\binom{\delta T}{\delta S}=0.}       \tag{H182.6a}
\]
This cancels the local gauge-orbit tangent when the two clock
readings are held fixed. It applies to admitted lapse/shift directions
on patches with \(\det\mathsf J\ne0\). The coefficient row itself
depends on the fields; this identity alone does not construct a global
phase-space Dirac functional or prove integrability of physical clock
selections.

## 3. Exact fixed-point normal drift on constrained data

Take H170's exactly constrained pair in \(\kappa=e^2=A=\rho=1\)
units, with \(\sigma=\sin x/4\), \(\eta=\beta=1/4\), smooth purely
electric data, and sign \(\lambda=\pm1\). Set \(N=1,\xi=0\).
Below, a dot is this canonical unit-lapse flow evaluated on the
initial slice. At \(x=0\), put \(K=\operatorname{diag}(1,-1)\),
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\)
and \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
At this point \(G=I,\ G'=\eta L,\ G''=\eta^2 I\) and
\[
 V_n=-6I+\lambda K,\quad V_s=\eta L,\qquad
 \dot A=2,\quad\dot\rho=-6,\quad\dot\Pi=-6.
\]
To evaluate the remaining velocities, add H170's kinetic density
and the electric density \(\pi^{\mathsf T}G\pi/(2\sqrt A\,\rho)\)
to (H182.5) at unit lapse before taking the functional derivatives.
Here \(\pi=(\sqrt{175/32},0)^{\mathsf T}\) at the point. This gives
\[
 \dot P=\operatorname{diag}(3+\lambda/2,\ 367/64-\lambda/2).
\]
Along the slice
\(\dot G=G^{1/2}(-6I+\lambda K)G^{1/2}\), hence
\((\dot G)'=-6\eta L\) at \(x=0\). Differentiating (H182.1) now gives
\[
 \dot V_n=-30I+(5\lambda-175/32)K,\qquad
 \dot V_s=-\eta L+\lambda\eta J.                             \tag{H182.7}
\]
An independent sign check follows from the block-metric transverse
Ricci equation: at this point it reads
\(2R^a{}_b=\dot V_n-5V_n\).
Indeed, for base metric \(h\) and \(V_i=G^{-1}\partial_iG\), the
transverse block of the Ricci tensor is
\[
 R^a{}_b=-\frac{1}{2\rho\sqrt{|\det h|}}
 \partial_i\!\left(\rho\sqrt{|\det h|}\,h^{ij}V_j\right)^a{}_b .
\]
Here \(\partial_xV_s=0\) at the point. The purely electric Einstein
source in H170's unit coupling has \(R^a{}_b=-(175/64)K\), which
reproduces the first equation (H182.7).

Since \(\mathcal R=\widehat f J_G\), the change of frame contributes
\(\operatorname{tr}(\dot J_G\mathcal R)=0\) by differentiating
\(J_G^2=-I\). Substituting (H182.7) into
\(-\operatorname{tr}(J\dot{\mathcal R})/2\) yields
\[
 \boxed{\{\widehat f(0),H[1]\}=\frac{\lambda}{2}-\frac{175}{256}
    =\begin{cases}-47/256,&\lambda=+1,\\-303/256,&\lambda=-1.\end{cases}}
                                                               \tag{H182.8}
\]
Thus the absence of lapse gradients in (H182.6) is compatible with
a nonzero normal constraint flow at a fixed coordinate event, even
on exact positive-energy data. H174 demonstrates the separate
spatial fixed-point obstruction. H179 instead evaluates spin at
field-selected spacetime coordinates.

These identities concern the original classical Einstein–Maxwell
Hamiltonian restricted to H170's marked symmetry sector. They do
not extend any deformed counterterm bracket, construct an unrestricted
phase-space Dirac observable, or define a quantum constraint.

[Sources and exact verification](SOURCE_MAP.md)
