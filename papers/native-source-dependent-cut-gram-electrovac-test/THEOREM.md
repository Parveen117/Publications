# QG-H195 — A source-dependent directional probe and two electrovac tests

10 December 2026. R36 supplies two signed cut readings and a phase
response metric. Here a declared directional probe uses the actual
readings to choose the direction tested by that metric. Its Gram matrix
varies along exact finite-mode solutions of R36's leading flow, and its
induced marked spin can be nonzero. Two explicit examples fail separate
necessary Einstein–Maxwell equations. A one-way example, with an
independently supplied base and Maxwell field, solves those equations
and has zero spin. The directional calibration is a proposed interface;
R36 supplies the inputs and has no axiom identifying them with spacetime.

## 1. A source-defined probe

R36.3 decodes a native coefficient \(w\) into paired signed readings
\(a=Pw,\ b=-PJw\), both in the same positive eight-role space.
Choose an oriented orthonormal pair \(e_1,e_2\) there. Work with real
readings in their span and with two ordered channel coefficients
\(z=(z_1,z_2)\). R36's leading generators mix the channel labels
and act identically on the components in this span, so this real
four-component sector is preserved by the one-dimensional leading
flow below. Define \(C_{i1}=\langle e_i,a\rangle,\ C_{i2}=\langle e_i,b\rangle\).
The added calibration identifies the components of \(z_1a+z_2b\)
in that pair with phase-probe coordinates, with normalization \(\sqrt2\):
\[
 q_w(z)=\sqrt2\,C z,\qquad
 Q_w(z,z)=\lim_{\delta\to0}\frac{{\cal I}(\delta q_w(z);w)}{\delta^2}
     =\|z_1a+z_2b\|^2,\qquad G=C^{\mathsf T}C.               \tag{H195.1}
\]
The last equality uses R36.1's \(\gamma(q,q)=|q|^2/2\).
The probe is constructed from the decoded readings before any metric
is selected. An orthogonal change of the native component frame
leaves this quadratic quantity fixed. The ordered channel labels
and their identification with two marked transverse directions are
additional data. Equation (H195.1) uses the infinitesimal response.
A finite phase-probe cost need not have the same rotational invariance.

In terms of R36.5's native density \(n=\|w\|^2\) and two currents
\(j_x,j_y\), the resulting matrix and its determinant are
\[
 G=\frac12\begin{pmatrix}n+j_x+j_y&j_x-j_y\\
                         j_x-j_y&n-j_x-j_y\end{pmatrix},\qquad
 \det G=\frac{n^2-2(j_x^2+j_y^2)}4.                        \tag{H195.2}
\]
This follows from \(n=\|a\|^2+\|b\|^2\),
\(j_x+j_y=\|a\|^2-\|b\|^2\) and \(j_x-j_y=2\langle a,b\rangle\).
The Gram is positive definite precisely when the two readings are
linearly independent. On this region set \(\rho=\sqrt{\det G}\).
For ordered base directions \(\partial_i,\partial_j\), H187 gives
the marked spin coefficient of the block metric with this transverse
Gram:
\[
 (d\omega)_{ij}
  =-\frac{\det\begin{pmatrix}
 n&j_x&j_y\\ \partial_i n&\partial_i j_x&\partial_i j_y\\
 \partial_j n&\partial_j j_x&\partial_j j_y
 \end{pmatrix}}{\big[n^2-2(j_x^2+j_y^2)\big]^{3/2}}.        \tag{H195.3}
\]
For example, write \(G=cI+dK+bL\), with \(K=\operatorname{diag}(1,-1)\)
and \(L=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).
In H187's chart \(\chi=b/(c+d),\ s=\rho/(c+d)\) and
\(d\omega=d\chi\wedge ds/(2s^2)\). This yields one half of the determinant
with rows \((c,d,b),\partial_i(c,d,b),\partial_j(c,d,b)\) divided by
\(\rho^3\). Substitution of (H195.2) gives the stated sign.
This is an induced geometric spin; it is not R36.2's native
operator commutator.

## 2. Nonzero spin from an allowed native leading-flow packet

Take fields independent of the second native spatial coordinate.
R36.5–6 give the following exact finite-mode leading equation on the
two cut columns:
\[
 \partial_t C=-(\partial_x C)A_x,\quad A_x=(K+L)/2,\quad
 P_\pm=(I\pm\sqrt2 A_x)/2.
\]
These constant spectral projectors have velocities \(\pm1/\sqrt2\).
Set \(U=t/\sqrt2-x,\ V=t/\sqrt2+x,\ D=\operatorname{diag}(2,1)\)
and choose \(0<|\epsilon|<1/2\). The following source uses only
a constant and unit-wavenumber real trigonometric modes:
\[
 C=I+\epsilon D[-\sin U\,P_++\sin V\,P_-].                  \tag{H195.4}
\]
Direct differentiation verifies the first-order equation, including
the compatibility of its two counterpropagating components. This
is an exact example within R36.16's finite-mode leading flow; no
claim about the finite lattice step replaces that flow.
The norm of the added matrix is at most \(2|\epsilon|<1\), so \(C\)
is invertible with positive determinant throughout. At \(t=x=0\),
\(C=I,\ C_x=\epsilon D,\ C_t=-\epsilon DA_x\). Therefore
\[
 G_x=2\epsilon D,\quad G_t=-\epsilon(DA_x+A_xD),\qquad
 \boxed{\ (d\omega)_{tx}=3\epsilon^2/4.\ }                 \tag{H195.5}
\]
Here \(R^a{}_{btx}=-[G_t,G_x]^a{}_b/4\) at \(G=I\), with positive
quarter-turn \(J_{21}=1\). For \(h=-2dU\,dV=-dt^2+2dx^2\) the
proper-area coefficient is \(3\epsilon^2/(4\sqrt2)\).
H193's fixed-direction quadratic protocol gives zero spin even as
the native coefficient varies. Equations (H195.1) and (H195.5)
give a quantitative distinction between the two protocols on the
same source.

