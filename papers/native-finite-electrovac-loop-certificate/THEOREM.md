# QG-H167 — A finite interior-loop interval for H155

## Result

In the local Einstein–Maxwell family of H155, set \(p=r=\lambda=1\) and
keep its oriented, calibrated \(u,v\) coordinates. For the positively
oriented boundary of the *specific* interior square

\[
  [s,2s]^2,\qquad s=10^{-12},
\]

write its H147 parallel-vector phase as \(e^{i\theta}\), with the real
angle chosen near zero. Then

\[
 \boxed{\quad {143\over50}s^5<\theta<{207\over50}s^5.\quad}  \tag{H167.1}
\]

In particular \(0<\theta<1\), so the finite loop phase is different
from one. At \(\lambda=0\) the corresponding phase is exactly one by
the reflection argument of H155. This is a finite, rational interval
certificate for one local loop; it does not assert a macroscopic
effect or a quantum constraint.

## 1. Explicit analytic radius

Use the H155 characteristic system \(Y_{uv}=\Phi(Y,Y_u,Y_v)\) with
\(Y=(G,\alpha)\), and set \(D=10^{-3}\). For complex
\(|u|,|v|\leq D\), extend the axis values by

\[
  Y_0(u,v)=a(u)+b(v)-a(0),\quad P_0=a'(u),\quad Q_0=b'(v).
\]

Here \(G_0=(\cos^2u+\cos^2v-1)I\), while the potential pieces are
the integrals of \(\cos u(\cos u,\sin u)^T\) and
\(\cos v(1,0)^T\), respectively. The potential itself does not enter
\(\Phi\); only its \(P,Q\) derivatives do.

The fixed-point space consists of triples of symmetric-metric and
potential components holomorphic in the open complex bidisk and
continuous on its closure, with the stated uniform norm and the real
subspace selected by complex conjugation on real \(u,v\). On the axes,
the elementary bounds \(|\sin z|\leq\sinh D<2D\),
\(|\sin2z|\leq\sinh(2D)<3D\), and
\(|\cos z|^2\leq\cosh^2D<1.001\) supply the free-extension
estimates below. The integral map preserves the symmetric-metric
and real subspaces.

Take the maximum absolute entry for matrices and vectors and the
supremum over the closed bidisk. The Picard domain is

\[
  |Y-Y_0|\leq 1/100,\qquad
  |P-P_0|,|Q-Q_0|\leq 1/50.                 \tag{H167.2}
\]

The elementary complex sine and cosine bounds on this bidisk give

\[
 |G-I|<11/1000,\quad |G|<102/100,\quad
 |U|,|V|<23/1000,\quad |f|,|h|<103/100.
\]

The Neumann series, in maximum row-sum norm, gives an entry bound
\(|G^{-1}|<103/100\). In particular the rational evolution map is
holomorphic on this entire Picard domain. To check its constants,
write

\[
 \ell_u=\tfrac12\operatorname{tr}(G^{-1}U),\quad
 q=f^TG^{-1}h,\quad B_u=\ell_u I-UG^{-1},
\]

and similarly for \(v\). The Maxwell evolution simplifies exactly to
\(\alpha_{uv}=-(B_u h+B_v f)/2\). Matrix entry estimates
\(|AB|\leq2|A||B|\), \(|Ax|\leq2|A||x|\), and
\(|x^TAy|\leq4|x||A||y|\) give

\[
 |\ell_i|<.048,\quad |q|<4.4,\quad |B_i|<.096,
 \qquad |\Phi|<16.                                      \tag{H167.3}
\]

For two triples in (H167.2), put \(\delta\) equal to the maximum
entry difference among their \(G,U,V,f,h\). The inverse identity
\(G_1^{-1}-G_2^{-1}=G_1^{-1}(G_2-G_1)G_2^{-1}\) gives
\(|\Delta G^{-1}|<5\delta\). Direct product estimates then give

\[
 |\Delta\ell_i|<2.3\delta,\quad |\Delta q|<30\delta,
 \quad |\Delta B_i|<4.6\delta,\quad
 |\Delta\Phi_G|<80\delta,\quad |\Delta\Phi_\alpha|<10\delta.
                                                               \tag{H167.4}
\]

