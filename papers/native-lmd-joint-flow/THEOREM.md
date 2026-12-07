# QG-H5 — Chart-covariant joint density and zero-conjugate reading

7 December 2026. Written continuation of QG-H2 and H4 on the *selected* LMD common parent. The result transports the configuration outcome and its **total zero-conjugate label** together. It does not identify a single fixed apparatus invariant under all material flows.

## 1. Orientation and the transported marginal POVM

Fix \(0<h<1/2\) and a smooth orientation-preserving material circle map \(g\). LMD-T2 defines the positive half-density material unitary \(T_g\) by composition with \(F_g^{a_h}\), \(a_h=1+h/2\). The active state with configuration \(s^g=F_g^{a_h}s\) is \(\psi^g=P_g\psi\), where \(P_g:=T_{g^{-1}}\). This inverse is essential: \(T_g\psi\) has the inverse-pushed configuration law.
Equivalently, for any bounded configuration function \(A(S)\),
\[
P_g^*A(S)P_g=A(F_g^{a_h}S),                         \tag{H5.0}
\]
which fixes the active-state convention before any outcome relabelling.

Let \(E^{(0)}\) be the inherited common-parent **joint marginal** on \((u,v_0)\), obtained by integrating out all other conjugate labels. Define the measurable outcome bijection
\[
R_g(u,v_0)=\bigl(F_g^{1+h}u,\ v_0\bigr)
\]
and the transported POVM on the physical \(H_h\)
\[
\boxed{E_g^{(0)}(B)
  :=P_g\,E^{(0)}(R_g^{-1}B)\,P_g^*.}              \tag{H5.1}
\]
Unitary conjugation and measurable pushforward preserve positivity, countable additivity and normalization. For every normal state \(\psi\),
\[
\langle\psi^g,E_g^{(0)}(B)\psi^g\rangle
 =\langle\psi,E^{(0)}(R_g^{-1}B)\psi\rangle.       \tag{H5.2}
\]
This defines a covariant *family* of selected joint marginals; it does not show that the original fixed \(E^{(0)}\) equals \(E_g^{(0)}\) for a non-rigid \(g\).

## 2. H5-T1: both marginals retain their declared meaning

