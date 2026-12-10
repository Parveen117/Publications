# QG-H206 — Two information-current readings recover the marked incident matter strengths

H201 gives a pair of local developments with identical incoming cut traces and different matter strengths. For the full two-parameter H199 family, the old R36 density and one component of its current distinguish those strengths once the interaction is observed. Three mixed derivatives of these two readings determine both squared strengths and their signed product. The R36 current-cone deficit, even if known throughout the patch, is blind to the entire family. The evolution used here is the Einstein–Maxwell law admitted in H199. The inverse measures the parameters of that law after evolution.

## 1. Relational coordinates from the incoming cuts

Use H199's marked transverse channels, two-real-component cut, positive orientation, analytic Einstein–Maxwell germ and calibrated incoming Maxwell strengths \(p,q\in\mathbb R\). Assume \(0<|a|,|b|<1/2\), and put \(G=C^{\mathsf T}C\), \(\rho=\det C>0\). Label the two incoming arcs by their own changes in area:
\[
 x=\rho(u,0)-1=a\sin u,\qquad y=\rho(0,v)-1=b\sin v .
 \tag{H206.1}
\]
Extend these labels by keeping \(x\) fixed on a line of constant \(u\), and \(y\) on a line of constant \(v\). The nonzero corner derivatives make this a local product chart. Independent relabellings of the original two null coordinates do not affect its derivatives. The two characteristic families, their crossing and the ordered R36 measurement channels are still marked.

Use the R36 readout formulas retained in H203,
\[
 N=G_{11}+G_{22},\qquad J=(G_{11}-G_{22})/\sqrt 2,\qquad L=N+\sqrt 2 J=2G_{11}.
 \tag{H206.2}
\]
Here \(N,J\) are the original frame's measured values, composed with the new coordinates. No tensor-component transformation or new continuity equation is imposed. Even the labels in (H206.1) can be obtained from these two readings on the incoming arcs. On the first arc \(G_{11}=(1+x)^2\), giving \(x=\sqrt{G_{11}}-1\). On the second arc \(G_{22}=y^2+(1+y)^2\), giving \(y=(\sqrt{2G_{22}-1}-1)/2\) near zero, where \(G_{22}=(N-\sqrt2J)/2\). These square-root branches use their values at the common corner.

## 2. Third-order reconstruction and its exact ambiguity

**Theorem.** On every H199 germ with the data above, the following three readings in (H206.1), evaluated at the crossing, recover the stated quantities:
\[
 \boxed{\quad Z=-\frac{N_{xyy}+2}{4}=pq,\qquad
 P=3+L_{xxy}=p^2,\qquad Q=-L_{xyy}-3Z=q^2 .\quad}
 \tag{H206.3}
\]
Consequently, the observed matrix
\[
 B_{\rm obs}=\begin{pmatrix}P&Z\\Z&Q\end{pmatrix}
            =\begin{pmatrix}p\\q\end{pmatrix}(p\ \ q)
 \tag{H206.4}
\]
determines \((p,q)\) up to simultaneous sign. For the three indicated readings, the image of the real H199 calibration family is exactly \(P,Q\ge0,\ PQ=Z^2\). For \(P>0\) one representative is \((\sqrt P,Z/\sqrt P)\). When \(P=0\) the product vanishes and a representative is \((0,\sqrt Q)\), including vacuum. This is an image test on three numbers. Other independently observed data must still satisfy their own equations. Simultaneously flipping both strengths flips the Maxwell field and preserves its stress, the metric and these readouts throughout the development.

