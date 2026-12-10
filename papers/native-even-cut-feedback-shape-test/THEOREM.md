# QG-H229 — Which cut responses can reproduce the first directional shape readings?

H228's ordered mixer uses the oriented area of two incident pulses. Here the mixing functions may be chosen separately for each preparation and may depend analytically on both incident coordinates. Even with that freedom, a measured third-order contrast excludes every response confined to the identity and the marked quarter-turn. A single extra shear direction suffices to pass this particular test including both measured third-order matrices. That constructive statement fixes a normalized strength within the specified marked channel class.

## 1. Relational coordinates and the response being tested

Use H199's two nondegenerate incident axes, with area labels \(x=a\sin u,\ y=b\sin v\), at the normalized crossing. The cut seed and the observable are
\[
 C_0=I+xA+yB,\quad A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
 B=\begin{pmatrix}0&1\\0&1\end{pmatrix},\quad G=C^TC.
\]
Rows and columns carry *different* marks: the observed real component plane and the two incident cut channels. Fix an identification of their bases at the crossing. In this identification let \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) and \(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). The real span of \(I,J\) models the even part of R36's two-generator response algebra; its use as an additive map from cut columns to component rows is an adapter. Different readouts or field-dependent identifications need their own test.

Take any \(C^3\) response \(C=C_0+fI+gJ\), where both functions vanish identically on the two axes. We compare *only the Gram jets* of this cut with those of H199 for real normalized incoming Maxwell strengths \(p,q\). Their simultaneous sign is invisible in these measurements. Matching through order two forces
\[
 C_{xy}=-I/2+hJ,\qquad pq=-1/2,\qquad h\in\mathbb R .
\]
Indeed the native mixed Gram is \(2f_{xy}I+A^TB+B^TA\), whose off-diagonal entry is 1. The electrovac mixed Gram has diagonal entries \(-1\) and off-diagonal \(1/2-pq\) by H206.

For a concrete exact area repair without metric or matter coefficients, set \(g=0\) and require the four-event area return of H207 to close for every subrectangle. Positivity near the marked identity then requires \(\det(C_0+fI)=1+x+y\), i.e.
\[
 f^2+(2+x+y)f+xy=0,\qquad
 f=\frac{-(2+x+y)+\sqrt{(2+x+y)^2-4xy}}{2}.
\]
This is the unique continuous identity-axis branch on a sufficiently small neighborhood. Its first mixed derivative is \(-1/2\). The feedback closes the area test on the whole local patch. It is an algebraic rule on the preparation, with finite-jet native approximants as in H211; its exact full germ has no asserted finite-wave realization.

## 2. A unit contrast between measured Gram derivatives

Define \(U=G_{xxy}(0)\), \(V=G_{xyy}(0)\) and the signed scalar
\[
 \mathcal W(U,V)=(U_{11}-U_{22})/2+U_{12}+V_{12}.
\]
Every even response just specified which matches the mixed Gram gives \(\mathcal W=-2\). Every H199 development with that same mixed Gram gives \(\mathcal W=-3\).

**Proof.** Put \(X=C_{xy}(0),Y=C_{xxy}(0),Z=C_{xyy}(0)\). Exact axial affinity gives
\[
 U=Y+Y^T+2(A^T X+X^T A),\qquad V=Z+Z^T+2(B^T X+X^T B).
\]
Since \(Y,Z\) are even, their symmetric parts are scalar. The three tested terms are respectively \(-1,-2h,2h-1\). For the imported equations put \(P=p^2>0\); the calibrated product gives \(q=-1/(2p)\). H206's directional Gram equations then give
\[
 U^{\rm EM}=\begin{pmatrix}(P-3)/2&1/4-P/2\\1/4-P/2&(3-P)/2\end{pmatrix},\qquad
 V^{\rm EM}=\begin{pmatrix}3/4-1/(8P)&-7/4\\-7/4&-3/4+1/(8P)\end{pmatrix}.
\]
Substitution gives \(-3\) identically. ∎

The norm of the linear functional \(\mathcal W\) in the product Frobenius metric on two symmetric matrices is \(\sqrt{3/2}\). Thus the combined norm of the measured third-jet residual is at least \(\sqrt{2/3}\), in these incident area coordinates. This bound serves as a witness. We make no assertion that this norm bound is attained. The contrast compares exact jets. Conditioning of a finite-spacing third-derivative measurement is a further question.

## 3. One extra shear channel and a constructive three-jet match

Keep the same calibrated mixed **Gram** as in section 2, and enlarge the allowed additive responses to \(fI+gJ+kL\). All three functions vanish on the axes. Matching that corner Gram forces \(f_{xy}=-1/2\) and \(k_{xy}=0\), while still permitting \(g_{xy}=h\). Since \(L\) is off-diagonal the first diagonal contrast of \(U\) remains \(-1\), independent of all cubic coefficients. Its electrovac value is \((P-3)/2\). Thus \(P=1\), and \(q^2=1/4\). The diagonal contrast of \(V\) is now \(1+2h\), compared with \(5/8\), forcing \(h=-3/16\).
 
These conditions suffice for the entire Gram three-jet. Use
\[
 X=-I/2-3J/16,\quad Y=I/2-5L/16,\quad Z=5I/16-3L/16,
 \qquad C=C_0+xyX+x^2yY/2+xy^2 Z/2 .
\]
Both axes stay unchanged. Its mixed derivatives give exactly
\[
 U=\begin{pmatrix}-1&-1/4\\-1/4&1\end{pmatrix},\qquad
 V=\begin{pmatrix}5/8&-7/4\\-7/4&-5/8\end{pmatrix},
\]
the matrices of H199 at \((p,q)=(1,-1/2)\) and its simultaneous negative. Pure derivatives of the Gram agree because the full axes agree. H211's finite-wave basis, applied in \(u,v\), can reproduce this finite jet on the marked torus with those same entire sine axes. It need only use coefficients in the specified response span, since the scalar mixed monomials can be fitted one at a time for each generator.

This gives a minimum of one additional matrix direction for matching all three-jet Gram data somewhere in this calibrated family and with this embedding. The skew term in \(X\) changes the unobserved cut frame relative to H199's selected symmetric lift; the equality refers to \(C^TC\). The added shear and its marking are inputs. The construction determines no higher jet, independent physical normalization, globally selected source, or quantum Einstein–Maxwell evolution.

[Sources and verification](SOURCE_MAP.md)
