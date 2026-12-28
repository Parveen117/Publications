# QG-H213 — Isometric refinement on the full positive Fourier metric chart

The Gaussian embedding of free Maxwell modes in [H209](../native-spectral-maxwell-bracket-tail/THEOREM.md) relies on the unconstrained range of their configuration coordinates. For the coupled transverse Einstein–Maxwell chart, pointwise positivity restricts each newly added metric harmonic by the old geometry. This chapter constructs normalized conditional embeddings for that chart, proves exact covariance under global spatial translation, and computes the correction for quadratic canonical momenta. The embeddings choose a regulator state for each added shell.

## 1. The positive chart has shrinking geometric fibers

Use [H196](../native-full-transverse-spectral-spin-constraint-gate/THEOREM.md)'s real orthonormal basis on the marked \(2\pi\)-circle and extend it through harmonic \(K\ge1\). The configuration coordinates are the four metric fields \(A,G_{11},G_{12},G_{22}\) and the two Maxwell potentials. Write \(Q_K\subset\mathbb R^{6(2K+1)}\) for the open region with \(A(x)>0, G(x)>0\) everywhere, \(\mathcal H_K=L^2(Q_K,dq)\), and \(\mathcal D_K=C_c^\infty(Q_K)\). Splitting the coefficients in \(Q_{K+1}\) as \((q,z,y)\) leaves eight real new metric coefficients \(z\) and four new Maxwell coefficients \(y\). Set \(k=K+1\). The added harmonic of each field is \((z_c\cos kx+z_s\sin kx)/\sqrt\pi\) or its Maxwell counterpart. All new metric components change sign under \(x\mapsto x+\pi/k\).

There is no fixed nonzero Lebesgue-\(L^2\) spectator \(g(z,y)\) for which extension by \(\psi(q)g(z,y)\), restricted to \(Q_{K+1}\) and taken zero outside \(q\in Q_K\), is an isometry on all of \(\mathcal H_K\). For \(\epsilon>0\), the low chart contains nonempty open sets with \(0<A<2\epsilon\) and \(0<G<2\epsilon I\) everywhere, around the constant geometry \(A=\epsilon,G=\epsilon I\). At any such low datum, positivity at \(x\) and \(x+\pi/k\) forces
\[
 |A_>(x)|<2\epsilon,\qquad -2\epsilon I<G_>(x)<2\epsilon I.
\]
Integrating \(|A_>|^2+\|G_>\|_F^2\) gives \(\|z\|^2\le24\pi\epsilon^2\) by orthonormality (the symmetric off-diagonal entry occurs twice in the integral). For any normalized \(\psi\) supported in that open set, the squared norm after the proposed fixed embedding is at most
\[
 \int_{\|z\|\le\sqrt{24\pi}\epsilon}|g(z,y)|^2\,dz\,dy\longrightarrow0.
                                                               \tag{1}
\]
Absolute continuity of integration gives the limit, including for non-product \(g\). This obstruction concerns fixed independent spectators in these additive coefficient coordinates.

## 2. An explicit safe width

A smooth, translation-invariant lower bound can be chosen directly from the low geometry. Write a bar for circle mean and set
\[
 h=(\bar A^2+\operatorname{tr}(\bar G^2))^{1/2}>0,\qquad
 \mathcal A=A/h,\quad \mathcal G=G/h .
\]
For a normalized metric component \(f\) define \(E(f)=\sum_{m=1}^K m^2(f_{m,c}^2+f_{m,s}^2)\), using its real orthonormal coefficients. Put
\[
 E=E(\mathcal A)+E(\mathcal G_{11})+2E(\mathcal G_{12})+E(\mathcal G_{22}),
 \quad B=1+K E/\pi,\quad
 I=1+\int_0^{2\pi}(\mathcal A^{-2}+\operatorname{tr}\mathcal G^{-2})\,dx,
 \quad \delta(q)=\frac{h}{4BI}.                                \tag{2}
\]
All quantities are smooth on the open positive chart. On a neighborhood of any positive datum the normalized eigenvalues stay bounded away from zero, justifying differentiation of the circle integral. Translations rotate each sine/cosine pair orthogonally, preserve the means and leave (2) invariant. A common positive multiplication of all four low metric fields multiplies \(\delta\) by that factor. The Maxwell coordinates do not enter (2).

Let \(m_*=\min_x\min(\mathcal A,\lambda_{\min}\mathcal G)\). By Cauchy–Schwarz on the Fourier coefficients, \(\sup_x(|\mathcal A'|^2+\|\mathcal G'\|_F^2)^{1/2}\le\sqrt{KE/\pi}\le B\). The smallest eigenvalue is Lipschitz with the same bound by the Rayleigh quotient. If \(m_*\le1\), on the arc of radius \(m_*/B\le1\) around a minimizing point the minimizing scalar branch is at most \(2m_*\). Its inverse square is bounded above by the integrand in (2). Consequently \(I\ge1/(2 B m_*)\). For \(m_*>1\) the inequality \(m_*\ge1/(2BI)\) holds as well. Thus
\[
 \min_x\min(A,\lambda_{\min} G)\ \ge\ 2\delta(q)>0 .          \tag{3}
\]
For the new harmonic \(\sup|A_>|\le\|z\|/\sqrt\pi\) and \(\sup\|G_>\|_{\rm op}\le\sqrt{2/\pi}\|z\|\). Hence every \(\|z\|\le\delta(q)\) is admissible and the new metric has smallest scalar or matrix margin at least \(\delta(q)\). For the constant test geometry \(A=\epsilon,G=\epsilon I\), the exact width is \(\sqrt3\epsilon/[4(1+18\pi)]\).

