# QG-H215 — Which mixed action do the Gram readout and an area rule permit?

H199 prescribes the reduced Einstein–Maxwell equations as mixed feedback. Here the input is instead a class of actions on the measured transverse Gram and a declared matter covector. Congruence covariance fixes the possible kinetic terms. A polarized determinant rule fixes the relative area and shape coefficients. Extending that same rule to a separately specified base line recovers the mixed base coefficient as well. The resulting bulk dynamics agree with classical Einstein–Maxwell on the marked block sector. The calculation identifies precisely which assumptions carry that agreement.

## 1. Classification of the transverse first-derivative terms

Work locally with two ordered real characteristic variables \(u,v\). Let \(G=C^{\mathsf T}C>0\) on the visible two-plane, \(\rho=\sqrt{\det G}\), \(\ell=\log\rho\), \(S=G/\rho\), \(K_i=G^{-1}G_i\), and \(J_i=S^{-1}S_i=K_i-\ell_i I\) for \(i=u,v\). The area is measured as \(\sqrt{\mathfrak D/2}\) in H203's fixed two-real-component readout. Introduce a real two-component covector potential \(\gamma\), with \(f=\gamma_u,\ k=\gamma_v\). This matter field is an additional input.

At each event consider a real density bilinear in the two first-derivative slots \((G_u,f),(G_v,k)\), symmetric upon exchanging the slots. Require independence of the value of \(\gamma\) under constant shifts, no explicit base coordinates or background tensors, and the following pointwise transformation rule under every **constant** \(T\in GL(2,\mathbb R)\):
\[
 G\longmapsto T^{\mathsf T}GT,\qquad \gamma\longmapsto T^{\mathsf T}\gamma,
 \qquad {\cal L}\longmapsto |\det T|\,{\cal L}.
 \tag{H215.1}
\]
The factor on the right is the transformation weight of the measured orbit area. Choosing this same weight for the action is an assumption. The full congruence group is a change of transverse marking for the proposed action. The two native characteristic channels carry additional dynamical structure; R36 does not identify arbitrary congruences as symmetries of its transport.

**Theorem.** The possible densities are precisely
\[
 {\cal L}_0=\rho\left[A\ell_u\ell_v+
 B\operatorname{tr}(J_uJ_v)+C_0 f^{\mathsf T}G^{-1}k\right],
 \tag{H215.2}
\]
with three real constants. To prove this, divide by \(\rho\) and move \(G\) to \(I\) by congruence. Its stabilizer is \(O(2)\). The symmetric metric strain splits into a scalar trace and the plane of symmetric tracefree matrices. A rotation by \(\theta\) acts on this plane with angle \(2\theta\), and on the covector plane with angle of magnitude \(\theta\). The three real representations are inequivalent, so there are no invariant cross pairings. Equivalently, \(-I\) already excludes terms mixing matter and metric strains, and a quarter-turn reverses the tracefree strain while preserving the trace. In each plane the invariant symmetric bilinear form is a scalar multiple of the Euclidean product. Transporting the three products back from \(I\) gives (H215.2); transitivity and the absence of background scalars make their coefficients constant. Conversely every displayed term has weight (H215.1). This class excludes higher derivatives, potentials and antisymmetric two-forms.

**Shape and matter variation.** Hold \(\rho\) fixed and write \(\delta S=SH\) with \(H\) tracefree and \(S\)-self-adjoint. Then \(\delta J_i=\partial_i H+[J_i,H]\), \(\delta S^{-1}=-H S^{-1}\). The commutator terms cancel in the trace. Integration by parts gives, for \(B C_0\ne0\),
\[
\begin{split}
 \partial_u(\rho J_v)+\partial_v(\rho J_u)
  &=-\frac{C_0}{2B}\operatorname{tf}
       [S^{-1}(f k^{\mathsf T}+k f^{\mathsf T})],\\
 \partial_u(S^{-1}k)+\partial_v(S^{-1}f)&=0 .
\end{split} \tag{H215.3}
\]
Here \(\operatorname{tf}L=L-\operatorname{tr}(L)I/2\). The matrix on the left of the first line is tracefree and \(S\)-self-adjoint: the skew terms arising from differentiating self-adjointness of each \(J_i\) cancel between the two directions. Thus variations against all allowed \(H\) give the displayed equality. For \(C_0/B>0\), the normalization \(\beta=\sqrt{C_0/(4B)}\,\gamma\) gives exactly H194's normalized matter source coefficient \(-2\). Changing that ratio changes the conversion from the original covector to the normalized field. H215.1 alone also admits \(C_0=0\).

