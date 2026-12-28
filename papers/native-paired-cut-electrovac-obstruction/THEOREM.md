# QG-H198 — A two-way electrovac obstruction for the paired-cut Gram map

10 December 2026. H195's source-dependent directional probe can give
nonzero transverse spin. Here the coupled field equations decide whether
that spin can occur in its two-channel construction with the same null
directions. Within the specified smooth, positive-definite leading-flow
sector, no real transverse Einstein–Maxwell development can have both
characteristic columns varying at the same point. Its selected spin
therefore vanishes wherever it solves the stated equations. The proof
allows every base conformal factor and both Maxwell polarizations.

## 1. From the native area condition to one local normal form

Use exactly H195.1: two signed real R36 cut readings lie in one fixed
oriented native two-plane, and their coefficient columns specify
\(G=C^{\mathsf T}C\). In the constant oriented eigenbasis of the
one-dimensional leading-flow generator, the columns are \(c_+(U)\)
and \(c_-(V)\). Here the source characteristics \(U,V\) are also the
two physical base null directions. Assume \(C\) invertible on a smooth
open patch. A constant native orthogonal transformation leaves its Gram
unchanged.

Suppose both column derivatives are nonzero at one point. They remain
nonzero on a small product neighborhood. The real transverse Maxwell
stress has zero transverse trace, so H195.6 requires
\(\partial_U\partial_V\sqrt{\det G}=0\). This gives
\(\det(c_+'(U),c_-'(V))=0\) on that neighborhood. Fix one nonzero
derivative from each column; comparing against all derivatives of the
other column shows they lie in the same fixed line. Use this line as
the first native axis. After this constant change of frame
\[
 C=\begin{pmatrix}a(U)&b(V)\\ c&d\end{pmatrix},\qquad
 a'(U)b'(V)\ne0,\qquad \rho=\sqrt{\det G}=|ad-bc|.           \tag{H198.1}
\]
If \(c=0\), then \(d\ne0,\ a\ne0,\ \rho_V=0\) throughout the
neighborhood, whereas \(G_{12}=ab\) has nonzero \(V\)-derivative.
H195.7 gives \(R_{VV}=-\operatorname{tr}[(G^{-1}G_V)^2]/4<0\),
since the nonzero endomorphism \(G^{-1}G_V\) is selfadjoint in the
positive transverse metric. This contradicts the Maxwell inequality
\(R_{VV}\ge0\). The case \(d=0\) is excluded by the \(UU\) equation.

Thus \(cd\ne0\). A constant transverse basis rescaling by \(1/c,1/d\)
and the legitimate local null reparametrizations \(u=a(U)/c,\ v=b(V)/d\)
reduce every remaining candidate to
\[
 C_*=\begin{pmatrix}u&v\\1&1\end{pmatrix},\qquad
 G_*=\begin{pmatrix}1+u^2&1+uv\\1+uv&1+v^2\end{pmatrix},\qquad
 r=u-v\ne0,\quad \rho_*=|r|.                                \tag{H198.2}
\]
This is a coordinate normalization within the argument, without any
freedom to choose a new physical \(G\). The affine columns in the new
chart are the old source components written in local coordinates; they
are not asserted to be new finite Fourier packets in the original
native parameters. A change in the sign of either
null coordinate is allowed: below \(b_0=h_{uv}=\pm e^{-M(u,v)}\)
has either sign. No spectral or area normalization is imposed on \(M\).

## 2. Necessary Einstein–Maxwell equations

Write \(f_a=F_{ua},\ k_a=F_{va}\) for the two transverse covectors.
In the local H170/H194 sector, \(F\) has no purely base or purely
transverse component. Put \(\chi=\kappa/e^2>0\), let
\(\langle f,k\rangle=f^{\mathsf T}G_*^{-1}k\), and let \(R_\perp\)
be the covariant transverse block of the spacetime Ricci tensor.
The independent Einstein component equations have the form
\[
 \begin{aligned}
 R_{uu}&=\chi\langle f,f\rangle,\quad
 R_{vv}=\chi\langle k,k\rangle,\quad R_{uv}=0,\quad R_{ia}=0,\\
 b_0 R_\perp&=\chi
 \big(fk^{\mathsf T}+kf^{\mathsf T}-\langle f,k\rangle G_*\big).
 \end{aligned}                                                \tag{H198.3}
\]
The source-free Maxwell equations in the same chart require
\(\partial_v f=\partial_u k\) and
\(\partial_u(\rho_*G_*^{-1}k)+\partial_v(\rho_*G_*^{-1}f)=0\);
the other components vanish by the reduction. Already the algebraic
Einstein equations and metric compatibility will contradict (H198.2).

