# NTO-31–36 — Conservative distinction ledger, mirror neutrality and exchange selection

Date: 2026-12-20. Continuation of [NTO-25–30](../THEOREM.md), exact parent 1df24ff0f1630038a87a1929c906bd8e035a7cfe (PR #341). The parent is preserved. This is a scoped rank-two representation theorem and new resource-selection test; not a derivation of a universal physical action from the uncut primitive.

## 1. NTO-31 — What information conservation actually fixes

Use the actual lambda-derived positive pairing H, a rank-one H-self-adjoint source projector P, nonzero H-skew curvature K, and J=K/omega, omega=sqrt(-tr(K²)/2)>0, as in NTO-25. Set

\[
N=2P-I,\qquad A=JN=[J,P].
\tag{1}
\]

Then J²=-I, N²=A²=I, J†=-J, N†=N, A†=A, NA=-AN, and all three are trace zero. Here A is the oriented native mirror (an H-isometric reflection, not the Cayley action). In particular APA=I-P and AJA=-J. Denote an observer aperture Q and its complement R=I-Q. Both are rank-one H-self-adjoint projectors. The full source distinction N=P-(I-P) has two observational pieces,

\[
D_Q(N)=QNQ+RNR,\qquad E_Q(N)=QNR+RNQ .
\tag{2}
\]

These retain signed matrices, not merely squared readings. D is diagonal in the observer channel split; E is its cross-channel seam. The four blocks reconstruct the input exactly, D+E=N. They are pairwise orthogonal under the H-Hilbert–Schmidt form. This is the finite rank-two specialization of the CF-2/U31 complete-cut retention principle, using the NTO-19 normalized quadratic residual. Define normalized *distinction loads*, not Shannon/von Neumann entropy or thermodynamic energy:

\[
I_D=\tfrac12\|D_Q(N)\|_{HS,H}^2,\quad
I_E=\tfrac12\|E_Q(N)\|_{HS,H}^2 .
\]

For every valid Q,

\[
d=2\operatorname{tr}(PQ)-1,\qquad
s=\operatorname{tr}(J[P,Q]),\qquad
2Q-I=dN+sA,
\quad d^2+s^2=1 .
\tag{3}
\]

Indeed the traceless H-self-adjoint operators are a real two-dimensional space with orthonormal basis N,A under half the H-Hilbert–Schmidt product. The coefficients are the traces in (3), by cyclicity and (1); the involution square gives the circle. The diagonal blocks of N are dQ and -dR, since the rank-one diagonal expectation is tr(QN)=d; hence

\[
D_Q(N)=d(2Q-I),\qquad
\boxed{I_D=d^2,\quad I_E=s^2,\quad I_D+I_E=1}.
\tag{4}
\]

Equivalently I_E=2||[P,Q]||². The identity holds across all real rank-two apertures, in any common frame. It is a conservation of the declared normalized squared distinction ledger, not permission to discard the sign or reconstructed matrices.

**No-selection theorem.** Full signed reconstruction, orthogonal balance and norm-preserving action closure alone do not select Q. For Q=P, (D,E)=(N,0). For Q=(I+A)/2, (D,E)=(0,N). Both preserve the same total information by (4), including on the full invariant carrier, while their contacts are 1 and 1/2 respectively. Infinite intermediate Q obey (3). Even Q+=(I+A)/2 and Q-=(I-A)/2 have identical unsigned loads (0,1) but opposite s. No scalar conservation rule depending solely on the total, or even on these two squared loads, can distinguish the signed pair. A claim that conservation alone forces a 45-degree physical observer is therefore false within the very same native algebra.

The two signed readings (d,s) do suffice to recover Q exactly, without using a measured kinetic coefficient. If R' has signed readings (d',s'), then ||Q-R'||²=((d-d')²+(s-s')²)/2. Thus retained sign is operationally significant. This is a coordinate statement on the admitted carrier, not collapse or an assertion about all information.

## 2. NTO-32 — Replace extremization by a mirror-neutral zero-cut condition

**New boundary requirement M (source-label neutrality).** The observation retains the full complementary and seam record, but neither local diagonal channel should distinguish the two complementary source labels. In matrix terms,

\[
D_Q(P)=D_Q(I-P).
\tag{5}
\]

This is a zero *of a selected comparison*, not the zero of the full distinction. It is a declared operational symmetry: exchange the source labels without introducing a corresponding local diagonal bias. It is stronger than ordinary information conservation or the covariance of the full ledger. In native terms A exchanges the source cuts and reverses J; asking that Q be fixed by A is the corresponding mirror-closure condition. A is not an assumed symmetry of the complete physical source when the J orientation is held externally fixed; neutrality must be independently appropriate to the task.

**Theorem (mirror-neutral selection).** In the specified rank two, the following are equivalent:

1. Q satisfies (5).
2. AQ A=Q (Q is a mirror-stationary aperture).
3. d=0 and the complete retained distinction is entirely in the signed seam.
4. c=tr(PQ)=1/2 and Q is Q+ or Q-.
5. The magnitude of the signed seam is maximal, |s|=1.

Proof: by (2)–(4), (5) iff D_Q(N)=0 iff d=0. Conjugation by A sends N to -N and fixes A, so (3) gives the equivalence to mirror stationarity. Then s²=1 and the projectors follow. Conversely either mirror eigencut gives zero diagonal, unit seam load. This recovers the magnitude-maximizing objective of NTO-25 **as a consequence** of the new mirror-neutral zero-response requirement and conservative ledger; no numerical seam optimization needs to be imposed. Both solutions have equal complementary transfer loads, 45-degree metric angle and full rank-two lawful action closure. A single aperture is not an invariant quotient.

An unlabelled neutral pair {Q+,Q-} is unique. With an independently retained orientation tag requiring s>0 (the positive seam sheet relative to the existing J), the labelled observer is uniquely Q+. Orientation reversal interchanges the tags. The positive sign is a label/selection boundary, not forced by norm conservation. If source curvature vanishes, J and the particular A prescription are singular; a separately calibrated native mirror may supply symmetry data, but this chapter does not derive it at that point.

**Quantitative robustness.** Let 0<=epsilon<1 bound |d| and suppose the resolved sign is s>=0. Equation (3) gives c in [(1-epsilon)/2,(1+epsilon)/2], I_E>=1-epsilon², and

\[
\frac{d^2}{2}\le \|Q-Q_+\|_{HS,H}^2=1-s
=\frac{d^2}{1+s}\le d^2 .
\tag{6}
\]

A label-blind near-zero reading therefore controls the selected aperture only on the resolved positive sheet. With unknown sign the other neutral aperture is equally admissible. The missing information is not a small noise term.

## 3. NTO-33 — Actual lambda comparison; stronger than equal-curvature contact

For the actual TLM two-port source family in NTO-22, take the old independently specified source/observer ports (not the new chosen aperture). Define d,s and the conserved ledger as above, on the actual H,K,P,Q. The point controls are:

| source m | contact c | signed bias d | signed seam s | diagonal load | seam load |
|---:|---:|---:|---:|---:|---:|
| -5 | 4/5 | 3/5 | 4/5 | 9/25 | 16/25 |
| -2 | 1/2 | 0 | 1 | 0 | 1 |
| -1 | 4/13 | -5/13 | 12/13 | 25/169 | 144/169 |
| 1 | 0 | -1 | 0 | 1 | 0 |
| 2 | 1/10 | -4/5 | -3/5 | 16/25 | 9/25 |
| 4 | 1/2 | 0 | -1 | 0 | 1 |
| 5 | 16/25 | 7/25 | -24/25 | 49/625 | 576/625 |

The equal-curvature pair m=+1,-1 from NTO-22 has identical total distinction load 1, but different partitions: an entirely diagonal distinction versus 144/169 seam load in the old actual ports. The two sources do not have the same full lambda tower. Independently, m=-2 and m=4 share the same contact and unsigned information loads while the signed seam is opposite. These are exact controls on the actual normalized source-adapter family, not measured physical materials; the latter pair need not have equal curvature. The signed seam of (3) is not automatically the measured kinetic skew coefficient of NTO-22.

For the selected mirror-neutral aperture of each nonzero-curvature source, the diagonal load is zero and E_Q(N)=N; the source distinction is fully retained in the seam. The λ-normalized J and N and thus A,Q± are compatible with truncation because products, invertible point-Gram denominators and the selected positive constant square root commute with it (NTO-29). The exact controls independently recompute mirror, cuts and D,E at lower retained depths. This makes a strict **zero as cut, not annihilation** distinction in the specified normalized operator model. It supplies no physical entropy or temporal conservation at an uncalibrated apparatus.

## 4. NTO-34 — Exchange closure, not a hand-selected angle target

Fix either neutral Q (the classification actually works for any rank-one Q). On the common carrier use W from the paired frozen Cayley catalogue of NTO-27: H-isometric, orientation-preserving and in the span of I,J. Write W=xI+yJ, x²+y²=1. Consider a setwise closure of the two complementary channel labels {Q,I-Q}.

**Theorem (closure classification).** The setwise stabilizer of this unordered pair in the admitted oriented rotations has exactly four matrices, {I,-I,J,-J}. Label-preserving closure selects I or -I. Label-exchanging closure selects J or -J.

Proof: in an oriented H-orthonormal basis adapted to Q, the first column of W is (x,y) up to the chosen sign of J. Preserving the line Q requires y=0, while taking it to its orthogonal complement requires x=0, and the unit relation completes the classification. The conjugations therefore implement the trivial and nontrivial permutations of a two-label record. A label-swap symmetry of the complete family is not itself a choice of which permutation to realize.

**New boundary requirement X (nontrivial exchange).** Realize WQW†=I-Q in the retained two-channel record rather than ordinary identity closure. This is the nontrivial element of the label permutation group; it yields W=±J, so the maximal pure-skew target of NTO-28 is now the consequence of a native *exchange-closure* requirement, not an imposed numerical angle or extremal skew value. A predeclared orientation selects +J or -J. If mere setwise closure is requested instead, the zero-block identity is allowed and nothing selects the exchange. Reflections also could exchange lines outside the orientation-preserving Cayley catalogue; that is a different action class.

The exchange has projective label order two but operator order four: W²=-I and W⁴=I. After two repetitions, the label projectors are back but a vector/sign or phase-sensitive record can still distinguish the central -I from I. Thus even a complete *matrix return* does not certify that all chronological, memory and winding records are identical. U28's lawful quotient requirement, CF-2's full complementary readout and RKF12's complete-return ledger remain separate. The exchange represents relative source/observer closure, not automatic physical evolution.

## 5. NTO-35 — Derive a word objective from an additive tagged resource

Keep the NTO-27 one-pass contact graph fixed, zero retained generator memory, and frozen generators through each paired return. With c=1/2 selected by M, a=3/4, b=1/4; the admitted nonnegative rising-branch relative angle is

\[
f(u)=2[\arctan(au)-\arctan(bu)],\qquad 0\le u\le1/\sqrt{ab}.
\tag{7}
\]

The one-block maximum is pi/3 and a label exchange needs absolute unwrapped phase at least pi/2. Hence one block cannot achieve exchange; two can. Let g be the inverse of f on the rising branch. NTO-28 proved strict concavity of f there; consequently g is strictly increasing and strictly convex. For fixed n>=2 blocks, the minimal total squared amplitude to achieve either signed exchange is

\[
E_n=n\,g\!\left(\frac{\pi}{2n}\right)^2=n u_n^2 .
\tag{8}
\]

Proof: each chosen u_i can be replaced by the smaller rising-branch root with the same signed phase if it lies beyond the turn; sign changes do not reduce the sum of absolute unwrapped phase below pi/2 for either exchange even with wrapping. Since g² is strictly increasing and strictly convex, Jensen gives (8); equality requires equal phase magnitude pi/(2n), same sign, and smaller roots. This generalizes NTO-28's minimum-length tie-break to every feasible count. For the untagged squared-amplitude cost, replacing each nonzero optimal block by two equal half-phase positive blocks strictly lowers cost: strict concavity implies g(f(u)/2)<u/2 for u>0, so the two squares sum to less than half the original square. Their combined relative return is exactly the original one. Thus finite splitting always improves the untagged optimum; there is no finite minimizing block count without another resource or a finite catalogue cap. The untagged sum of absolute amplitudes also decreases strictly under this splitting. No time limit or continuum motion is needed for this non-selection proof.

**New resource requirement T (normalized retained tags).** Model each admitted physical protocol block as an independent retained unit-tag residual in a declared positive direct-sum resource space, orthogonal to its dimensionless amplitude residual. Different block tags and amplitude slots are orthogonal and the tag and unit normalized amplitude share the NTO-19 cost unit. A block contributes a vector e_i+u_i f_i with ||e_i||=||f_i||=1 and inner product zero. The orthogonal-additive isotropic cost derived in NTO-19 then gives, with no separate lexicographic objective,

\[
\boxed{\mathcal C_n=\tfrac12\sum_{i=1}^n(1+u_i^2)
       =\tfrac12(n+E_n)\quad\text{at the best word of length }n.}
\tag{9}
\]

It is crucial that an independent block's stored tag *counts as a resource residual*. Merely retaining a chronological record does not force this cost or its unit. This is a specified information-resource adapter, not a demonstrated material energy, physical time or thermodynamic entropy. An arbitrary re-description/duplicate of a single block is not an independent tag. Under a different measured tag norm use the corresponding cost, not (9).

**Theorem (two blocks selected by the common normalized resource cost).** Under M, X, T and the frozen catalogue, the global minimizer of (9) has exactly two blocks, both of equal signed phase magnitude pi/4, with the smaller algebraic amplitude root from NTO-29. For an oriented exchange the word is unique in this representation; for an unoriented exchange the two opposite-signed words tie.

Proof: the half-angle targets for n=2,3 are t2=sqrt(2)-1 and t3=2-sqrt(3). Set delta=a-b=1/2. The rising roots satisfy t_n ab u_n²-delta u_n+t_n=0, with positive discriminant and

\[
u_n=\frac{2t_n}{\delta+\sqrt{\delta^2-4ab t_n^2}}.
\]

The following strict rational brackets are certified by exact comparison of t(u)=delta u/(1+ab u²) with t_n, on the rising branch:

\[
\frac{976}{1000}<u_2<\frac{977}{1000},\qquad
\frac{568}{1000}<u_3<\frac{569}{1000}.
\tag{10}
\]

They give two exact inequalities: 2+2u2²<3+3u3² and 2+2u2²<4. Since every n>=4 supplies at least n>=4 in tag load before amplitude load, no larger n can improve the optimum. One block is impossible, so n=2 wins globally. Strict convexity proves the equal relative phase allocation and smaller roots are unique for the chosen orientation. This derives the previous minimal two-block word from a single additive declared resource cost rather than two ordered minimization preferences.

More generally let independent tags have squared resource strength rho relative to unit amplitude strength. Then 2C_n=rho n+E_n. The exact pairwise switch between two and three blocks occurs at rho=E2-E3, bracketed by (10):

\[
\frac{933869}{1000000}<E_2-E_3<\frac{470593}{500000}.
\tag{11}
\]

For the full all-n classification at balanced contact this is also the threshold for two blocks to be a global minimizer: letting h=g², the perspective n h(T/n) with T=pi/2 is strictly convex for real n>=2 (convex perspective or its second derivative T² h''(T/n)/n³>0 on the smooth interior), and strictly decreasing by strict convexity with h(0)=0. Hence successive savings E_n-E_(n+1) strictly decrease. If rho>E2-E3, costs strictly rise after n=2; equality gives precisely a two-/three-block tie; if 0<rho<E2-E3, three beats two and the optimum is at a larger finite n (tag load grows at least rho n). At rho=0 the splitting obstruction above applies. For rho=1/2 the three-block word is already cheaper than the two-block word. Thus a measured nonunit relative resource would change or invalidate the old shortest-word prediction. The comparison is an experimental control proposal, not an inference that nature prices every record equally.

## 6. NTO-36 — Gate map, independent falsifier and interpretations

This closes the conditional derivation chain *if* the following operational requirements are met, each with a distinct counterexample if removed:

| Requirement | Consequence | What conservation alone permits |
|---|---|---|
| Complete complementary ledger (2) | unit signed distinction norm, exact reconstruction | every aperture |
| Mirror-neutral local zero M | unique **unlabelled** 45-degree aperture pair, maximal seam magnitude | diagonal P also lossless |
| Orientation tag | unique labelled Q+ or Q- | equal unsigned scores on opposite sheets |
| Nontrivial exchange X | target ±J, order four on carrier | identity or -I also setwise-close |
| Normalized positive independent-tag resource T (and frozen catalogue, zero memory) | two equal blocks minimize one additive cost; sharp threshold in rho | splitting lowers untagged amplitude cost, alternative resources favor more blocks |

These steps reduce the previous intentionally declared norm maximization/target and lexicographic preferences to explicit, independently testable structural boundary and resource conditions. They do **not** prove that all physical interactions satisfy M, X or T. Conservation fixes the ledger, not where the distinction is placed, which symmetry operation is required, or the physical price of a distinct chronological action. Nor are these conditions derived for higher rank, noncommuting generators, variable memory, rank-changing or zero-curvature strata. A new dynamic law must select the actual symmetry, exchange and resource in a real material; no context derivative or dimensionless amplitude has been equated to time.

**Falsification protocol.** Before response measurement, independently reconstruct H,K, original source/observer port spans and orientation labels, test signed source-label exchange and both local diagonal channels using complementary preparations, retain cross-channel signed completions and check (3)–(6). Calibrate the actual unit tag/amplitude resource independently, declare the frozen comparison/memory protocol, then compare one-, two-, three- and more-block exchanges; the one-block ceiling and the threshold (11) are preregisterable. Include the m=±1 old-port split and m=-2,4 opposite-seam controls, a label-preserving identity target, and a changed tag norm or a recut/memory-update control. A failure of the predicted signed ledger or resource optimum under its stated input contract rejects that adapter. A programmed unitary circuit that implements the stipulated matrices only validates the representation, not a new physical law. Absolute gain, physical clock/energy units, actual admissibility and Onsager-Casimir parity remain separate experimental obligations. No empirical or priority claim is made.

## Exact Python certificate and source pins

[Verifier](verify_closure_selection.py), [deterministic certificate](CLOSURE_SELECTION_CERTIFICATE.json). Frozen parent verifier is imported unchanged. All computations use standard-library Fraction, exact contextual rational jets, or exact quadratic-ring sign/cross-multiplication. The verifier checks actual λ-source mirror and opposite-label identities, rival and independently prescribed cuts, signed-coordinate reconstruction, complete ledger, neutral and orientation counterexamples, equivariance, lower-layer recomputation, lawful rotation closure and central sign, exact two-/three-block radical identities and rational brackets, strict resource comparisons, and exact four-block amplitude bracketing via the rational half-angle doubling formula. It is a finite replay supporting the written general proofs, not an enumeration of all real inputs or independent experimental certification.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/word-selection/closure-selection/verify_closure_selection.py --check

**2259 exact controls passed**, generated and byte-for-byte replayed, SHA-256 d5c3f49a9e3229bd343027ab384d6fe854b1188eb045c55dc05ce4ae1ebc2507. Previous 265 + 1926 + 947 + 707 controls replayed unchanged; combined exact model controls 6104. Application-first replay: 15 challenges, 30 examples, 30 reversals, 30 missing-input rejections, 90 transitions, commitment 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5. These are synthetic applications and exact finite representation checks. No CI execution or merge claimed for this continuation.

Source pins at 6f8c92b33da4589bde995cf7dfa1ba651c68a1bf:
- [CF-1/2](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/coherence-first-thermodynamics/THEOREM.md), native involutions, complementary apertures and retained recognition.
- [U28–29](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md), lawful action family; [U30–32](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md), cut and seam ledger.
- [NTO-19–24](../../THEOREM.md) and [NTO-25–30](../THEOREM.md), invariant quadratic residual and rotation catalogue, actual lambda witnesses, original declared selection criteria.

Orthogonal projection, real two-dimensional involutions, unit rotations, convexity and norm additivity are established mathematics. The contribution claimed is the conservative distinction/seam identity applied to the actual λ sources, mirror-zero and exchange-closure equivalences, exact no-selection boundaries, and the derived common-unit tagged optimum and measurable resource threshold. Physical validation and external research priority remain open.
