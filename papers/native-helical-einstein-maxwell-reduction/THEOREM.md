# H233. A sourced helical Einstein–Maxwell sector on the marked circle

A nonzero spatial Maxwell harmonic and a rotating transverse metric close together under H170's classical equations. The reduction is exact for spatially constant lapse and longitudinal shift. Each local constraint then reduces to one number. The Maxwell evolution retains a conserved oscillator action even as its two polarizations exchange amplitude and the geometry backreacts. An explicit constrained pair has the same metric, electric field and magnetic field but opposite signed transverse spin curvature.

## 1. Helical data and the two constraints

Use H170's block chart and its Maxwell representative on \(x\in\mathbb R/(2\pi\mathbb Z)\), per unit marked transverse area. Set
\[
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 R_x=\exp(kxJ),\quad k\in\mathbb Z\setminus\{0\}.
\]
Take \(A>0,\Pi\) independent of \(x\), a positive symmetric matrix \(g\), symmetric \(P\), and real columns \(c,d\), all allowed to depend on time. Write
\[
 G(x)=R_x g R_x^T,\quad P(x)=R_x P R_x^T,\qquad
 a(x)=R_x c,\quad \pi(x)=R_x d,\qquad
 \rho=\sqrt{\det g},\quad S=g/\rho .
 \tag{1}
\]
Here \(P\) without argument denotes the constant coefficient in the rotating frame. Both \(G\) and its contravariant momentum transform by the displayed conjugation because the marked rotation is orthogonal. The vector and covector Maxwell components likewise have the same real rotation matrix. A nonzero transverse vector and the circle marking require integer \(k\) in this ansatz. The metric has constant area and harmonics \(0,\pm2k\); the Maxwell fields have harmonics \(\pm k\).

Let \(B=A\Pi,\ T=\operatorname{tr}(gP),\ U=\operatorname{tr}[(gP)^2],\ F=B^2+U-(B+T)^2/2\), and \(s=\operatorname{tr} S\). The restricted symplectic potential and the scalar-lapse constraint density are
\[
 \Theta=2\pi[\Pi\,\delta A+\operatorname{tr}(P\delta g)+d^T\delta c],
 \qquad h=A^{-1/2}\mathcal C ,
\]
\[
 \boxed{\mathcal C=
 \frac{2\kappa}{\rho}F
 +\frac{\rho k^2}{4\kappa}(s^2-4)
 +\frac12\operatorname{tr}(S M),\qquad
 M=e^2 dd^T+\frac{k^2}{e^2}cc^T .}                        \tag{2}
\]
The longitudinal momentum density, after integrating the periodic shift by parts, is
\[
 d_x=k\mathcal J,\qquad
 \mathcal J=\operatorname{tr}(P[J,g])+d^T Jc .                \tag{3}
\]
The Gauss density vanishes as in H170, with \(a_x=\pi^x=0\), no transverse derivative and the same fixed longitudinal Wilson line. These are two spatially constant densities. For arbitrary smooth periodic test functions \(n,\eta\) the values of the full smeared constraints are \((\int n\,dx)h\) and \((\int\eta\,dx) k\mathcal J\). In particular, \(h=\mathcal J=0\) imposes the original local constraints throughout this sector.

