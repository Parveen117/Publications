# QG-H207 — Closed cut-area return leaves a measurable shape residual

The corrected Information Invariance paper tests an assigned response one-form by its circulation. Apply the same test to a different, explicitly defined reading on the two incoming cut families. The new reading detects the free packet's extra area on a finite rectangle. Its exact closure supplies an area equation, but the cut interaction that enforces closure with the least relative acceleration misses the electrovac shape by a fixed third-order reading.

## 1. A four-event area measurement

Take H195/H203's oriented, two-real-component Gram map \(G=C^{\mathsf T}C\) on a positive-determinant patch. Put \(\rho=\det C=\sqrt{\mathfrak D/2}\), where \(\mathfrak D\) is the R36 current-cone deficit on this plane. Use arbitrary marked characteristic labels \(x,y\), separately reparametrizable. Give a change of area on the second family the opposite sign to a change on the first:
\[
 \eta=\rho_x\,dx-\rho_y\,dy .
\]
This rule needs the two characteristic families and their ordering. The entropy-scaled accessibility one-form of the thermodynamic paper has a separate definition. No equality of the forms is assumed.

**Finite return.** Write \(\rho_{ij}=\rho(x_i,y_j)\) on a rectangle traversed first from \(x_0\) to \(x_1\), then from \(y_0\) to \(y_1\). Integration of the two signed increments on each edge gives exactly
\[
 \oint_{\partial R}\eta=-2(\rho_{11}-\rho_{10}-\rho_{01}+\rho_{00}).
 \tag{H207.1}
\]
For \(C^2\) fields this is \(-2\int_R\rho_{xy}\,dx\,dy\). Every subrectangle closes if and only if \(\rho_{xy}=0\) throughout the patch, hence \(\rho(x,y)=\rho(x,0)+\rho(0,y)-\rho(0,0)\) locally. Each term in (H207.1) is a single scalar reading at a marked event. One rectangle alone tests only its own mixed increment.

For the H199 seed take \(x=a\sin u,\ y=b\sin v\), with \(ab\ne0\) and nonzero axial derivatives near the crossing. In these incoming area labels, the free packet has \(\rho=(1+x)(1+y)\) and return \(-2(x_1-x_0)(y_1-y_0)\). The H199 developments all have \(\rho=1+x+y\) and zero return. This separates the free packet from the area-repaired family. Within that family it assigns the same four-event result to all matter strengths.

## 2. Least relative acceleration realizing the return

Fix the incoming cut frame as in H199. Let \(U=C_xC^{-1}\), \(V=C_yC^{-1}\), \(T=C_{xy}C^{-1}\) and
\[
 m=\operatorname{tr}U\,\operatorname{tr}V-\operatorname{tr}(UV).
\]
Differentiating the determinant gives \(\rho_{xy}/\rho=\operatorname{tr}T+m\). At a fixed first cut jet, among all mixed responses giving zero return density, the unique minimizer of \(\|T\|_F\) is \(T=-mI/2\). Indeed the tracefree part is orthogonal to \(I\). The candidate interaction is therefore
\[
 C_{xy}=-\tfrac12m C. \tag{H207.2}
\]
This is a declared choice of a frame-dependent cost. Separate reparametrizations of the incident labels multiply both sides by the same factor. Constant orthogonal role frame changes preserve the norm; an arbitrary local change of moving frame changes the acceleration being minimized. The resulting **Gram observations** below can be compared independently of how each completed cut frame is displayed.

The law is a genuine local evolution: its right side is analytic in \(C,C_x,C_y\) near an invertible corner. For analytic axial traces with compatible common value, put \(F=-mC/2\). Integrate \(F\) once in the opposite coordinate to get each first derivative and twice to get \(C\), with those traces as integration data. On a closed ball of holomorphic triples around the free extension the rational right side is bounded and Lipschitz. Shrinking the bidisk makes the integral map preserve this ball and makes its Lipschitz factor smaller than one. Its fixed point satisfies (H207.2) with the prescribed axes and has positive determinant on a real neighborhood of the H199 crossing. Any analytic solution germ lies in such a ball on a sufficiently small bidisk. Integration of \(\rho_{xy}=0\) gives the intended area throughout that neighborhood. No Maxwell data enter (H207.2).

## 3. Sharp failure of the shape prediction

For the same incident axes in area labels, let \(A=C_x(0)=\operatorname{diag}(1,0)\) and \(B=C_y(0)=\left(\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\right)\). Both pure second cut derivatives vanish there. Write \(X=C_{xy}(0)\), \(Y=C_{xxy}(0)\). At \(C=I\), \(m=1\), so (H207.2) gives \(X=-I/2\). Its full mixed Gram derivative is
\[
 G_{xy}=-I+\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
In H199 this agrees with the Einstein–Maxwell mixed Gram derivative exactly when \(pq=-1/2\). Every other calibration already disagrees at order two.

On this remaining family put \(P=p^2>0\) and \(q=-1/(2p)\). To differentiate (H207.2), write \(C_{xy}=\phi C\). Then \(Y=\phi_x I-A/2\). Since the area is \(1+x+y\), its \(xxy\) derivative vanishes. Polarizing the two-by-two determinant at the corner gives
\[
 0=\operatorname{tr}Y+2(\operatorname{tr}A\,\operatorname{tr}X-\operatorname{tr}(AX)).
\]
Thus \(\operatorname{tr}Y=1,\ \phi_x=3/4\), and \(Y=\operatorname{diag}(1/4,3/4)\). The repeated Gram derivative is \(G_{xxy}=Y+Y^{\mathsf T}+2(A^{\mathsf T}X+X^{\mathsf T}A)=\operatorname{diag}(-3/2,3/2)\). Subtract it from the electrovac Gram jet in H201.6–7, using the whole cut matrix in H201.6. The residual is
\[
 D=G_{xxy}^{\rm EM}-G_{xxy}^{\rm area}
   =\begin{pmatrix}P/2&1/4-P/2\\1/4-P/2&-P/2\end{pmatrix}.
\]
It obeys two exact relations:
\[
 \boxed{\quad D_{11}-D_{22}+2D_{12}=\tfrac12,\qquad
 \|D\|_F^2=(P-\tfrac14)^2+\tfrac1{16}.\quad} \tag{H207.3}
\]
The bound \(\|D\|_F\ge1/4\) is attained by \(p=1/2,\ q=-1\) and their simultaneous negatives. The fixed contrast specifies one marked directional shape test: it uses the two channel readings and their off-diagonal Gram reading. Normalization uses the incoming area coordinates; in the original sine labels the \(uuv\) difference is \(a^2bD\).

Consequently no real H199 calibration produces the same Gram germ as (H207.2) for these axes. An unobserved local orthogonal rotation of either cut cannot remove a discrepancy in \(G\). The result rules out this specified pointwise minimization as a selector of the H199 development. More general native cut or shape responses, different costs, and independent matter couplings remain open. Physical use of the comparison still requires a calibrated cut-to-metric map.

[Sources and exact control](SOURCE_MAP.md)
