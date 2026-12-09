# CC3 — An event bridge orients a complementary cut on matched support

9 December 2026. Companion to [Information Invariance v5](paper/information_invariance_v5.tex)
and [CC2](CROSS_CUT_COST.md). This note develops a conditional finite
interface between the event-indexed polar bridge in Recognition-Kernel
Framework N21 and CC2's complementary-cut witness. The event is specified
independently of the unknown prepared state. A single bridge gives a complete
two-quadrature readout at rank one; at higher rank, additional accessible,
channel-labelled settings are necessary for a uniform readout.

## 1. Typed input and active support

Let \(\mathcal H\) be a finite Hilbert adapter with orthogonal first-cut
sectors \(P\mathcal H\) and \(Q\mathcal H\), where \(P+Q=I\). Following
N21, take a recognized inclusion \(V_0:\mathcal H_{\mathrm{rec}}\to
P\mathcal H\) and an independently supplied admissible event \(a\) represented by
\(\pi(a)\). For this adapter assume \(V_0\) is isometric and set
\[
C_a=Q\pi(a)V_0=u_a|C_a|,\qquad
E=V_0u_a^\dagger u_a V_0^\dagger,\qquad
F=u_a u_a^\dagger,\qquad U=u_aV_0^\dagger.
\tag{CC3.1}
\]
The polar partial isometry \(u_a\) is fixed uniquely on the initial
support of \(|C_a|\); \(U\) is its image inside the first-cut carrier.
In particular \(U^\dagger U=E\), \(UU^\dagger=F\), and \(U=FUE\).
The spaces \(E\mathcal H\subseteq P\mathcal H\) and
\(F\mathcal H\subseteq Q\mathcal H\) have equal finite rank \(r\).
Restrict the following claims to the **matched active support**
\(K=E\mathcal H\oplus F\mathcal H\), with identity \(I_K=E+F\).
If \(C_a=0\), then \(K=0\) and this event supplies no orientation.
Coherence in inactive first-cut channels is outside this event's claim.

The event, represented algebra, isometric recognized inclusion and
nonzero bridge are **supplied inputs**; the polar orientation is then
computed from \(C_a\). This note does not infer an event or its detector access from an unknown
\(\rho\), and does not identify this adapter with the whole native
lambda/compass carrier. No preferred phase origin has yet been fixed.

## 2. CC3-T1: event-oriented complementary family

On \(K\) define
\[
J=E-F,\quad X=U+U^\dagger,\quad
Y=i(U-U^\dagger),\quad
\mathfrak i_C=U-U^\dagger,\quad
J_\phi=e^{i\phi}U+e^{-i\phi}U^\dagger
=\cos\phi\,X+\sin\phi\,Y,
\quad S_\phi=\frac{I_K+J_\phi}{2}.
\tag{CC3.2}
\]

**Theorem.** \(J,X,Y,J_\phi\) are self-adjoint involutions on
\(K\); \(X,Y\) both anticommute with \(J\), and
\[
XY=iJ,\qquad \mathfrak i_C^2=-I_K,\qquad
X=\tfrac12[\mathfrak i_C,J],\qquad Y=i\mathfrak i_C.
\tag{CC3.3}
\]
The \(S_\phi\) are binary projectors balanced across the two
first-cut sheets:
\(E S_\phi E=E/2\) and \(F S_\phi F=F/2\).
Consequently this event's polar bridge determines a **relative circle**
of complementary analyzers. The formula has a formal \(\phi=0\)
relative to a chosen complex representative of \(C_a\), but it does
not calibrate that phase against a physical apparatus reference.

**Proof.** Orthogonality of \(E\) and \(F\) gives \(U^2=(U^\dagger)^2=0\).
Then \(X^2=Y^2=E+F=I_K\), \(XY=i(E-F)=iJ\), and direct multiplication
gives \(\{J,X\}=\{J,Y\}=0\). Likewise
\(\mathfrak i_C^2=-(E+F)\); its displayed commutator follows from
\(\mathfrak i_C J=X=-J\mathfrak i_C\). The same identities apply to
\(J_\phi\), so \(S_\phi^2=S_\phi\). Its off-diagonal term vanishes
when sandwiched by either \(E\) or \(F\). \(\square\)

This is the finite matrix consequence of N21's polar quarter-turn
construction. It is not a claim that the polar decomposition or Pauli
algebra is a new mathematical theorem.

## 3. Intact-versus-pinched contrast and rank-one completeness

