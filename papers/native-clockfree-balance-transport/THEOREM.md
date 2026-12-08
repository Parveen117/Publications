# QG-H127 — Finite clock-free balance transport and the two-path observation gate

9 December 2026. This is a **conditional finite-carrier theorem** and a research gate, not a physical quantum-gravity law. It gives an exact criterion for transporting zero balance through ordered recognition arrows without an elapsed-time parameter, and states the separate requirement for nonzero inputs to survive. A second criterion distinguishes balance preservation from observer-independent physics. The chosen arrows and physical readouts still require a source-selection rule.

## 1. Typed carrier and balance

Use T24's recognition objects and composable arrows. On a declared finite face over the native cut field \(C_\Sigma\), give each object \(x\) a source module \(V_x\), a constraint/recognition map \(\mathcal C_x:V_x\to W_x\), and a nonzero balanced sector \(K_x=\ker\mathcal C_x\). An arrow \(\gamma:x\to y\) has a specified linear source transport \(A_\gamma:V_x\to V_y\), with \(A_{\delta\gamma}=A_\delta A_\gamma\). The labels \(x,y\) distinguish typed source and target relations; no spatial dimension, clock duration, Hilbert state, or numerical prime is selected by these definitions. A zero means \(\mathcal C_xv=0\) for an admitted \(v\ne0\), so it need not mean an empty event.

The constraint map here may have several components. It is **not** identified with the full Einstein Hamiltonian, diffeomorphism and Gauss constraints merely because those are also constraints. T24's event lift \(Z_x\), cut \(P_x+Q_x=I\), and event arrow \(U_\gamma\) can be added when the intertwiner \(Z_yA_\gamma=U_\gamma Z_x\) is supplied. A source balance by itself does not supply that intertwiner or its complementary return.

## 2. H127-T1: exact finite-arrow balance criterion

For every specified arrow between finite-dimensional cut-field faces, the following are equivalent:

\[
A_\gamma K_x\subseteq K_y;
\qquad
\mathcal C_y A_\gamma=L_\gamma\mathcal C_x
\quad\hbox{for some linear }L_\gamma:W_x\to W_y.
\tag{H127.1}
\]

Thus a **chosen** arrow preserves every balanced input exactly when the target recognition factors through the source recognition. If \(A_\gamma|_{K_x}\) is injective, nonzero balanced inputs remain nonzero. If the arrow also has a positive isometric chart, \(Z_x=\mathcal C_x^\dagger\mathcal C_x\ge0\) is a positive balance defect and every density state supported in \(K_x\) has zero defect after the corresponding isometric transport. Positivity is a later chart admission; the factorization itself is algebraic.

**Proof.** Factorization immediately sends \(\ker\mathcal C_x\) into \(\ker\mathcal C_y\). Conversely, if the kernel is preserved, define \(L_\gamma(\mathcal C_xv)=\mathcal C_yA_\gamma v\) on \(\operatorname{im}\mathcal C_x\). Two representatives differ by an element of \(K_x\), so this is well defined. Extend it linearly to a complement of the image in \(W_x\); the extension is not unique. For a positive defect, \(\langle v,Z_xv\rangle=\|\mathcal C_xv\|^2\), and the same support argument applies to mixtures of balanced vectors. \(\square\)

For composable arrows, the **chosen** factors \(L_{\delta\gamma}=L_\delta L_\gamma\) obey

\[
\mathcal C_zA_{\delta\gamma}
=L_\delta L_\gamma\mathcal C_x.
\tag{H127.2}
\]

Even if an independently chosen extension of \(L_{\delta\gamma}\) differs outside \(\operatorname{im}\mathcal C_x\), its action on the physically generated recognition image agrees. Equation (H127.2) is finite composition, with no quotient by a time increment.

The same identities admit H80's **constant algebraic lambda lift**: tensor all the displayed finite-face maps with the identity on its free typed-residue algebra \(\mathcal B\). The augmentation \(\pi_0=\epsilon\otimes\mathrm{id}\) commutes with the compositions, while separately carried history labels are retained. This is a compatible lift of the selected arrows, not an event-dependent source law; tensoring does not establish a native gravitational action or positivity of the full residue algebra. For a general non-split module over an arbitrary ring, kernel inclusion alone need not extend \(L_\gamma\) to all of \(W_x\); the finite-field or split-image hypothesis in H127.1 matters.