## 3. The Einstein–Maxwell area and focusing tests

Here choose the native characteristic lines as the base null lines,
so \(h=-2e^{-M}dU\,dV\) with arbitrary smooth \(M\). Consider H170's
transverse potential \(\mathcal A=\alpha_a(U,V)dX^a\) and
\(R_{\mu\nu}=(\kappa/e^2)T_{\mu\nu}[F]\), where \(T\) is the
standard Maxwell stress without the coupling factor. As its only
possibly nonzero field components have one base and one transverse
index, \(T^a{}_a=0\). Taking the trace of H194's block Ricci formula
gives \(R^a{}_a=-\Box_h\rho/\rho=2e^M\rho_{UV}/\rho\). Thus
\[
 \boxed{\rho_{UV}=0.}                                         \tag{H195.6}
\]
Choose an oriented orthonormal eigenbasis of \(A_x\) in the channel
space, ordered by \(+,-\). Every smooth one-dimensional leading
solution has, in that basis, columns \(c_+(U),c_-(V)\).
On an invertible patch with positive determinant,
\(\rho=\det(c_+,c_-)\), so (H195.6) requires
\(\det(c_+',c_-')=0\). With negative determinant the derivative
has the opposite overall sign and the zero condition is identical.
On a product patch this condition holds precisely when one column is
constant or both columns' derivatives lie in a common fixed native
line. If both vary, choose one nonzero derivative of each family;
each derivative in the other family must be parallel to it. The
converse follows by taking the determinant. This criterion concerns
the stated two-component directional map and the chosen null lines.

For (H195.4), \(\det C\) contains the mixed term
\(-\epsilon^2\det(D)\sin U\sin V\); the linear terms depend on a
single characteristic each. Hence
\(\rho_{UV}(0,0)=-2\epsilon^2\ne0\). The nonzero-spin example
fails the trace equation for every \(M\) and every transverse
Maxwell field on this null assignment.

The area test alone is insufficient. For either null coordinate
\(i=U,V\) write \(\ell=\log\rho\) and \(V_i=G^{-1}\partial_iG\).
The null Einstein equation requires the focusing inequality
\[
 \boxed{\quad
 R_{ii}=-\ell_{ii}-M_i\ell_i-\tfrac14\operatorname{tr}(V_i^2)
 =(\kappa/e^2)\,\alpha_i^{\mathsf T}G^{-1}\alpha_i\ge0 ,
 \qquad \alpha_i=\partial_i(\alpha_a).\quad}                  \tag{H195.7}
\]
The base Ricci tensor has zero null-null component in two dimensions,
and the remaining terms follow from the block Christoffel symbols.
In the characteristic basis take the admissible leading-source columns
\[
 C_{\rm ch}=\begin{pmatrix}1+\epsilon\sin U&\epsilon\sin V\\
                            0&1\end{pmatrix},\qquad 0<\epsilon<1 .
\]
Its determinant gives \(\rho=1+\epsilon\sin U\), so it satisfies
(H195.6). At the origin \(G=I,\ G_U=2\epsilon\operatorname{diag}(1,0),\
G_V=\epsilon L\), giving \((d\omega)_{UV}=\epsilon^2/2\).
Yet \(\ell_V=\ell_{VV}=0\), so (H195.7) yields
\(R_{VV}=-\epsilon^2/2<0\). Every term that could depend on the
unspecified \(M\) vanishes. No real transverse Maxwell source can
supply this null stress. These two examples test distinct necessary
conditions, without excluding other two-way sources.

## 4. A one-way electrovac control

Take instead the actual native leading solution
\(C=I+\epsilon\cos U\,P_+\), \(0<\epsilon<1\). With constant
orthonormal bases chosen along the eigendirections of \(A_x\), its
Gram is \(G=\operatorname{diag}(r^2,1)\), \(r=1+\epsilon\cos U\).
On \(\cos U>0\), supply the affine base and one transverse Maxwell
two-form
\[
 g=-2\,dU\,dV+r^2(dX^+)^2+(dX^-)^2,\qquad
 F=\frac{e}{\sqrt\kappa}\sqrt{r(r-1)}\,dU\wedge dX^+,
 \qquad e=\sqrt{e^2}>0 .                                   \tag{H195.8}
\]
This Maxwell choice is additional and tailored to the unit-wavenumber
cosine; R36 does not predict it. The only potentially nonzero Ricci
component is \(R_{UU}=-r''/r=(r-1)/r\). The field is closed,
\(F_{\mu\nu}F^{\mu\nu}=0\), and
\(\partial_\mu(\sqrt{|g|}F^{\mu\nu})=0\), since its only raised
components are the \(V,+\) pair with coefficient depending on \(U\).
Its only stress component obeys
\((\kappa/e^2)T_{UU}=(r-1)/r\). Thus the full local Einstein–Maxwell
equations hold on this patch. Both transverse metric derivatives lie
in at most one direction and \(d\omega=0\).

The construction gives a variable source-defined quadratic readout,
a nonzero kinematic spin calculation, two exact electrovac failures,
and one spin-flat electrovac realization with extra data. It gives
no general native selection of the physical base, Maxwell law,
nonzero-spin electrovac solution, or quantum constraints. The tests
also do not address other physical identifications of the native
characteristic directions.

[Sources and verification](SOURCE_MAP.md)
