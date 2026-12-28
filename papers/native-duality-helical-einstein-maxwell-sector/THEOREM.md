# H241. A helical Einstein–Maxwell sector with nonzero duality winding

On H233's rotating spatial metric, a Maxwell field can carry a second winding and still have spatially homogeneous stress in the rotating frame. The electric and magnetic readings rotate together by a duality phase. This synchronization produces a four-real-dimensional symplectic matter sector of the **full classical** H170 equations, including configurations beyond H238's common positive oscillator band. Two exact constrained solutions with different windings have identical initial metric, gravitational momentum and stress on the entire marked circle. A third time derivative of the transverse metric distinguishes them. Conversely, the full equations force an affine integer duality phase for every smooth nonvanishing Maxwell source that maintains this helical geometry and stress.

## 1. Periodic Maxwell data

Take the H170 and H233 conventions on the marked \(2\pi\)-circle. Here \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), \(R_x=\exp(kxJ)\), \(k\in\mathbb Z\setminus\{0\}\), \(g=\rho S>0\) with \(\det S=1\), and the spatial fields are \(G(x)=R_x g R_x^T,\ P(x)=R_x P R_x^T\), with \(A,\Pi\) spatially constant. Use \(S(x)=R_x S R_x^T\) for the space-dependent shape. Define the two real columns
\[
 E=e\pi,\quad B_m=-Ja'/e,\quad W=E+i B_m
       =e^{inx}R_x w,\qquad
 n\in\mathbb Z\setminus\{0,k,-k\},\quad w(t)\in\mathbb C^2 .
 \tag{1}
\]
The sign of \(B_m\) fixes the duality-phase convention; \(E,B_m\) are normalized canonical transverse densities. They are independent here of any extra matter species. The body translation considered in H238 multiplies \(W\) by \(e^{in\delta}\). Taking real and imaginary parts therefore mixes the electric and magnetic data by a constant duality rotation for each such translation. Generally the field itself does not inherit the screw symmetry.

Put \(Q_n=kI-inJ\), a Hermitian matrix with eigenvalues \(k\pm n\). The unique zero-mean potential and the corresponding momentum are explicitly
\[
 a(x)=R_x\Re\{e^{inx}(-i e Q_n^{-1}w)\},\qquad
 \pi(x)=R_x\Re(e^{inx}w/e).
 \tag{2}
\]
In fact \(-J(inI+kJ)=Q_n\), so (2) gives precisely (1). Its physical Fourier wave numbers are contained in \(\{\pm(n+k),\pm(n-k)\}\), all nonzero. The excluded edges \(n=\pm k\) instead allow physical zero harmonics, and a periodic potential has zero mean derivative; those cases require separate data and are not part of this theorem. All fields are periodic. As in H233 the coefficient construction does not require a continuous rotation of a transverse torus lattice.

## 2. Exact total constraints and symplectic pairing

Since \(J^TS(x)^{-1}J=S(x)\), the H170 Maxwell energy and longitudinal momentum depend on
\[
 \begin{aligned}
 EE^T+B_mB_m^T &= R_x M R_x^T,\qquad M=\Re(ww^\dagger),\\
 e^2\pi^T S(x)\pi+e^{-2}a'{}^T S(x)^{-1}a'&=w^\dagger S w,
 & \pi^T a'&=E^T J B_m=\frac{w^\dagger Jw}{2i}.
 \end{aligned}                                                      \tag{3}
\]
The mixed Poynting component retains its sign. The stress sources for variations of \(g\) involve precisely the real symmetric \(M\), while varying \(A\) uses the same scalar energy. In general arbitrary independent Fourier coefficients would give an additional \(2n\) harmonic in these sources; the quadratures in (1) cancel that term.

