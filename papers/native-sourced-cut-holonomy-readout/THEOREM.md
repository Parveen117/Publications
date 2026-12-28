# QG-H159 — A sourced cut reading of the Maxwell polarization loop

10 December 2026. H155 constructs a local analytic Einstein–Maxwell
family with fixed incoming gravitational geometry and null energy
profiles, while one incident Maxwell polarization rotates at rate
\(\lambda\). Its marked transverse loop changes with that rate.
Here the **declared H151 real two-by-two cut representation** reads
that sourced classical transport. The oriented odd trace preserves
the sign of the leading response. A single compression between two
half-loop transports returns a positive composition term, with a
flat-connection negative control. These are exact operator identities
and controlled small-square asymptotics; they neither select a
physical cut instrument nor quantize Einstein–Maxwell theory.

## 1. Typed sourced transport and spin lift

Retain H155's calibrated null coordinates \((u,v)\), oriented
transverse basis \((x,y)\), fixed \(p,r>0\), and sufficiently small
interaction square \(D_s=[s,2s]^2\). In its positive transverse
metric \(G\), let \(\Omega=\omega J\) be the oriented
Gram–Schmidt Levi-Civita connection. H155 proves

\[
 (d\omega)_{uv}=-p^2r^2\lambda u^2v+O(d^4),
 \quad d=|u|+|v|,\qquad
 \theta_\lambda(s):=-\oint_{\partial D_s}\omega
 =\frac72p^2r^2\lambda s^5+O(s^6).          \tag{H159.1}
\]

The remainder is for fixed incident data and fixed \(\lambda\).
Use H151's real matrices

\[
 R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 K=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 E(a,b)=aK+bRK,\qquad P=\frac{I+K}{2},\quad Q=I-P.
                                                        \tag{H159.2}
\]

H155's vector-plane generator \(J\) has the same displayed
matrix entries as \(R\); their roles are distinguished by
the vector and operator modules.

The spin lift along a path \(j\to i\) is the specified smooth
branch \(U_{i\leftarrow j}=\exp[-R\int_{j\to i}\omega/2]\).
For the positive square boundary,

\[
 \boxed{U_C=\exp\!\left(\frac{\theta_\lambda(s)}2R\right),
 \quad \operatorname{Ad}_{U_C}E(w)
 =E(\operatorname{Rot}(\theta_\lambda(s))w),
 \quad \zeta_C=e^{i\theta_\lambda(s)}.}       \tag{H159.3}
\]

The central \(i\) in \(\zeta_C\) is not the noncentral
matrix \(R\). The half-angle is required: conjugation by
\(e^{\beta R}\) rotates a real transverse vector by \(2\beta\).
On the declared module of smooth \(E(w)\) sections, put
\(D_\mu T=\partial_\mu T+[\omega_\mu R/2,T]\).
Because the base coordinate derivatives commute and
\([R/2,E(w)]=E(Jw)\), its typed curvature arrow is

\[
 [D_u,D_v]E(w)=E\bigl((d\omega)_{uv}Jw\bigr)
 =-p^2r^2\lambda u^2v\,E(Jw)+O(d^4).
                                                        \tag{H159.3a}
\]

This is H151's **adjoint connection module** supplied with
H155's classical metric connection, not an independent
quantum-constraint commutator.

The same Maxwell field supplies H147's endpoint vectors. H155
sets \(f=\alpha_u\) for \(\mathcal F=d(\alpha_a dX^a)\);
the metric dual \(w_i=G_i^{-1}f_i\) is nonzero at every small
square vertex. With \(V_i=E(w_i)\), H151's trace identity reads

\[
 \chi_{ij}=\frac{\operatorname{tr}
    (V_i\operatorname{Ad}_{U_{i\leftarrow j}}V_j)
  +i\operatorname{tr}
    (RV_i\operatorname{Ad}_{U_{i\leftarrow j}}V_j)}
  {2|w_i||w_j|}.                                  \tag{H159.4}
\]

Number the square vertices \(p_0=(s,s)\), \(p_1=(2s,s)\),
\(p_2=(2s,2s)\), \(p_3=(s,2s)\). The four factors
\(\chi_{p_1p_0}\chi_{p_2p_1}\chi_{p_3p_2}\chi_{p_0p_3}\)
cancel each normalized endpoint vector and equal \(\zeta_C\).
Individual pair phases still retain source direction: on the
incoming \(v=0\) characteristic H155 gives exactly
\(\chi_{u_1,u_0}=e^{-i\lambda(u_1-u_0)}\).
The loop, by itself, retains transport rather than a list of
endpoint polarization angles.

## 2. H159-T1: complementary trace response and sign

Apply the two H151 cut-coordinate readings to
\(T_C=\operatorname{Ad}_{U_C}K\):

\[
 \boxed{X_C=\tfrac12\operatorname{tr}(KT_C)
    =\cos\theta_\lambda(s)
    =1-\frac{49}{8}p^4r^4\lambda^2s^{10}+O(s^{11}),}
                                                        \tag{H159.5}
\]
\[
 \boxed{Y_C=\tfrac12\operatorname{tr}(RKT_C)
    =\sin\theta_\lambda(s)
    =\frac72p^2r^2\lambda s^5+O(s^6).}      \tag{H159.6}
\]

