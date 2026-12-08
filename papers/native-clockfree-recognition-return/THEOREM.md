# QG-H80 — Clock-free recognition, finite quantum balance, and returning radial channels

8 December 2026. H79 supplies a nonstationary, zero-integrated-constraint state in H62's translation-projected TT/volume model. This packet tests whether a **finite relation of cut-path channels** can carry its balance and changes without taking time as primitive. It then asks what a radius observer must retain to predict future readings and exactly where the finite physical compression fails. The native algebra, the positive two-shell Hilbert chart, and the local gravitational constraints are different types; their adapters are displayed rather than silently identified.

## 1. An admitted full path carrier before the zero-reading

Use RKF N01's cut field \(C_\Sigma=R_\Sigma+\iota R_\Sigma\), \(\iota^2=-1\), \(\iota^\dagger=-\iota\), and its finite pair-groupoid path algebra \(A_2=\operatorname{Mat}_2(C_\Sigma)\). The indices 0 and 1 label source/target recognition channels and ordered arrows, not two primitive physical objects. In the exact rational subfield put

\[
q=\frac{3+4\iota}{5},\quad q^\dagger q=1,\qquad
U_q=\begin{pmatrix}1&0\\0&q\end{pmatrix},\quad
D=\begin{pmatrix}1&-1\\-1&3\end{pmatrix},\quad
G=\begin{pmatrix}2&0\\0&6\end{pmatrix},\quad
T=\begin{pmatrix}1&1\\1&3\end{pmatrix}.                  \tag{H80.1}
\]

An ordered word of \(n\) turns is \(U_q^n\), with \(U_q^nU_q^m=U_q^{n+m}\) for nonnegative integers. This **order**, not a clock duration or a limit, defines the native action. Here \(D+T=G\), \([U_q,G]=0\), and the signed balance operator \(B=-G+D+T\) is identically zero. With the admitted cut \(J=\operatorname{diag}(1,-1)\), the diagonal and off-diagonal parts have even and odd grades respectively; the off-diagonal parts of \(D\) and \(T\) cancel in \(B\), yet neither reading has to stay fixed under \(U_q\).

To obey the full-carrier/zero-specialization contract without calling the two-by-two face all of lambda space, choose a typed event set \(E\) and the *separately admitted algebraic lift* of RKF PG14,

\[
\mathcal B=C_\Sigma\langle z_e,z_e^*:e\in E\rangle,
\quad A_\lambda=\mathcal B\otimes_{C_\Sigma}A_2,
\quad \pi_{0,A}=\epsilon\otimes\mathrm{id}_{A_2},
\quad \epsilon(z_e)=\epsilon(z_e^*)=0.                       \tag{H80.2}
\]

Only finite words occur; dagger reverses their order and path arrows. The \(z_e\) labels carry declared event types, without yet furnishing event-to-event physical transitions. Let \(\mathcal H\) be a set of source-bearing finite histories with their complementary and ordered event labels. On the finite-support module \(M_\lambda=\bigoplus_{h\in\mathcal H}\mathcal B^2\), the declared algebra-valued pairing is \(\langle v,w\rangle_\lambda=\sum_{h,j}v_{hj}^*w_{hj}\); specialization applies \(\epsilon\) coordinatewise and **retains** every history label \(h\), so \(\epsilon\langle v,w\rangle_\lambda=\langle\pi_{0,M}v,\pi_{0,M}w\rangle_0\). It is algebraically nondegenerate, but no physical positivity is asserted here. Constant lifts \(U_\lambda=1\otimes U_q\), \(D_\lambda=1\otimes D\), \(T_\lambda=1\otimes T\), \(G_\lambda=1\otimes G\) act within each history summand and on all finite words; for every \(X\in A_\lambda\) and finite \(n\),

\[
\pi_{0,A}(U_\lambda^nX(U_\lambda^\dagger)^n)
 =U_q^n\pi_{0,A}(X)(U_q^\dagger)^n,
\quad \pi_{0,A}(-G_\lambda+D_\lambda+T_\lambda)=B=0.     \tag{H80.3}
\]

The first equality follows because \(\epsilon\) is a dagger algebra homomorphism. It is a genuine domain and composition compatibility for this **chosen constant lift**, while the event residues and source labels remain available before specialization. It does not derive \(q,D,T,G\), physical pressure, an Einstein action, or full EMK dynamics from primitive cuts. A nonconstant gravitational event/return action is still required.

## 2. H80-T1: active zero under finite composition

Only now choose the positive representation \(\iota\mapsto i\) and a normalized two-channel density matrix \(\rho\ge0\), \(\operatorname{tr}\rho=1\). This positivity and trace are **physical-chart admissions**, not properties of the formal free residue algebra. The eigenvalues of both \(D\) and \(T\) are \(2\pm\sqrt2>0\), and \(G\ge2I\). For \(\rho_n=U_q^n\rho(U_q^\dagger)^n\), define \(d_n=\operatorname{tr}(\rho_nD)\), \(t_n=\operatorname{tr}(\rho_nT)\), \(g_n=\operatorname{tr}(\rho_nG)\). Exact finite multiplication gives

