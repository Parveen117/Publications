# NTO-13–18 — Joint native source–observer selection, backreaction and retained lag

20 December 2026. Continuation of [NTO-7–12](../THEOREM.md) at Publications commit d52bda20a5c2e236e23c9e811f146d4695d506b8. NTO-12 proved that the equilibrium lambda tower does not choose between fixed and co-moving detectors. Here a joint selection rule is constructed on the admitted native carrier from independently recorded probe channels, local mismatch cost and two retained boundary relations. Both the source generator and the observer generator are solved for. It recovers fixed/co-moving branches in appropriate regimes, and predicts a signed intermediate kinetic response with a memory-dependent half-turn obstruction. It is a conditional selection theorem, not the derivation of a unique material law from the uncut primitive.

## 1. Which relation modifies the next relation?

In NTO-7–12 the source supplied the curvature K=F^H_sv, the positive pairing H, and the matched probe Jacobian C=df from actual TVSP lambda layers. The source preparation cut selected B=H^(-1)C^T. Given a source transport, the later receive port could either remain fixed or move. Both choices were compatible with the same equilibrium source.

The present packet retains the full source germ, actual lambda layers, normalized port labels, ordered source and observer records (including their common base frame, winding and Smriti), the earlier observer-generator anchor M and the independently registered comparison catalogs. We ask: **how much of the current source drive becomes source motion, how much becomes observer motion, and which relative transport is visible at the next cut?** Two histories can agree in the current source germ and differ in the earlier retained generator. The new joint selection may distinguish them.

Use the positive real tangent pairing H at a declared stage, and the native anti-dagger sector

\[
\mathfrak g_H=\{X:X^*=-X\}, \qquad X^*=H^{-1}X^TH.
\]

The pairing on endomorphisms is the real Hilbert–Schmidt pairing induced by H. Positive H is the source-derived stable response pairing, not a new primitive physical spacetime metric. K is the independently reconstructed source curvature endomorphism (NTO-7); M is the already retained observer-generator reference in the *same calibrated carrier*. M is not NT-5's general one-form Smriti connection. If earlier records are in other frames, a declared transport must bring them to this comparison carrier first. For the rank-two TLM realization both are H-skew. The larger-rank construction below applies to any admitted finite positive carrier with supplied skew drive/anchor.

## 2. NTO-13 — Derive the joint interaction from local native recognition cost

Retain three comparison catalogs of independently calibrated carrier columns Y_s,Y_c,Y_m, which may have different sizes. In the TLM realization a natural choice uses columns of B (stationary source response); copies or independent stored probe columns are permissible. They are registered before the kinetic test, not extracted from the crossed coefficients it predicts. The catalogs express respectively source anchoring, source–observer comparison and observer memory anchoring. Empty catalogs give a zero corresponding comparison; absence of a record must not be disguised by setting an unknown measurement to zero.

The graph of recognized relations has boundary vertices with generators K and M and internal vertices with unknown X_s,X_o:

    K -- Y_s -- X_s -- Y_c -- X_o -- Y_m -- M

For two neighboring generators X,Y, the actual signed difference on a probe column y is (X-Y)y. Following the positive native response pairing of U30–U32 and U36's local quadratic mismatch selection, impose **additivity over the predeclared independent catalog columns, exactly quadratic local cost, and common-generator shift symmetry**. If the columnwise cost is the previously calibrated positive response norm with unit normalization, its sum is

\[
\mathcal E(X_s,X_o)
=\tfrac12\|(K-X_s)Y_s\|_H^2
+\tfrac12\|(X_s-X_o)Y_c\|_H^2
+\tfrac12\|(X_o-M)Y_m\|_H^2 .
\tag{1}
\]

Here ||Z||_H²=Tr(Z^THZ) for a matrix of actual vector columns. Symmetry under changing all generators by a common skew endomorphism is exact. In the real one-dimensional skew-coefficient sector an additive local quadratic common-shift-invariant cost must be a nonnegative multiple of the respective squared differences (U36); equation (1) fixes each multiple from the independently specified vector norm rather than fitting it to kinetic data. Outside that normalization, a different comparison norm or channel catalog is a distinct model selection. This is the stationary native mismatch construction on **generator relations**; it is not U36's original scalar gravity field, and it does not claim CID-D2's conservative dynamics automatically relaxes to a minimum.

