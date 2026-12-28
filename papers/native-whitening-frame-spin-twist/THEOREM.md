# QG-H225 — The spin angle decides whether the matter frame is periodic

A spatially varying external transverse metric changes the two Maxwell polarizations in H170. H222 treated a diagonal shape in a fixed marking. For an arbitrary smooth positive determinant-one shape on the marked spatial circle, a locally canonical change of matter variables still puts the energy into a flat kinetic term plus a symmetric matrix potential. The obstruction to making that change periodic equals an already known transverse spin angle. The angle fixes the boundary conditions. The actual spatial energy operator retains both constant-potential modes at every angle.

## 1. The frame and the signed periodicity criterion

Let the circle have circumference \(L>0\) and let \(S(x)\) be a smooth periodic positive symmetric matrix with determinant one. Write \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), \(R(\alpha)=\exp(\alpha J)\). Any oriented frame with \(EE^T=S\) gives adapted canonical matter variables at fixed geometry by \(a=e E b,\ \pi=e^{-1}E^{-T}p\), where \(e>0\) is constant. With \(\Gamma=E^{-1}E'\), the densitized Maxwell energy has spatial term \(\|b'+\Gamma b\|^2\). Orthogonal frame changes \(E\mapsto EO\) change \(\Gamma\) to \(O^T\Gamma O+O^T O'\).

Choose the H187 coordinates \((\chi,v)\), \(v>0\), and the global lower-triangular frame
\[
 E_0=\begin{pmatrix}1/\sqrt v&0\\ \chi/\sqrt v&\sqrt v\end{pmatrix},\quad
 E_0E_0^T=S=\frac1v\begin{pmatrix}1&\chi\\\chi&\chi^2+v^2\end{pmatrix}.
\]
The skew part of \(E_0^{-1}dE_0\) is \(J\,d\chi/(2v)\). On the universal cover of the circle let \(O'=-\operatorname{skew}(E_0^{-1}E_0')O,\ O(0)=I\). Then \(E=E_0O\) gives a symmetric trace-free \(\Gamma\) and
\[
 E(x+L)=E(x)H,\qquad
 H=R(-\mathcal A/2),\qquad \mathcal A=\oint_{S}d\chi/v .
\]
The closed integral counts *signed* hyperbolic area with multiplicity. Indeed \(d(d\chi/v)=d\chi\wedge dv/v^2\). The sign agrees with the marked parallel-vector convention in H187/H189. Multiplication by the initial rotation is the only freedom in this ordinary differential equation. Since the rotation group in two dimensions is abelian, the twist is independent of that choice. Starting instead from a smooth periodic oriented frame changes the angle integral by an integer multiple of \(2\pi\).

