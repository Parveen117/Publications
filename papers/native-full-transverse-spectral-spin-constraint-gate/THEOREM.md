# QG-H196 — A full-transverse spectral shift with spin, and its local constraint defect

10 December 2026. H170 supplies the smooth Einstein–Maxwell transverse
ADM chart and exact continuum hypersurface-deformation brackets. H190
and H191 tested finite-site Maxwell regulators. Here a one-harmonic
**Fourier–Galerkin restriction of the entire H170 chart** keeps the
positive transverse metric, both Maxwell polarizations, all canonical
momenta, and a local signed spin reading on one quantum test domain.
Its global spatial translation is exact, including the coupled
Hamiltonian and spin transport. Its local normal–normal bracket already
fails the expected shift identity. A separate gravitational cubic
principal symbol makes the corresponding quantum local failure exact
for the declared second-order ordering. This selects a regulator
gate, not a full quantum constraint representation or a physical
loop state.

## 1. The declared full chart and common domain

Use the real orthonormal basis on the marked \(2\pi\)-circle
\[
 \phi_0=(2\pi)^{-1/2},\quad
 \phi_c=\cos x/\sqrt\pi,\quad
 \phi_s=\sin x/\sqrt\pi,\qquad
 E=\operatorname{span}(\phi_0,\phi_c,\phi_s).             \tag{H196.1}
\]
Expand **each** of \(A,G_{11},G_{12},G_{22},a_1,a_2\), and its
canonical momentum, in \(E\). For the symmetric off-diagonal entry
use the canonical coefficient \(p_{G_{12}}=2P^{12}\); the other
metric coefficients have momenta \(\Pi,P^{11},P^{22}\). Then H170.2
pulls back to \(\Theta=\sum_{\alpha=1}^{18}p_\alpha\,dq_\alpha\).
Let
\[
 Q=\{q\in\mathbb R^{18}: A_q(x)>0,\ G_q(x)>0
               \text{ for every }x\in S^1\}.              \tag{H196.2}
\]
It is an open, nonempty subset; all inverse-metric and square-root
coefficients of H170 are smooth there. The truncated phase space is
\(T^*Q\). Define \(H_E[N],D_E[\xi]\) by substituting these finite
fields into the *full* H170.3–5 densities and integrating exactly
against the smooth external smearings. No collocation or nonlinear
aliasing rule is added. The reduced Gauss density remains zero in
H170's representative.

Let \(L\phi\) encode differentiation of coefficient vectors:
\[
 L=\begin{pmatrix}0&0&0\\0&0&1\\0&-1&0\end{pmatrix},
 \qquad q(x+s)=\sum_I(e^{sL}q)_I\phi_I(x).             \tag{H196.3}
\]
The matrix acts on each of the six field blocks. Write
\(T_s=e^{sL}\) on the full coefficient space. The classical
constant shift is exactly
\[
 D_0=D_E[1]=p\cdot Lq,
 \quad (q,p)\longmapsto(T_s q,T_s p).                    \tag{H196.4}
\]
It preserves \(Q\), since it literally translates each positive
\(A(x),G(x)\) on the circle. This is a complete, continuous,
nontrivial shift action on the positive region of the **full
transverse degree-one coefficient chart**.

On \(\mathscr H=L^2(Q,d^{18}q)\), take the common dense invariant
test domain \(\mathscr D=C_c^\infty(Q)\). Set
\(\widehat p_\alpha=-i\hbar\partial_{q_\alpha}\),
\[
 \widehat D_0=-i\hbar(Lq)\cdot\nabla_q,
 \qquad (U_s\psi)(q)=\psi(T_{-s}q).                       \tag{H196.5}
\]
The \(T_s\) are orthogonal, so \(U_s\) is a strongly continuous
unitary group and preserves \(\mathscr D\). The closure of
\(\widehat D_0\) on this core is its self-adjoint generator:
\(U_s=\exp(-is\overline{\widehat D_0}/\hbar)\).
For each real \(N\), the full
restricted Hamiltonian has the form
\(H_E[N]=C_N^{\alpha\beta}(q)p_\alpha p_\beta+V_N(q)\), with real
smooth symmetric \(C_N\). Choose the explicit symmetric ordering
\[
 \widehat H_E[N]=-\hbar^2\partial_\alpha
    \big(C_N^{\alpha\beta}(q)\partial_\beta\big)+V_N(q)
        \quad\text{on }\mathscr D .                       \tag{H196.6}
\]
This is a formal symmetric differential operator on this core;
essential self-adjointness, a preferred extension, and a physical
kernel are not established. All operators and their commutators
below map \(\mathscr D\) into itself.