**Selection theorem (finite dimension).** For e in {s,c,m}, let T_e:X→XY_e be linear on the admitted skew space with the column pairing above, and G_e=T_e^*T_e (in the operator/column dual pairings; these are positive semidefinite linear maps on the skew space, not physical metrics). The stationarity equations are

\[
\boxed{
\begin{aligned}
(G_s+G_c)X_s-G_c X_o &=G_sK,\\
-G_c X_s+(G_c+G_m)X_o &=G_mM .
\end{aligned}}
\tag{2}
\]

The solution is unique exactly if the joint null directions satisfy

\[
T_s\delta_s=0,\quad T_c(\delta_s-\delta_o)=0,\quad
T_m\delta_o=0\quad\Longrightarrow\quad\delta_s=\delta_o=0.
\tag{3}
\]

**Proof.** Vary independently within the linear anti-dagger sector. The gradient is precisely (2) because each quadratic is a Gram pullback. The quadratic part on perturbations is the sum of the three squared observed differences, giving (3). As a finite least-squares problem it always has minimizers; any null direction gives an affine family of minimizers and a non-identification, rather than a unique chosen zero. When (3) holds, the normal block is positive definite and the stationary solution is the unique global minimum. Expanding at the stationary solution cancels all linear terms and gives the exact excess-energy identity

\[
\mathcal E(X_s+\delta_s,X_o+\delta_o)-\mathcal E(X_s,X_o)
=\tfrac12\|T_s\delta_s\|^2+
 \tfrac12\|T_c(\delta_s-\delta_o)\|^2+
 \tfrac12\|T_m\delta_o\|^2.
\]

This is U36's anchored positive-cut argument lifted to a jointly observed native generator space, with source and observer both variables. The common-frame covariance follows directly: for an invertible frame T, use H'=T^{-T}HT^{-1}, Y_e'=TY_e, X'=TXT^{-1}, K'=TKT^{-1}, M'=TMT^{-1}. Each column discrepancy transforms by T and its norm is unchanged. The distinct source and observer records are compared only after declaring the common frame. A rank-deficient observer catalog cannot be assumed sufficient: in a real 3-dimensional positive carrier rotations in the orthogonal plane to a single retained vector annihilate that vector. If all three catalogs are that same vector, (3) fails. Three full basis catalogs repair this witness.

## 3. NTO-14 — Source load and observer following are selected together

In the rank-two TLM sector the real H-skew space is a line. Choose a nonzero oriented generator R_0 with R_0²=-omega² I, omega²>0, and write K=kR_0, M=mR_0, X_s=xR_0, X_o=yR_0. R_0 is a basis of an admitted represented skew line, not the native central scalar iota. Any such basis gives the same final operators. Since R_0^*R_0=omega² I, the three coefficients in (1) are a common omega² multiplied by

\[
\sigma=\|Y_s\|_H^2,\quad c=\|Y_c\|_H^2,\quad \nu=\|Y_m\|_H^2 .
\]

These are the independent source, comparison and memory probe strengths. In particular, if each catalog comprises one identical complete normalized B record, they are equal. Distinct measurement catalogs or different numbers of matched records change their ratios. This is a calibration of model stiffnesses, not a proof that counting probes establishes a physical interaction strength in a material.

**Theorem.** Put d=sigma c+sigma nu+c nu. For nonnegative strengths with d>0, the unique selection is

\[
\boxed{
X_s=M+a(K-M),\qquad X_o=M+b(K-M),
\quad
a=\frac{\sigma(c+\nu)}d,\quad b=\frac{\sigma c}d .}
\tag{4}
\]

In particular 0<=b<=a<=1 and the algebraically conserved stationary comparison current is

\[
\boxed{
\sigma(K-X_s)=c(X_s-X_o)=\nu(X_o-M)
=\frac{\sigma c\nu}{d}(K-M).}
\tag{5}
\]

This current is a signed generator discrepancy ledger, not a physical heat current until calibrated. Its relative generator lag is X_s-X_o=(sigma nu/d)(K-M). The source itself is loaded by the observer, since X_s need not equal K. The source and observer are *jointly selected*, not a prescribed source trajectory with a passive detector.