Under the original selected \(u\) marginal, \(u=s+\xi\), where \(s\) has the physical configuration law and \(\xi\sim N(0,hC)\) is independent. By H4,
\[
R_g^u(u)=u^g=F_g^{1+h}u
=\underbrace{F_g^{1+h/2}s}_{s^g}
 +\underbrace{\bigl(\xi\circ g+(h/2)\log g'\bigr)}_{\xi^g}.
                                                               \tag{H5.3}
\]
Thus the \(u^g\) marginal of (H5.1) is the H4 transformed-source plus independently calibrated Gaussian-noise law. The raw and posterior positive measures have the H4 pullback identities.

LMD's total conjugate \(D_0\) commutes strongly with the material \(T_g\): constant Cameron–Martin shifts commute with \(F_g^{a_h}\) and the positive half-density unitaries. The original \(v_0\) POVM marginal is the spectral law of \(D_0\) convolved with \(N(0,h/4)\). Since \(R_g\) leaves \(v_0\) unchanged, its marginal in (H5.1) is again this same noisy \(D_0\) measurement:
\[
(E_g^{(0)})_{v_0}=P_g(E^{(0)})_{v_0}P_g^*
                  =(E^{(0)})_{v_0}.              \tag{H5.4}
\]
No transformation rule for the nonzero \(v_j\) fields follows.

*Proof.* Equation (H5.2) is immediate from (H5.1). The original common-parent Gaussian configuration coupling and H4.1 give (H5.3), including independence. The strong commutation of \(D_0\) and \(T_g\), applied to its bounded spectral functions and their fixed Gaussian convolution, proves (H5.4). \(\square\)

## 3. H5-T2: actual source pulses intertwine with the joint reading

For a bounded positive physical window \(w\), put \(w^g=w\circ g\) and \(U_t(w)=\exp[-itM_h(w)/h]\). The LMD source density pullback gives the **physical multiplication** intertwining
\[
P_g U_t(w)P_g^*=U_t(w^g).                         \tag{H5.5}
\]
Consequently, if \(\psi_t=U_t(w)\psi\) and
\(\psi_t^g=U_t(w^g)\psi^g=P_g\psi_t\), then for every bounded Borel reading \(f(u^g)\) and real \(k\)
\[
\boxed{\mathbb E_{\psi_t^g,E_g}
 [f(u^g)e^{ikv_0}]
 =\mathbb E_{\psi_t,E}
 [f(F_g^{1+h}u)e^{ikv_0}].}                      \tag{H5.6}
\]
The outcome functions are multiplied before integrating the **one** joint POVM, as in H2. This is not a product of sharp noncommuting spectral projections.

For the transformed physical vacuum and the H2 nonuniform source window
\(w_{e,\beta}^g\), (H5.6) gives the explicit full-\(k\) chart formula
\[
\mathcal C^g_{t,f}(k)
=e^{-hk^2/4}\,
  \mathbb E_{s,\xi}\!\left[
   f(F_g^{1+h}(s+\xi))
   e^{i(2t/h)\sinh(hk/2)J_e(s)}\right].            \tag{H5.6a}
\]
The expectation on the right is in the **original** vacuum coupling;
the left uses the pushed physical preparation and transported detector.

*Proof.* Acting on a configuration related by \(s^g=F_g^{a_h}s\), the pulled-back measure gives \(M_h(s^g,w\circ g)=M_h(s,w)\). Hence the multiplication phases agree, proving (H5.5) with the active-state orientation above. Apply (H5.2) first to simple bounded outcome functions and then bounded approximation to \(f(u^g)e^{ikv_0}\), proving (H5.6). \(\square\)

## 4. H5-T3: the H2 response survives a non-rigid chart change

In the original vacuum choose \(w_{e,\beta}(z)=1+e\cos(2\pi z-\beta)\), \(|e|<1\), and the H2 posterior harmonic \(g_\beta(u)=\operatorname{Re}(e^{-i\beta}L_*/J_*)\). In the \(g\)-chart use \(w_{e,\beta}^g=w_{e,\beta}\circ g\) and the **H4 transported posterior** \(M_*^g(u^g)=g^*M_*(u)\). Its transported first harmonic is tested against \(e^{2\pi i g(z)}\), so
\[
J_*^g(u^g)=M_*^g(1)=J_*(u),\quad
L_*^g(u^g)=M_*^g(e^{2\pi i g(z)})=L_*(u).
\]
Therefore \(g_\beta^g(u^g)=g_\beta(u)\) and (H5.6), together with H2.13, gives
\[
\boxed{\operatorname{Cov}_{U_t(w_{e,\beta}^g)\psi_{\rm vac}^g,\ E_g^{(0)}}
       (g_\beta^g(u^g),v_0)=\frac{teh}{8}.}       \tag{H5.7}
\]
The \(e=0,t=0\) controls and common rotation comparison transport too. This is *chart covariance of a specified response in a transported detector family*, not a second independent physical prediction. Holding \(e^{2\pi iz}\) or the old heat kernel fixed while changing material coordinates would ask a different question.

The same pullback applies to the raw H3 shape: its exact coefficient \(C(h)\) and weak-coupling sign bound are invariant for transported windows. They do not become valid at larger \(h\) merely by changing chart.

The comparison fails as a claim about the **unchanged** detector:
replacing \(E_g^{(0)}\) in (H5.7) by \(E^{(0)}\) is not licensed by
(H5.1), and applying the old centred noise to \(s^g\) reintroduces
H4's non-rigid normalization defect. Those are explicit refusal
controls for the covariance statement.

## 5. Boundary and next construction

H5 closes the **selected joint \((u,v_0)\) family** at the level of a unitary-transported POVM, its physical source pulse, and the H2/H3 shape responses. Equation (H5.1) is a mathematical transport construction from the inherited parent and LMD's already implemented material unitaries. It is not a new local detector, an equality with the original fixed apparatus, a transformation of the entire \(v\) field, an autonomous gravitational Hamiltonian, spacetime curvature or physical 3+1 gravity.

The next substantive gate is a full nonzero-mode conjugate-label transport with controlled covariance and domain, followed by a source-independent apparatus calibration. A coordinate relabelling alone cannot settle either.

## Dependency record

- [LMD material unitaries and source law](../native-logarithmic-material-density/THEOREM.md), T2/T4.
- [Selected common-parent POVM](../native-lmd-common-parent/THEOREM.md), countable isometry and \(v_0\) marginal.
- [Radial geometric readout](../native-radial-geometric-readout/THEOREM.md), section 5, strong \(T_g\)–\(D_0\) commutation.
- [QG-H2 exact joint pulse](../native-lmd-joint-response/THEOREM.md), H2.10–H2.13.
- [QG-H3 raw response](../native-lmd-raw-shape-response/THEOREM.md) and [QG-H4 calibration](../native-lmd-material-calibration/THEOREM.md).

Written analytic deduction, pending independent review. No additional execution or experiment is inferred.
