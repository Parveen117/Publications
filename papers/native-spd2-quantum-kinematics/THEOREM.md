# QG-H178 — A centerless quantum kinematics for the full transverse metric

10 December 2026. H170 restores the positive symmetric transverse
metric \(G_{ab}\) and its independent symmetric momentum \(P^{ab}\)
to the admitted Einstein–Maxwell canonical chart. This chapter
quantizes their **finite-cell congruence kinematics** on a specified
Hilbert space. The resulting \(\mathfrak{gl}(2)\) generators are
self-adjoint, their commutators reproduce the classical momentum-map
brackets without a central term, and the operator-ordering correction
is fixed by the invariant measure. Neither the ADM Hamiltonian nor
H174's field curvature has been quantized here.

## 1. Classical momentum map and its sign

At one marked transverse cell of H170, write
\[
 G=\begin{pmatrix}a&b\\b&c\end{pmatrix}>0,\qquad
 P=\begin{pmatrix}p&r\\r&s\end{pmatrix},\qquad
 \Theta=\operatorname{tr}(P\,dG)
       =p\,da+2r\,db+s\,dc.                       \tag{H178.1}
\]
Thus \(\{a,p\}=\{c,s\}=1\), \(\{b,r\}=1/2\).
For a fixed real \(2\times2\) matrix \(X\), the infinitesimal
congruence vector field and its canonical generator are
\[
 V_X(G)=X^{\mathsf T}G+GX,\qquad
 J_X(G,P)=\operatorname{tr}(P V_X(G))
         =2\operatorname{tr}(PGX).                 \tag{H178.2}
\]
The cotangent action is
\(G\mapsto R^{\mathsf T}GR\),
\(P\mapsto R^{-1}PR^{-{\mathsf T}}\), for
\(R\in GL^+(2,\mathbb R)\). It preserves \(\Theta\).
With the **ordered convention**
\(\delta_XF=\{F,J_X\}\), direct canonical differentiation gives
\[
 \boxed{\{G,J_X\}=V_X(G),\quad
 \{P,J_X\}=-XP-PX^{\mathsf T},\quad
 \{J_X,J_Y\}=-J_{[X,Y]}.}                         \tag{H178.3}
\]
The final minus sign is required because this is a cotangent lift
with \(\delta F=\{F,J\}\); it must not be silently identified with
the sign of a pullback-operator commutator.

For an exact \(2\times2\) sign control, take
\(X=E_{12}\), \(Y=E_{21}\), so \([X,Y]=K=\mathrm{diag}(1,-1)\).
At \(G=\begin{psmallmatrix}a&b\\b&c\end{psmallmatrix}\),
\[
 J_X=2ar+2bs,\quad J_Y=2bp+2cr,\quad
 \{J_X,J_Y\}=2cs-2ap=-J_K.                      \tag{H178.4}
\]
The \(r,b\) bracket uses the factor \(1/2\) from H178.1.

## 2. The invariant cone Hilbert space

On \(\mathcal M=\operatorname{Sym}^+_2\), use the
locally finite Borel measure and Hilbert space
\[
 d\mu(G)=\frac{da\,db\,dc}{(ac-b^2)^{3/2}},\qquad
 \mathcal H_{\rm shape}=L^2(\mathcal M,d\mu).       \tag{H178.5}
\]
The real linear congruence transformation on
\(\operatorname{Sym}_2\) has Jacobian \((\det R)^3\);
\(\det(R^{\mathsf T}GR)=(\det R)^2\det G\).
These factors cancel in H178.5. Hence
\[
 (U_R\psi)(G)=\psi(R^{\mathsf T}GR),\qquad
 U_RU_S=U_{RS},\qquad
 \|U_R\psi\|=\|\psi\|.                            \tag{H178.6}
\]
The representation is strongly continuous. It preserves
\(\mathcal D=C_c^\infty(\mathcal M)\), which is dense in
\(\mathcal H_{\rm shape}\).

Put \(D_X=V_X^{ab}(G)\partial_{G_{ab}}\), where the independent
coordinates are \(a,b,c\), and define on \(\mathcal D\)
\[
 \boxed{\widehat J_X=-i\hbar D_X,\qquad
 \operatorname{div}_{\mu}V_X=0.}                 \tag{H178.7}
\]
The complete flow of \(V_X\) is
\(G(t)=e^{tX^{\mathsf T}}G(0)e^{tX}\).
Thus \(D_X\) is the skew-adjoint generator of the unitary
one-parameter group \(U_{e^{tX}}\), and its restriction to
\(\mathcal D\) is essentially skew-adjoint. To see the core
claim directly, approximate a vector in the generator graph
norm by smoothing along the unitary flow with a compactly
supported time mollifier, then approximate the unsmoothed
vector in Hilbert norm by \(\mathcal D\) before mollifying.
The time-mollified compact supports remain compact because
the flow is continuous over the compact time interval.
Consequently \(\widehat J_X\) has the specified self-adjoint
closure for every real \(X\).

