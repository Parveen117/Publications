# QG-H205 — Complementary incident cuts: spin and information-current exchange

10 December 2026. H203 computed an information-current exchange jet for
H199's chosen diagonal incoming cuts. The corner argument has a more
general form. Two arbitrary incoming velocity vectors in the selected
real cut plane give **complementary dot and oriented-area readings**:
the dot product fixes marked transverse spin, while the oriented area
fixes the first time derivative of the old native current divergence
when the electrovac area equation is imposed. They obey one exact
Pythagorean identity. The special H199 directions balance the two
readings at 45 degrees. This is a necessary corner calculation in a
declared cut-to-metric adapter, not a field equation derived from R36
or a universal physical angle.

## 1. Declared two-cut corner

Use H195/H203's ordered characteristic eigenchannels of the
one-dimensional R36 leading flow and its fixed real two-component
subspace, with no hidden plus-cut components. Write
\[
 u=t/\sqrt2-x,\qquad v=t/\sqrt2+x,\qquad
 G=C^{\mathsf T}C,\qquad C(0,0)=I .                 \tag{H205.1}
\]
In an oriented orthonormal component frame, assume the *entire* incoming
axes are one-way:
\[
 C(u,0)=\big(c_+(u)\quad e_2\big),\qquad
 C(0,v)=\big(e_1\quad c_-(v)\big),\qquad
 c_+(0)=e_1,\quad c_-(0)=e_2 .                       \tag{H205.2}
\]
Let \(C\) be \(C^2\) near the corner with positive determinant. Its
incoming first cut velocities are arbitrary real vectors
\[
 r=c_+'(0)=(r_1,r_2)^{\mathsf T},\qquad
 s=c_-'(0)=(s_1,s_2)^{\mathsf T},\qquad
 A=C_u(0)=(r\quad0),\quad B=C_v(0)=(0\quad s).
                                                        \tag{H205.3}
\]
The positive determinant identifies H195's transverse area with
\(\rho=\det C\) near the corner. Impose only the necessary transverse
Einstein–Maxwell area condition \(\rho_{uv}(0)=0\), under the additional
identification of native characteristics with physical base nulls.
This condition by itself does not provide a base metric, Maxwell field,
or the remaining Einstein equations.

## 2. H205-T1: dot fixes spin, wedge fixes exchange

Let \(X=C_{uv}(0)\). In H148's marked convention with
\(J_{21}=+1\), define the signed corner spin \(\varsigma\) by
\(-[G_u,G_v]/4=\varsigma J\) at \(G(0)=I\). Retain R36's leading
density and characteristic current as algebraic readings of this same
two-plane cut field:
\[
 n=G_{11}+G_{22},\quad j_x=(G_{11}-G_{22})/\sqrt2,
 \quad K=\partial_t n+\partial_xj_x
       =\sqrt2(G_{11,v}+G_{22,u}).                    \tag{H205.4}
\]
Then the area equation and the complete axial traces force
\[
 \boxed{\quad \varsigma=\frac{r\cdot s}{2},\qquad
        K(0)=0,\qquad \partial_tK(0)=-2\det(r,s).\quad}
                                                        \tag{H205.5}
\]
The spin identity uses the spin commutator at the corner and does
not need the area equation. The \(\partial_tK\) identity is
incompatible with continuing the *unmodified* R36 leading-current
conservation when
\(\det(r,s)\ne0\). It is not a violation of physical energy
conservation or of the exact finite native transport law.

**Proof.** The first Gram jets are
\[
 G_u=\begin{pmatrix}2r_1&r_2\\r_2&0\end{pmatrix},
 \qquad G_v=\begin{pmatrix}0&s_1\\s_1&2s_2\end{pmatrix}.
                                                        \tag{H205.6}
\]
Direct multiplication gives \(-[G_u,G_v]/4=(r\cdot s)J/2\).
Because the second column on the \(u\)-axis and first column on the
\(v\)-axis are constant, \(G_{22,uu}(0)=G_{11,vv}(0)=0\).
The diagonal of \(A^{\mathsf T}B+B^{\mathsf T}A\) is zero, so
\(G_{uv,11}=2X_{11}\) and \(G_{uv,22}=2X_{22}\).
Equation (H205.4) yields
\[
 K(0)=0,\quad K_u(0)=2\sqrt2 X_{11},\quad
 K_v(0)=2\sqrt2 X_{22},\quad
 \partial_tK(0)=2\operatorname{tr}X.               \tag{H205.7}
\]
At \(C=I\) the determinant product rule gives
\[
 \rho_{uv}(0)=\operatorname{tr}X+
     \operatorname{tr}A\operatorname{tr}B-
     \operatorname{tr}(AB)
   =\operatorname{tr}X+r_1s_2-r_2s_1 .              \tag{H205.8}
\]
Set this to zero to obtain (H205.5). Only the incoming corner two-jet,
the declared current map, and the area condition enter. \(\square\)