In a \(G_*\)-orthonormal transverse frame, the parenthesis in
(H198.3) is tracefree with eigenvalues
\(\pm\|f\|\|k\|\). Therefore every solution obeys the algebraic
Maxwell identity
\[
 R_{uu}R_{vv}=\tfrac12\operatorname{tr}
           [(b_0G_*^{-1}R_\perp)^2].                         \tag{H198.4}
\]
Both sides are independent of the sign of \(b_0\). The equality
also covers zero or aligned polarizations.

For (H198.2), define \(H=4u^2v^2+(u+v)^2>0\) where \(r\ne0\).
Direct differentiation gives
\[
 \begin{aligned}
 2r^2R_{uu}&=-2rM_u-v^2=:P,\qquad
 2r^2R_{vv}=2rM_v-u^2=:Q,\\
 R_{uv}&=M_{uv}+\frac{uv}{2r^2},\qquad
 \tfrac12\operatorname{tr}[(b_0G_*^{-1}R_\perp)^2]
       =\frac{H}{4r^4}.
 \end{aligned}                                                \tag{H198.5}
\]
For example the first three formulas follow from
\(R_{ij}=\operatorname{Ric}(h)_{ij}-
\nabla_i\nabla_j\log\rho_*-\operatorname{tr}(V_iV_j)/4\),
\(V_i=G_*^{-1}\partial_iG_*\).
For the fourth, use H194's identity
\(G_*^{-1}R_\perp=-(2\rho_*)^{-1}\nabla_i(\rho_*V^i)\).
The verifier recalculates all displayed Ricci components from the
four-dimensional Christoffel symbols and checks (H198.4) with general
Maxwell covectors.

## 3. Mixed derivatives rule out every open two-way patch

Equations (H198.3–5) require \(PQ=H\) and
\(M_{uv}=-uv/(2r^2)\). In particular \(P,Q\ne0\). Differentiating
their definitions in (H198.5) and substituting this mixed derivative
yields \(P_v=-P/r-v,\ Q_u=Q/r-u\). Eliminating \(Q=H/P\) gives
the required first-order equations for the single unknown \(P\):
\[
 P_v=B(u,v,P)=-P/r-v,\qquad
 P_u=A(u,v,P)=\frac P H\left(H_u-\frac Hr+uP\right).
                                                               \tag{H198.6}
\]
The functions \(A,B\) on the right are explicit rational functions.
In the following partial derivatives their third argument \(p\) is
independent of \(u,v\). Define two polynomials by
\[
 C=r^2H^2(A_v+A_p B-B_u-B_p A),\qquad
 D=r(C_v+C_p B).
                                                               \tag{H198.7}
\]
The denominators cancel and both are of degree at most two in \(p\).
On a smooth solution, equality of the two derivatives \(P_{uv},P_{vu}\)
forces \(C(u,v,P)=0\). Differentiating that identity on the patch
forces \(D(u,v,P)=0\) as well.

At the *algebraic test point* \((u,v)=(1,0)\), both polynomials retain
degree two:
\[
 C(1,0,p)=-3p^2-4p,\qquad D(1,0,p)=-p^2-6p-1,\qquad
                \operatorname{Res}_p(C,D)(1,0)=-47.           \tag{H198.8}
\]
One may compute the last value using \(C\)'s roots \(0,-4/3\)
and its leading coefficient \(-3\). The resultant is therefore
a nonzero polynomial in \(u,v\). A common root \(p=P(u,v)\)
throughout any open solution patch would force this polynomial to
vanish on that open set, which a nonzero real polynomial cannot do.
The candidate patch need not contain \((1,0)\). No analyticity or
continuation of a putative solution to the test point is assumed.

It follows that on every admitted electrovac patch at each point at
least one of \(c_+'(U)\) and \(c_-'(V)\) vanishes. Then at least one
of \(G_U,G_V\) vanishes at the point. H148's commutator
\(-[G^{-1}G_U,G^{-1}G_V]/4\) is zero, so the selected geometric
spin two-form vanishes there. H195.8 gives a local one-way
realization with nonzero Maxwell field and zero selected spin.
This conclusion does not exclude other curvature components or
electrovac solutions derived from other directional maps.

The obstruction concerns one fixed two-real-component paired-cut Gram
rule, one-dimensional native leading-flow characteristics used as
physical null lines, a block metric, and H170's real transverse
Maxwell matter without a cosmological term. H155's nonzero-spin
electrovac example is outside this proposed source image. Other
source maps, additional native components, other base assignments
and matter sectors remain separate questions.

[Sources and exact verification](SOURCE_MAP.md)