The vector fields and the corresponding operators satisfy on
their common invariant core
\[
 [D_X,D_Y]=D_{[X,Y]},\qquad
 \boxed{[\widehat J_X,\widehat J_Y]
       =-i\hbar\,\widehat J_{[X,Y]}
       =i\hbar\,\widehat{\{J_X,J_Y\}}.}          \tag{H178.8}
\]
There is **no central term** in this finite-cell kinematic
algebra. For the unbounded multiplication operator
\(M_{G_{ab}}\), on \(\mathcal D=C_c^\infty(\mathcal M)\),
\[
 [\widehat J_X,M_{G_{ab}}]
  =-i\hbar M_{(X^{\mathsf T}G+GX)_{ab}}.        \tag{H178.9}
\]

The same quantum representation on flat Lebesgue measure
\(da\,db\,dc\) follows by multiplying wavefunctions by
\((\det G)^{-3/4}\). Its symmetric-ordered generator is
\[
 \widehat J_X^{\,\rm Leb}
  =-i\hbar\bigl(D_X+\tfrac32\operatorname{tr}X\bigr).
                                                        \tag{H178.10}
\]
Indeed \(\operatorname{div}_{\rm Leb}V_X=3\operatorname{tr}X\),
so the half-divergence is exactly the displayed ordering
term. It is a measure transformation, not a new physical
central charge. In H178.5 the half-divergence vanishes.

For \(K\) marked cells, the finite tensor product
\(\mathcal H_{\rm shape}^{\otimes K}\) with product measure
carries the exact direct-sum algebra
\(\mathfrak{gl}(2)^K\) on a tensor compact-support core.
This is a finite regulator only; no infinite tensor-product
or continuum limit is claimed.

## 3. H178-T1: what the representation does and does not measure

The area operator \(\widehat\rho=M_{\sqrt{\det G}}\) is
positive, and H178.9 gives
\[
 [\widehat J_X,\widehat\rho]
       =-i\hbar(\operatorname{tr}X)\widehat\rho.
                                                        \tag{H178.11}
\]
Traceless \(X\) changes transverse shape while preserving
area, exactly the degree of freedom H170's opposite-spin
pair makes indispensable.
At the \(x=0\) slice of H170.11, its two constrained data have
\(G=I\), \(P_\pm=I\pm\beta K\), and the same area
\(\rho=1\). Their classical generator symbols obey
\[
 J_I(P_+)=J_I(P_-)=4,\qquad
 J_K(P_\pm)=\pm4\beta.                            \tag{H178.11a}
\]
The trace generator is blind to their sign and the traceless
shape generator resolves it. These are **classical symbols**
at the constrained datum, not simultaneous sharp quantum
eigenvalues of \(G\) and \(P\).

H174's selected curvature involves both the canonical
momentum and the **spatial derivative** \(G_x\):
\[
 \mathcal R_{tx}
  =-\tfrac14[G^{-1}\{G,H[N]\},\,G^{-1}G_x].
                                                        \tag{H178.12}
\]
Under a constant oriented congruence of the marked transverse
coordinates, both matrices are conjugated by the same \(R\);
their commutator is conjugated and the oriented orthonormal
spin coefficient is unchanged. Equations H178.8–11 give exact
quantum action on the *metric variables*, but a single
\(L^2(\operatorname{Sym}^+_2,d\mu)\) cell contains no \(G_x\).
The expression H178.12 therefore has **no operator in this
construction**. A multi-cell difference plus a joint choice of
Hamiltonian ordering/domain would be additional input, not an
automatic consequence of the centerless \(\mathfrak{gl}(2)\)
kinematics.

There is also no nonzero Hilbert vector fixed by every \(U_R\):
the congruence action is transitive on \(\mathcal M\), so a
measurable invariant function is constant almost everywhere;
the invariant cone measure is infinite, and nonzero constants
are not square-integrable. This is a kinematic normalizability
control, **not** a physical constraint claim; a transverse
coordinate-frame action has not been declared to be a
gravitational gauge constraint here.

H178 is an explicit Hilbert representation of H170's
full transverse shape variables in this QG sequence. It does not
derive their metric from native recognition, quantize the
Einstein–Maxwell Hamiltonian, close the field-theory Dirac
algebra, select H147's loop, or build a physical state space.
[Sources and exact checks](SOURCE_MAP.md).
