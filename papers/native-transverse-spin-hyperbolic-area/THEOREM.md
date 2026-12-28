# QG-H187 — Transverse spin is half the signed hyperbolic shape area

10 December 2026. H148 expresses selected transverse spin curvature
as a commutator of two metric changes; H176 reads its pointwise size
from a shear Gram determinant. The same two-form has a global geometric
description on every smooth, marked block metric: it is **one half the
pullback of the oriented area form** of the determinant-one transverse
shape space. A contractible parallel-vector loop therefore records
signed hyperbolic shape area. This is a classical identity for an
admitted metric, not a native cut-to-metric law, a topological
quantization rule, or a quantum-gravity observable.

## 1. Shape space and orientation

Let \(B\) be an oriented two-dimensional Lorentzian base and let a
smooth positive transverse Gram matrix \(G:B\to\operatorname{Sym}_2^+\)
specify H148's block metric
\[
 g=h_{ij}(z)dz^i dz^j+G_{ab}(z)dX^a dX^b,
 \qquad \rho=\sqrt{\det G},\qquad S=\rho^{-1}G,\quad\det S=1.
                                                        \tag{H187.1}
\]
The ordered transverse Killing basis and its orientation are marked.
The unimodular shape target \(\mathcal M_1\) is the positive
determinant-one symmetric cone. Give it H180's metric
\[
 g_{\rm sh}(\delta S_1,\delta S_2)
   =\tfrac12\operatorname{tr}
       (S^{-1}\delta S_1S^{-1}\delta S_2).        \tag{H187.2}
\]
At \(S=I\), orient the tangent plane by the ordered tracefree
matrices
\[
 K=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 L=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
The oriented area form \(\Omega_{\mathbb H}\) is fixed by
\(\Omega_{\mathbb H}(K,L)=1\). In H180's global upper-half-plane
coordinates,
\[
 S(\chi,v)=\frac1v
   \begin{pmatrix}1&\chi\\ \chi&\chi^2+v^2\end{pmatrix},
 \quad v>0,\qquad
 g_{\rm sh}=\frac{d\chi^2+dv^2}{v^2},\quad
 \Omega_{\mathbb H}=\frac{d\chi\wedge dv}{v^2}.
                                                        \tag{H187.3}
\]
This is the ordinary curvature-\(-1\) hyperbolic plane.

## 2. H187-T1: exact spin-curvature/shape-area identity

On an oriented transverse orthonormal frame write H148's
Levi-Civita spin curvature as \(F^{\rm orth}=d\omega\,J\), with
\(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
The coefficient \(d\omega\) is a real two-form on \(B\). Then
\[
 \boxed{\quad d\omega=\tfrac12 S^*\Omega_{\mathbb H},
 \qquad
 d\omega=\frac{d(\chi\circ S)\wedge d(v\circ S)}
                    {2(v\circ S)^2}.\quad}        \tag{H187.4}
\]
In particular a positive conformal rescaling of \(G\) changes
\(\rho\) but not this selected curvature; reversal of the marked
transverse orientation reverses its signed coefficient.

**Proof.** For any base tangent \(X\), decompose the metric response
\[
 V_X=G^{-1}X(G)=X(\log\rho)I+S^{-1}X(S).
                                                        \tag{H187.5}
\]
The second summand is tracefree and self-adjoint in the positive
\(S\)-inner product. At a marked base event choose an oriented
transverse orthonormal frame. Write the two tracefree responses to
oriented base vectors \(X,Y\) as \(aK+bL\) and \(cK+dL\).
The target metric (H187.2) gives their Gram entries
\(a^2+b^2\), \(ac+bd\), \(c^2+d^2\); its oriented area is
\(\Omega_{\mathbb H}(dS(X),dS(Y))=ad-bc\).
H148's exact mixed-curvature formula and \([K,L]=-2J\) give
\[
 F^{\rm orth}(X,Y)
       =-\tfrac14[V_X,V_Y]^{\rm orth}
       =\tfrac12(ad-bc)J .
 \]
This proves the first identity for every pair \(X,Y\). The trace
part of (H187.5) commutes, establishing conformal independence.
At \(S=I\), \(\partial_\chi S=L\) and \(\partial_vS=-K\), so
the \((\chi,v)\) chart has the declared positive orientation.
Direct substitution gives (H187.3), hence the second formula.
\(\square\)

For an explicit nonidentity check, put
\(J_S=S^{-1}J\), the positive quarter-turn in the shape metric.
In the \((\chi,v)\) chart,
\[
 -\tfrac14[S^{-1}S_\chi,S^{-1}S_v]
       =\frac{J_S}{2v^2}.                         \tag{H187.6}
\]
Thus the factor \(1/2\) and the sign do not rely only on a
calculation at \(S=I\). Under an orientation-preserving *constant*
change of the marked transverse basis, the normalized congruence
action on \(S\) is a hyperbolic isometry and preserves the displayed
scalar two-form.

## 3. H187-T2: finite loop and constrained controls

Let \(D\subset B\) be a smooth oriented contractible disk with
boundary \(\gamma\), with a smooth transverse frame on it. H147's
parallel-vector angle convention and Stokes give
\[
 \boxed{\quad\Theta(\gamma)
    =-\int_Dd\omega
    =-\tfrac12\int_D S^*\Omega_{\mathbb H}
    =-\tfrac12\oint_{\gamma}\frac{d(\chi\circ S)}{v\circ S}.
 \quad}                                             \tag{H187.7}
\]
The target \(\mathbb H^2\) is contractible, and
\(\Omega_{\mathbb H}=d(d\chi/v)\). The signed integral counts
orientation and multiplicity if the shape path self-intersects.
It is not quantized. The physically unambiguous SO(2) parallel
transport is \(e^{i\Theta}\); selecting a measured loop is separate.

For one exact finite control take a local base rectangle on which
\((t,x)=(\chi,v)\), \(v>0\), and prescribe \(G=S(t,x)\) with any
positive transverse scale. The base metric may be \(-dt^2+dx^2\).
For the positively oriented rectangle
\(D=[\chi_0,\chi_1]\times[v_0,v_1]\), \(v_1>v_0>0\),
\[
 \boxed{\quad\Theta(\partial D)=
  -\frac{\chi_1-\chi_0}{2}
        \left(\frac1{v_0}-\frac1{v_1}\right).\quad} \tag{H187.8}
\]
This prescribed-metric rectangle is an algebraic geometry check;
it is not asserted to solve Einstein–Maxwell equations.

H170's exactly constrained opposite-spin initial data give a
source-bearing control. At \(x=0\), their oriented normal and
spatial shape derivatives are \(\pm4\beta K\) and \(\eta L\),
so
\[
 \Omega_{\mathbb H}(dS(n),dS(s))
     =\pm4\beta\eta=\pm\tfrac14,\qquad
 d\omega(n,s)=\pm2\beta\eta=\pm\tfrac18
 \quad(\beta=\eta=\tfrac14).                        \tag{H187.9}
\]
The same instantaneous transverse metric and Maxwell data thus
have opposite **oriented shape-area rates**, as required by
H170.13. Their later finite loops need the actual classical
developments and a relational selection such as H179/H183.

The hyperbolic shape metric is also used in H180's homogeneous
quantum constraint. Equation (H187.4) is classical and does not
turn that finite-cell Hilbert representation into a spin operator.
The native source-to-\(G\) law, field-theory quantum constraints,
physical loop selection outside the marked reduced sector and a
detector remain open.
[Sources and exact verification](SOURCE_MAP.md).