\[
\boxed{\operatorname{tr}(\rho_n B)=0,\quad
g_n=d_n+t_n=g_0\ge2,
\quad (d_m-d_n)=-(t_m-t_n)\quad(n,m\ge0).}                 \tag{H80.4}
\]

This is a *nonempty changing balance*: the zero is a relation among positive retained readings, and their separate values may change under an ordered arrow. It is an identity in the chosen model, with the matrices and action explicitly selected; it is not an independently selected universal gravitational law. A different unit rational phase also gives the identity and generally a different observation sequence.

## 3. H80-T2: exact two-shell physical adapter and its limits

Let H62's normalized radial Laguerre eigenvectors be \(\phi_j\), with \(h_2\phi_j=2\Omega(2j+1)\phi_j\), \(\Omega>0\). The **weighted physical** clock-branch sequences are first sent to ordinary radial oscillator amplitudes by H62's unitary \(J_{\rm rad}\); do not identify raw sequence coefficients with \(L^2\) amplitudes. Put \(x=\Omega r^2\) and \(P_2\) for the orthogonal projection onto \(\operatorname{span}\{\phi_0,\phi_1\}\). The Laguerre recurrence gives

\[
x\phi_j=(2j+1)\phi_j-(j+1)\phi_{j+1}-j\phi_{j-1},
\quad \phi_{-1}=0;\qquad
P_2xP_2=D,\quad
P_2(h_2/\Omega-x)P_2=T,\quad P_2(h_2/\Omega)P_2=G. \tag{H80.5}
\]

The expressions involving \(x\) and \(|\mathbf b|^2\) are rotation-invariant radial quadratic forms; the individual Cartesian operators need not descend through the compact translation projection. On this *selected* two-shell sector, H62's expanding-branch relational clock is \(e^{-i\tau\sqrt{h_2}}\). Discarding its unobservable common ray phase yields \(\operatorname{diag}(1,e^{-i\delta\tau})\), \(\delta=\sqrt{6\Omega}-\sqrt{2\Omega}>0\). Hence the exact adapter to the native turn \(U_q\) exists whenever

\[
e^{-i\delta\tau}=q;
\quad\text{for example }\tau=[2\pi-\arg(q)]/\delta>0.       \tag{H80.6}
\]

The angle and \(\tau\) are **later physical-clock calibration choices**; the primitive ordered word does not set seconds, \(\Omega\), or that clock. This is a dagger-preserving identification of the finite **corner** \(A_2\) with operators on \(P_2\mathcal H_{\rm rad}\), not a dagger homomorphism from every full radial observable under compression. For \(\rho=|(\phi_0+\phi_1)/\sqrt2\rangle\langle(\phi_0+\phi_1)/\sqrt2|\), H80.4 at the calibrated turn reproduces H79's \(V/\Omega=2-\cos(\delta\tau)\), \(K/\Omega=2+\cos(\delta\tau)\), \(S/\Omega=4\). H66's radial instrument can distinguish the corresponding changing radius laws. The separate volume-momentum signs \(P_{0,\pm}=\pm\sqrt{h_2}\) have identical same-slice radial statistics: the branch label is an additional retained recognition channel, not read from \(B=0\).

## 4. H80-T3: an exact future-complete observer count

For an arbitrary density matrix in the interior of the two-channel Bloch ball, write \(\rho=(I+x_b\sigma_x+y_b\sigma_y+z_b\sigma_z)/2\), where the subscript distinguishes \(x_b\) from the radial operator \(x\). If \(q^n=a_n+ib_n\), the sequence of radius readings is

\[
d_n=2-z_b-a_nx_b+b_ny_b.                                \tag{H80.7}
\]

For the declared rational phase, the coefficient rows of \(d_0,d_1,d_2\) on \((z_b,x_b,y_b)\) are

\[
\begin{pmatrix}-1&-1&0\\-1&-3/5&4/5\\-1&7/25&24/25\end{pmatrix},
\qquad\det=\frac{16}{25}\ne0.                             \tag{H80.8}
\]

Thus three consecutive radius expectations reconstruct the normalized density matrix and predict **every** finite future radius expectation, with no derivative and no primitive time. In RKF N03's finite-dimensional **linear observer** contract, the orbit of the one present-radius row has real rank three on trace-one states: exactly two additional independent real scalar channels beyond a single radius reading are necessary and sufficient for future-complete observation on the full open Bloch ball. This is a rank count, not a claim about bits, nonlinear encodings, or a restricted one-parameter preparation family. The balance scalar \(\operatorname{tr}\rho B=0\) by itself identifies no state. If the same radial action sequence is assigned to both clock sign branches, radius history alone is blind to their signs; signed normal-momentum or another orientation reading must be retained. A physically reversed branch clock is a distinct adapter and is not assumed to have the same time-labelled history.