## 3. H127-T2: a moving zero with an exact active witness

In the rational subfield, take \(V_x=V_y=C_\Sigma^3\) and

\[
\mathcal C_x=(1,-1,0),\quad
A=\begin{pmatrix}3/5&-4/5&0\\4/5&3/5&0\\0&0&1\end{pmatrix},\quad
\mathcal C_y=\mathcal C_xA^{-1}=(7/5,1/5,0).
\tag{H127.3}
\]

Then \(\mathcal C_yA=\mathcal C_x\). The nonzero source \(v=(1,1,0)^T\) is balanced and changes to \(Av=(-1/5,7/5,0)^T\). The transported target recognition reads zero, while the frozen source row would read \(\mathcal C_xAv=-8/5\). A moving reference is therefore essential for this **selected** arrow. This is a rational finite example of an active zero; it does not select a gravitational coupling, a physical vacuum or a prime rotation.

In the separately admitted ordinary positive chart, choose \(G=\operatorname{diag}(2,6,10)\) and normalized \(\widehat v=v/\sqrt2\). Jointly transporting \(G_y=AGA^\dagger\) with \(\widehat v_y=A\widehat v\) preserves its positive reading \(\langle G\rangle=4\). Holding \(G\) fixed at the target instead gives \(\langle G\rangle=148/25\). These unequal numbers distinguish a changed observer/readout relation from an intrinsic new energy law; they do not by themselves show that a physical minimum moved. H80.13–15 supplies a separate, explicitly aperture-relative moving-minimum example.

## 4. H127-T3: a second gate for observation-path equivalence

Suppose two arrows \(\gamma_1,\gamma_2:x\to y\) both preserve the same physical sector and are **declared gauge-equivalent routes**. In a later positive isometric chart, let \(P_{K_x}\) project onto balanced states and \(O_y=O_y^\dagger\) be an admitted target readout. All balanced states give the same expectation after either route **if and only if**

\[
P_{K_x}A_{\gamma_1}^\dagger O_y A_{\gamma_1}P_{K_x}
=P_{K_x}A_{\gamma_2}^\dagger O_y A_{\gamma_2}P_{K_x}.
\tag{H127.4}
\]

**Proof.** Equality of operators gives equality of expectations. Conversely their Hermitian difference has zero expectation on every vector in \(K_x\); the polarization identity makes every matrix element on that sector zero. \(\square\)

Balance preservation does not imply (H127.4). Set \(\mathcal C_x=\mathcal C_y=(0,0,1)\), let \(A_1=I\), \(A_2=\operatorname{diag}(1,-1,1)\), and take \(O=|e_1\rangle\langle e_2|+|e_2\rangle\langle e_1|\). Both routes satisfy H127.1 with \(L=1\). For \(\psi=(e_1+e_2)/\sqrt2\) their readings are respectively \(+1\) and \(-1\). They therefore **cannot** be declared gauge-equivalent for this readout. If a route is intended to represent physical change, different readings can be lawful; the equivalence requirement only applies to routes identified as gauge descriptions of one event relation.

The T24 cut-corner composition \(\mathsf R_{\delta\gamma}=\mathsf R_\delta\mathsf R_\gamma+\mathsf J_\delta\mathsf C_\gamma\) adds another check: dropping the complementary return may falsify (H127.4) even when a compressed one-arrow observer appears balanced. H127.1 is a physical-sector transport criterion, not a claim that compression is an exact algebra quotient.

## 5. H127-T4: an event-dependent lambda arrow and a selection obstruction

The constant lift in Section 2 is not the only algebraic possibility. At one declared recognition object, take two composable, typed event loops \(a,b\). Use H80's free typed-residue algebra \(\mathcal B=C_\Sigma\langle z_a,z_b,z_a^*,z_b^*\rangle\) and the **right** module \(V_\lambda=\mathcal B^3\), so matrices acting on columns are right-module maps. Choose the predeclared balance \(\mathcal C=(1,-1,0)\), with no physical clock, and two named event arrows

\[
N_a=\begin{pmatrix}0&0&1\\0&0&1\\0&0&0\end{pmatrix},\qquad
N_b=\begin{pmatrix}0&0&0\\0&0&0\\1&1&0\end{pmatrix},\qquad
A_a=I+z_aN_a,\quad A_b=I+z_bN_b.
\tag{H127.5}
\]