For a density operator \(\rho\) supported on \(K\), set
\[
\mathcal D_J(\rho)=E\rho E+F\rho F,\qquad
B=F\rho E,\qquad
M=\rho-\mathcal D_J(\rho)=B+B^\dagger,
\qquad \zeta=\operatorname{tr}(U^\dagger B).
\tag{CC3.4}
\]
In the \(E\oplus F\) blocks,
\(M=\left(\begin{smallmatrix}0&B^\dagger\\ B&0\end{smallmatrix}\right)\).
For matched intact and first-pinched preparations, define
\(\delta_\phi=\operatorname{tr}[S_\phi\rho]-
\operatorname{tr}[S_\phi\mathcal D_J(\rho)]\).

**Theorem.** The event-oriented readout obeys
\[
\delta_\phi=\operatorname{Re}(e^{-i\phi}\zeta),\quad
\delta_0=\operatorname{Re}\zeta,\quad
\delta_{\pi/2}=\operatorname{Im}\zeta,\quad
\max_\phi|\delta_\phi|=|\zeta|
\leq\|B\|_1=\tfrac12\|M\|_1.
\tag{CC3.5}
\]
When \(r=1\), equality holds: the two signed settings reconstruct the
one complex hidden entry, and a suitable phase gives the optimal CC2
binary contrast. At higher rank, the inequality can be strict.

**Proof.** The diagonal blocks of \(S_\phi\) make zero contribution
to \(\operatorname{tr}(S_\phi M)\). Taking its off-diagonal trace
gives the first equality and two quadratures. Maximizing the real
part of a complex number over its phase gives \(|\zeta|\). Since
\(U\) is isometric between the supports, Hölder's trace inequality
gives \(|\operatorname{tr}(U^\dagger B)|\leq\|B\|_1\). The eigenvalues
of \(M\) are the positive and negative singular values of \(B\),
so \(\|M\|_1=2\|B\|_1\). For \(r=1\), \(U^\dagger B\) is a scalar,
whose modulus equals its trace norm. \(\square\)

The two phase settings need calibration and repeatable matched
preparations. The first operation in the contrast is a *counterfactual
or separately prepared pinched arm*, rather than an instruction to
read an erased phase after performing its physical erasure.

## 4. CC3-T2: a rank-two negative control

Take \(\mathcal H=\mathbb C^2_P\oplus\mathbb C^2_Q\), with \(V_0\)
the inclusion into \(P\), and a positive **projection** event
\[
\pi(a)=\frac12\begin{pmatrix}I_2&I_2\\I_2&I_2\end{pmatrix}.
\tag{CC3.6}
\]
Its bridge is \(C_a=I_2/2\), so the polar map \(U\) identifies the
two copies of \(\mathbb C^2\). Put
\[
D=\operatorname{diag}(1,-1),\quad B=D/8,\quad
\rho=\frac{I_4}{4}+
\begin{pmatrix}0&B^\dagger\\B&0\end{pmatrix}.
\tag{CC3.7}
\]
This is a density operator: its eigenvalues are \(3/8,3/8,1/8,1/8\).
The first-pinched state is \(I_4/4\) and \(\|B\|_1=1/4\), hence an
optimal CC2 analyzer can have contrast \(1/4\). Yet
\(\zeta=\operatorname{tr}(U^\dagger B)=\operatorname{tr}(D)/8=0\),
so **every** \(J_\phi\) on this single polar circle gives zero
contrast. The two channels cancel. If an additional internal unitary
\(W=D\) is an available *predeclared labelled setting*, replacing
\(U\) by \(UW\) yields
\(\operatorname{tr}(W^\dagger U^\dagger B)=1/4\), and its phase-zero
analyzer reaches the optimum. The control shows precisely which
higher-rank conclusion the bare event bridge cannot support.

## 5. CC3-T3: internal unitary catalogue and its access assumption

For any unitary \(W\) on \(E\mathcal H\), let
\[
U_W=UW,\qquad
J_{\phi,W}=e^{i\phi}UW+e^{-i\phi}W^\dagger U^\dagger,
\qquad S_{\phi,W}=(I_K+J_{\phi,W})/2.
\tag{CC3.8}
\]
The same complementary algebra applies. Put \(A=U^\dagger B\),
an operator on the rank-\(r\) space \(E\mathcal H\). The contrast is
\[
\delta_{\phi,W}=\operatorname{Re}\!\left(
e^{-i\phi}\operatorname{tr}(W^\dagger A)\right),\qquad
\max_{W,\phi}|\delta_{\phi,W}|=\|A\|_1=\|B\|_1.
\tag{CC3.9}
\]
**Proof.** Trace Hölder gives the upper bound. In a polar
decomposition \(A=V|A|\), extend \(V\) from its support to a unitary
\(W\) on the finite equal-dimensional space. Then
\(\operatorname{tr}(W^\dagger A)=\operatorname{tr}|A|\); the isometric
\(U\) preserves the nonzero singular values of \(B\). \(\square\)

