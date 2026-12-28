# QG-H151 — Complementary cuts and the vacuum holonomy return

9 December 2026. H149 gives an on-shell *classical vacuum*
Levi-Civita SO(2) connection with a finite loop phase. This
chapter places that computed transport in a **declared real
two-by-two operator carrier** of the public cut algebra. A
even cut-parity channel retains a cosine shadow, the oriented odd
channel retains the signed sine, and compression between two
transport legs makes a
finite composition defect. The construction is a typed
representation of the classical metric connection, not a law
deriving Einstein gravity from a cut or a quantum spinor state.

## 1. Declared operator carrier and the transport map

Use real matrices and a central bookkeeping imaginary unit
\(\mathrm i\) only when forming H147's complex phase:

\[
 R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 K=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 R^2=-I,\quad K^2=I,\quad KR=-RK.
                                                   \tag{H151.1}
\]

The noncentral matrix \(R\) is **not** the central scalar
\(\mathrm iI\). For a real transverse vector \(v=(v_1,v_2)\),
define its faithful, self-transpose operator representation

\[
 E(v)=v_1K+v_2RK,\qquad E(v)^2=|v|^2I.
                                                   \tag{H151.2}
\]

For an angle \(\beta\), put
\(U(\beta)=e^{\beta R}=\cos\beta\,I+\sin\beta\,R\).
Direct multiplication yields

\[
 \boxed{U(\beta)E(v)U(\beta)^{-1}
   =E\bigl(\operatorname{Rot}(2\beta)v\bigr).}
                                                   \tag{H151.3}
\]

This is a selected \(\operatorname{Spin}(2)\to SO(2)\)
double-cover representation. The real trigonometric coefficients
are admitted through the usual analytic completion of the
finite matrix algebra; no claim is made that arbitrary real
angles are native exact rational cut scalars.
For the stated **Euclidean transverse vector** convention,
\(K\) and \(RK\) are declared Clifford grade-one and \(R\)
grade-two. This is distinct from N01's later **cut parity**
under \(J_{\rm cut}=K\), in which \(K\) is even and \(RK\) odd.
The Clifford grading is extra typing on the matrix algebra.

Let \(\omega\) be H149's actual vacuum Levi-Civita frame form.
For a path \(j\to i\) in that metric's \((t,x)\) base, define

\[
 \boxed{U_{i\leftarrow j}
       =\exp\!\left(-\frac R2\int_{j\to i}\omega\right).}
                                                   \tag{H151.4}
\]

By H151.3, \(\operatorname{Ad}_{U_{i\leftarrow j}}E(v)\)
represents exactly the physical transverse Levi-Civita
parallel transport \(v\mapsto\operatorname{Rot}(-\int\omega)v\).
For H149's oriented rectangle, \(\oint\omega=-3/10\), so

\[
 U_C=e^{(3/20)R},\qquad
 \operatorname{Ad}_{U_C}E(v)
       =E\bigl(\operatorname{Rot}(3/10)v\bigr),
 \qquad \zeta_C=e^{3\mathrm i/10}.
                                                   \tag{H151.5}
\]

The last scalar is exactly H149/H147's phase convention.

## 2. H151-T1: even and odd readings reconstruct the signed relation

Take the admitted cut involution \(J_{\rm cut}=K\); it is
distinct from the spin generator \(R\). On \(T=E(v)\), the
cut grading is

\[
 \boxed{T_{\rm even}=\frac{T+KTK}{2}=v_1K,
 \qquad T_{\rm odd}=\frac{T-KTK}{2}=v_2RK.}
                                                   \tag{H151.6}
\]

The two linear readings

\[
 X(T)=\tfrac12\operatorname{tr}(KT)=v_1,\qquad
 Y(T)=\tfrac12\operatorname{tr}(RKT)=v_2
                                                   \tag{H151.7}
\]

have identity Gram matrix on the declared real plane
\(\operatorname{span}\{K,RK\}\) with positive pairing
\(\langle S,T\rangle=\operatorname{tr}(ST)/2\). Applied to
\(\operatorname{Ad}_{U_C}K\), they return
\((X,Y)=(\cos(3/10),\sin(3/10))\), the oriented phase
\(X+\mathrm iY\). Each one-channel reading alone loses the
complementary coordinate. Equivalently set
\(P_K=(I+K)/2\), \(P_{RK}=(I+RK)/2\); since \(T\) is
traceless, \(X(T)=\operatorname{tr}(P_KT)\) and
\(Y(T)=\operatorname{tr}(P_{RK}T)\). These are two different
noncommuting **axis projections** used as signed operator
coordinates, not probabilities of one unprepared quantum state.
The odd trace is a cross-sector reading relative to \(K\);
it is **not** the diagonal \(Q U Q\) in Section 3, which also
returns a cosine. This gives a precise model of
complementary information without asserting simultaneous
physical measurement or universal orthogonality of all cuts.
Under independently changed local frames the declared \(K,RK\)
axes must be co-rotated with their endpoint frames and the
transport transformed as in H147.2. Keeping one fixed coordinate
cut at separately rotated events would recreate H147's
spurious naive phase.

The trace also types H147's general event-pair phase. Put
\(V_i=E(v_i)\),
\(W_j=\operatorname{Ad}_{U_{i\leftarrow j}}E(v_j)\).
For nonzero endpoint vectors,

