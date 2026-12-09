# CC2 — A complementary cut can witness a first cut's hidden information

9 December 2026. Companion research note to the preserved
information_invariance_v5.tex. The proposed insight is that a second,
complementary cut can read the distinction hidden by a first cut.
This note proves a typed finite version, including the physical-erasure
obstruction. The mathematical ingredients (pinching witnesses, trace
distance, complementary bases) are established; the cross-paper
interpretation is the scoped development here, not a worldwide
priority claim or a quantum-gravity law.

## 1. Three different meanings of cost

On a finite Hilbert adapter, let \(P+Q=I\) be orthogonal projections,
\(J=P-Q\), and define the first cut's classical reading
\[
\mathcal D_P(\rho)=P\rho P+Q\rho Q,\qquad
M_P(\rho)=\rho-\mathcal D_P(\rho)=P\rho Q+Q\rho P.
\tag{CC2.1}
\]
The full \(\rho\) is retained until an explicitly specified physical
dephasing operation. A second binary detector cut is a projection \(S\)
with complementary outcome \(I-S\). Its contrast, **between matched
intact and first-erased preparations**, is
\[
\delta_S(\rho)
 =\operatorname{tr}[S\rho]-
  \operatorname{tr}[S\mathcal D_P(\rho)]
 =\operatorname{tr}[S M_P(\rho)].
\tag{CC2.2}
\]
This real number is an operational **hidden-information witness**.
The maximum absolute gap is a continuous distinguishability measure.
It is distinct from U2's discrete minimum target-repair alphabet
\(b_h(c)=\lceil\log_2K_h(c)\rceil\), from thermodynamic formation
energy, T42's mixed cut-loop commutator, the Information Invariance
paper's response curvature \(d\omega\), and gravitational curvature.
No equality among these typed quantities is assumed.

## 2. CC2-T1: an optimal complementary detector cut

**Theorem.** For any finite-dimensional binary first cut and density
operator \(\rho\), \(M=M_P(\rho)\) is Hermitian, traceless and cut-odd:
\(JMJ=-M\). Optimizing over all second binary projections gives
\[
\boxed{\max_S|\delta_S(\rho)|=\tfrac12\|M\|_1.}
\tag{CC2.3}
\]
The positive spectral projector \(S_+=\mathbf1_{M>0}\) attains the
maximum. Each nonzero-eigenvalue eigenvector \(v\) of \(M\) has
\(\|Pv\|^2=\|Qv\|^2=1/2\) when normalized: the optimal second cut is
balanced across the two first-cut sheets on the active subspace.
This does **not** assert that its full basis is mutually unbiased in
arbitrary dimensions or that the source-independent apparatus knows
\(S_+\) in advance.

**Proof.** Equation (CC2.1) gives \(JMJ=-M\), and the off-diagonal
blocks have zero trace. Write \(M=M_+-M_-\) for its positive/negative
parts. Since \(\operatorname{tr}M=0\), their traces both equal
\(\|M\|_1/2\). For any \(0\le S\le I\),
\(-\operatorname{tr}M_-\le\operatorname{tr}(SM)
\le\operatorname{tr}M_+\); \(S_+\) reaches the upper endpoint.
If \(Mv=\lambda v\) with \(\lambda\ne0\), anti-commutation gives
\(\langle v,Jv\rangle=0\), hence the two sheet weights agree. \(\square\)

This is the familiar trace-distance/optimal-binary-discrimination
calculation specialized to a cut's hidden block. It compares
probability laws of two declared protocols; it does not recreate
an erased phase in the same system.

## 3. CC2-T2: two genuinely complementary directions on a qubit

Use the Pauli matrices \(X,Y,Z\), with first cut \(J=Z\). Write
\[
\rho=\tfrac12(I+r_xX+r_yY+r_zZ),\qquad
J_\phi=\cos\phi\,X+\sin\phi\,Y,\qquad
S_\phi=\tfrac12(I+J_\phi).
\tag{CC2.4}
\]
Each \(J_\phi\) anticommutes with \(Z\); the corresponding axes are
orthogonal on the Bloch sphere. Their eigenbases are mutually
unbiased, with squared overlap \(1/2\). Their projector ranges
are **not** orthogonal to the first-cut projector ranges.

**Theorem.** The second-cut probability contrast is
\[
\boxed{\delta_\phi(\rho)
 =\tfrac12(r_x\cos\phi+r_y\sin\phi),\quad
\max_\phi|\delta_\phi|
 =\tfrac12\sqrt{r_x^2+r_y^2}
 =|\rho_{01}|=\tfrac12\|\rho-\mathcal D_Z\rho\|_1.}
\tag{CC2.5}
\]
The two settings \(X\) and \(Y\) recover the hidden quadratures:
\(\rho_{01}=\delta_0-i\delta_{\pi/2}\) in the stated Pauli convention.
The angle maximizing the **absolute** contrast gives its orientation
only modulo \(\pi\); the signed contrast or both \(X,Y\) settings
resolve the full phase direction.
One fixed \(X\) setting is blind to \(Y\)-only hidden coherence.

**Proof.** \(\mathcal D_Z\rho=(I+r_zZ)/2\), so
\(M=(r_xX+r_yY)/2\). Pauli trace orthogonality gives the first
formula. Maximizing a real unit-vector inner product gives its
Euclidean length. The two eigenvalues of \(M\) are
\(\pm\sqrt{r_x^2+r_y^2}/2\), proving the final equality. The
off-diagonal entry in the \(Z\) basis is
\((r_x-ir_y)/2\). \(\square\)

