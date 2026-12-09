# QG-H155 — Maxwell polarization changes a transverse loop at fixed incoming geometry

## Statement

Use the source-free Einstein–Maxwell equations with signature
\((-+++)\) and normalization
\[
R_{ij}=2T_{ij},\qquad T_{ij}=\mathcal F_{ik}\mathcal F_j{}^k
                 -g_{ij}\mathcal F_{kl}\mathcal F^{kl}/4 .
\]
Fix \(p,r>0\), an ordered orthonormal transverse basis at a corner,
and the affine normalizations of the incident null coordinates \(u,v\).
There is a family of real-analytic local interaction solutions indexed
by the rotation rate \(\lambda\in\mathbb R\) of one incident Maxwell
polarization. Both single-wave incoming metrics, both incident Maxwell
energy profiles, and the free gravitational characteristic data are
identical across this family.

Let \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
For the oriented transverse Levi-Civita connection of H148, its
curvature in a positively oriented orthonormal frame is \((d\omega)J\), with
\[
 \boxed{(d\omega)_{uv}=-p^2r^2\lambda u^2v
                         +O((|u|+|v|)^4).}                 \tag{H155.1}
\]
For the boundary of the interior square \([s,2s]^2\), oriented by
\(du\wedge dv\), H147 parallel-vector transport has phase
\[
 \boxed{\operatorname{Hol}_\lambda(s)
   =1+\tfrac72 i\,p^2r^2\lambda s^5+O(s^6),\qquad s\downarrow0.}
                                                            \tag{H155.2}
\]
Every fixed \(\lambda\ne0\) therefore produces a nonunit phase for all
sufficiently small positive \(s\). At \(\lambda=0\) the phase is
exactly one. The constants in the remainder may depend on the fixed
data. The comparison uses the same calibrated null coordinates and
transverse orientation in each solution.

## 1. Incident fields and characteristic constraints

With \(X=(x,y)\), use the symmetry reduction
\[
 g=-2e^{-M}du\,dv+G_{ab}dX^a dX^b,\qquad
 \mathcal F=d(\alpha_a\,dX^a),\qquad f=\alpha_u,\quad h=\alpha_v .
\]
All coefficients depend on \(u,v\), with \(G=G^{\mathsf T}>0\).
Set \(\alpha(0,0)=0\), \(M=0\) on both axes, and prescribe
\[
\begin{array}{lll}
v=0: &G=A^2 I,\quad A=\cos(pu),&
 f=pA(\cos\lambda u,\sin\lambda u)^{\mathsf T},\\
u=0: &G=B^2 I,\quad B=\cos(rv),&
 h=rB(1,0)^{\mathsf T}.
\end{array}                                                   \tag{H155.3}
\]
The values of \(\alpha\) on the axes are the integrals of these data.
Both shears vanish. The incoming null constraints are
\(-2A''/A=2 f^{\mathsf T}G^{-1}f=2p^2\) and
\(-2B''/B=2 h^{\mathsf T}G^{-1}h=2r^2\).
The single-wave continuation independent of \(v\) has
\(R_{uaub}=-AA''\delta_{ab}\). Its Weyl tensor vanishes, and the
analogous calculation holds for the other wave. The transverse frame
\(A^{-1}\partial_{X^a}\) is parallel along the affine incident \(u\)
direction. Thus \(\lambda\) is the field rotation rate measured in
that calibrated frame. All metric data supplied to the characteristic
problem are fixed as \(\lambda\) varies. Transverse derivatives into
the interaction region are determined by evolution.

The electromagnetic relative orientation is intrinsic to the
oriented development. With volume orientation
\(du\wedge dv\wedge dx\wedge dy\), the source pseudoscalar obeys
\[
 \frac{\mathcal F\wedge\mathcal F}{\mathrm{vol}_g}
 =\frac{2(f_2h_1-f_1h_2)}{e^{-M}\rho}
 =2pr\lambda u+O((|u|+|v|)^2).                 \tag{H155.3a}
\]
Here \(f_2=p\lambda u+O((|u|+|v|)^2)\) and
\(h_2=O((|u|+|v|)^2)\) by the boundary data and
\(\alpha_{uv}(0,0)=0\). Thus the varying Maxwell input is
physically distinguishable, even though its incident null
energies and incoming metrics coincide. Its orientation sign
changes with the declared volume orientation.

## 2. Local existence and the full field equations

Put \(U=G_u\), \(V=G_v\), \(\rho=\sqrt{\det G}\),
\(\ell=\log\rho\), \(S=\rho G^{-1}\).
The transverse Einstein equations and Maxwell divergence form the
following characteristic evolution system.
\[
\begin{split}
G_{uv}={}&-2\{fh^{\mathsf T}+hf^{\mathsf T}
                    -(f^{\mathsf T}G^{-1}h)G\}
 -\tfrac12(\ell_u V+\ell_v U)
 +\tfrac12(UG^{-1}V+VG^{-1}U),\\
\alpha_{uv}={}&-\tfrac12 S^{-1}(S_u h+S_v f).              \tag{H155.4}
\end{split}
\]
Indeed, \(e^{-M}R_{ab}\) equals \(G_{uv}\) plus
\((\ell_u V+\ell_v U-UG^{-1}V-VG^{-1}U)/2\).
The Maxwell equation is \(\partial_u(Sh)+\partial_v(Sf)=0\),
and the potential enforces the homogeneous Maxwell equation.

Equation (H155.4) is \(Y_{uv}=\Phi(Y,Y_u,Y_v)\) for
\(Y=(G,\alpha)\), with analytic right side near the corner.
For axis values \(Y(u,0)=a(u),Y(0,v)=b(v)\), the integral
system for \((Y,P,Q)\) has right sides
\[
 a(u)+b(v)-a(0)+\int_0^u\!\int_0^v\Phi\,dv'\,du',\qquad
 a'(u)+\int_0^v\Phi(u,v')\,dv',\qquad
 b'(v)+\int_0^u\Phi(u',v)\,du',