**Proof.** In the area coordinates the axial cuts are \(C(x,0)=I+xA\) and \(C(0,y)=I+yD\), with
\[
 A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
 D=\begin{pmatrix}0&1\\0&1\end{pmatrix},\quad
 U=G_x(0)=A+A^{\mathsf T},\quad V=G_y(0)=D+D^{\mathsf T}.
\]
Write \(f=\beta_x\), \(k=\beta_y\) for the reduced Maxwell derivatives. H199's mixed equations transform to \(x,y\) since every term has one derivative of each family. At the crossing, with \(e_1,e_2\) the standard channel columns, the Maxwell corner data are
\[
 f=p e_1,\quad k=q e_2,\quad f_x=p e_1,\quad k_y=q e_2,\qquad
 f_y=k_x=-\tfrac12[(I-U)k+(I-V)f].
 \tag{H206.5}
\]
Indeed \(S=\rho G^{-1}=I\) there, \(S_x=I-U\), \(S_y=I-V\). For arbitrary nearby \(G\), the projected H199 mixed equation is
\[
 G_{xy}=W=-(fk^{\mathsf T}+kf^{\mathsf T}-(f^{\mathsf T}G^{-1}k)G)
 -\tfrac12(\ell_x G_y+\ell_y G_x)
 +\tfrac12(G_xG^{-1}G_y+G_yG^{-1}G_x),\qquad \ell=\log\rho .
 \tag{H206.6}
\]
At the corner \(\ell_x=\ell_y=1\), and this gives
\[
 W=\begin{pmatrix}-1&1/2-Z\\1/2-Z&-1\end{pmatrix}.
\]
Differentiate (H206.6) once in each of the two directions separately. In direction \(x\), use \((\delta G,\delta G_x,\delta G_y)=(U,2A^{\mathsf T}A,W)\); in direction \(y\), use \((V,W,2D^{\mathsf T}D)\). The inverse and logarithm rules at \(G=I\) are \(\delta G^{-1}=-\delta G\) and \(\delta\ell_i=\operatorname{tr}(\delta G_i-\delta G\,G_i)/2\). Substituting (H206.5) yields the following two symmetric matrices, with the asterisks fixed by symmetry:
\[
 G_{xxy}=\begin{pmatrix}(P-3)/2&-P/2-Z-1/4\\ *&(3-P)/2\end{pmatrix},
 \quad
 G_{xyy}=\begin{pmatrix}-(3Z+Q)/2&-Z-9/4\\ *&-5Z/2+Q/2-2\end{pmatrix}.
 \tag{H206.7}
\]
Their traces are zero and \(-4Z-2\), respectively. Taking the first diagonal entries and the second trace proves (H206.3). If an additional off-diagonal Gram measurement is available, \((G_{xy})_{12}=1/2-Z\) checks the product already at order two. On H201's sharp family \(q=-1/(2p)\), its \((G_{uuv})_{11}=a^2b(P-3)/2\) is recovered using \(x'(0)=a, y'(0)=b, x''(0)=0\). No smallness condition on \(p,q\) is required for the corner calculation. The available neighborhood can depend on them. ∎

**Minimum order at the marked corner.** All pure axial derivatives of \(N,J\) come from the fixed cuts. Their only mixed derivative through order two reads the diagonal \((-1,-1)\) of \(W\), independent of both strengths. Thus even vacuum and one nonzero incident Maxwell beam have identical current-readout corner data to this order. The complete third-order jet of \(N\) alone adds only \(Z\), since \(N_{xxy}=0\). The order-three pair \((N,J)\) distinguishes all strength classes in (H206.4). These are statements about derivatives at the crossing and this particular class of observations.

**Area deficit at all orders.** By H199 and H203 the deficit of the two-component R36 cone satisfies
\[
 \mathfrak D=2\det G=2\rho^2=2(1+x+y)^2 .
 \tag{H206.8}
\]
This entire scalar field is common to vacuum, one-beam and two-beam developments. Thus the deficit supplies the area clock while its full history cannot select the strengths. Information Invariance's thermodynamic response one-form, this R36 deficit and the transverse spin curvature have different definitions. The present inverse uses channel-resolved readings and the H199 propagation law.

## 3. A finite-read stability budget