The same fixed sum \(K_u+K_v=-2\sqrt2\det(r,s)\) gives a sharp
coordinate-marked gradient cost
\[
 \boxed{\quad K_u(0)^2+K_v(0)^2\ge4\det(r,s)^2,\quad}
                                                        \tag{H205.9}
\]
with equality precisely when \(X_{11}=X_{22}=-\det(r,s)/2\).
For every prescribed incoming pair, take the free extension
\(C_{\rm free}(u,v)=C(u,0)+C(0,v)-I\) and add
\(-uv\det(r,s)I/2\). This sets the mixed jet to
\(-\det(r,s)I/2\) without changing either axis, realizes equality
in (H205.9), and satisfies the *corner area equation*. It does not
establish the area equation throughout an open patch or a full
electrovac solution for an arbitrary pair of velocities.

## 3. H205-T2: exact complementary-reading identity

The two-dimensional Lagrange identity gives
\((r\cdot s)^2+\det(r,s)^2=\|r\|^2\|s\|^2\). Substituting
(H205.5) yields
\[
 \boxed{\quad (2\varsigma)^2+
       \left(\frac{\partial_tK(0)}2\right)^2
       =\|r\|^2\|s\|^2.\quad}                      \tag{H205.10}
\]
Thus fixed incoming strengths can distribute between selected
geometric spin and required old-current exchange. A parallel pair
has \(\det(r,s)=0\) and may have spin; an orthogonal pair has zero
corner spin but a nonzero required exchange when both vectors are
nonzero. These are witnesses for
the **area-plus-current corner data only**: the other Einstein and
Maxwell equations may reject either choice. The identity is an
ordinary Euclidean two-vector identity applied to this marked
interface, not a new fundamental uncertainty law or conservation
equation.

For H199's exact incoming traces \(r=(a,0),s=(b,b)\),
\(r\cdot s=\det(r,s)=ab\). Their unsigned lines meet at
\(45^\circ\); the signed angle depends on \(\operatorname{sgn}(ab)\).
Here
\[\varsigma=ab/2,\qquad \partial_tK(0)=-2ab=-4\varsigma.\]
This equality of dot and wedge is specific to that incident
polarization; it is not a universal \(\sqrt2\) correction for
physical quantities. H199 supplies a full *conditional* local
electrovac witness for this special pair, whereas the general
identity claims only necessary corner compatibility.

One can compare (H205.10) to R36.2's response-area identity **only
after** H195's extra directional calibration maps role-plane
components into phase-probe directions. Recenter its varying probes
at the common corner:
\[
 \widetilde q_+(u)=\sqrt2[C(u,0)-I]e_1,\qquad
 \widetilde q_-(v)=\sqrt2[C(0,v)-I]e_2.
\]
They both vanish at the corner, and their tangent phase-probe
directions are \(\xi=\widetilde q_+'(0)=\sqrt2r\) and
\(\zeta=\widetilde q_-'(0)=\sqrt2s\). These are not the
unshifted H195 probe values \(\sqrt2e_1,\sqrt2e_2\).
R36's quadratic response has
\(\gamma(\xi,\zeta)=r\cdot s=2\varsigma\), and
the R36 equation (36.6) *commutator* is
\([A(\xi),A(\zeta)]=\det(\xi,\zeta)J_{\rm role}\), whose
coefficient is \(\det(\xi,\zeta)=2\det(r,s)=-\partial_tK(0)\).
The antisymmetric coefficient in the ordered response product (36.5)
is half this commutator coefficient.
Also \(\gamma(\xi,\xi)=\|r\|^2\) and
\(\gamma(\zeta,\zeta)=\|s\|^2\), so (H205.10) is exactly
\((2\varsigma)^2+(\partial_tK/2)^2
  =\gamma(\xi,\xi)\gamma(\zeta,\zeta)\) in this calibrated
corner chart.
The native role operator multiplying that coefficient is a different
mathematical object from H148's geometric transverse quarter-turn.
Simultaneously rotating the native component frame by a proper
orthogonal matrix preserves both dot and oriented determinant; mixing
the fixed \(\pm\) characteristic channels without also changing their
physical assignments is outside the stated comparison.
This calibrated coefficient comparison does not derive the physical
null assignment, Einstein–Maxwell area law, or an operator identity
between native and spacetime curvatures. It concerns zero-carrier
tangent responses; it is not an identity for a finite phase cost or
an evolution law for the source-dependent probe itself.

The exact identity links two complementary corner conditions a proposed
native interaction must handle, together with H200's nonlinear
source-degree term and H201's matter-selection gap. Native dynamics,
coupled quantum constraint closure, physical calibration and detector
construction remain open.

[Sources and exact verification](SOURCE_MAP.md).
