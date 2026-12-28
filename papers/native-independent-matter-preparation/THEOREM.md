# QG-H217 — Can separate incoming preparations select the least cut interaction?

H216 selects a metric on a reciprocal family by exchange symmetry and a direction-independent mixed correction. Here the two incoming shears can be set independently. A single Maxwell field cannot meet the same least-correction rule across four such settings if each incoming field is prepared using only its own shear. The obstruction persists with arbitrary real transverse polarizations. Two independent Maxwell fields suffice in the explicitly enlarged matter model.

## 1. The polarized correction measured by a cut probe

Use the H199 characteristic sector in incident area coordinates \(x,y\), with a positive cut frame and \(\rho=\det C\). The two affine incoming traces are
\[
 C(x,0)=\begin{pmatrix}1+x&0\\ \alpha x&1\end{pmatrix},\qquad
 C(0,y)=\begin{pmatrix}1&\beta y\\0&1+y\end{pmatrix}.
\]
Here \(\alpha,\beta\) are independent real shear settings. They are parameters of the incoming cut, distinct from a Maxwell potential. One can take \(x=a\sin u,\ y=b\sin v\) with \(ab\ne0\) near the crossing to obtain one-way native incident seeds. H199's null identification, normalized matter stress and measured transverse Gram remain stipulated. Prescribe the two incident potential derivatives in area labels as \(C(x,0)^{\mathsf T}F(\alpha)\) and \(C(0,y)^{\mathsf T}K(\beta)\), with real two-component constant vectors on each respective incident arc. No regularity in the settings is required.

In the oriented orthonormal corner frame write \(f=F_1+iF_2,\ k=K_1+iK_2\). The traceless stress \(FK^{\mathsf T}+KF^{\mathsf T}-(F\cdot K)I\) corresponds to \(fk\) under
\[
 {\cal S}(z)=\begin{pmatrix}\Re z&\Im z\\\Im z&-\Re z\end{pmatrix}.
\]
Indeed its diagonal and upper off-diagonal entries are the real and imaginary parts of the product. Put \(A=C_x(0), B=C_y(0)\). Subtract the known free Gram cross term from the mixed Gram response and write
\[
 H=G_{xy}(0)-A^{\mathsf T}B-B^{\mathsf T}A=C_{xy}(0)^{\mathsf T}+C_{xy}(0).
\]
At the corner the H199 Gram equation gives
\[
 H=-(1-\alpha\beta)I-{\cal S}\!\left(fk+i(\alpha+\beta)/2\right).
 \tag{H217.1}
\]
For example the terms of \(G_{xy}\) independent of matter have diagonal \( -1+\alpha\beta\) and off-diagonal \((\alpha+\beta)/2\); \(A^{\mathsf T}B+B^{\mathsf T}A\) has off-diagonal \(\alpha+\beta\). In the symmetric relative lift \(C_{xy}=H/2\) at the crossing. Its trace is fixed by \(\rho_{xy}=0\). Thus the sharp least Frobenius norm occurs exactly when the traceless part vanishes. Equivalently, the spread between the largest and smallest unit directional-probe responses \(w^{\mathsf T}Hw\) equals
\[
 2\,\big|fk+i(\alpha+\beta)/2\big| .                    \tag{H217.2}
\]
This comparison uses the same free reference and the same ordered, measured Gram in each setting.

## 2. A four-setting obstruction with a sharp error

Suppose the source preparation for one Maxwell species is **separate on the two incoming arcs**: one rule chooses \(f(\alpha)\) and one chooses \(k(\beta)\), with the same rules across settings. Direction-independent correction throughout a shear rectangle would require
\[
 f(\alpha)k(\beta)=-i(\alpha+\beta)/2.                    \tag{H217.3}
\]
For any \(\alpha_1\ne\alpha_2,\ \beta_1\ne\beta_2\), the left side on the four settings is a complex outer product. Its \(2\times2\) determinant vanishes. The target's determinant is \((\alpha_1-\alpha_2)(\beta_1-\beta_2)/4\ne0\). The contradiction also holds with arbitrary phases, since the transverse polarizations of one real Maxwell field have already been included in the complex product. H216 only imposed its two selectors on the reciprocal diagonal.

There is an exact worst-case comparison. Set both controls independently to \(-s,+s\), \(s>0\), in that order. The target is \(T=i s\,\operatorname{diag}(1,-1)\). Every separately prepared one-field table \(R\) has rank at most one. Choose a complex unit vector in its kernel, so \(\|T-R\|_F\ge\|T-R\|_2\ge s\). Thus at least one of the four settings has entry error at least \(s/2\). Equality is attained by
\[
 R=\frac{is}{2}\begin{pmatrix}1&1\\-1&-1\end{pmatrix},
\]
which is a product of separate incident choices. Consequently the minimum over one-field preparations of the **largest directional response spread across the four settings** is exactly \(s\). No data from an opposing incident cut are available to either preparation in this test.