The maximizing \(W\) generally depends on the unknown \(\rho\).
For a **fixed, source-independent** complete catalogue, select a
labelled orthonormal basis \(|m\rangle\), \(m\in\mathbb Z_r\), in
\(E\mathcal H\), set \(\omega=e^{2\pi i/r}\), and define generalized
Weyl unitaries \(Z|m\rangle=\omega^m|m\rangle\),
\(T|m\rangle=|m+1\rangle\), \(W_{jk}=Z^jT^k\) for
\(j,k\in\mathbb Z_r\) (at \(r=1\), use the identity).
They satisfy
\(\operatorname{tr}(W_{jk}^\dagger W_{\ell n})
=r\delta_{j\ell}\delta_{kn}\). Two phase settings per label give
\[
\zeta_{jk}:=\operatorname{tr}(W_{jk}^\dagger A)
=\delta_{0,W_{jk}}+i\delta_{\pi/2,W_{jk}},\qquad
A=\frac1r\sum_{j,k}\zeta_{jk}W_{jk},\qquad B=UA.
\tag{CC3.10}
\]
Thus \(2r^2\) independent real binary contrasts reconstruct every
hidden block *conditional on access* to those phase-calibrated,
channel-labelled analyzers and matched intact/pinched preparations.
The algebra constructs a catalogue; N21's event alone does not supply
the physical devices, labels or a canonical basis.

**Necessity for this measurement model.** Hermitian off-diagonal
blocks \(B+B^\dagger\) have real dimension \(2r^2\). Every sufficiently
small \(B\) occurs in a positive state of the form
\(I_{2r}/(2r)+B+B^\dagger\), so they contain an open real neighborhood
of hidden directions. Each binary probability contrast is one real
linear functional. A fixed list that reconstructs *all* such blocks
therefore has at least \(2r^2\) independent scalar readings; (CC3.10)
attains that count. This lower bound is for separate binary contrasts,
not an assertion about arbitrary multi-outcome or collective
instruments. Any N21 target-relevant rank bound (for example \(r\leq5\))
must be carried as an explicit hypothesis; there is no universal
50-setting bound without it.

## 6. CC3-T4: first-cut-alone no-go, covariance and phase labels

**First-cut-alone no-go.** Suppose a rule outputs a *single* binary
analyzer \(S(J)\) from only the first-cut operator \(J=P-Q\), and
is covariant under every unitary that fixes \(J\). The relative
phase stabilizer \(V_\alpha=P+e^{i\alpha}Q\) fixes \(J\). Hence
\(S(J)=V_\alpha S(J)V_\alpha^\dagger\) for every \(\alpha\), which
forces \(QS(J)P=0\). It follows that
\[
\operatorname{tr}\{S(J)[\rho-\mathcal D_P(\rho)]\}=0
\quad\text{for every }\rho.
\tag{CC3.11}
\]
An event, reference or calibration must break this relative-phase
symmetry to orient one phase-sensitive setting. An equivariant
*family* of settings can exist without choosing a privileged member.