Use \(B_g=A\Pi,\ T=\operatorname{tr}(gP),\ F=B_g^2+\operatorname{tr}((gP)^2)-(B_g+T)^2/2\). Both full constraint densities are spatially constant:
\[
 \begin{aligned}
 h&=\mathcal C/\sqrt A,&
 \mathcal C&=\frac{2\kappa}{\rho}F+
 \frac{\rho k^2}{4\kappa}[(\operatorname{tr}S)^2-4]
              +\tfrac12 w^\dagger S w,\\
 d_x&=k\operatorname{tr}(P[J,g])+\frac{w^\dagger Jw}{2i}.
 \end{aligned}                                                       \tag{4}
\]
The full reduced Gauss density vanishes with the same representative as H170. The integral of the derivative-of-shift term \(2A\Pi\xi'\) vanishes for every periodic smearing. Thus imposing both numbers in (4) to be zero enforces the local constraints for every test. The spatial curvature in (4) is H233.4 for the same geometry.

For \(n\ne0\), \((2\pi)^{-1}\int\Re(e^{inx}u)^T\Re(e^{inx}v)dx=\Re(u^\dagger v)/2\). Equation (2) therefore gives the **exact** pullback, without discarding a differential:
\[
 \frac{\Theta}{2\pi}=\Pi\,\delta A+\operatorname{tr}(P\delta g)
               +\tfrac12\Im(w^\dagger Q_n^{-1}\delta w).             \tag{5}
\]
For the strict zero-mean choice, no additional harmonic potential occurs. The last symplectic block is nondegenerate since the Hermitian \(Q_n\) is invertible, regardless of its signature. Diagonalizing it gives two ordinary real position–momentum pairs, with the orientation of each block set by its eigenvalue. With the convention \(\Theta=p\,\delta q\), a real density Hamiltonian \(K\) integrated as \(2\pi K\) produces \(\dot w=2iQ_n\partial_{\bar w}K\). This follows directly by writing the real and imaginary parts of each diagonal component in (5). In particular,
\[
 \partial_{\bar w}h=Sw/(2\sqrt A),\qquad
 \partial_{\bar w}d_x=Jw/(2i),\qquad Q_nJ=kJ+inI.                  \tag{6}
\]

## 3. Preservation by the full equations

Choose scalar lapse \(N(t)\) and longitudinal shift \(\xi(t)\) independent of \(x\). H170's Maxwell Hamilton equations in the field variables (1) read
\[
 E_t=(N/\sqrt A)J\partial_x(S(x)B_m)+\xi E',\qquad
 (B_m)_t=-(N/\sqrt A)J\partial_x(S(x)E)+\xi B_m'.
\]
They use \(S(x)^{-1}J=J S(x)\), and give \(W_t=-i(N/\sqrt A)J\partial_x(S(x)W)+\xi W'\). Substituting (1) yields
\[
 \boxed{\quad
 \dot w=i(N/\sqrt A)Q_n S w+\xi(inI+kJ)w .
 \quad}                                                             \tag{7}
\]
This agrees with (5)–(6). The potential equation is recovered as well: the differentiated equation fixes it up to its spatial mean, and both \(S(x)E\) and \(a'\) have zero mean for the stated windings, so the original equation preserves the zero mean in (2).

In the gravitational equations (3) gives exactly the helical source obtained from varying (4). More explicitly, all the H233.5 gradients in \(A,\Pi,g,P\) hold with \(M=\Re(ww^\dagger)\). The matter contribution to \(\mathcal C_g\) at fixed \(w\) is \(M/(2\rho)-\operatorname{tr}(SM) g^{-1}/4\), and there is no direct matter term in \(\mathcal C_P\). The gravitational part, including the spatial curvature variation, is tangent to the helical tensors by H233's rotation and translation symmetry. The canonical matter change here does not depend on any evolving metric variable. The coefficient equations (H233.6 for geometry, (7) for matter) therefore reconstruct the full field equations under the stated multipliers. This proof uses Maxwell's equations and invariant stress directly. A global canonical duality transformation of *all* torus fields, which would have to address harmonic magnetic flux, is unnecessary. The total shift (4) generates simultaneous gravitational rotation and the matter action \(w\mapsto e^{in\delta}R_\delta w\). It preserves (4)'s Hamiltonian, so the two imposed constraints propagate.

At zero shift the quadratic form \(w^\dagger Q_n^{-1}w\) is conserved by (7), and the shift commutes with \(Q_n\), preserving it too. If \(|n|<|k|\), it has definite sign, and \(|Q_n|^{-1/2}w\) evolves unitarily up to the Hamiltonian sign convention. If \(|n|>|k|\), the conserved form has signature \((1,1)\), while the Maxwell energy \(w^\dagger S w/(2\sqrt A)\) is still positive for \(w\ne0\). This is a real finite symplectic sector even on the exterior band. H238's quantum test holds the geometry fixed, excites unrestricted modes and tests a proposed flat-vacuum embedding. The present result instead locks the electric and magnetic initial data, includes their gravitational backreaction, and establishes a classical invariant subspace. It supplies no vacuum-sector embedding or anomaly cancellation for H238.

The H233 area-clock proof also extends to this sector. Write \(\ell=\log\rho,\ X=\log A\). After multiplying \(\mathcal C\) by \(\rho/(2\kappa)\) one has \(\widetilde C=B_g^2/2-B_g T+K_{\rm sh}+V_2+V_1\) with the same nonnegative shape kinetic and curvature terms as H233.9 and \(V_1=e^\ell w^\dagger S w/(4\kappa)\). At \(B_g=0\) the constraint forces \(w=0,S=I,p_{\rm sh}=0\). On the sourced branch \(B_g\ne0\) is constant. The remaining relational Hamiltonian is \(-B_g/2-(K_{\rm sh}+V_2+V_1)/B_g\) in zero shift. For \(U=K_{\rm sh}+V_2+V_1\), \(dU/d\ell=2V_2+V_1\in[0,2U]\). The shape and its covectors stay in a compact set on each finite clock interval by the hyperbolic completeness estimate in H233. On the same interval the positive smallest eigenvalue of \(S\) and \(e^\ell\) are bounded below, so \(V_1\le U\) also bounds \(\|w\|\) on the *exterior* band despite its indefinite conserved form. The longitudinal variables remain bounded as in H233. The zero-shift solution thus extends through all finite real \(\ell\). This concerns the area clock, with no assertion of proper-time geodesic completeness.

## 4. A low and a high winding with identical initial stress

Set \(k=2\), \(n=1\) or \(n=3\), and at the initial time let
\[
 \kappa=e^2=A=\rho=\Pi=1,\quad g=S=\operatorname{diag}(2,1/2),
 \quad w=e_1,\quad
 g^{1/2}P_\pm g^{1/2}=(9/8)I\ \pm (1/4)K_0,
 \qquad K_0=\operatorname{diag}(1,-1).
\]
In each case \(d_x=0\), and the kinetic, curvature and matter terms of \(\mathcal C\) equal \(-13/4,9/4,1\) respectively. The real fields along the initial circle are \(E=\cos(nx)R_x e_1, B_m=\sin(nx)R_x e_1\). They have positive total energy everywhere and zero Poynting. The individual phases differ between the two windings but the full initial gravitational source is identical. H170's transverse spacetime curvature at \(x=0\) in unit lapse and zero shift has orthonormal matrix
\[
 -\tfrac14[-2I\pm K_0,3L_0]=\pm\tfrac32J,qquad
 L_0=\begin{pmatrix}0&1\\1&0\end{pmatrix}.                         \tag{8}
\]
Both low and high sectors therefore carry a sourced nonzero-spin local development, with either normal-shear sign.

For fixed shear sign, choose the same unit scalar lapse and zero shift for both windings. Equation (7) gives initially \(\dot w=4i e_1+2n e_2\), hence \(\dot M=2nL_0\). At the initial event the metric, momentum, their first rates and \(M\) are diagonal. The off-diagonal derivative of the force \(\dot P=-h_g\) comes only from \(\dot M/(2\rho\sqrt A)\); thus \(\ddot P_{12}=-n\). Differentiating \(\dot g=(2\kappa/(\rho\sqrt A))[2gPg-(B_g+T)g]\) twice, the initial first and second off-diagonal metric derivatives vanish and all other matrix product terms are diagonal. Since \(g_{11}g_{22}=1\),
\[
 \boxed{\quad \partial_t^3 G_{12}(0,0)=-4n:
 \qquad -4\ \text{for }n=1,\qquad -12\ \text{for }n=3.\quad}      \tag{9}
\]
This higher metric response is tied to the marked transverse axes, unit lapse and common initial geometry. It separates two actual classical developments whose instantaneous stress does not. The calculation uses the admitted Einstein–Maxwell coupling and its chosen wave data; the native derivation and coupled quantum theory remain open.

## 5. Rigidity of the duality winding

Consider a smooth H170 solution on a connected open time interval with spatially homogeneous lapse \(N>0\) and shift \(\xi\), the same marked helical gravitational fields, and a nonzero Maxwell field. Suppose its full Maxwell stress co-rotates, including the signed longitudinal momentum density. Equivalently the body quantities \(M\) and \(d_m=E^TJB_m\) in (3) are spatially constant at each time. These data are also necessary for a solution that preserves the stated helical geometry and momentum: the scalar and momentum constraints fix the matter energy and \(d_m\) in the body frame, while the trace-free transverse momentum evolution fixes the remaining two real stress components by the force in §3. We allow an arbitrary smooth periodic Maxwell field in this argument. No winding or finite Fourier ansatz is initially imposed.

Put \(Z=R_x^T W\). Its Hermitian matrix \(ZZ^\dagger=M-i d_m J\) is independent of \(x\). At a nonzero time slice it has rank one and is nowhere zero on the circle. Work on an interval where that holds. With \(w(t)=Z(0,t)\), equality of these matrices implies \(Z(x,t)=e^{i\phi(x,t)}w(t)\). The smooth phase has a real lift on the spatial universal cover, fixed by \(\phi(0,t)=0\). Its increment around the marked circle is an integer multiple of \(2\pi\). Write \(v=N/\sqrt A\). The full Maxwell equation in §3 yields
\[
 \dot w+i(\phi_t-\xi\phi_x)w
       = i v k S w+v\phi_x J S w+\xi k Jw .                          \tag{10}
\]
For any two points, subtract these equations, with \(\Delta\) denoting the difference. Then \(i\Delta(\phi_t-\xi\phi_x)w=v\Delta\phi_x JS w\). If the slope varies across the circle, \(w\) is an eigenvector of the real complex structure \(JS\), whose square is \(-I\). Write \(JS w=i\epsilon w\), \(\epsilon=\pm1\). Taking real and imaginary parts shows that \(d_m=\epsilon\mathcal E_m\), where \(\mathcal E_m=w^\dagger S w/2>0\). In particular a non-null source, \(\mathcal E_m>|d_m|\), already forces constant spatial phase slope by Maxwell evolution alone.

The momentum constraint removes the remaining possibility. If the slope differs at two points at any time, continuity preserves that difference on an open time interval. On a smaller such interval the sign \(\epsilon\) is fixed. The eigenvector equation implies \(S w=-i\epsilon Jw\), and (10) gives \(\dot w=k(\xi+\epsilon v)Jw+i c(t)w\) for some real \(c(t)\). Thus the eigenline rotates with angular velocity \(k(\xi+\epsilon v)\). The line and its conjugate determine the real matrix \(JS\) by its actions \(\pm i\epsilon\). As real rotations commute with \(J\), this gives
\[
 \dot S=k(\xi+\epsilon v)[J,S].
\]
Contract H233's metric equation
\(\dot g-\xi k[J,g]=(2\kappa v/\rho)[2gPg-(B_g+T)g]\)
with \(g^{-1}[J,g]g^{-1}\) and take its trace. The trace part vanishes. The signed gravitational and matter contributions must then add up to
\[
 d_x=k\operatorname{tr}(P[J,g])+d_m
    =\epsilon\left\{\frac{\rho k^2}{4\kappa}\operatorname{tr}[(S^{-1}[J,S])^2]
                     +\mathcal E_m\right\}
    =\epsilon\left\{\frac{\rho k^2}{2\kappa}[(\operatorname{tr}S)^2-4]
                     +\mathcal E_m\right\}\ne0 .                    \tag{11}
\]
This contradicts the local momentum constraint. Consequently \(\phi_x=n\) is spatially constant, periodicity gives \(n\in\mathbb Z\), and smoothness keeps that integer fixed throughout the connected nonvanishing interval. The affine duality winding in (1) is therefore necessary for every such constrained solution, including a null time slice. This classification concerns the field strengths. The construction (2)–(7) covers \(n\notin\{0,\pm k\}\) with fixed zero-mean potential. Other windings and harmonic potential data must be handled separately.

## 6. The winding also appears in a relational geometry reading

For the two developments in §4, define the signed gravitational part of the momentum density \(d_g=k\operatorname{tr}(P[J,g])\) using the fixed orientation of the marked circle. This uses gravitational data alone and is invariant under the simultaneous body rotations generated by the residual shift. On the constraint it equals \(-d_m\). H241's Maxwell equation (7) and \(Q_nJ=kJ+inI\) give, for \(v=N/\sqrt A\),
\[
 \dot d_m=(vk/2)\,w^\dagger[J,S]w=(vk/2)\operatorname{tr}([J,S]M).
\]
The shift term vanishes since its generator commutes with \(J\). In the examples take unit lapse and zero shift for evaluation. Initially \([J,S]=3L_0/2\), \(M=e_1e_1^T\), and \(\dot S\) is diagonal. Therefore \(\dot d_m=0\), and only \(\dot M=2n L_0\) contributes to its second derivative. This gives \(\ddot d_m=6n\). The logarithmic area satisfies \(\dot\ell=-2\kappa v B_g/\rho=-2\) initially. Thus the clock derivatives are
\[
 \left.\frac{d d_g}{d\ell}\right|_{\ell=0}=0,\qquad
 \boxed{\left.\frac{d^2 d_g}{d\ell^2}\right|_{\ell=0}=-\frac{3n}{2}}
  =\begin{cases}-3/2,& n=1,\\-9/2,& n=3.\end{cases}                    \tag{12}
\]
Both \(d_g\) and \(\ell\) are invariant under residual spatial translations and rotations induced by them, and the monotone clock removes a change of homogeneous lapse. Equation (12) consequently distinguishes the two constrained developments through a relational gravitational reading for either sign of the initial shear. Equation (9) records the separate marked metric response in its specified lapse and shift.

[Sources and exact controls](SOURCE_MAP.md)