For example, the Maxwell source in \(\Phi_G\) has difference below
\(2[2(2\cdot1.03)+30(1.02)+4.4]\delta<79\delta\);
the remaining metric derivative terms contribute below
\(.31\delta\). The absolute source bound follows similarly:
\(2[2(1.03)^2+4.4(1.02)]+.01<16\).

The integral Goursat map from H155 changes \(Y,P,Q\) from their free
extensions by at most \(16D^2,16D,16D\), respectively. It maps
(H167.2) into itself. Its Lipschitz constant in the unweighted
maximum norm is at most \(80D=2/25<1\). The holomorphic fixed point
therefore exists throughout the open bidisk; the boundary bound
passes to limits from smaller bidisks. This explicit radius also
supplies the real positive-definite solution on the interior real
square below.

## 2. Uniform curvature bound and its cubic Taylor coefficient

H148's curvature endomorphism in the coordinate fiber basis is

\[
  C=R^a{}_{buv}=-\tfrac14[G^{-1}U,G^{-1}V].
\]

In the positively oriented Gram–Schmidt frame let \(F=(d\omega)_{uv}\).
An explicit frame change gives the analytic scalar formula

\[
  F={\sqrt{\det G}\over G_{11}}C^2{}_1.       \tag{H167.5}
\]

Choose the square-root branch equal to one at the corner. Indeed
\(|\det G-1|<.023\), so this branch is analytic, and
\(|\sqrt{\det G}/G_{11}|<2\). Also
\(|G^{-1}U|,|G^{-1}V|<.048\), hence
\(|C^2{}_1|<(.048)^2\). The deliberately loose uniform bound is

\[
       |F(u,v)|<1/200\qquad (|u|,|v|<D).     \tag{H167.6}
\]

The first mixed coefficients follow from the analytic Goursat Taylor
recursion. At the corner the axial data give \(G_{uu}=G_{vv}=-2I\),
\(U=V=0\), \(f=h=(1,0)^T\), \(f_u=(0,1)^T\), and
\(f_v=h_u=h_v=0\). Equation H155.4, differentiated once, gives

\[
 G_{uv}=-2K,\quad G_{uuv}=-2L,\quad G_{uvv}=0.
\]

Thus, with \(K=\operatorname{diag}(1,-1)\) and
\(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\),

\[
  G=I-(u^2+v^2)I-2uvK-u^2vL+O_4,
  \qquad F=-u^2v+O_4.                        \tag{H167.7}
\]

The final identity follows by substituting the jet into (H167.5),
using \([K,L]=-2J\). The exact symbolic field-equation replay in
H155/verify_exact.py independently checks this coefficient and the
frame orientation. Here \(O_4\) means a holomorphic power series
whose total degrees are at least four.

## 3. Cauchy tail and finite-square sign

Writing \(F=\sum a_{ij}u^iv^j\), the bidisk Cauchy estimate from
(H167.6) is \(|a_{ij}|\leq(1/200)D^{-i-j}\). At
\(|u|,|v|\leq2s\), let \(x=2s/D=2\cdot10^{-9}<1/4\). The total-degree
tail obeys the elementary rational inequality

\[
 \left|F+u^2v\right|
 \leq {1\over200}\sum_{n\geq4}(n+1)x^n
 ={x^4\over200}{5-4x\over(1-x)^2}
 \leq {8x^4\over200}.                       \tag{H167.8}
\]
The last comparison is strict because \(0<x<1/4\) gives
\((5-4x)/(1-x)^2<8\).

Let \(\theta=-\int_s^{2s}\int_s^{2s} F(u,v)\,dv\,du\), the H147
parallel-vector sign convention. The cubic term integrates to
\(7s^5/2\). Bounding the remainder by its uniform absolute value
times the square's area yields

\[
  \left|\theta-\tfrac72s^5\right|
  \leq {8\over200}\left({2s\over D}\right)^4s^2
  ={16\over25}{s^6\over D^4}
  ={16\over25}s^5,
\]

where the last equality uses \(s=D^4\). This proves (H167.1).
The bound is intentionally conservative; its purpose is to turn
H155's infinitesimal sign into a fully specified finite test.

## Replay

Run `python draft_qg/H155/verify_exact.py` and
`python draft_qg/H167/verify_finite.py` from the workspace root.