## 5. H80-T4: the return lost by every finite radial cut

The finite phase action preserves \(P_2\mathcal H_{\rm rad}\), but the actual radius operator \(x\) does **not**: \(x\phi_1=-\phi_0+3\phi_1-2\phi_2\). By N06's path-compression identity,

\[
P_2x^2P_2-(P_2xP_2)^2
 =P_2x(I-P_2)xP_2=4|\phi_1\rangle\langle\phi_1|.          \tag{H80.9}
\]

For the equal two-shell superposition, the actual dimensionless second-radius moment exceeds the naively squared two-channel operator by 2. The complementary \(\phi_2\) path is therefore needed even while H80.4's first-moment balance and phase evolution close exactly.

This is a boundary law for **every** finite radial spectral cut. Let \(P_N\) retain \(\phi_0,\ldots,\phi_{N-1}\), \(N\ge1\). On their finite span all products below are defined, and the same recurrence shows that only the top vector exits under one action of \(x\), with amplitude \(-N\phi_N\). Hence

\[
\boxed{P_Nx^2P_N-(P_NxP_N)^2
 =P_Nx(I-P_N)xP_N
 =N^2|\phi_{N-1}\rangle\langle\phi_{N-1}|\ne0.}       \tag{H80.10}
\]

No finite \(P_N\) makes radius compression multiplicative even for its second moment. The missing channel is exactly located and has a positive return; it is not a second-moment anomaly of the full infinite radial oscillator. The physical high-shell return in (H80.10) is **not** automatically identical to H70–H76's missing Fourier canonical directions in local ADM brackets. Their common algebraic pattern is N06's \(P a Q b P\), and a source-derived intertwiner between those distinct complementary channels remains open.

## 6. H80-T5: when a "minimum" can move after a prime cycle

The user's proposed moving minimum has **two distinct exact meanings** in these sources: least observer memory for a specified future catalogue, and least positive reading for a specified physical sector. Neither is an absolute number independent of the source, admissible states and cut.

For the first meaning, conditionally assign a prime-order phase \(q_p=e^{2\pi i/p}\) to H80.1's phase arrow, keeping the readout \(D\) and positive representation, with \(p\) prime. This assignment is an **added phase-selection rule**, not a result of POS-1's prime classification or H62's gravity. For \(c=\cos(2\pi/p)\), \(s=\sin(2\pi/p)\), the first three radius rows have determinant

\[
\det\begin{pmatrix}-1&-1&0\\-1&-c&s\\-1&-\cos(4\pi/p)&\sin(4\pi/p)\end{pmatrix}
=2s(1-c).                                                    \tag{H80.11}
\]

At the prime cycle \(p=2\), the phase \(q_2=-1\) makes the \(y_b\) coherence invisible at every future radius reading, and the row closure has rank **two**: one more real linear channel is needed beyond present radius. For **every** prime \(p\ge3\), (H80.11) is nonzero and the row closure has rank **three**: two more real channels are needed. This is a precise *shift of the minimum future-complete representation* when the **action catalogue itself changes**. \(q_3\) lies outside H80's rational-iota subfield and requires a stated cyclotomic extension in an exact implementation; the original rational \(q=(3+4\iota)/5\) already has rank three and no prime-order claim. Under a mere co-rotating relabeling of both action and observer, the row-space rank is invariant. RKF POS-1 selects prime *additive modular observer* quotients; it does not select the phase \(q_p\) used in this illustrative conditional adapter.

For the second meaning, H79's selected physical floor is **still** \(\min\operatorname{spec}h_2=2\Omega\) under every \(U_q\) above, because phase rotations commute with \(G\). Enlarging \(P_N\) to include more *higher* Laguerre shells does not lower that floor either. In any finite positive sector with admissible state family \(\mathcal S\), a common unitary re-description \(\rho\mapsto W\rho W^\dagger\), \(G\mapsto WGW^\dagger\) preserves the selected minimum \(m=\min_{\rho\in\mathcal S}\operatorname{tr}(\rho G)\). A genuine new orthogonal physical detail sector with independently selected positive floor \(a_{r+1}\) and a block-diagonal source instead gives

\[
m_{r+1}=\min(m_r,a_{r+1}).                              \tag{H80.12}
\]