## 2. A determinant rule and what it adds

For an SPD matrix \(Q\) of size two or three and symmetric strains \(E,F\), form the negative normalized mixed Hessian of its determinant:
\[
 {\cal P}_Q(E,F)=-\frac{D^2\det Q[E,F]}{\det Q}
 =\operatorname{tr}(Q^{-1}E\,Q^{-1}F)
  -\operatorname{tr}(Q^{-1}E)\operatorname{tr}(Q^{-1}F).
 \tag{H215.4}
\]
This identity follows by differentiating \(D\det Q[E]=\det Q\,\operatorname{tr}(Q^{-1}E)\). A rank-one strain has \({\cal P}_Q(E,E)=0\). Conversely at \(G=I\) a rank-one strain with trace \(t\) has \(\ell'=t/2\) and \(\operatorname{tr}(J^2)=t^2/2\). Requiring every such metric strain to be null in (H215.2) fixes \(A=-2B\). This is equivalent, within that class, to using \(B\rho\,{\cal P}_G(G_u,G_v)\). A Gram strain created by varying one cut column can have rank two. Rank-one nullity here is a constitutive condition on Gram strains.

The two-plane part of this candidate is itself computable from native information readings. In H211's ordered frame put \(n=G_{11}+G_{22}\), \(j_x=(G_{11}-G_{22})/\sqrt2\), \(j_y=-\sqrt2\,G_{12}\). These three functions are linear in the marked Gram. Since \(4\det G=n^2-2j_x^2-2j_y^2\), polarization gives
\[
 {\cal P}_G(E,F)=
 -\frac{\delta_E n\,\delta_F n-2\delta_E j_x\,\delta_F j_x-2\delta_E j_y\,\delta_F j_y}{2\det G}.
\]
Here \(\delta_E\) is the first variation along the Gram strain \(E\). Thus the old cone gives the actual bilinear reading, including the sign of its trace term. Using that reading as a kinetic action and extending it to the base line are the additional steps. The thermodynamic one-form in Information Invariance has a different domain.

Now specify a positive base line \(e^{-M}\) with the physical null normalization \(h=-2e^{-M}du\,dv\). **Transfer assumption:** use the same normalized determinant Hessian on \(Q=\operatorname{diag}(e^{-M},G)\), with the original transverse area \(\rho\) as its weight. Applying (H215.4) to the block diagonal strains gives
\[
 {\cal P}_Q(Q_u,Q_v)=
 \operatorname{tr}(J_uJ_v)-2\ell_u\ell_v+
 2(M_u\ell_v+M_v\ell_u).
 \tag{H215.5}
\]
The two terms in \(M_uM_v\) cancel. Thus the extension adds
\(2B(\rho_uM_v+\rho_vM_u)\) to (H215.2). It uses a specific line and weight. Mixing the line with the visible plane is not a symmetry of this block construction. For example, packaging \(e^{-\lambda M}\) instead gives \(2\lambda B\) as the mixed coefficient, even though (H215.4) continues to hold. This is an explicit test of which normalization is required.

For a general added coefficient \(D\ne0\), varying \(M\) and \(\rho\) independently gives
\[
 \rho_{uv}=0,\qquad
 2D M_{uv}=A(\ell_u\ell_v-2\rho_{uv}/\rho)+B\operatorname{tr}(J_uJ_v).
\]
At \(A=-2B,\ D=2B,\ B\ne0\), these become
\[
 M_{uv}=-\tfrac12\ell_u\ell_v+\tfrac14\operatorname{tr}(J_uJ_v),\qquad
 \rho_{uv}=0. \tag{H215.6}
\]
Since \(K_i=\ell_i I+J_i\), the first equation is H199's mixed base equation \(-\ell_u\ell_v+\operatorname{tr}(K_uK_v)/4\). The second is exactly the area equation tested by H207's four-event signed return. The tracefree part from (H215.3) and the area together reconstruct \(G_{uv}\): the tracefree and trace of the transverse mixed equation exhaust its symmetric components. More explicitly, expanding \(\partial_u(\rho G^{-1}G_v)+\partial_v(\rho G^{-1}G_u)\) and using \(\rho_{uv}=0\) gives H206.6 after the above matter normalization.

## 3. Which null constraints follow?

Fix the scalar normalization by \(\beta=\sqrt{C_0/(4B)}\,\gamma\). With indices raised by a two-dimensional Lorentz metric \(h\), one covariant action realizing these terms up to an overall constant and a boundary term is
\[
 \int \sqrt{-h}\left[
    \rho R_h+\frac{\rho}{2}\partial_i\ell\,\partial^i\ell
    -\frac{\rho}{4}\operatorname{tr}(J_iJ^i)
    -h^{ij}(\partial_i\beta)^{\mathsf T}S^{-1}(\partial_j\beta)
 \right]\,d^2z .                                            \tag{H215.7}
\]
For \(h=-2e^{-M}du\,dv\), \(\sqrt{-h}\rho R_h=-2\rho M_{uv}\) in H199's sign convention. Integration by parts gives \(\rho_u M_v+\rho_v M_u\) up to a boundary term. The other three terms reduce to \(-\rho\ell_u\ell_v,\ \rho\operatorname{tr}(J_uJ_v)/2,\ 2\beta_u^{\mathsf T}S^{-1}\beta_v\), respectively. These are (H215.2,5) with \(B=1/2\). Separate relabellings of the null coordinates shift \(M\) by a sum of one-variable log Jacobians; the mixed action changes by a boundary term in this gauge.

Vary **all** inverse metric components in (H215.7) before choosing null gauge. The dilaton-curvature variation has metric coefficient \(h_{ij}\Box_h\rho-\nabla_i\nabla_j\rho\), as the two-dimensional Einstein tensor vanishes identically. The three kinetic metric variations are tracefree in dimension two. The metric trace therefore gives \(\Box_h\rho=0\). The \(uu\) equation in null gauge reads
\[
 -(\rho_{uu}+M_u\rho_u)+\tfrac{\rho}{2}\ell_u^2
 -\tfrac{\rho}{4}\operatorname{tr}(J_u^2)
 -\beta_u^{\mathsf T}S^{-1}\beta_u=0
\]
and likewise for \(vv\). Dividing by \(\rho\) gives exactly
\[
 -\ell_{ii}-M_i\ell_i-\tfrac14\operatorname{tr}(K_i^2)
 =\beta_i^{\mathsf T}G^{-1}\beta_i,\qquad i=u,v .
 \tag{H215.8}
\]
These are H199's null constraints. Varying only a gauge-fixed \(M\) would drop the two equations. H199's admitted initial arcs satisfy them for every normalized real \(p,q\) in its family, so even this action does not select a particular incident field.

The target system is the known classical Einstein–Maxwell reduction in the orthogonally transitive sector with transverse source-free potential. The result here is its conditional reconstruction from specified response and determinant-weight assumptions. This goes beyond selecting only the area: it supplies the tracefree mixed equation that H207's area-only minimum missed. R36 supplies a typed area observable on the chosen plane. It does not yet supply this variational principle, the additional base line, the physical covector preparation, the relative matter normalization, or the quantization of the coupled action. Nor does a Gram action distinguish local orthogonal choices of the factor \(C\); H199's symmetric relative lift is an additional frame prescription.

[Sources and exact controls](SOURCE_MAP.md)