**Conclusion.** A periodic oriented frame with \(EE^T=S\) and symmetric \(E^{-1}E'\) exists exactly when \(\mathcal A\in4\pi\mathbb Z\). In any such local symmetric frame, \(S'=2E\Gamma E^T\), so \(\|S'\|^2_{\rm sh}=\frac12\operatorname{tr}((S^{-1}S')^2)=2\operatorname{tr}(\Gamma^2)\) and \(\Gamma^2=(\|S'\|^2_{\rm sh}/4)I\).

## 2. The operator on the actual domain

Periodic \(a,\pi\) give the inverse twist \(b(x+L)=H^{-1}b(x),\ p(x+L)=H^{-1}p(x)\); \(\Gamma(x+L)=H^{-1}\Gamma(x)H\). For Sobolev functions these equalities impose the corresponding endpoint traces. In particular integration by parts cancels the endpoint terms at \(0,L\). For any smooth real periodic densitized lapse \(N\) the extra potential is \(U_N=N\Gamma^2-(N\Gamma)'\), as in H222; this time the two components need not decouple. With unit lapse the positive stiffness operator on complexified square-integrable doublets is
\[
 L_\Gamma^* L_\Gamma=-\partial_x^2+\Gamma^2-\Gamma',\qquad L_\Gamma=\partial_x+\Gamma.
\]
Its domain is \(H^2\) with the same inverse twist on both \(b\) and \(b'\). To see this, \(L_\Gamma\) on twisted \(H^1\) has adjoint \(-\partial_x+\Gamma\) with the same domain; membership of \(L_\Gamma b\) in that domain is exactly the stated second-order condition. Equivalently the smooth symmetric bounded potential perturbs the self-adjoint twisted Laplacian. Its kernel consists precisely of \(b(x)=E(x)^{-1}c\) for all constant two-vectors \(c\), since \((Eb)'=E L_\Gamma b\). The kernel has dimension two for every spin angle in this ungauged potential chart. A further gauge quotient would need to specify the fate of constant potentials.

The bare twisted derivative shifts the two circular-component Fourier wave numbers by opposite multiples of the angle per unit length. Dropping \(\Gamma\) would misidentify the zero modes of the physical quadratic energy in this chart. There is no inference here about a many-body quantum gap.

## 3. Rotating, noncommuting shapes with a closed-form spectrum

Let \(m\in\mathbb Z\), \(\kappa=m\pi/L\), \(D=\operatorname{diag}(e^s,e^{-s})\) and \(S(x)=R(\kappa x)D^2R(\kappa x)^T\). The rotating frame \(E_r=R(\kappa x)D\) closes up to \((-1)^m\). Its logarithmic derivative is the constant \(C=\kappa D^{-1}JD\), with skew part \(\kappa\cosh(2s)J\). Cancel this skew part by the compensating rotation. After including the original \((-1)^m\) transition, the symmetric-frame spin angle is
\[
 \Theta=-m\pi(\cosh(2s)-1)\pmod{2\pi}.
\]
For \(m=1\), \(e^{2s}=2\) gives \(-\pi/4\); \(e^{2s}=3+2\sqrt2\) gives \(-2\pi\) and a periodic frame despite varying noncommuting shapes.

The rotating variables have boundary multiplier \((-1)^m\). At wave number \(k=(2n+m)\pi/L\), the mode stiffness matrix is \((ikI+C)^*(ikI+C)\). Its two eigenvalues are
\[
 k^2+\kappa^2\cosh(4s)
 \ \pm\sqrt{\kappa^4\sinh^2(4s)+4k^2\kappa^2\cosh^2(2s)} .
\]
Their product is \((k^2-\kappa^2)^2\). For nonzero \(m\) the modes at \(k=\pm\kappa\) recover the constant-potential kernel. Changing between rotating and symmetric frames is a smooth orthogonal multiplication with the matching boundary identifications, hence gives the same spectrum. All arguments in this chapter treat \(S\) as a prescribed coefficient. A pointwise frame change on matter fields has a separate unitary-implementation question on a chosen field representation.

## 4. A sharp potential cost of a given return angle

For a simple regular closed marked shape loop let \(\vartheta\in[0,\pi]\) be the magnitude of the principal rotation angle of \(H\). The trace of the unit-lapse potential in the symmetric frame is \(\operatorname{tr}U_1=\|S'\|^2_{\rm sh}/2\), since \(\operatorname{tr}\Gamma'=0\). Its integral obeys
\[
 L\int_0^L\operatorname{tr} U_1\,dx\ \ge\ 2\vartheta^2+4\pi\vartheta.
\]
Indeed, let \(\ell\) and \(A_{\rm sh}\) denote unsigned hyperbolic perimeter and area of this shape loop. By Cauchy–Schwarz, the left side is at least \(\ell^2/2\). The curvature-minus-one hyperbolic isoperimetric inequality gives \(\ell^2\ge A_{\rm sh}^2+4\pi A_{\rm sh}\); the marked holonomy gives \(A_{\rm sh}\ge 2\vartheta\). Every \(0<\vartheta\le\pi\) has an equality case. In section 3 choose \(m=1,\ \cosh(2s)=1+\vartheta/\pi\). This has constant shape speed \(2|\kappa\sinh(2s)|\) and rotation magnitude \(\vartheta\). Substitution gives the claimed equality directly. At zero angle the zero lower bound is attained by a constant path if degenerate loops are admitted. The integral measures variation of a specified spatial metric. Its lower bound is compatible with the two exact stiffness zero modes in section 2.

[Sources and verification](SOURCE_MAP.md)
