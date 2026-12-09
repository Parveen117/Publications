# QG-H203 — An information-current exchange forced by the mixed area repair

10 December 2026. H199 imports a mixed Einstein–Maxwell cut interaction
while retaining the incoming traces of an exact one-dimensional R36
leading-flow source. Here a compatibility test uses R36's *own* density,
current and retained-mismatch deficit on the same two-real-component
Gram adapter. The electrovac area equation forces a nonzero first jet
of the **unmodified leading-current divergence** at the interaction
corner. This conclusion needs neither H199's particular frame lift
nor its Maxwell polarization. H199 saturates a sharp bound on that
divergence jet, but it does not preserve the old source conservation
law in the interacting interior. The result identifies the exchange
term or changed adapter needed for a native interaction law; it is
not a physical energy-nonconservation statement.

## 1. Keep the current, cut and coordinates typed

Restrict R36.16–17 to fields independent of its second native spatial
coordinate. In the fixed real characteristic eigenchannel basis of
\(A_x\), its two eigenvalues are \(\pm1/\sqrt2\). Let the coefficient
columns of H195/H199's selected two-plane be \(c_+,c_-\), write
\(C=(c_+\ c_-)\), and use precisely the native labels
\[
 u=t/\sqrt2-x,\qquad v=t/\sqrt2+x,
 \qquad G=C^{\mathsf T}C.
                                                               \tag{H203.1}
\]
Assume both actual R36 plus-cut readings lie entirely in this fixed
real two-plane. Then \(n,j_x,j_y\) below are the complete native
quadratic readings, without hidden-role contributions. If additional
plus-cut components are present, their full Gram and currents must be
included separately; the selected \(2\times2\) Gram alone no longer
computes the total R36 deficit.
On a genuine R36 leading-flow solution the quadratic density and
\(x\)-current, written in these channels, are
\[
 n=G_{11}+G_{22},\qquad
 j_x=(G_{11}-G_{22})/\sqrt2,
 \qquad \partial_t n+\partial_xj_x=0 .                 \tag{H203.2}
\]
The \(y\)-current has zero \(y\)-derivative in this sector. For an
*arbitrary* smooth interacting cut field \(C\), retain the first two
algebraic reading formulas and denote their divergence by
\[
 K:=\partial_t n+\partial_xj_x
   =\sqrt2\,(\partial_vG_{11}+\partial_uG_{22}).       \tag{H203.3}
\]
Equivalently, with \(A_x=\operatorname{diag}(1/\sqrt2,-1/\sqrt2)\)
in this fixed channel basis,
\(K=2\langle C,C_t+C_xA_x\rangle_F\). This equality shows exactly
which old native leading-flow equation would make \(K\) vanish.
Equation \(K=0\) is guaranteed for the unmodified R36 leading flow,
not for an arbitrary H199 interacting cut matrix.

The same R36.14 sharp-cone deficit has an exact algebraic relation to
H195's Gram area. With the original two signed readings \(r_1,r_2\),
write \(r_a=\|r_1\|^2,r_b=\|r_2\|^2,h=\langle r_1,r_2\rangle\).
An orthogonal eigenchannel rotation preserves their Gram determinant,
so even when evaluated on an arbitrary interacting pair
\[
 \mathfrak D:=n^2/2-j_x^2-j_y^2
     =2(r_a r_b-h^2)=2\det G,
 \qquad \rho_{\rm geom}=\sqrt{\det G}=\sqrt{\mathfrak D/2}.
                                                               \tag{H203.4}
\]
These equalities identify an algebraic information *mismatch* reading
with the area of this selected Gram adapter. They do not identify
R36 information density with physical stress or derive the Einstein
area equation \(\rho_{uv}=0\).

## 2. The unavoidable divergence jet

Take exactly H199's entire incoming cut traces, with \(ab\ne0\):
\[
 C(u,0)=\begin{pmatrix}1+a\sin u&0\\0&1\end{pmatrix},\qquad
 C(0,v)=\begin{pmatrix}1&b\sin v\\0&1+b\sin v\end{pmatrix}.
                                                               \tag{H203.5}
\]
Let \(C\) be any \(C^2\) real matrix field in a neighborhood of the
corner, with these traces and positive determinant. Impose the
**additional** transverse electrovac area equation
\((\det C)_{uv}=0\) at the corner. This is H195.6/H199.5 under
the declared physical null identification; it is not an R36 law.