\]
where \(\Phi=\Phi(Y,P,Q)\) at its integration point. On a sufficiently
small complex bidisk these operators preserve a closed uniform ball
about the free axis extensions. Their Lipschitz constant is \(O(d)\)
for bidisk radius \(d\), since \(\Phi\) has bounded first derivatives
on a smaller neighborhood of the corner data. Choose the analytic
square-root branch equal to \(1\) at \(G=I\). The contraction on
bounded holomorphic triples gives a unique holomorphic solution
satisfying \(P=Y_u,Q=Y_v\). Its real restriction has \(G>0\) after
shrinking the neighborhood.

Taking the \(G^{-1}\)-trace of the first equation gives
\(\rho_{uv}=0\). The remaining mixed base equation \(R_{uv}=0\)
determines \(M\) by double integration.
\[
 M_{uv}=-\ell_u\ell_v+
          \tfrac14\operatorname{tr}(G^{-1}UG^{-1}V).         \tag{H155.5}
\]
Here the mixed Maxwell stress vanishes identically. All base–fiber
Einstein equations vanish by the ansatz. The remaining Einstein
residual \(E_{ij}=R_{ij}-2T_{ij}\) has only \(uu,vv\) components
and zero trace. Maxwell conservation and the contracted Bianchi
identity give \(\partial_v(\rho E_{uu})=\partial_u(\rho E_{vv})=0\).
Equation (H155.3) sets these residuals to zero on their respective
axes. Thus the analytic solution satisfies the full local equations.

## 3. Leading curvature and loop phase

Write \(K=\operatorname{diag}(1,-1)\),
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
These obey \([K,L]=-2J\). In the corner calculation \(\mathrm{tf}\)
removes half the Euclidean matrix trace times \(I\). At \((0,0)\),
\(G=I\), \(U=V=0\), \(f=p(1,0)^{\mathsf T}\), \(h=r(1,0)^{\mathsf T}\).
Maxwell gives \(h_u=f_v=0\). Also \(f_u=p\lambda(0,1)^{\mathsf T}\)
and \(h_v=0\). Every product of first metric derivatives in
(H155.4), and every first derivative of such a product, vanishes at
the corner. Differentiating its Maxwell source gives
\[
 X=(G_{uv})^{\rm tf}=-2prK,\qquad
 Z=(G_{uuv})^{\rm tf}=-2pr\lambda L,\qquad
 (G_{uvv})^{\rm tf}=0.                                     \tag{H155.6}
\]
All pure axial shape derivatives vanish by (H155.3).
For \(d=|u|+|v|\), Taylor's formula yields
\[
 (G_u)^{\rm tf}=Xv+Zuv+O(d^3),\qquad
 (G_v)^{\rm tf}=Xu+Zu^2/2+O(d^3).
\]
Since \(G^{-1}=I+O(d^2)\), replacing \(G_i\) by \(G^{-1}G_i\)
affects the commutator only at degree four and higher. H148 gives
\[
 R^a{}_{buv}
  =-\tfrac14[G^{-1}G_u,G^{-1}G_v]^a{}_b
  =\tfrac18[X,Z]^a{}_b\,u^2v+O(d^4).
\]
Here \([X,Z]=-8p^2r^2\lambda J\).
The positive Gram–Schmidt frame is \(I+O(d^2)\), proving (H155.1).
Stokes' theorem and the parallel-vector sign
\(\operatorname{Hol}=\exp(-i\int d\omega)\) give (H155.2), since
\(\int_{[s,2s]^2}u^2v\,du\,dv=7s^5/2\).

Equivalently use the dimensionless incident phases
\(\hat u=pu,\ \hat v=rv\). The leading curvature form is then
\(-(\lambda/p)\hat u^2\hat v\,d\hat u\wedge d\hat v\). On an
interior square in these phase labels the leading transport angle is
\((7/2)(\lambda/p)s^5\). These labels are invariant under reciprocal
constant rescalings of the calibrated null coordinates when the
incident rates are transformed with them.

At \(\lambda=0\), reflection \(y\mapsto-y\) preserves the
characteristic data. Uniqueness forces \(G_{xy}=0\) everywhere near
the corner, so the selected curvature vanishes identically. More
generally, this reflection exchanges the data for \(\lambda\) and
\(-\lambda\). Their signed loop phases are complex conjugates.

## 4. Endpoint vectors from the same electromagnetic field

The marked incident null direction selects the transverse covector
\(\mathcal F(\partial_u,\cdot)=f\) on each fiber. Its metric dual
\(w=G^{-1}f\) is nonzero near the corner because \(p>0\).
Consequently it supplies an actual Maxwell-defined endpoint vector
at every vertex of the small interior loop. Along \(v=0\), its
normalized components in the parallel transverse frame are
\((\cos\lambda u,\sin\lambda u)\). For the edge \(u_0\to u_1\)
on this characteristic, the H147 convention compares the transported
initial vector with the final vector, giving the exact pair phase
\(e^{-i\lambda(u_1-u_0)}\). Around the closed interior loop the
endpoint directions cancel and (H155.2) measures the geometric
response. This supplies pair and cycle observables on one Einstein–Maxwell
development with explicitly chosen null calibration.

The measured Riemann component is algebraically Weyl because the
metric is block diagonal. Its source dependence follows from
comparing solutions with the same gravitational initial data. The
loop compares transport along calibrated paths mathematically.
Global evolution, the relation to H145's prepared packets,
operational readout and the coupled quantum constraints require
separate results. [Sources and checks](SOURCE_MAP.md)