Exact target-cost example: \(\rho_\pm=(I\pm X)/2\) have the same
first-cut reading \(I/2\). On the presented two-state set, the target
that names \(+\) or \(-\) has \(K_h=2\) and requires **one exact
repair bit**. The intact \(X\) cut gives \(+\)-outcome probabilities
\(1\) and \(0\); the first-erased baseline gives \(1/2\) for both.
Yet the pair \((I\pm Y)/2\) has the same one-bit target cost after
\(Z\), and a fixed \(X\) cut gives \(1/2\) for both. A \(Y\) setting
recovers that phase quadrature. For
\(\rho_\pm^\varepsilon=(I\pm\varepsilon X)/2\), every
\(\varepsilon>0\) retains one exact target bit while the selected
intact-versus-erased contrast is only \(\varepsilon/2\to0\).
The discrete bit does not impose a universal positive contrast,
curvature, energy or action scale.

## 4. CC2-T3: what a catalogue of second cuts must retain

Let \(\mathcal V\) be the real span of differences of admissible
preparations with equal first-cut readings; then
\(\mathcal V\subseteq\ker\mathcal D_P\). A family of subsequent
readout maps \(\{\mathcal R_k\}\), applied to **intact** preparations,
separates all those hidden directions at the linear-span level
exactly when
\[
\boxed{\mathcal V\cap\bigcap_k\ker\mathcal R_k=\{0\}.}
\tag{CC2.6}
\]
For full second pinching one may set \(\mathcal R_k=\mathcal D_{S_k}\);
for a binary outcome take
\(\mathcal R_k(M)=\operatorname{tr}(S_kM)\).
This is the elementary kernel criterion for injectivity of a
linear observation map restricted to \(\mathcal V\). In the qubit
example \(\mathcal V=\operatorname{span}_{\mathbb R}\{X,Y\}\);
the two nonparallel \(X,Y\) settings separate it, while one
fixed equatorial setting leaves one hidden direction.
Any claim of a universal finite observer catalogue must establish
its rank on its actual admissible carrier.

Under a **common** unitary change of observer \(W\), transport the
state, first cut and second effect together:
\(\rho'=W\rho W^\dagger\),
\(P'=WPW^\dagger\), \(S'=WSW^\dagger\). Cyclic trace then gives
\(\delta_{S'}(\rho')=\delta_S(\rho)\), and both the trace-distance
maximum and the kernel rank are preserved. Rotating only the state
while holding the instrument fixed is a different experiment.
This is a finite observer-covariance statement, not a derived
physical Lorentz action.

## 5. The erasure boundary and source-response boundary

If the first operation physically dephases and the complementary
record is discarded, two states with equal
\(\mathcal D_P\rho\) become the **same** output state. No later
system-only operation or adaptive tree distinguishes them; in
particular \(X\) after an actual \(Z\) dephasing gives \(1/2\) for
both \(\rho_\pm\). Therefore CC2.2 is a comparison of matched
preparations across intact/erased arms, or of an intact source
and a retained coherent complementary register. It does not clone
an unknown quantum state or evade measurement disturbance.
One-shot approximate joint reading requires an explicit probe and
its noise, as in MDD-1, not a sequence of two sharp cuts.

Nor does a complementary cut automatically meter U36's **native
source/probe energy**. GP-2 exhibits two positive grounded graph
laws with the same entire density-matrix channel, even for every
ordinary quantum input, and different stationary source cross
costs \(-1/3\) and \(-5/8\). That cost needs an additional absolute
phase/step reference or calibrated source response. The present
theorems meter the first cut's *hidden state distinction*, not
every notion called cut cost.

## 6. A discriminating protocol and next construction gate

Predeclare a repeatedly preparable two-channel source, the first
dephasing instrument, and phase-calibrated \(X,Y\) analyzers.
Compare matched intact and first-erased arms for each setting.
The predicted contrast is the sinusoid in (CC2.5); a planted
\(Y\)-only state is the control that defeats an \(X\)-only analyzer.
This validates or challenges the declared finite adapter, but the
sinusoid itself is standard quantum coherence, not a new
gravitational prediction.

To promote the user's proposal into a native physical law, construct
both complementary cuts, their retained history, and their observer
transport from the full lambda/compass carrier; prove compatible
zero-specialization; then give a physical apparatus and action/scale
calibration. The native rule must specify which complementary
direction the second cut takes without learning the unknown source
state, and how it retains the relevant phase through the first
measurement. A source-derived departure from ordinary quantum
statistics or a derivation from weaker primitives remains open.

## Lineage and evidence

- [Information Invariance v5](paper/information_invariance_v5.tex),
  Theorems V–X: target repair, coherence witness and independent
  mixed-commutator/zero-rest-turn boundaries.
- [U2 minimum target repair](../uncut-cut-measurement/MANUSCRIPT.md),
  [CW-1 cut witness](../uncut-cut-measurement/MEASUREMENT_CUT_WITNESS.md),
  [CHD-T3 erasure and two-cut order](../native-cut-generated-history/THEOREM.md),
  and [MDD-1 joint noisy apparatus](../native-material-detector-dilation/THEOREM.md).
- [GP-1/2 phase-referenced source response](../uncut-cut-measurement/GRAVITY_PHASE_TRANSLATOR.md)
  separates hidden coherence from native source energy.
- Standard coherence/measurement context: Baumgratz, Cramer and Plenio,
  Phys. Rev. Lett. **113**, 140401 (2014);
  Kiukas, McNulty and Pellonpää,
  *Amount of quantum coherence needed for measurement incompatibility*,
  arXiv:2011.07239.
- CC2_cut_pair.py / CC2_RESULT.json / EXPECTED_CC2.sha256
  check selected exact rational controls. The quantified
  finite-dimensional statements have the written proofs above;
  finite fixtures do not prove the physical adapter.