At the corner \(C=I\), \(C_u=A=\operatorname{diag}(a,0)\) and
\(C_v=B=\left(\begin{smallmatrix}0&b\\0&b\end{smallmatrix}\right)\).
Write \(X=C_{uv}(0)\). The determinant product rule and the axial
traces give, respectively,
\[
 0=(\det C)_{uv}(0)=ab+\operatorname{tr}X,
 \quad G_{22,uu}(0)=G_{11,vv}(0)=0,
 \quad \operatorname{tr}(A^{\mathsf T}B)=0.            \tag{H203.6}
\]
Differentiating (H203.3), using
\(G_{uv}=X^{\mathsf T}+X+A^{\mathsf T}B+B^{\mathsf T}A\), proves
\[
 \boxed{\quad K(0)=0,\qquad
 K_u(0)=2\sqrt2 X_{11},\quad K_v(0)=2\sqrt2 X_{22},\quad
 K_u(0)+K_v(0)=-2\sqrt2 ab.\quad}                  \tag{H203.7}
\]
In particular \(\partial_tK(0)=-2ab\), and no such area-corrected
field can satisfy the **unmodified** native law \(K=0\) throughout
any neighborhood of the corner. The result is independent of the
off-diagonal mixed cut jet, Maxwell calibration, and choice of base
conformal factor. It assumes the fixed native current definition,
characteristic identification and Gram adapter in (H203.1–3).

The current-defect gradient has a sharp bound in the declared native
coordinate normalization:
\[
 \boxed{\quad K_u(0)^2+K_v(0)^2\ge4a^2b^2,\quad}
                                                               \tag{H203.8}
\]
with equality if and only if \(X_{11}=X_{22}=-ab/2\). This follows
from \((K_u-K_v)^2\ge0\) and the fixed sum (H203.7). It is a
coordinate-marked quadratic diagnostic, not a physical invariant
energy/action or a universal information cost.

For the free native leading-flow packet \(C_0\) of H199.1,
\(K\equiv0\), while \((\det C_0)_{uv}(0)=ab\). For H199's
interacting electrovac lift, \(X=-ab[I+(1/2+pq)L]/2\), where
\(L_{12}=L_{21}=1,L_{11}=L_{22}=0\). Hence for *every* real
polarization choice \(p,q\), including vacuum \(p=q=0\),
\[
 K_u(0)=K_v(0)=-\sqrt2ab,
 \qquad K(t,x)=-2ab\,t+O(t^2+x^2).                    \tag{H203.9}
\]
This branch saturates (H203.8) but the minimum does not determine
\(pq\). H201's distinct matter sectors and strengths persist. The
free and interacting mismatch readings are explicitly
\[
 \mathfrak D_0=2(1+a\sin u)^2(1+b\sin v)^2,
 \qquad \mathfrak D_{\rm int}=2(1+a\sin u+b\sin v)^2 .
                                                               \tag{H203.10}
\]
Both respect R36's algebraic current-cone inequality where \(C\) is
invertible. Only the *free* branch satisfies R36's unmodified leading
continuity law. The interacting branch meets the imported area law.

## 3. Selection and conservation gate

If a future native interaction retains the same physical labels,
Gram map and \(n,j_x\) readout, it must state an exchange law
\(\partial_t n+\partial_xj_x=S_{\rm int}\) with the necessary
corner conditions \(S_{\rm int}(0)=0\),
\(\partial_tS_{\rm int}(0)=-2ab\), or supply additional degrees of
freedom whose current compensates it. Alternatively it must justify
a changed mapping of native currents to the physical sector. These
are typed options, not laws derived here. The information deficit
\(\mathfrak D\) remains algebraically nonnegative; its positivity
alone supplies no exchange dynamics.

Adding uncoupled hidden-role modes evolving under the *unchanged*
one-dimensional R36 leading generator does not compensate the
selected-sector defect: that generator acts identically on the
plus-cut component roles, commutes with the constant two-plane
projector, and preserves the hidden-sector current separately. A
reservoir that actually compensates \(K\) would require an interacting
coupling or a revised total readout, to be specified and checked.

There is a stronger corner restriction for a \(C^2\) hidden-role matrix
\(H(u,v)\) whose columns lie in the orthogonal complement of the fixed
observed plane, using the same quadratic current readout. If
\(H(u,0)=H(0,v)=0\) on both entire incoming axes, then
\(H(0)=H_u(0)=H_v(0)=0\). Thus the hidden Gram \(H^{\mathsf T}H\)
and all its first and second corner derivatives vanish. Its
contribution to \(K(0),K_u(0),K_v(0)\) is zero, even if its later
evolution is interacting. Such a completely silent hidden reservoir
cannot cancel (H203.7) at first order under that readout; a proposed
compensation must involve nonzero incident/background hidden readings
or a changed current readout.

R36's law is proven for its controlled finite-mode *leading flow*;
R36 explicitly does not claim an exact finite-lattice current law.
H199's interacting matrix is not asserted to obey that unmodified
flow away from its incoming axes. No violation of physical
energy-momentum conservation or of Maxwell/Einstein Bianchi identities
follows from \(K\ne0\). Global interactions, a native action/source
selection, coupled quantum constraints and operational observables
remain open.

[Sources and exact verification](SOURCE_MAP.md).