The inverse can be tested on a two-sided marked square provided its relational coordinates are known and each sampled readout has an error budget. For either scalar \(T=N,L\), use a centered second difference in the repeated direction and a centered first difference in the other, each of step \(h>0\). For example,
\[
 \widehat T_{xxy}=(\Delta_{x,h}^{2}D_{y,h}^{c}\widehat T)(0,0),
 \quad D_{y,h}^{c}T=\frac{T(x,y+h)-T(x,y-h)}{2h},\quad
 \Delta_{x,h}^{2}T=\frac{T(x+h,y)-2T(x,y)+T(x-h,y)}{h^2}.
\]
For \(T\in C^5\) write \(M_{ij}(T)=\sup_{[-h,h]^2}|\partial_x^i\partial_y^jT|\). If each sampled value has error at most \(\epsilon_T\), then
\[
 \begin{aligned}
 e_{21}(T)&=h^2[M_{41}(T)/12+M_{23}(T)/6]+4\epsilon_T/h^3,\\
 e_{12}(T)&=h^2[M_{14}(T)/12+M_{32}(T)/6]+4\epsilon_T/h^3
 \end{aligned}
 \tag{H206.9}
\]
bound the absolute errors in the two mixed readings. To see the constants, write the second-difference quotient as a triangular average of the second derivative on \([-h,h]\), and the first-difference quotient as a uniform average of the first derivative there. Each kernel has unit mass and zero first moment. Their second moments are \(h^2/6\) and \(h^2/3\); Taylor's theorem and the operator product give the two displayed bias terms. The product stencil has absolute weight sum \(4/h^3\). Applying (H206.3) gives
\[
 |\widehat Z-Z|\le e_{12}(N)/4,\quad
 |\widehat P-P|\le e_{21}(L),\quad
 |\widehat Q-Q|\le e_{12}(L)+3e_{12}(N)/4.
\]
One may take \(\epsilon_L=\epsilon_N+\sqrt2\epsilon_J\) for separately bounded raw readings. The budget assumes exact sample positions. For H204's range \(0<|a|,|b|\le1/4\), \(|p|,|q|\le1\), and its complex null-coordinate radius \(d_0=10^{-5}\), one explicit specialization uses
\[
 R_x=|a|d_0/2,\qquad R_y=|b|d_0/2,\qquad
 M_{ij}(N),M_{ij}(L)\le
 4\,i!j!\,(2/R_x)^i(2/R_y)^j
 \quad\text{for }h\le\tfrac12\min(R_x,R_y).
\]
In fact \(u=\arcsin(x/a),v=\arcsin(y/b)\) on the local branches. For complex \(|z|\le d_0/2\), integrating \((1-z^2)^{-1/2}\) along the radius gives \(|\arcsin z|\le |z|/\sqrt{1-|z|^2}<2|z|\) for \(z\ne0\). Thus the closed area-coordinate polydisk with these radii maps strictly inside H204's null bidisk, where \(\|G\|_2<2\) and \(|N|,|L|\le 4\). Cauchy's formula on circles of radii \(R_x/2,R_y/2\) at each stencil-square point proves the displayed bounds. The constants can be large. A detector, attainable noise and coordinate errors still need separate calibration.

For two **exact compatible** strength vectors \(v,w\), set \(d=\min(\|v-w\|,\|v+w\|)\) and \(E=\|vv^{\mathsf T}-ww^{\mathsf T}\|_F\). Then
\[
 d^2\le\sqrt2 E,\qquad
 d\le E/m\quad\text{if }\|v\|,\|w\|\ge m>0 .
 \tag{H206.10}
\]
Indeed put \(\alpha=\|v\|^2,\gamma=\|w\|^2,c=|v\cdot w|\). Then \(2E^2-d^4=(\alpha-\gamma)^2+4c\,d^2\ge0\), with equality for equal-length orthogonal vectors. For nonzero lengths \(r,s\) set \(t=c/(rs)\). Write \(E^2=(r-s)^2(r+s)^2+2r^2s^2(1-t^2)\) and \(d^2=(r-s)^2+2rs(1-t)\); termwise comparison gives the second bound. At vacuum, a strength change of size \(r\) changes the outer product by exactly \(r^2\). No Lipschitz inverse for the strengths can hold there. Raw noisy samples can violate rank or positivity and do not automatically specify a compatible vector.

[Source map and exact controls](SOURCE_MAP.md)