**Proof.** The two scalar equations are sigma(x-k)+c(x-y)=0 and c(y-x)+nu(y-m)=0. Their determinant is d; invert and substitute. Their equations give the three equal currents and the inequality because d-sigma(c+nu)=c nu and a-b=sigma nu/d. This is exact finite balance, including zero-strength cases when d>0. With all three strengths positive the effective minimum energy is omega²(sigma c nu/d)(k-m)²/2, found by inserting the three drops. The three reciprocal stiffnesses combine in series only in this stationary scalar mismatch sector.

Special cases:
- sigma,c>0 and nu=0: X_s=X_o=K, unanchored observer follows the source exactly.
- sigma,nu>0 and c=0: X_s=K, X_o=M, no joint loading; with M=0 the receiver is fixed.
- c,nu>0 and sigma=0: X_s=X_o=M, no current source anchoring.
- With a **hard source boundary** X_s=K, minimize the remaining two comparisons: X_o=M+c/(c+nu)(K-M). With a **hard observer memory boundary** X_o=M, X_s=M+sigma/(sigma+c)(K-M). These are separate constrained selections; neither constraint is inferred from the equilibrium lambda tower.
- If d=0, the two unknowns are not uniquely identified; do not report an arbitrary zero as closure.

## 4. NTO-15 — Ordered relative return predicts the kinetic coefficient

Use the same native RKF51/U27 midpoint rule on each selected compatible generator, with signed finite protocol parameter q:

\[
U_s=(I-qX_s)^{-1}(I+qX_s),\quad
U_o=(I-qX_o)^{-1}(I+qX_o),\quad W=U_o^{-1}U_s.
\tag{6}
\]

Both isometries preserve their declared common source pairing and are invertible for real q. These are local native generator-driven continuation steps, not a claim of equality to arbitrary finite thermodynamic path holonomies. If actual source and observer ordered isometries are measured separately they may instead be used directly in W. The receiver is C U_o^{-1}, because the observer's chosen frame moved; it compares the source return to that separately selected frame. Thus NTO-8's stationary injection and independent receiving test give, with the two direct calibrated reference branches kept as in NTO-9,

\[
\boxed{L=2G+\gamma^2 C W H^{-1}C^T,\qquad
G=\gamma^2 C H^{-1}C^T.}
\tag{7}
\]

As in NTO-9 its symmetric production satisfies L_s>=G. The inequality is a consequence of the reference-branch construction; physical thermodynamic production requires identified conjugate force/fluxes. Neither source loading nor observer following has been inferred from L itself.

For the rank-two case write

\[
 A=1+q^2xy\omega^2,\qquad B=q(x-y),\qquad
 D=A^2+\omega^2 B^2=(1+q^2 x^2\omega^2)(1+q^2 y^2\omega^2)>0.
\]

Direct multiplication of the two rational Cayley matrices using R_0²=-omega²I yields

\[
\boxed{W=\frac{(A^2-\omega^2 B^2)I+2AB R_0}{D},\qquad
L_a=\frac{2\gamma^2 AB}{D}\,C R_0 H^{-1} C^T.}
\tag{8}
\]

This formula is globally finite on real q. If A != 0, W is the Cayley step of R_0 with effective signed parameter B/A; if A=0 then W=-I. The latter is valid rather than a pole in the actual relative transport. It is important to use the relative product, not take the Cayley of X_s-X_o without the correction A. In a larger skew space the two generators may not commute; retain (6) in order, not (8) or an exponent of the difference.

For zero retained memory M=0 and all strengths positive, x=ak,y=bk hence A>0, except that for k=0 the whole drive is zero. With full-rank probe C, finite q!=0 and K!=0, the skew is nonzero. With nu=0, W=I and reciprocity holds even for a curved source. Thus the result determines when source curvature is actually recognized by this interaction. Reversal q→-q transposes L for the rank-two commuting case with *the same retained generator data*; whether that is a physical time/field reversal of the preparation and memory must be tested separately. General noncommuting path reversal must reverse order of the complete word; simultaneous parameter negation at fixed order is not sufficient.

**A TLM quantitative example.** For source parameter d_src in the actual cubic TLM source at p=(0,0), use R_0=F^H_sv for d_src=1, so omega²=25/11664 and k=d_src². Independent source probe columns B=H^{-1}C^T give C=[[2,d_src],[0,5]] and H=[[2,1],[1,5]]. Then (CR_0H^{-1}C^T)_12=25/162 by multiplication. Choose one identical probe catalog on each of the three edges (equal independently specified strengths), gamma=q=1, M=0. Equation (4) gives x=2 k/3,y=k/3, and (8) gives exactly L_a,12=(25/81)AB/D. This is the new backreacting selection, not NTO-10's externally clamped source/fixed receiver. Exact controls are:

| d_src | selected source / observer fraction | predicted L_a,12 |
|---:|---:|---:|
| 0 | 2/3, 1/3 | 0 |
| 1 | 2/3, 1/3 | 283570200/2758271269 |
| -1 | 2/3, 1/3 | 283570200/2758271269 |
| 2 | 2/3, 1/3 | 8924850/21934673 |
| 5 | 2/3, 1/3 | 9195255000/5049443269 |

All point Lambda values of this family are equal, as in TLM. The actual higher layers determine the source drive; the independently retained catalogs determine the loading fractions. The table is a dimensionless model prediction, not fitting or graphene measurements. For d_src=1, NTO-10's fixed unloaded source prediction was 3600/11689. The selection now reduces that signed response for this preparation; this is not a universal monotonicity theorem for arbitrary larger steps and memories.

## 5. NTO-16 — Why zero curvature today can retain asymmetry tomorrow

Equation (8) gives two distinct zero-reading mechanisms: B=0 gives W=I; A=0 gives W=-I, an invisible half-turn in skew alone. Also q=0 gives B=0 regardless of the selected generator mismatch: no step is no measured transport. The complete NTO-3 even/skew packet separates I and -I. No universal full-history return follows from either.

**Memory counterexample.** In a normalized two-component carrier H=C=I with R_0=[[0,-1],[1,0]], use equal positive catalogs and q=gamma=1; omega²=1. This is an abstract exact native rank-two fixture, not a graphene material model.
- Current curvature k=0 and stored memory m=1: (4) gives x=1/3,y=2/3. The source is backreacted by memory and W has nonzero relative skew. Its (L_a)_12 is +33/65.
- Same current curvature k=0 and memory m=0: x=y=0,W=I, so skew vanishes.
- Opposite stored memory m=-3, current k=3: x=1,y=-1, A=0 and B=2, so W=-I even though X_s-X_o=2R_0. L_a=0 and the complementary symmetric reading detects the return defect.

The first distinction also survives on the *actual* flat TLM source d_src=0, using its H and probe Jacobian and a retained M=R_0/2 from the compatible earlier m=1 tangent frame. Equal catalogs, q=gamma=1 yield x=1/6,y=1/3 and L_a,12=-2267751600/44092964929; the otherwise identical flat source with memory M=0 gives zero. This is a retained-generator-dependent response, not a claim that the currently zero raw NT-3 curvature has become nonzero. A native connection/word that carries the prior memory is explicit input. Its physical retention mechanism remains to be established.

**Finite memory interaction.** Adopt the explicit handoff law M_(n+1)=X_(o,n), retaining the prior record and ordered source/observer words in the full packet; transport between comparison frames when needed. The handoff is a candidate memory overwrite for the active anchor, not erasure of the ledger. With the same common frame, fixed catalogs and constant drive K, (4) implies exactly

\[
M_n=K+(1-b)^n(M_0-K),\qquad
X_{s,n}-X_{o,n}=(a-b)(K-M_n).
\tag{9}
\]

At each operation there is a joint stationary preparation; this is not continuous dissipative healing inferred from conservative algebra. The coefficient b is selected from the declared comparison records. For equal nonzero strengths and M_0=0, after five selections the active memory retains gap (2/3)^5 K=32K/243. Different earlier histories at the same present K make different M and therefore may predict distinct later readings. Preserve the full ordered sequence of transported factors; (9) is a statement about the active generator anchor, not permission to replace a noncommuting word by a scalar source history. A real device must justify the handoff, relaxation and physical clock independently. U36-W51 and CID-D2 show why conservative transport alone does not settle to a stationary minimum.

## 6. NTO-17 — λ-layer construction and readout at zero