\[
 \boxed{\chi_{ij}
 =\frac{\operatorname{tr}(V_iW_j)
       +\mathrm i\operatorname{tr}(RV_iW_j)}
       {2|v_i||v_j|}.}                          \tag{H151.8}
\]

Indeed \(E(v)E(w)=(v\cdot w)I-\det(v,w)R\), so the two traces
give dot and oriented wedge with the correct signs. The endpoint
vectors may be H145/H146's source-selected vectors **in their
own admitted sector**, or arbitrary nonzero geometric test
vectors on H149's vacuum chart. No common Maxwell source
development with H149 has yet been constructed.

## 3. H151-T2: on-shell two-leg cut-composition defect

Take the projector onto the positive \(K\) face,
\(P=(I+K)/2\), \(Q=I-P\). For any two spin rotations
\(U(\beta),U(\gamma)\), the compression \(\Phi_P(T)=PTP\)
obeys the exact N06-type identity

\[
 \boxed{\Phi_P(U(\beta)U(\gamma))
 -\Phi_P(U(\beta))\Phi_P(U(\gamma))
 =PU(\beta)QU(\gamma)P
 =-\sin\beta\sin\gamma\,P.}               \tag{H151.9}
\]

H149's rectangle has two nonzero spin legs: the right vertical
edge \(t=2,x:0\to1\) integrates \(\omega=+1/5\) and has
\(\beta=-1/10\); the left edge
\(t=1,x:1\to0\) integrates \(\omega=-1/2\) and has
\(\gamma=+1/4\). The horizontal edges have zero spin. Hence
their uncut composition has angle \(\beta+\gamma=3/20\),
whereas cutting after each nonzero leg loses exactly

\[
 \boxed{PU(-1/10)QU(1/4)P
   =\sin(1/10)\sin(1/4)\,P>0.}            \tag{H151.10}
\]

This is a finite returned contribution in a **declared cut
representation of an on-shell classical GR loop**. It can be
bounded by rational sine Taylor enclosures and is not assigned
an independent universal gravitational energy or mass.
The two-leg defect in H151.9 is signed in general; the positive
value in H151.10 follows from these particular opposite leg angles.
N06's positive square is the special reversed-path case.

A necessary negative control separates this cut return from
physical curvature. On a **flat connection**, take two inverse
frame rotations \(U(\beta)U(-\beta)=I\). The uncut loop is the
identity, but applying \(\Phi_P\) between the rotations leaves
\(\sin^2\beta\,P\) as the composition defect. Therefore a
nonzero cut-compression return by itself does **not** imply a
nonzero Riemann tensor. The H149 metric and its independently
verified curvature are essential to the on-shell example.

## 4. H151-T3: the spin-sign and winding boundary

For every operator \(T\),
\(\operatorname{Ad}_{U}T=\operatorname{Ad}_{-U}T\).
Consequently no combination of readings of the form
\(L(\operatorname{Ad}_U T)\) can distinguish the two spin lifts
\(U\) and \(-U\). The two cuts in H151.7 reconstruct the
oriented **SO(2) phase modulo \(2\pi\)**, not a spin sign or
an unwrapped winding number. H149's smooth connection and
specified path independently fix the lift \(e^{3R/20}\);
endpoint cuts alone cannot supply that history. H148's
unit-phase circle with nonzero local curvature gives a separate
geometric aliasing control.

This theorem uses standard Clifford/Spin(2) matrix algebra to
represent a specified **classical** connection. It does not
derive a physical cut from the metric, establish that native
commutator curvature equals Riemann curvature, construct an
apparatus, or alter H139's quantum matter cocycle. Its positive
cut-return expression cannot be inserted as a quantum anomaly
counterterm without a new common-domain generator and full
bracket audit. [Source map](SOURCE_MAP.md).

## 5. H151-T4: typed curvature arrow for the supplied metric

There is also a direct connection-calculus adapter, with its
module declared. On \(C^\infty(U)\otimes M_2(\mathbb R)\), use
the **commuting** coordinate derivatives \(\partial_t,\partial_x\)
of H149's base and restrict to the real self-transpose module
\(\mathcal W=\operatorname{span}_{C^\infty(U,\mathbb R)}
\{K,RK\}\) of smooth real two-plane sections. Put

\[
 A_\mu=\tfrac12\omega_\mu R,\qquad
 D_\mu T=\partial_\mu T+[A_\mu,T].
                                                   \tag{H151.11}
\]

Then \([R/2,E(v)]=E(Jv)\), and the exact commutator reads

\[
 \boxed{[D_t,D_x]T
   =\left[\frac{(d\omega)_{tx}}{2}R,T\right],
 \qquad [D_t,D_x]E(v)
   =E\bigl((d\omega)_{tx}Jv\bigr).}
                                                   \tag{H151.12}
\]

For the H149 vacuum at \((t,x)=(1,0)\),
\((d\omega)_{tx}=-1/2\). The spin coefficient is
\(-R/4\) and its vector action is \(-J/2\), matching
H149's ambient transverse Riemann component in its orthonormal
frame. This specializes EMK-C1's commuting-direction
connection formula and chooses an **adjoint module**; it is not
EMK-C1's left-regular module or its inner-generator
\(\delta_R,\delta_K\) frame. Both the base derivatives and
\(A_\mu\) were pulled back from the already specified classical
metric, so this arrow does not select a metric from native
operators.