## 2. H196-T1: exact coupled global shift and spin transport

The **whole** restricted \(H_0=H_E[1]\) is invariant under
\((q,p)\mapsto(T_s q,T_s p)\): every H170 density at the translated
fields is the same density evaluated at \(x+s\), and its full-circle
integral is unchanged. The coefficient tensor in H196.6 therefore
transforms by orthogonal conjugation and \(V_0\) is invariant.
Consequently
\[
 \boxed{\{D_0,H_0\}=0,\qquad
        U_s\widehat H_0U_s^{-1}=\widehat H_0,\qquad
        [\widehat D_0,\widehat H_0]=0\text{ on }\mathscr D.}
                                                               \tag{H196.7}
\]
This includes the nonlinear gravitational kinetic and spatial
curvature terms, gravitational–Maxwell metric coupling, the electric
and magnetic energies, and both transverse metric shape modes.
It is an exact **global** symmetry, not a local Dirac algebra.

There is also a nonzero signed local spin operator on the same core.
Let \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\),
\(\rho=\sqrt{\det G}\), and \(J_G=\rho G^{-1}J\), the oriented
positive quarter-turn in the metric \(G\). The **regulated** unit-lapse,
zero-shift velocity is the projection of H170.7,
\[
 \dot G_E=P_E\!\left[\frac{4\kappa}{\sqrt A\rho}
       \left(GPG-\frac{A\Pi+T}{2}G\right)\right],\qquad
 \mathcal R_E(x)=-\tfrac14[G^{-1}\dot G_E,G^{-1}G'](x)
       =f_E(x)J_G(x),\quad
 f_E=\tfrac12\operatorname{tr}(J_G^{-1}\mathcal R_E).
                                                               \tag{H196.8}
\]
The projection matters: inserting the unprojected H170 velocity
would not describe this finite-mode Hamiltonian flow. This
regulated curvature is an algebraic local time/spatial commutator
reading, not the Levi-Civita curvature of an exact Einstein–Maxwell
spacetime. Its symbol is smooth in \(q\) and linear in the gravitational
momentum coefficients: \(f_E(x)=v_x^\alpha(q)p_\alpha\). Its symmetric
first-order representative
\[
 \widehat f_E(x)=\tfrac12\big(v_x^\alpha\widehat p_\alpha+
                     \widehat p_\alpha v_x^\alpha\big)
      =-i\hbar\big(v_x\cdot\nabla_q+\tfrac12\operatorname{div}v_x\big)
                                                               \tag{H196.9}
\]
maps \(\mathscr D\) into itself. Exact translation covariance gives
\[
 \boxed{U_s^{-1}\widehat f_E(x)U_s=\widehat f_E(x+s),\qquad
 [\widehat D_0,\widehat f_E(x)]=-i\hbar\partial_x\widehat f_E(x)
             \quad\text{on }\mathscr D.}                    \tag{H196.10}
\]
For an explicit nonzero principal symbol, set \(A=1,\Pi=0\),
\(G=I+\epsilon\sin x\,L_d\), \(P=\delta K_d\), where
\(K_d=\operatorname{diag}(1,-1)\),
\(L_d=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\),
\(0<|\epsilon|<1\), and \(\delta\ne0\). The eigenvalues of \(G\)
are \(1\pm\epsilon\sin x>0\). Here \(T=0\) and the unprojected
velocity is \(4\kappa\delta\sqrt{1-\epsilon^2\sin^2x}\,K_d\).
Its projection has only the constant Fourier mode, with positive
mean \(\bar h=(2\pi)^{-1}\int_0^{2\pi}
\sqrt{1-\epsilon^2\sin^2x}\,dx
=2\mathrm E(\epsilon^2)/\pi\in[\sqrt{1-\epsilon^2},1]\),
where \(\mathrm E\) is the complete elliptic integral of the
second kind.
At \(x=0\),
\[
 G=I,\quad G'=\epsilon L_d,\quad \dot G_E=4\kappa\delta\bar h K_d,\quad
 \mathcal R_E(0)=2\kappa\epsilon\delta\bar h J,
 \quad f_E(0)=2\kappa\epsilon\delta\bar h\ne0.    \tag{H196.11}
\]
This establishes a kinematic leading local spin reading in the
finite-mode **full-SPD** chart, not a self-adjoint holonomy operator
or a Dirac observable.

## 3. H196-T2: exact local normal–normal defect

The global success does not extend to local lapse deformations.
Choose \(\kappa=e^2=1\) and the exact phase-space point
\[
 A=1,\ G=I,\ \Pi=P=0,\quad
 a_1=\cos x,\ \pi^1=\sin x,\quad a_2=\pi^2=0,
 \qquad N=\cos x,\quad M=\sin x.                         \tag{H196.12}
\]
At this point all derivatives of \(H_E[N]\) and \(H_E[M]\) with
respect to gravitational momenta vanish, so gravitational
contributions to their canonical bracket vanish. The projected
Maxwell coordinate gradients also vanish:
\[
 \begin{aligned}
 \frac{\delta H_E[N]}{\delta a_1}
  &=-P_E\partial_x(Na'_1)=P_E(\cos 2x)=0,\\
 \frac{\delta H_E[M]}{\delta a_1}
  &=-P_E\partial_x(Ma'_1)=P_E(\sin 2x)=0.
 \end{aligned}                                                \tag{H196.13}
\]
Here \(P_E\) is the orthogonal projection onto H196.1. Hence
the **full restricted** bracket is zero, while the H170.6
right-hand side requires the constant shift:
\[
 \boxed{\{H_E[\cos x],H_E[\sin x]\}=0,\qquad
 D_E[(NM'-MN')/A]=D_0
       =\int_0^{2\pi}\sin x(-\sin x)dx=-\pi.}        \tag{H196.14}
\]
These data need not satisfy the constraints: a constraint-algebra
identity is off shell. This is an exact defect of the specified
Fourier projection, not a claim that H170's smooth constraints fail.

The defect also occurs where the **full shape spin is nonzero**.
Keep the Maxwell fields in H196.12 and set
\(G=I+\epsilon\sin x L_d\), \(P=\delta K_d\), with \(A=1,\Pi=0\).
The bracket defect is a continuous function of
\((\epsilon,\delta)\) on \(|\epsilon|<1\), equal to \(+\pi\) at
\((0,0)\); therefore it remains nonzero for every sufficiently
small pair \(0<|\epsilon|,|\delta|\). Equation H196.11 gives
\(f_E(0)=2\epsilon\delta\bar h\ne0\) on those **same phase-space points**.
The next test separately detects an unavoidable highest-derivative
quantum term for the declared ordering.

## 4. H196-T3: a gravitational cubic symbol forces a quantum local defect

The previous Maxwell point detects a classical projection defect;
at variable coefficients, comparing its quantum commutator directly
would require an ordering calculation. The gravitational kinetic
terms give a stronger test at the positive, homogeneous metric
\[
 A=1,\quad G=I,\quad P=0,\quad \Pi=\lambda\cos x,\quad
 a=\pi=0,\qquad N=1,\quad M=\cos x,\quad \lambda\in\mathbb R .
                                                               \tag{H196.15}
\]
Let \(K_E[N]\) denote the restriction of the momentum-quadratic
part of H170.4–5. At this point the unprojected kinetic density is
\(h_{\rm kin}=\kappa\Pi^2\). Its **functional derivatives before
Fourier projection** are
\[
 \begin{array}{c|cccccc}
 \text{variable}&A&\Pi&G_{11}&G_{22}&P^{11}&P^{22}\\ \hline
 \partial h_{\rm kin}&
 \tfrac32\kappa\Pi^2&2\kappa\Pi&
 -\tfrac12\kappa\Pi^2&-\tfrac12\kappa\Pi^2&
 -2\kappa\Pi&-2\kappa\Pi
 \end{array} .                                                 \tag{H196.16}
\]
The off-diagonal pair contributes zero here; its canonical momentum
remains \(2P^{12}\). Varying the actual finite-mode functionals
projects each derivative by \(P_E\). The \(A,\Pi\) pair contributes
\(3\kappa^2 I_\lambda\) to their bracket, and the two diagonal
\(G,P\) pairs contribute another \(2\kappa^2 I_\lambda\), where
\[
 I_\lambda=\int_0^{2\pi}
 \big[P_E(N\Pi^2)P_E(M\Pi)
      -P_E(M\Pi^2)P_E(N\Pi)\big]\,dx.                 \tag{H196.17}
\]
For H196.15 the four projections, in the order appearing here, are
\(\lambda^2/2,\lambda/2,3\lambda^2\cos x/4,\lambda\cos x\).
Consequently
\[
 \boxed{\{K_E[1],K_E[\cos x]\}
       =5\kappa^2 I_\lambda
       =-\frac{5\pi}{4}\kappa^2\lambda^3.}           \tag{H196.18}
\]
The spatial-curvature potential supplies the linear piece exactly.
At this flat metric its first variation is
\(\delta R^{(3)}=-(\operatorname{tr}\delta G)''\), so
\(\delta V_N/\delta G_{11}
=\delta V_N/\delta G_{22}=P_E(N'')/(2\kappa)\)
and \(\delta V_N/\delta A=0\). For \(N=1\) these derivatives vanish;
for \(M=\cos x\), the two diagonal \(G,P\) pairs give
\(\{K_E[1],V_E[M]\}=2\int\Pi M''dx=-2\pi\lambda\).
All other potential cross terms vanish at this point. Therefore
the full bracket and the required H170 shift are
\[
 \boxed{\begin{aligned}
 \{H_E[1],H_E[\cos x]\}
     &=-2\pi\lambda-\frac{5\pi}{4}\kappa^2\lambda^3,\\
 D_E[(NM'-MN')/A]=D_E[-\sin x]
     &=-2\pi\lambda,\\
 \{H_E[1],H_E[\cos x]\}-D_E[-\sin x]
     &=-\frac{5\pi}{4}\kappa^2\lambda^3 .
 \end{aligned}}                                                \tag{H196.19}
\]
The defect is nonzero for every \(\kappa>0,\lambda\ne0\).

This also gives an **exact quantum operator obstruction** on
\(\mathscr D\). The principal differential order of each
\(\widehat H_E[N]\) in H196.6 is two, with symbol \(K_E[N]\).
The order-three principal symbol of
\([\widehat H_E[1],\widehat H_E[\cos x]]/(i\hbar)\)
is \(\{K_E[1],K_E[\cos x]\}\). Equation H196.18 evaluates that
symbol to a nonzero cubic polynomial at one interior configuration
and cotangent direction. The quantized expected shift (with any
smooth multiplication ordering of \(1/A\)) is at most first order.
Changing lower-order symmetric factor-ordering terms in
\(\widehat H_E[N]\) cannot cancel a third-order coefficient.
Therefore the local commutator **cannot equal** the quantized
H170.6 shift on this common core. This is a failure of this
Fourier–Galerkin regulator and this class of differential
orderings; it does not rule out a different regulator, a modified
constraint set, or a nonstandard quantum representation.

## 5. Interpretation

A finite spectral chart can preserve positivity and a continuous
spatial translation while retaining a nonzero transverse spin
operator. Local normal deformations multiply fields and smearings;
the products leave the retained Fourier subspace, which removes
terms needed for H170.6. The gravitational cubic calculation also
shows that the local quantum commutator retains an extra third-order
piece, beyond lower-order factor-ordering choices. This gate asks
a future regulator to recover local constraint brackets on a common
positive-metric domain and then to distinguish kinematic spin from
a physical loop observable. No full quantum gravity dynamics or new
native source/action law follows from this test.

[Sources and exact checks](SOURCE_MAP.md).