That elementary identity is realized by the **separately typed** RKF POS-1 prime-depth register example, which allows new detail energies \(a_k\) and has gap \(\min_{k\le r}a_k\); its prime arithmetic alone does **not** select those energies. An off-diagonal source coupling, changed constraint, or moving admissible cut needs its actual new positive operator before (H80.12) may be used. In the RH moving-observer source, prime-3 activation genuinely changes the pulled-back prime/Gamma/pole form, while a covariant frame relabeling alone does not create a new source. The quantum calculator likewise distinguishes a closed rotation schedule from source-state return and jointly transports its analyzer and record. These are informative cross-branch *tests of the distinction*, not an RH/prime-to-gravity energy identification.

## 7. H80-T6: a finite moving-cut floor and its exact return

There is a closer **gravity-sector control** for the owner's idea. Work inside H62's positive radial physical branch, now retaining \(\phi_0,\phi_1,\phi_2\) with \(h_2/\Omega=\operatorname{diag}(2,6,10)\) in that shell basis. At one recognition step, admit an *active preparation aperture* \(P_\theta\) onto the two-dimensional span of

\[
v_\theta=\cos\theta\,\phi_0+\sin\theta\,\phi_2,
\qquad w=\phi_1,\qquad 0\le\theta\le\pi/2.             \tag{H80.13}
\]

All normalized states supported in this aperture remain states of the full H62 physical branch and obey its integrated constraint \(C=-P_0^2+h_2=0\); the cut changes which states are **eligible for this particular observer**, not the full branch. Since \(w\) and \(v_\theta\) are orthogonal and \(h_2\) is diagonal in shells, the least retained positive reading is exactly

\[
\boxed{m_\theta=\min_{\psi\in\operatorname{Ran}P_\theta,\ \|\psi\|=1}
 \langle\psi,h_2\psi\rangle
 =\Omega\min\{2+8\sin^2\theta,6\}>0.}                \tag{H80.14}
\]

This is a **moving aperture minimum** while the zero integrated constraint remains exact. For a proposed prime-indexed cut rule \(\theta_p=\pi/p\), which is an extra admission rather than an RH/POS derivation, \(m_2=m_3=6\Omega\) but \(m_5=(7-\sqrt5)\Omega\), and for primes \(p\ge5\) it decreases strictly as \(p\) increases. All are finite comparisons; no prime limit or universal Planck scale is asserted.

Let \(Q_\theta=I-P_\theta\) on the three-shell space. The complementary unit vector in \(\operatorname{span}\{\phi_0,\phi_2\}\) is \(v_\theta^\perp=-\sin\theta\,\phi_0+\cos\theta\,\phi_2\). Its return amplitude is \(\langle v_\theta^\perp,h_2v_\theta\rangle=8\Omega\sin\theta\cos\theta\). N06 therefore gives another exact finite identity,

\[
\boxed{P_\theta h_2^2P_\theta-(P_\theta h_2P_\theta)^2
 =64\Omega^2\sin^2\theta\cos^2\theta\,
 |v_\theta\rangle\langle v_\theta|.}                   \tag{H80.15}
\]

Writing \(E_\theta=\langle v_\theta,h_2v_\theta\rangle=\Omega(2+8\sin^2\theta)\), the nonzero coefficient in (H80.15) is exactly \((E_\theta-2\Omega)(10\Omega-E_\theta)\). This connects a rotating retained reading with the positive return it would lose by treating its cut as a multiplicative algebra projection. At the endpoints the defect vanishes; at an intermediate active cut it need not. A co-transported cut \(P'=WP_\theta W^\dagger\) **together with** \(h_2'=Wh_2W^\dagger\) leaves both (H80.14) and (H80.15) invariant. Under H62's own phase evolution \(U(\tau)\), the mixed aperture is generally not invariant; keeping it as a continuing admissibility rule requires an actual re-preparation/selection mechanism. The chosen \(\theta_p\), its physical source, cost and observer coupling remain unconstructed.

## 8. What would make this quantum gravity rather than a selected adapter?

H80 supplies a clock-free exact phase relation, a checked selected-sector quantum realization, a minimum **linear** future observer, a precise every-cutoff return, a conditional prime-cycle memory-rank transition, and an exact aperture-relative moving-floor/return identity in a three-shell physical branch. The free-residue lambda lift in H80.2–3 is algebraically compatible but constant in the event residues; it does not derive the phase, shell, action or clock from the framework's primitive recognition rules. A next physical construction must source the TT/volume quadratic form, eligible cuts and phase arrow from a typed EMK/coframe history, retain the sign and complementary channels, and test the same proposed map on a common domain against H70's local nonzero normal–normal bracket and its high-mode returns. A changing full physical gravity floor would require an actual source-selected new admissible sector or changed operator, with co-transport and its coupling checked; H80.14 changes only the specified aperture's floor. H79's integrated constraint is only one global balance; no full local quantum constraint closure, all-mode positive physical space, continuum, empirical vacuum energy or universal minimum is claimed here. [Sources and scope](SOURCE_MAP.md).