## 3. Isometric refinements and the translation generator

Choose any fixed real, normalized radial \(b\in C_c^\infty(B_1(\mathbb R^8))\) and \(c\in C_c^\infty(\mathbb R^4)\) with \(c\) also real, normalized and radial. For example, normalized versions of \(\exp[-1/(1-\|w\|^2/R^2)]\) on \(\|w\|<R\), extended by zero, work for \(R=1/2\). At each stage choose the conditional isometry
\[
 (V_K\psi)(q,z,y)=\psi(q)\,\delta(q)^{-4} b(z/\delta(q))c(y)
        \quad(q\in Q_K),                                       \tag{4}
\]
with zero extension when the low projection is outside \(Q_K\). The variables in a section of its support are admissible by (3). Changing variables \(z=\delta(q)w\) and using Fubini gives \(V_K^*V_K=I\). For \(\psi\in\mathcal D_K\), the low support is compact in \(Q_K\), the width is bounded above and away from zero there, and the new support is compact in the interior by (3). Smoothness and zero extension then give \(V_K\mathcal D_K\subset\mathcal D_{K+1}\).

Let \(U_K(s)\psi(q)=\psi(T_{-s}q)\) be H196's exact unitary translation of all modes. Translation of the new harmonic is orthogonal on both \(z,y\). Radiality, (2), and preservation of \(Q_K\) give
\[
 U_{K+1}(s)V_K=V_K U_K(s),\qquad
 \widehat D_{0,K+1}V_K\psi=V_K\widehat D_{0,K}\psi
 \quad (\psi\in\mathcal D_K).                                 \tag{5}
\]
The second identity follows by differentiating the first on this test space. Composing (4) defines a Hilbert inductive limit with a strongly continuous unitary circle translation. Strong continuity holds on each embedded stage and extends from the dense union by unitarity. The images of the \(\mathcal D_K\) form a dense translation-invariant test space there. The width and spectator choices are added regulator data. The construction preserves the global shift for the full positive geometry and matter configurations.

## 4. Compression of canonical kinetic readings

Write \(d=8\), \(D_b=(w\cdot\nabla_w+d/2)b\), \(c_b=\|D_b\|_2^2\), and \(h_i=\partial_{q_i}\log\delta\). For any old real canonical momentum \(p_i=-i\hbar\partial_{q_i}\), its coefficient agrees at the two stages (the momentum for \(G_{12}\) is \(2P^{12}\)). Integration by parts gives \(\langle b,D_b\rangle=0\). Also \(c_b>0\), since \(D_b=0\) would require \(r^{d/2}b(r\theta)\) to be constant for positive \(r\) and compact support forces that constant to vanish. Differentiating (4) at fixed \(z,y\) gives the orthogonal decomposition into the old momentum applied to \(\psi\) and \(i\hbar h_i\psi\,\delta^{-d/2}D_b(z/\delta)c(y)\). Thus on \(\mathcal D_K\), as forms with test functions \(\psi,\phi\),
\[
 \begin{aligned}
 V_K^*p_i V_K &=p_i,\\
 \langle p_i V_K\psi,p_j V_K\phi\rangle
   &=\langle p_i\psi,p_j\phi\rangle
    +\hbar^2c_b\int_{Q_K}\overline\psi\, h_i h_j\,\phi\,dq .
 \end{aligned}                                                    \tag{6}
\]
The matrix correction is positive semidefinite of rank one at every interior point. Its vector \(d\log\delta\) has contraction one with the common metric scaling vector, by homogeneity of (2), and has zero components along the old Maxwell coordinates. A nonzero value does not indicate breaking of (5), since the translation vector is tangent to the width's level sets.

On the new geometric coordinates \(p_{z_i}=-i\hbar\partial_{z_i}\), radiality gives
\[
 \langle p_{z_i} V_K\psi,p_{z_j}V_K\phi\rangle
 =\frac{\hbar^2\|\nabla b\|_2^2}{8}\,\delta_{ij}
    \int_{Q_K}\overline\psi\,\delta(q)^{-2}\phi\,dq .             \tag{7}
\]
There is a kinematic lower bound even for other normalized, compactly supported smooth conditional spectators on an admissible section. If the low metric obeys the upper bounds in section 1, positivity forces \(|z_{A,c}|<2\sqrt\pi\epsilon\), by the exact amplitude of the added \(A\) harmonic. For a normalized section, integration by parts gives \(1\le2\|z_{A,c}g\|\,\|\partial_{z_{A,c}}g\|\). Its new momentum square thus has expectation at least \(\hbar^2/(16\pi\epsilon^2)\). Equation (7) has this inverse-square scaling on a uniformly small constant geometry.