Since \(N_a^2=N_b^2=0\) and \(\mathcal CN_a=\mathcal CN_b=0\), both arrows have finite inverses \(I-z_eN_e\) and satisfy \(\mathcal CA_e=\mathcal C\) on the **full noncommutative residue carrier**. For the nonempty balanced input \(v=e_3\), ordered composition gives

\[
A_bA_av=(z_a,z_a,1+2z_bz_a)^T,\qquad
A_aA_bv=(z_a,z_a,1)^T.
\tag{H127.6}
\]

Both outcomes obey \(\mathcal C=0\); the third source channel detects their different ordered histories. The augmentation \(\epsilon(z_e)=\epsilon(z_e^*)=0\) sends both outcomes to \(e_3\) and each arrow to \(I\). Thus this **selected algebraic example** has exact event-dependent, balance-preserving activity invisible in its zero reading. It does not derive a positive state, a dagger-unitary physical dynamics, a gravity coupling or a prime-sourced event choice. The separate history labels in H80's lift must also be retained when applying the example to a declared history module.

There is a precise selection obstruction. On any split finite face \(V=K\oplus J\) with \(K=\ker\mathcal C\) and \(\dim K\ge2\), every invertible map \(S:K\to K\) extends as \(S\oplus I_J\) and preserves \(\mathcal C\). Distinct \(S\) can give distinct admitted readings on \(K\) (Section 4 already gives a unitary witness). Hence **balance preservation alone cannot select an action, its gauge status, or a gravitational law**. The event symbols and matrices in (H127.7) are explicitly supplied constitutive data; choosing them after an observed residual would not satisfy T24's predeclared-ledger rule.

## 6. An exact classical comparison arrow from H87

H87.8 already gives a real, **classical** instance of constraint transport for the chiral Maxwell relation \(s_\sigma=e^2\pi-\sigma\alpha'\):

\[
\partial_t s_\sigma+\partial_x(w s_\sigma)=0,
\qquad w=\sigma N/\sqrt A-\xi .
\tag{H127.7}
\]

On a smooth interval where the characteristic map \(X_{t_1,t_0}(a)\) is an orientation-preserving diffeomorphism, finite transport gives

\[
s_\sigma(t_1,X_{t_1,t_0}(a))\,\partial_aX_{t_1,t_0}(a)
=s_\sigma(t_0,a).
\tag{H127.8}
\]

Consequently a nonzero balanced Maxwell wave at the source has \(s_\sigma=0\) at every comparison slice, while its energy can remain positive. The maps \(X\) and their density transports compose exactly; this realizes the *factorization pattern* of H127.1 in the selected classical chart. Here \(t,N,A,\xi\) come from the already supplied Einstein–Maxwell model. Equation (H127.8) does **not** derive this spacetime or its clock from a native cut, and the single chiral condition is not the full local gravitational constraint set.

## 7. What remains to complete quantum gravity

H127 closes a **finite algebraic admissibility and two-route observation gate** for supplied arrows and gives a nonconstant full-residue algebraic example. It does not select a *physical* action from source/cut data, derive its gravity dynamics and positivity on the full typed lambda/history carrier, construct local quantum gravitational constraints or a physical state, or show path equivalence for arbitrary refoliations. A possible native gravitational law must supply \(\mathcal C_x,A_\gamma,L_\gamma\) and a gauge-square catalogue from actual source/cut data *before* evaluating the target; otherwise one can make H127.1 true retrospectively by defining \(\mathcal C_y=\mathcal C_xA_\gamma^{-1}\).

For an Einstein–Maxwell correspondence claim, build a typed adapter from the native arrow/cut/return system to ADM fields and source stresses. The adapter must preserve composition and the selected physical readings, recover the classical H87.13 normal–normal and mixed brackets with their metric-dependent shift, and survive the local Fourier returns and nonflat gates in H70 and H119–H126. H126's cancellation through a third **classical-chart** time coefficient cannot establish this arrow-square or a general four-dimensional constraint algebra. A clock-free primitive and an effective 3+1 spacetime can coexist, but their map remains an open physical construction. [Source and review map](SOURCE_MAP.md).