Perform the source reconstruction of NTO-7 and finite TLM jet operations of NTO-11 in J_N. Retain source j^(N+1)Lambda, its chart/frame and actual required tower layers. Record catalogs as compatible contextual jet columns, and the previous memory anchor as an H-skew germ; if memory is known only at a point, do not invent its higher derivatives. On an admitted stage take their column Gram strengths over J_N with coefficientwise transpose. The two scalar-generator formulas (4) make sense using the formal products and inverses when the point contact determinant d_0>0. Over the rank-two formal algebra, the condition X^TH+HX=0 means HX is an alternating 2-by-2 matrix; hence the skew module is free on H^{-1}[[0,-1],[1,0]], whose square is -I/det H. This gives the same common factor in all column Gram strengths, a unit since H is invertible. The selection coefficients can therefore be constructed in the jet algebra itself, or computed pointwise and then lifted, even when K=0: no division by the source curvature itself is required. The equation of the generator relation is valid in the enclosing algebra, with positivity restricted to actual source point pairings, not posited for the nilpotent jet algebra.

The source/memory relations, link balance, Cayley maps (6), and paired output (7) are then operations of the contextual matrix algebra. Their inverses exist by invertibility of the point constant terms. Truncation to depth j<=N commutes with all these products, and the derivative reconstruction consumes the one extra input layer as in NTO-11. Therefore with the appropriate input/output projection types

\[
 \pi_{N\to j}\mathcal S_N(\Lambda_{N+1},Y_{e,N},M_N)
 =
 \mathcal S_j(\pi_{N+1\to j+1}\Lambda_{N+1},
                  \pi_{N\to j}Y_{e,N},\pi_{N\to j}M_N).
\]

Here \mathcal S includes the jointly selected generators and relative readout; it retains all admitted source, observer and ordered-history channels before reading a point value. Proof is substitution and the homomorphism property of TLM's jets, exactly retaining the source-layer offset. The memory handoff law is likewise compatible on this declared stage. In the full relative return-flat sector W=I the degree-zero flux specialization is L=3G, whereas a zero-skew half-turn or a null protocol must not be equated with full-state zero. This does not construct an unrestricted universal lambda/compass carrier or make order depth into time.

## 7. NTO-18 — Can the interaction rule be uniquely identified?

For a positive three-edge rank-two protocol with K!=M and independently known q!=0, the selected generator coefficients are in strict order between the anchors. Measure U_s,U_o independently (not by inverting the kinetic coefficient). When U_i+I is invertible, the inverse native midpoint map reads

\[
 X_i=q^{-1}(U_i-I)(U_i+I)^{-1}.
\]

This is true for each finite Cayley step here. Quantify the generator drops along K-M using measured operators after calibrating the common pairing/frame. For k>m the three scalar drops k-x,x-y,y-m are all positive; for k<m they are all negative. The stationary current law (5) is equivalent to

\[
 \sigma:c:\nu
 =1/|k-x|:1/|x-y|:1/|y-m|.
\]

The relative load ratios can thus be independently recovered/tested, *up to common scale*, with sufficient calibrated source+observer readings. A common rescaling of all catalog strengths leaves the selection unchanged; a single relative response W cannot recover both individual generators. For instance with R_0²=-I,q=1, anchors k=1,m=0, the strictly ordered pair (x,y)=(1/2,1/5) and the different pair (2/3,1/3) give the same B/A=3/11 and same W. Both are realizable with positive ratios by the drop formula. Measuring only L would miss the difference. A relative readout may thus be complete for W and still blind to the joint intervention.

On higher-dimensional carriers the independent observed operator Gram normals (2), including residuals outside the admitted directions, replace the scalar drop ratio. In all cases a failed anchor or comparison residual rejects this selected rule within its calibration/error budget. Do not derive the weights by fitting the same response they predict.

A prospective experiment holds the actual source lambda reconstruction and prior memory fixed; preregisters separate calibrated source/observer comparison columns and their norm/strengths; independently measures both returned source and observer transport from full probes; checks (2)/(5) and ordered W; then tests crossed coefficients on a held-out run via (7)/(8). Repeat with the receiver reference released, independently increased memory anchoring, reset vs retained memory, orientation reversal and source-flat controls. Changes of source/observer frames together are not experimental load changes. In particular a physical observer cannot be assumed to be a cut-dependent hardware receiver with these stationary quadratic costs before validation. Match actual time-reversal parity, field reversals, transduction and noise; source and observer comparison inversions must be well conditioned before using exact identities on measured values.

