# QG-H236 — An invariant comparison between the helical spacetime and the two-cut family

The helical reduction has dynamical geometry and a nonzero Maxwell spatial harmonic. H199 has a different classical development from explicit characteristic data. An exact comparison of the marked transverse Gram decides whether these results can describe the same analytic germ. It excludes the specified H199 characteristic family from the regular-areal helical sector under arbitrary constant transverse congruence. Allowing independently polarized Maxwell species with the same axial profiles postpones the contradiction by one derivative.

## 1. A necessary intrinsic shape reading for the helical sector

In H233 a positive transverse metric can be written \(G_{\rm h}(t,X)=\rho(t)R(kX)S(t)R(kX)^T\), \(\det S=1\). Consider a neighborhood where \(\rho\) can be used as a time coordinate. The trace of this Gram depends only on \(\rho\), since rotations preserve the Euclidean trace. After **any constant** change of transverse basis, there is still a fixed positive symmetric matrix \(H\) for which \(\operatorname{tr}(HG)\) depends only on the transverse area. Indeed a congruence \(G=T^T G_{\rm h}T\) replaces the trace weight by \(H=T^{-1}T^{-T}\); the area has also been scaled by a fixed positive constant. A change of coordinates on the two-dimensional base cannot alter the functional dependence of these two scalars. Multiplying \(H\) by a positive constant is harmless. This is a necessary test for the specified marked Killing plane, independent of a Maxwell gauge.

Now use H199's observed incoming area labels \(x=a\sin u,y=b\sin v\) near a crossing with \(ab\ne0\). The area in its metric is \(1+x+y\). A helical comparison therefore requires \(\operatorname{tr}(HG)=F(x+y)\). In this family the area differential is nonzero. A putative equivalence itself forces the corresponding helical area-time derivative to be nonzero.

The incident Grams are \((I+xA)^T(I+xA)\) and \((I+yB)^T(I+yB)\), with \(A=\operatorname{diag}(1,0)\) and \(B=\left(\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\right)\). Equality of the two one-variable traces gives \(H_{11}=H_{12}+H_{22}\) at first order and \(H_{11}=2H_{22}\) at second. Normalize \(H_{22}=1\). The only possible weight and function are
\[
 H=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
 F(w)=3+4w+2w^2 .
\]
This matrix is positive with determinant one, so positivity alone does not decide the comparison.

## 2. A mixed-derivative rejection for one Maxwell field

Use \(P=p^2,z=pq,Q=q^2\) for H199's normalized incident strength data. More generally if independent Maxwell fields have the same incident directions and axial profiles, put \(P=\sum p_j^2,z=\sum p_jq_j,Q=\sum q_j^2\). Each field satisfies the same linear Maxwell propagation on the common metric. Summing its quadratic stress gives the H214 mixed system with parameter matrix \(J=\left(\begin{smallmatrix}P&z\\z&Q\end{smallmatrix}\right)\). The data have a local analytic solution on a sufficiently small chart by the same local characteristic construction: there are finitely many analytic fields, the common matrix remains invertible near the identity, and the integrated system is locally Lipschitz on its bounded analytic ball. Only derivatives at the crossing are needed below. No uniform inverse-measurement radius is assumed for these strengths.

Set \(f=\operatorname{tr}(HG)\). The mixed derivative and its first directional changes, obtained by contracting H206's Gram system, are
\[
 f_{xy}=-2-2z,\qquad f_{xxy}=-P/2-2z-2,\qquad
 f_{xyy}=-(15z+Q+13)/2 .
\]
The proposed \(F\) requires the three values \(4,0,0\), which force \(z=-3,\ P=8,\ Q=32\). A single Maxwell field obeys \(PQ=z^2\); the required values give \(256\) and \(9\). Thus no choice of the two single-field strengths passes even these cubic tests.

There is a sharp error already at this stage. Supposing the mixed derivative has been matched, the best possible maximum absolute residual of the two cubic readings for one field is \(10-3\sqrt{17}/2\) in the marked area coordinates. Indeed an error at most \(d<4\) implies \(P\ge 8-2d\) and \(Q\ge32-2d\), while \(PQ=9\). Solving \((8-2d)(32-2d)\le9\) gives the bound. At equality choose \(P=3\sqrt{17}-12\), \(Q=3\sqrt{17}+12\) and \(pq=-3\); both cubic residuals equal the bound. Larger errors do not affect this infimum.

## 3. Even the rank-two matter data fail at fourth order

The forced matrix \(J=\left(\begin{smallmatrix}8&-3\\-3&32\end{smallmatrix}\right)\) has determinant \(247>0\). It is realizable by two real strength vectors, for instance \(p=(2\sqrt2,0)\) and \(q=(-3/(2\sqrt2),\sqrt{247/8})\). Thus one must actually test the geometry for multiple matter species.

For a short independent check take the incoming line \(y=0\). In H214's representation its Gram and incident field matrix are \(G=\operatorname{diag}((1+x)^2,1)\), \(a=\operatorname{diag}(1+x,0)\). The unknown cross derivatives on this line are \(V=G_y\) and the other incoming field matrix \(b\). Write \(U=G_x\), \(h_i=\tfrac12\operatorname{tr}(G^{-1}G_i)\). The differential equations determining them are
\[
 \begin{split}
 V'={}&-aJb^T-bJa^T+\operatorname{tr}(J a^T G^{-1} b)G
  -(h_x V+h_y U)/2+(UG^{-1}V+VG^{-1}U)/2,\\
 b'={}&-[(h_xI-UG^{-1})b+(h_yI-VG^{-1})a]/2 .
 \end{split}
\]
Initially \(V=\left(\begin{smallmatrix}0&1\\1&2\end{smallmatrix}\right)\), \(b=\operatorname{diag}(0,1)\). Successive coefficients of the right sides give
\[
 \begin{split}
 V'={}&\begin{pmatrix}-1&7/2\\7/2&-1\end{pmatrix}
 +x\begin{pmatrix}5/2&-5/4\\-5/4&-5/2\end{pmatrix}
 +x^2\begin{pmatrix}83/8&-159/16\\-159/16&1/8\end{pmatrix}+O(x^3),\\
 b'={}&\begin{pmatrix}-1/2&0\\1/2&-1/2\end{pmatrix}
 +x\begin{pmatrix}-3/4&0\\1&3/4\end{pmatrix}+O(x^2).
 \end{split}
\]
At each step the determined coefficients are integrated once and inserted in the right side at the next order. Thus \(\operatorname{tr}(HV')=4+x^2+O(x^3)\) and
\[
 \boxed{\ f_{xxxy}(0)=2,\qquad \partial_x^3\partial_yF(x+y)=0.\ }
\]
The full bivariate recursion independently gives \(f_{xxyy}=-81\) and \(f_{xyyy}=43/4\) instead of zero. Independent Maxwell species with these fixed axial directions and profiles cannot produce the helical Gram. If a constant weight were to work only on an open interior subset of the same connected analytic area chart, its implication \((\partial_x-\partial_y)\operatorname{tr}(HG)=0\) would extend by analytic continuation and give the same contradiction.

This separates two exact admitted Einstein–Maxwell sectors. It does not preclude other characteristic input profiles, a different choice of Killing plane, or a different fully dynamical quantum sector realizing an H199 history. Re-marking the transverse frame differently at each event is outside the fixed geometric congruence in this comparison.

[Sources and exact controls](SOURCE_MAP.md)