**Common observer transport.** Let \(G\) be a unitary change of
Hilbert observer, and transport the state, \(P,Q,\pi(a),V_0\), and any
accessible \(W\) together. In the recognized domain use its
corresponding unitary identification as well. Then
\(C_a'\) is the transported bridge, \(U'=GUG^\dagger\) on the
embedded active space, \(J_{\phi,W}'=GJ_{\phi,W}G^\dagger\), and
\(S_{\phi,W}'=GS_{\phi,W}G^\dagger\). Cyclic trace gives the same
\(\delta_{\phi,W}\), and singular values give the same
\(\|B\|_1\). Rotating only the source while fixing the apparatus
is a different protocol. This is unitary frame covariance in the
finite adapter; a physical Lorentz implementation is a separate task.

**Relative analyzer phase reparameterization.** Algebraically replacing
\(C_a\) by \(e^{i\alpha}C_a\) changes its polar map to
\(U'=e^{i\alpha}U\). With the *same* \(\rho\) and \(B\), one has
\(\zeta'=e^{-i\alpha}\zeta\) and \(J'_\phi=J_{\phi+\alpha}\).
Relabel the same projector by \(\phi'=\phi-\alpha\), giving
\(\delta'_{\phi'}=\delta_\phi\). The full analyzer circle and its
maximum are unchanged, although an event \(a\) fixed as a projection
need not remain that event under multiplication by a complex phase:
this algebraic relabelling is **not** an assertion of a physical
gauge symmetry of an unchanged event. By contrast, genuine common
observer transport with \(G=P+e^{i\alpha}Q\) transports both \(U\)
and \(B\) by the same phase, so \(\zeta\) and the contrast at a
co-transported fixed label stay invariant. An absolute phase-zero
apparatus setting needs a calibrated shared reference; uncontrolled
relative-phase averaging can cancel its signed contrast.

## 7. Physical erasure and scope

If the first operation actually implements \(\mathcal D_P\) and
discards every complementary record, any two inputs with identical
pinched state have identical output. No later system-only channel
or second cut can retrieve their former off-diagonal distinction.
The witness above compares matched intact and erased arms or requires
a retained coherent history. It does not assert cloning, noiseless
simultaneous sharp measurement, or restoration of a discarded phase.

The new step here is a **typed connection** between an N21 event polar
bridge and CC2's cut witness, together with the rank-two failure
mode and the precise extra access needed for tomography. Polar
decomposition, complementary matrix algebra, trace-norm binary
discrimination, and Weyl operator bases are established tools.
The full native lambda/compass reduction, its compatible zero-specialization,
event availability,
physical analyzer implementation, detector calibration, dynamics,
action scale \(\hbar\), mass, spacetime information response and
gravitational curvature have not been derived by CC3. The
first-cut's target-repair bit count, this continuous contrast,
N21's quarter-turn operator, response curvature and gravitational
curvature retain distinct types.

### Interpretive motivation — outside the proof

One can use distinct textual images as **questions**, without treating
them as equations. The [Gāyatrī verse, Ṛgveda 3.62.10](https://vedicheritage.gov.in/samhitas/rigveda/shakala-samhita/rigveda-shakala-samhita-mandal-03-sukta-062/)
suggests asking how a reading acquires a shared orientation;
the [Tryambaka verse, Ṛgveda 7.59.12](https://vedicheritage.gov.in/samhitas/rigveda/shakala-samhita-2/mandal-07/rigveda-shakala-samhita-mandal-07-sukta-059/)
suggests asking what a release from a bond would mean for a retained
record; and the [Aghora invocation, Taittirīya Āraṇyaka 10.19.1 in this edition](https://indike.org/pramana/in.veda.aranyaka.taittiriya.10)
suggests asking whether one event admits several relational faces.
[Nāgārjuna, Mūlamadhyamakakārikā 24.18](https://sa.wikisource.org/wiki/मूलमध्यमकारिका)
belongs to a distinct Buddhist argument about dependent arising and
emptiness; its use here is only a caution against assigning an
intrinsic privileged phase axis. The Buddhist [five skandhas in
Saṁyutta Nikāya 22.48](https://suttacentral.net/sn22.48/en/bodhi)
are aggregates, neither Vedic mantra sections nor five cut operators.
The later Śaiva [Spandakārikā 1.1–1.2](https://textgridrep.org/browse/49mk9.0?lang=en)
supplies a separate opening-and-closing image. These texts neither
state a Hilbert cut nor prove (CC3.1)–(CC3.11). In the native corpus,
[RKF 78's Spanda generator](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/78_shaiva_sources_maheshvara_spanda_pratyabhijna_theorem.md)
is its own finite EMK \(R\) with \(R^2=-I\), distinct from this
adapter's \(\mathfrak i_C\); [RKF 56](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/56_canvas_operators_nativized_theorem.md)
refuses a nonzero positive semidefinite odd anticommuting Aghora
operator, and [RKF 62](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/62_silence_vibration_sutra_flow_theorem.md)
refuses the proposed Gāyatrī operator pipeline. [RKF 79's crystal
cocycle](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/79_shaiva_sources_varga_grid_crystal_theorem.md)
lives in rational commutative-monoid memory and is not the Hilbert
phase measured here. The programme's [pre-reference Śūnya](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/philosophy/01_zero_cut_shunya.md)
is a philosophical proposal distinct from arithmetic zero and the
Buddhist dependent-arising account. These analogies supply questions,
not identities across Vedic, Śaiva, Buddhist, RKF and detector
constructions. A recognition cocycle also is not this probability
contrast \(\delta_\phi\).

## Lineage and test status

- [Recognition-Kernel-Framework N21](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/21_cut_memory_spectral_isomorphism.md): event bridge,
  polar partial isometry, matched active support and quarter turn.
  The use of its bridge is conditional on the stated adapter.
- [CC2](CROSS_CUT_COST.md): optimal binary trace-distance witness,
  qubit complementary cuts and the physical-erasure boundary.
- [Information Invariance v5](paper/information_invariance_v5.tex):
  target-relative repair and independent response/curvature gates.
- `certificates/CC3_event_bridge.py`, its result and pinned hash:
  selected exact rank-one and rank-two controls. The proofs here
  cover the declared finite statements; a fixture does not prove
  the adapter is physically realized.