**Remaining non-selection theorem.** The anti-dagger algebra, source pairing and equilibrium lambda tower do not determine which physical comparisons are recorded or why nature minimizes exactly (1), rather than evolves conservatively under CID-D2 or uses other admissible energies. Changing independently specified catalogs while keeping source germ fixed changes a,b; the same algebra and full equilibrium data admit the different responses. A conservative dynamics with selected energy need not settle (U36-W51). Therefore NTO-13–17 derive a unique selection *within the independently specified local positive quadratic recognition class and rank condition*, not a unique universal rule from the algebra alone. The earlier source-only no-go is sharpened to an explicit joint normal equation, load selection, memory-dependent prediction and observability gate. The next missing physical relation is a selection law for the comparison records/strengths, the stationary or other causal preparation, and the memory handoff from a real source–observer interaction.

## 8. Exact Python checks and preserved sources

The [verifier](verify_observer_selection.py) uses Python standard-library Fraction and the frozen NTO-7 source reconstruction. It independently assembles the recorded-column Gram normal block and solves by exact Gaussian elimination, compares the scalar current/closed form and exact excess-energy residual, tests source/observer isometry and relative pairing and relative return through basis receive experiments, rank degeneracy in 3D, memory handoff, hidden half-turn, zero-current-source/history separation, common scale and relative-readout ambiguity, covariance, and the lifted selection on actual source jets through depth two with unequal column catalogs. No floating-point fitting, no numerical evolution, no new canonical Morphic engine, no changed upstream certificates.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/verify_observer_selection.py --check

Python 3.12.16 executed generation and independent byte-for-byte check: **1926 exact controls passed**. [Certificate](OBSERVER_SELECTION_CERTIFICATE.json), SHA-256 b9127ae0b37a91f0cc50fee5b795c89e33c31e9d678d43f7f9f5f9f0d6ee7acc. The certificate commits the deterministic sorted list of unique check names by SHA-256; the verifier enumerates and checks all names on replay. Exact finite controls are not proof-assistant verification of the general theorem or physical measurements.

Application-first check: Python 3.12 -IB global_applications.py, PASS (30 examples, 30 reversals, 30 missing inputs rejected, 90 portable transitions, commitment 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5). The cold-chain fixture retains a six-minute excess against a declared allowance; independent calibrated shipping logs are required for a real case. Synthetic checks are not evidence for the proposed kinetic mechanism.

Sources at Publications 6f8c92b33da4589bde995cf7dfa1ba651c68a1bf:
- [U36 source cost and stationary cut](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/SOURCE_RESPONSE_AND_GRAVITY_TESTS.md), positive graph mismatch, exact current balance and conservative non-healing witness.
- [U30–U32 response tensor and cut ledger](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md), independently declared signed response columns, native positive norm, observer loss.
- [CF-2](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/coherence-first-thermodynamics/THEOREM.md), complementary native record and hidden-return principle.
- [CID-D2](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-cut-transport-feedback/THEOREM.md), existing source/cut/transport feedback from selected conservative action; not a stationary selection theorem.
- [CID-D3](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-coupling-reconstruction/THEOREM.md), coefficient identifiability and independent-preparation tests.
- [TET](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-tvsp-exponential-transport/THEOREM.md), moving observer and calibrated relative isometries.
- [U27](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md), native anti-dagger Cayley law; [TLM](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-tvsp-lambda-matrices/THEOREM.md), typed finite context jets.
- NTO-7–12 at d52bda20a5c2e236e23c9e811f146d4695d506b8, preserved and used directly, including the previously verified source generator and response port.

| Gate | Status |
|---|---|
| Native recorded-column mismatch -> joint stationary source/observer selection | Written proof with exact uniqueness condition and finite controls |
| Backreaction, memory-anchored/intermediate/co-moving branches | Derived within the chosen local quadratic class |
| Actual lambda source -> selected relative finite transport and kinetic skew | Derived conditional on (1), (6), NTO-8/9's paired protocol; exact source fixtures |
| Hidden memory and half-turn -> zero-reading ambiguity | Written proof and counterexamples, additional even channel retained |
| Joint selection on admitted finite lambda contexts | Written compatibility proof and exact finite truncation tests |
| Selecting actual physical stiffness/cost/observer memory update from primitive algebra | Not universally derived; independent material validation and selection needed |
| Real thermodynamic kinetics, reversal, experimental validation, external review | Open; no universal physical law claimed |

Finite Gram elimination, quadratic minimization, Cayley products and graph mismatch are established mathematics. No priority claim for these operations. The continuation is their source-bound composition into a specific joint observer–source law and distinct, falsifiable retention predictions. Old paper and certificates remain unchanged.