Relative to the declared \(K\) involution, \(X_C\) is the
even cut-parity coordinate and \(Y_C\) the **oriented odd**
coordinate. For each fixed nonzero \(\lambda\), \(Y_C\) has
its sign for all sufficiently small \(s>0\); the leading even
departure is quadratic and sign blind. H155's reflection
\(\lambda\mapsto-\lambda\) conjugates the exact SO(2) phase,
so \(X_C\) is even and \(Y_C\) odd in \(\lambda\) exactly,
with the marked orientation retained. A reversed orientation
reverses the odd sign.

## 3. H159-T2: one cut between two sourced half loops

Fix the **same marked positive Gram–Schmidt frame** throughout
the small square. Its transverse metric jets from H155.6 imply

\[
 G_{xy}=-pr\lambda u^2v+O(d^4),\quad
 G_{xx}=1+O(d^2),\quad \sqrt{\det G}=1+O(d^2),
 \quad
 \omega=\frac{G_{xx}}{2\sqrt{\det G}}
        d\!\left(\frac{G_{xy}}{G_{xx}}\right)
 =-\frac{pr\lambda}{2}d(u^2v)+O(d^3).       \tag{H159.7}
\]

The final remainder is a one-form whose coefficients are
\(O(d^3)\). Split the boundary into the ordered arcs
\(A:p_0\to p_1\to p_2\) and
\(B:p_2\to p_3\to p_0\). Their spin angles are

\[
 \beta_A=-\tfrac12\int_A\omega
     =\frac74pr\lambda s^3+O(s^4),\qquad
 \beta_B=-\tfrac12\int_B\omega
     =-\frac74pr\lambda s^3+O(s^4),
 \qquad \beta_A+\beta_B=\tfrac12\theta_\lambda(s).
                                                        \tag{H159.8}
\]

The \(s^3\) terms cancel in the uncut loop; the first
gauge-invariant loop angle occurs at \(s^5\) in H159.1.
Place exactly one declared \(P\)-face compression between
\(U_A=e^{\beta_A R}\) and \(U_B=e^{\beta_B R}\). H151.9 gives
the exact algebraic defect

\[
 \boxed{\Phi_P(U_BU_A)
   -\Phi_P(U_B)\Phi_P(U_A)
   =PU_BQU_AP
   =-\sin\beta_B\sin\beta_A\,P
   =\left(\frac{49}{16}p^2r^2\lambda^2s^6
                  +O(s^7)\right)P,}
 \qquad \Phi_P(T)=PTP.                          \tag{H159.9}
\]

For fixed \(\lambda\ne0\) the coefficient is strictly
positive for sufficiently small \(s\). It is even under
\(\lambda\mapsto-\lambda\), so this return alone loses the
source orientation. Its leading \(s^6\) contribution depends
on the two arc angles and the declared cut frame; it is not
itself the H155 curvature flux. For comparison, compression
between the **whole loop** and its inverse has the exact
return
\(PU_CQU_C^{-1}P=\sin^2(\theta_\lambda/2)P
=(49/16)p^4r^4\lambda^2s^{10}P+O(s^{11})\).

## 4. Controls and scope

For \(\lambda=0\), H155's uniqueness/reflection control has
diagonal \(G\) near the corner. In the stated Gram–Schmidt
frame \(\omega=0\) **exactly**: \(U_C=I\),
\((X_C,Y_C)=(1,0)\), and both returns in Section 3 vanish.
The incoming Maxwell amplitudes \(p,r>0\) and their Ricci
sources remain active. Thus a nonzero selected loop is not
forced by matter energy alone.

There is also a flat negative control for the compressed
return: on a simply connected patch take a pure-gauge
connection \(\omega=d\varphi\) with the two arc spin angles
\(\beta,-\beta\). Its uncut loop is \(I\), while
\(PU(\beta)QU(-\beta)P=\sin^2\beta\,P\).
The order-\(s^6\) number in H159.9 can therefore occur with
zero curvature in another cut/frame arrangement. The physical
evidence for H155's source-conditioned curvature is its full
Einstein–Maxwell development, its fixed incoming geometry
comparison, and the nonzero H147 loop, not compression alone.

Finally, \(\operatorname{Ad}_{U}=\operatorname{Ad}_{-U}\).
The two trace coordinates reconstruct the oriented SO(2)
phase only modulo \(2\pi\). No adjoint cut reading determines
the central spin sign or an unwrapped winding. The smooth
small-loop connection and chosen path specify the branch
\(U_C\to I\) as \(s\downarrow0\); that history is an input,
not a recovered cut datum. H159 leaves native metric selection,
an operational cut, H145 packet matching, generic refoliation,
and H139/H140's joint quantum domain and anomaly gates open.
[Sources and audit](SOURCE_MAP.md).