## 3. Constructive comparison with two independent Maxwell fields

For multiple source-free, normalized Maxwell fields with the same metric and additive stresses, the complex product in (H217.1) becomes \(\sum_j f_j k_j\). Two channels suffice for any settings. In a fixed oriented corner frame choose
\[
 F_1(\alpha)=\alpha e_1/\sqrt2,\quad K_1(\beta)=-e_2/\sqrt2,\qquad
 F_2(\alpha)=e_1/\sqrt2,\quad K_2(\beta)=-\beta e_2/\sqrt2 .
\]
The sum is \(-i(\alpha+\beta)/2\), and the spread is zero for all settings. The preceding rank argument proves two is the minimum number of **separately prepared additive species** in this model class on a nondegenerate rectangle. An additional physical gauge field has been assumed in this comparison. A single beam with two adjustable real polarization components is already covered by (H217.3).

This choice is also dynamically realizable **inside the declared classical multi-field model**. Use H199's symmetric cut evolution with the sum of the two tracefree Maxwell sources in \(G_{xy}\), and its Maxwell equation separately for each potential in the common Gram. The mixed equations are analytic near the invertible crossing. On each incident axis the null stress is the sum of the two squared prescribed strengths times the squared area slope. For \(s_i=a\sin u\) or \(b\sin v\), shear \(\eta=\alpha\) or \(\beta\), and total squared strength \(E\) on that arc, choose
\[
 M_i^{\rm axis}(s_i)=
 -\log(s_i'/s_i'(0))-\frac{\eta^2}{2}\log(1+s_i)
 -\frac{E}{2}\big[(1+s_i)^2-1\big].
\]
Here the left side is the **value of the conformal factor on the arc**, not a derivative. The null constraint follows from \(\operatorname{tr}[(G^{-1}G_i)^2]/4=(1+\eta^2/2)(s_i'/(1+s_i))^2\). The same small-bidisk integral contraction as H199 applies to this finite list of analytic mixed equations. Trace, mixed-base integration and propagation of the axial constraints work as before because each source satisfies its Maxwell equation and hence their summed stress is divergence-free. This provides a local classical germ per preparation. No common global domain is asserted.

In area labels the two incoming null focusings at the crossing in this explicit model are \((1+\alpha^2)/2\) and \((1+\beta^2)/2\). At equal settings \(\beta=\alpha\), the model is reciprocal in its metric (the fields can be interchanged with a common sign under the geometric reflection). Its common focusing exceeds H216's selected single-field value \(|\alpha|\) by
\[
 \frac{(1-|\alpha|)^2}{2}.
\]
The two mechanisms therefore have the same direction-independent mixed correction and a generally different focusing measurement. This difference applies to the specified two-field construction. Other factorizations can redistribute the incoming energies.

There is a sharp bound even when the number of fields and their polarizations can vary. Require exact zero spread for all independently chosen positive shears from \([m,M]\), \(0<m\le M\). Across both incident legs let \(\Lambda\) be the largest ratio of the total incident squared norm to its own shear, taking the supremum over settings. The reciprocal single-field target for that ratio is one. Evaluating (H217.3) with summed products at settings \(m,M\) and using complex Cauchy–Schwarz gives
\[
 (m+M)/2\le \|f(m)\|_2\|k(M)\|_2\le\Lambda\sqrt{mM}.
\]
Set \(r=\sqrt{mM}\) and take complex two-species vectors
\[
 f(\alpha)=(\alpha/\sqrt{2r},\sqrt{r/2}),\qquad
 k(\beta)=-i(\sqrt{r/2},\beta/\sqrt{2r}).
\]
Their product sum is the required \(-i(\alpha+\beta)/2\). At a positive shear \(t\) on either leg the focusing ratio is \((t/r+r/t)/2\), maximized at \(t=m,M\) with equal values. Thus
\[
 \boxed{\quad\inf\Lambda=\frac{m+M}{2\sqrt{mM}}.\quad}
\]
The result holds also when both signs of every magnitude in \([m,M]\) are admitted, with the ratio defined using the magnitude. Positive endpoint settings provide the same lower bound, and the construction attains it on the larger set. Therefore *no number* of independently prepared additive species can retain the reciprocal single-field focusing at every magnitude on a nontrivial interval while cancelling every cross-setting shear. For a one-point magnitude interval the factor is one.

The obstruction tests compatibility of three simultaneous assumptions: one-field rank, separate incident preparation across independently variable shears, and a direction-independent mixed correction in H199's readout. A preparation coordinated in advance across both settings, another stress law, or a different observable requires a new test. The result does not establish an additional matter species in nature or derive any of the preparation rules from R36.

[Source map and exact checks](SOURCE_MAP.md)