**Derivation.** Orthogonal conjugation preserves the momentum contractions in H170. Along proper length its area rate is zero and its shape derivative is conjugate to \(k[J,g]/\sqrt A\). In an oriented principal basis the off-diagonal entries of \([J,g]\) are both the difference of the two eigenvalues of \(g\). Consequently
\[
 \operatorname{tr}[(g^{-1}[J,g])^2]=2(s^2-4),\qquad
 R^{(3)}=-\frac{k^2}{2A}(s^2-4).                            \tag{4}
\]
The curvature term in H170.4 gives the middle term of (2). Since \(a'=kR_x Jc\) and \(J^T S^{-1}J=S\) for every symmetric unimodular \(2\times2\) matrix, H170.5 gives the last term of (2). In the shift, \(2A\Pi\,\eta'\) integrates to zero and \(\operatorname{tr}(P(x)G')+\pi^T a'\) gives (3). No Fourier truncation or omitted-product projection was used.

## 2. Why the reduced evolution solves the field equations

On the full coefficient chart, translate \(x\) by \(\delta\) and conjugate transverse matrices by \(R_{-\delta}\), multiplying transverse vectors by \(R_{-\delta}\). Here \(R_{-\delta}=\exp(-k\delta J)\). The data (1), with \(A,\Pi\) constant, are precisely its fixed points for all \(\delta\). The transformation is canonical on the periodic coefficient fields by invariance of their symplectic integrals. For a spatially constant scalar lapse \(N(t)\) and shift \(\xi(t)\) the full Hamiltonian is invariant under this circle action. Its vector field at each fixed datum is therefore fixed and tangent to (1). The pulled-back symplectic form above is nondegenerate on the coefficient variables, so restricting the Hamiltonian gives exactly that tangent vector field. The smooth finite ODE on \(A>0,g>0\) has a unique local solution for each regular choice of the time-dependent multipliers and initial datum. Reconstructing (1) satisfies the full H170 equations with those multipliers, including variations in directions outside the ansatz. Spatially inhomogeneous lapse or shift generally takes the evolution out of this sector.

For transparency the following give all reduced gradients. Use \(\delta\mathcal C=\operatorname{tr}(\mathcal C_g\delta g+\mathcal C_P\delta P)+\cdots\) for symmetric matrices, and define scalar-lapse derivatives from \(h=\mathcal C/\sqrt A\). Then
\[
 \begin{aligned}
 \mathcal C_A&=2\kappa\Pi(B-T)/\rho, &
 \mathcal C_\Pi&=2\kappa A(B-T)/\rho,\\
 \mathcal C_P&=(2\kappa/\rho)[2gPg-(B+T)g], &
 \mathcal C_d&=e^2 S d,\qquad
 \mathcal C_c=k^2 e^{-2} S c,\\
 \mathcal C_g&=\frac{2\kappa}{\rho}
 [2PgP-(B+T)P-(F/2)g^{-1}]\\
 &\quad+\frac{k^2}{4\kappa}
 [2sI-\rho(s^2+4)g^{-1}/2]
 +\frac{M}{2\rho}-\frac14\operatorname{tr}(SM)g^{-1}.
 \end{aligned}                                                  \tag{5}
\]
Indeed \(\delta\rho=(\rho/2)\operatorname{tr}(g^{-1}\delta g)\). The scalar derivative is \(h_A=\mathcal C_A/\sqrt A-\mathcal C/(2A^{3/2})\); all other \(h\)-derivatives divide their displayed \(\mathcal C\)-derivative by \(\sqrt A\). The coefficient equations are
\[
 \begin{aligned}
 \dot A&=N h_\Pi,&\dot\Pi&=-N h_A,\\
 \dot g&=N h_P+k\xi[J,g],&\dot P&=-N h_g+k\xi[J,P],\\
 \dot c&=N h_d+k\xi Jc,&\dot d&=-N h_c+k\xi Jd .
 \end{aligned}                                                  \tag{6}
\]
The factors \(2\pi\) from the total Hamiltonian and symplectic form cancel. The total generator \(2\pi\mathcal J\) produces simultaneous rotations of \(g,P,c,d\). Every term of \(h\) is invariant under this rotation, so the two remaining constraints commute and are preserved. The bracket of these two integrated generators is a reduction of the full local algebra. In particular it does not represent arbitrary nonconstant longitudinal shifts within this finite configuration space.

The transverse torus can retain its marking. The periodic coefficients in (1) define globally single-valued fields. On the universal cover the one-forms \(dx\) and \(\boldsymbol\omega=R_x^T dX\) obey \(d\boldsymbol\omega=-k\,dx\wedge J\boldsymbol\omega\); the spatial metric and potential are \(A\,dx^2+\boldsymbol\omega^T g\boldsymbol\omega\) and \(c^T\boldsymbol\omega\). This is the familiar Bianchi VII\(_0\) local homogeneous coframe. A rotation of the transverse coordinates only descends to a global torus automorphism if it preserves the transverse lattice. The coefficient-circle argument above does not require a continuous group of such global automorphisms. It establishes consistent evolution on the given marked periodic chart.

## 3. A nonzero Maxwell oscillator without a varying oscillator scale

For \(e>0\) define \(Z=\sqrt{|k|}\,c/e+i e\,d/\sqrt{|k|}\). Equation (6) gives the exact finite equation
\[
 i\dot Z=\left[\frac{|k|N}{\sqrt A}S+i k\xi J\right]Z,
 \qquad \frac d{dt}(Z^\dagger Z)=0 .                           \tag{7}
\]
The evolution is unitary along the *actual* evolving geometry because both terms in the matrix are Hermitian at each time. Its dependence on the solution does not make the coupled system a linear Schrödinger equation. At fixed geometry, zero shift and unit scalar lapse, the two positive frequencies are \(|k|\lambda_{1,2}(S)/\sqrt A\). With unit densitized lapse these are \(|k|e^{\pm r}\), with \(2\cosh r=\operatorname{tr} S\) and \(r\ge0\). A general evolving \(S\) need not commute with its earlier values. The common oscillator coordinates in (7) stay fixed even then. This feature follows from the magnetic identity in section 1, so a calculation for a different prescribed standing Maxwell doublet cannot be transferred by equating the frequencies. The mode carries nonzero spatial frequency in the marked chart; its scalar energy is independent of \(x\) and its two polarizations are referred to a rotating basis. The residual shift rotates the polarization basis and must still be imposed. A frozen-background frequency is not, by itself, a physical clock or Dirac observable.

## 4. Constrained pair with opposite true curvature

For a rational example fix \(k=\kappa=e^2=A=\rho=\Pi=1\), \(g=S=\operatorname{diag}(2,1/2)\), \(c=d=e_1\). Use \(K_0=\operatorname{diag}(1,-1)\), \(L_0=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) and choose the two symmetric momenta from
\[
 g^{1/2}P_\pm g^{1/2}=(61/64)I\ \pm (1/4)K_0 .
\]
Both have \(T=61/32\) and are diagonal in this frame, so \(\mathcal J=0\). The three terms of (2) are \(-41/16,9/16,2\) respectively: the kinetic term cancels the geometric curvature and the two positive, equal electric and magnetic energies. In particular the Maxwell field is nonzero. At unit lapse and zero shift, use the oriented transverse orthonormal frame at \(x=0\). The two metric rates from (1) and (6), expressed as self-adjoint endomorphisms in this frame, are
\[
 V_t=-2I\pm K_0,\qquad V_x=\tfrac32 L_0 .
\]
H170.9 then gives the actual oriented mixed spacetime curvature at that event,
\[
 -\tfrac14[V_t,V_x]=\pm\tfrac34 J .                            \tag{8}
\]
Thus even within this exact finite sector a common instantaneous metric and full Maxwell data admit opposite curvature through the freely chosen normal shear. Each datum has a local classical development by section 2. The signed value refers to the stated orientation, coordinates, and lapse. This is a consistent nonzero-mode sector of the admitted classical Einstein–Maxwell action. Deriving this action from the native information law or closing the spatially varying quantum constraints are separate obligations.

## 5. Global classical evolution in logarithmic area

Put \(X=\log A,\ell=\log\rho\) with conjugate momenta \(B=A\Pi,T=\operatorname{tr}(gP)\). Keep the original Maxwell variables \(c,d\) of (1). The remaining canonical shape variable lies on H187's complete hyperbolic plane, with covector \(p_{\rm sh}\). As in H224's geometric kinetic term, \(U-T^2/2=\|p_{\rm sh}\|_{\rm sh,*}^2/2\). In coordinates \(\chi,v=e^{-2s_0}\) the shape line element is \(4ds_0^2+e^{4s_0}d\chi^2\) and the right side is \(p_{s_0}^2/8+e^{-4s_0}p_\chi^2/2\). A positive rescaling of the constraint gives
\[
 \widetilde C=\frac{\rho\mathcal C}{2\kappa}
 =\frac{B^2}{2}-BT+W(\ell),\quad
 W=\tfrac12\|p_{\rm sh}\|_{\rm sh,*}^2+V_2+V_1,
\]
\[
 V_2=\frac{e^{2\ell}k^2}{8\kappa^2}[(\operatorname{tr}S)^2-4],
 \qquad V_1=\frac{e^\ell}{4\kappa}\operatorname{tr}(SM).       \tag{9}
\]
All three terms in \(W\) are nonnegative. Neither \(W\) nor the rotation constraint depends on \(X,B,T\). In zero-shift gauge and with unit lapse for \(\widetilde C\), \(\dot B=0\) and \(\dot\ell=-B\). A constrained datum with \(B=0\) must have \(S=I,\ p_{\rm sh}=0,\ c=d=0\); a longitudinal vacuum evolution can still remain in that exceptional branch. Every sourced datum and every nonconstant rotating metric in (1) therefore belongs to a branch \(B\ne0\). There one solves \(T=B/2+W/B\). In relational time \(\ell\) the remaining Hamiltonian is \(-B/2-W/B\) and the rotation constraint is preserved.

Along this relational evolution,
\[
 \frac{dW}{d\ell}=\partial_\ell W=2V_2+V_1,\qquad
 0\le dW/d\ell\le2W.                                          \tag{10}
\]
Indeed the evolution bracket of \(W\) with its relational Hamiltonian vanishes. The estimate bounds \(W\) on every finite clock interval. The hyperbolic speed of the shape is at most \(\sqrt{2W}/|B|\), so it stays in a closed finite-radius ball on a finite interval. Such balls are compact in the hyperbolic plane. The kinetic bound then controls the shape covectors over this compact base. Equation (7) bounds \(c,d\); also \(dX/d\ell=-1/2+W/B^2\) bounds the longitudinal coordinate on finite intervals. The reconstructed \(T\) is finite. The smooth finite-dimensional equations therefore continue across every finite clock value, both forward and backward. Each \(B\ne0\) solution has a zero-shift representative on the whole \(\ell\in\mathbb R\), including the pair (8). The result is relational-time completeness; it leaves open geodesic completeness in spacetime proper or affine time.

[Sources and verification](SOURCE_MAP.md)