Equations (6)–(7) concern canonical derivative forms. H196's full Hamiltonian has variable, indefinite coupled coefficients and derivatives in the new variables. The following test isolates one principal coefficient of that complete operator.

## 5. The coupled Hamiltonian fails exact refinement at unit lapse

Use H196.6's divergence ordering on the full coupled chart. In the quadratic form of \(V_K^*\widehat H_{K+1}[1]V_K\), the coefficient of \(\hbar^2\overline{\partial_i\psi}\,\partial_j\phi\) for **two old coordinates** is the conditional average of the old-index block \(C^{ij}_{K+1}(q,z,y)\) of the principal tensor. Indeed both derivatives must land on old test functions to contribute at that order. Derivatives of the spectator and all new-coordinate derivatives contribute at lower old differential order. Here \(C^{ij}\) denotes the coefficient of \(p_i p_j\) in the classical Hamiltonian, with its factor \(1/2\) included.

At the old constant metric \(A=1,G=I_2\), use the trace \(T\) of the two diagonal coefficients for the **old constant Maxwell momenta**, one per polarization. Their normalized basis function is \((2\pi)^{-1/2}\). H170.5 gives \(T_K=e^2\). In the new chart write \(A_+=1+A_>,G_+=I+G_>\) and let \(\mathbb E\) average against the squared normalized spectator in (4) at this low datum. With \(\langle\cdot\rangle_x=(2\pi)^{-1}\int_0^{2\pi}\cdot\,dx\), define the relative principal-coefficient discrepancy
\[
 B_{\rm kin}=\frac{T_{\rm comp}}{e^2}-1,\qquad
 \frac{T_{\rm comp}}{e^2}
   =\mathbb E\left\langle
    \frac{\operatorname{tr}G_+}{2\sqrt{\det G_+}}\,A_+^{-1/2}
    \right\rangle_x .                                             \tag{8}
\]
At this order the gravitational kinetic coefficients carry different momentum indices and the magnetic and curvature potentials contain no Maxwell momenta.

For every positive \(G_+\), the two-eigenvalue arithmetic–geometric mean inequality gives \(\operatorname{tr}G_+/(2\sqrt{\det G_+})\ge1\). Write \(A_>=r\cos(kx-\theta)\), so \(r^2=(z_{A,c}^2+z_{A,s}^2)/\pi\) and positivity implies \(r<1\). For each such harmonic the binomial series converges uniformly in \(x\). Averaging its even powers gives
\[
 \langle(1+r\cos(kx-\theta))^{-1/2}\rangle_x
 =\sum_{m\ge0}\frac{\binom{4m}{2m}\binom{2m}{m}}{4^{3m}}r^{2m}
 \ge 1+\frac{3r^2}{16}.
\]
The coefficient \(3/16\) is the exact local quadratic coefficient of this longitudinal harmonic average as \(r\to0\). The transverse shape may add a positive contribution to (8). Therefore
\[
 \boxed{\ B_{\rm kin}\ \ge\ \frac{3}{16\pi}\mathbb E|z_A|^2>0,\qquad
 B_{\rm kin}\;\mathbb E(p_{z_{A,c}}^2+p_{z_{A,s}}^2)
           \ \ge\ \frac{3\hbar^2}{16\pi}\ }.                     \tag{9}
\]
Here the momentum expectation means the positive canonical derivative form on the conditional spectator. For the second bound, integration by parts of the two-coordinate divergence \(\operatorname{div}_{z_A}(z_A|g|^2)\) yields \(\||z_A|g\|\,\|\nabla_{z_A}g\|\ge1\) for each normalized section \(g\) in (4). Strictness in the first bound follows from the nonzero normalized Lebesgue spectator having positive mass away from the codimension-two plane \(z_A=0\). In particular the radial choice has \(\mathbb E|z_A|^2=\delta(q)^2\int |w|^2|b(w)|^2\,dw/4\).

The principal coefficient averages are smooth near this old metric by (2)–(4), rescaling \(z=\delta(q)w\) and integration on compact support in the positive cone. The strict discrepancy persists on an open set. Thus the compressed second-order principal tensor differs from that of \(\widehat H_K[1]\), and \(\widehat H_{K+1}[1] V_K=V_K\widehat H_K[1]\) fails on the compact smooth test domain. Adding a scalar, a multiplication potential or any lower differential order term to the operators cannot correct this principal mismatch. Equation (9) bounds a specific Maxwell coefficient and canonical shell reading. Neither the sign of the complete Hamiltonian difference nor a physical gravitational energy bound follows. Changes to principal kinetic terms, the choice of chart, or the embedding require their own analysis. Local coupled quantum closure, native interaction and physical states remain open.

[Sources and verification](SOURCE_MAP.md)
