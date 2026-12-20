# NTO-19–24 — Invariant cut cost, contact strengths and the λ-selected interaction

20 December 2026. Continuation of [NTO-13–18](../THEOREM.md) at Publications commit 1f8060668d324b0bde218493339c88c9f4beec63. The previous model used independently specified calibrated comparison catalogs and a quadratic mismatch cost. This continuation removes arbitrary scalar edge weights and arbitrary probe-basis/duplication dependence **within a particular invariant complete-cut recognition class**. It proves a conditional uniqueness theorem for the cost from orthogonal additivity, constructs the contact strengths from native trace invariants, makes a new same-curvature/different-coupling prediction and identifies the remaining physical non-selection. It is not a proof that all matter realizes this class.

## 1. What two histories must distinguish

Use the admitted native positive real carrier at a regular stage of NT/TLM's source-derived H pairing, together with its actual Lambda layers, source curvature K, matched source/receiver probes and full ordered memory packet. The prior observer-generator anchor M is carried into the same comparison fiber. The joint generator model of NTO-13–18 is retained. Instead of counting or weighting repeated scalar probe records, retain the **subspaces recognized by declared cuts**, their complementary channels, and the chronological transfer word between them. We ask whether two histories with the same displayed source curvature but different relationships between source and observer cuts can have different interaction strengths. We also distinguish a mere change of basis/duplicate description of one cut from a genuinely changed ordered interaction word.

The cost will describe discrepancy of generator actions on normalized recognized channels. It is not assumed to be the complete thermodynamic energy or entropy. The interaction topology, identities of source and receive cuts, and earlier memory are parts of the retained native packet. They are not inferred from a numerical zero response.

## 2. NTO-19 — Cost selection from orthogonal recognition additivity

Let the response carrier be finite real V, dim V>=2, with its admitted positive pairing H already derived in the selected thermodynamic chart or supplied by the finite native representation. Write X^*=H^{-1}X^T H for operators. For a single residual vector v, consider a cost c_H(v) with the following **recognition-class requirements**:

1. It uses only the pairing H and the residual v, with no additional directional datum; it is invariant under every H-isometry (equivalently natural under a common change of frame when only these inputs are present).
2. It is nonnegative, vanishes at the zero residual, and adds exactly on H-orthogonal complementary residuals: c_H(v+w)=c_H(v)+c_H(w) when v^T H w=0. This is the cost-level recognition ledger requirement, motivated by the complementary native cut in CF-2 and U31; the actual squared norm has precisely this ledger.
3. The same unit-residual normalization is used on every normalized edge and every represented channel. For definiteness c_H(e)=1/2 for H-unit e, which fixes a common dimensionless cost unit. There are no independently adjustable edge-specific cost units in this model.
4. A complete tagged orthonormal input basis is used once per recognized independent direction; the cost of the tagged residual columns of an operator E adds over those tags. Repeated descriptions of the same direction do not create new independent channels. This is a span-normalized operator recognition, not a rule about statistically independent repeated physical preparations.

**Selection theorem.** These requirements uniquely imply

\[
 c_H(v)=\tfrac12 v^THv,\qquad
 \mathcal C_H(E)=\tfrac12\operatorname{Tr}(E^*E).
\tag{1}
\]

No quadratic ansatz for c_H is required. **Proof.** Isotropy gives c_H(v)=f(v^THv), because an H-isometry takes any two vectors of the same norm to one another. In dim>=2 choose orthogonal vectors of squared norms a,b>=0. Requirement 2 implies f(a+b)=f(a)+f(b). Nonnegativity makes f monotone on the nonnegative reals. Additivity and the unit normalization first give f(r)=r/2 for nonnegative rational r; bounding a real by rationals gives f(t)=t/2. This is a proof about finite orthogonal balance and ordinary real arithmetic, not a postulated time-limit dynamics. Summing the resulting squared output norms on a complete H-orthonormal source basis e_i gives (1), which is basis-independent by trace invariance. Positivity and a common cost unit leave an overall positive multiplier if no unit is fixed; that multiplier cancels from a stationary minimum.

This norm is the standard invariant Hilbert–Schmidt form on the admitted carrier. U28 independently classifies the preserved positive forms for its *complete connected real interaction catalogue* as a single scalar line, in its normalized representation. It supports why an additional freely oriented bilinear cost would be incompatible with that full specified family. We do not identify every NT/TLM chart with U28's connected graph or assume arbitrary restricted physical controls have this uniqueness. The theorem above uses the explicitly stated stronger isotropic cost-class requirement.

**Boundary:** invariance alone does not imply (1). For example c_H(v)=||v||_H^4 is positive and invariant with a suitable common unit, but with nonzero orthogonal v,w its cross term violates exact complementary additivity. An anisotropic cost may also be covariant if genuine extra data are supplied. It is the no-extra-direction and complete orthogonal ledger requirements, not abstract symmetry alone, that select (1). Unit normalization is conventional; physical energy units and whether a material realizes the recognized cost are external obligations.

## 3. NTO-20 — Normalize a cut before deriving its coupling

Let R denote a matrix of spanning columns of an actually admitted recognized subspace (for instance columns of B=H^{-1}C^T from NTO-8). Form the unique H-orthogonal projector P_R onto its span. For independent columns,

\[
P_R=R(R^T H R)^{-1}R^T H.
\]

For redundant columns take any independent spanning subset, and for the zero span use P_R=0. Do not invert a singular Gram or pretend duplicate columns increase rank.

**Proof of uniqueness/covariance.** The displayed operator is idempotent, H-self-adjoint, and fixes the given span; it annihilates precisely the H-orthogonal complement. This characterizes it uniquely, so any change of spanning basis, repeated columns or nonzero rescaling preserving the span gives the same P_R. With common invertible frame T and H'=T^{-T}HT^{-1}, R'=TR, one obtains P_R'=TP_RT^{-1}. A common scale multiplier on H also cancels. Mixing *physical source and observer port identities* can change their separate recognized subspaces; this is not merely relabeling a basis of one fixed subspace.

For a directed comparison into cut Q from cut P, take the **declared one-pass chronological recognized transfer**

\[
T_{Q\leftarrow P}=QP.
\tag{2}
\]

The input is recognized by P then by Q. This consumes the CF-2 tagged cut operation: applying the next recognized cut to the earlier retained branch composes the native projectors, not a numerical estimate of coupling. An independent comparison path between frames, if present, must be inserted explicitly between P and Q. Here all cuts are already compared in the common frame. The complement (I-Q)P is retained in the complete ledger; it is not passed through as if it were QP. Longer ordered words may be used when that is the actual protocol.

For the generator discrepancy D=X_i-X_j on this interface, NTO-19 fixes the normalized discrepancy cost

\[
\boxed{\mathcal E_{Q\leftarrow P}(D)
=\tfrac12\operatorname{Tr}\big((DQP)^*(DQP)\big).}
\tag{3}
\]

This is the previous NTO-13 comparison norm with its complete orthonormal source instead of unnormalized probe columns and with its effective transfer now selected by the two actual cuts. A complete H-orthonormal carrier basis includes zero output directions for an incomplete cut, so it does not fabricate missing channels. Formula (3) is defined before measuring the proposed kinetic response and is invariant under simultaneous H/cut/generator frame changes. It is a *span-normalized single-word model*: statistically repeated trials and genuinely distinct sequential interactions must be recorded separately if relevant. No physical noise averaging or rate is inferred from this normalization.

## 4. NTO-21 — Coupling strength from the native involution invariant

For two H-orthogonal cuts P,Q the total one-pass transferred squared unit response is

\[
\boxed{w(P,Q)=\operatorname{Tr}\big((QP)^*(QP)\big)
=\operatorname{Tr}(PQ).}
\tag{4}
\]

The proof is cyclicity of trace, idempotence and self-adjointness: (QP)^*(QP)=PQP. This positive operator is bounded above by P because I-Q is positive. Consequently

\[
0\le w(P,Q)\le\min(\operatorname{rank}P,\operatorname{rank}Q),\quad
w(P,Q)=0\ \Leftrightarrow\ QP=0,\quad
w(P,Q)+w(P,I-Q)=\operatorname{rank}P .
\tag{5}
\]

The last equation is the exact complementary transfer ledger. The symmetric scalar w(P,Q)=w(Q,P) is not the complete ordered transfer; QP and PQ can differ, and the full word is separately retained. It is frame and span-basis invariant. The comparison with a complement fixes the degree-one transfer strength in the selected normalized ledger; reweighting by w² generally fails (5). This is not an assertion that all possible physical couplings are scalar overlaps.

In real rank two for rank-one cuts P=(I+N)/2,Q=(I+J)/2, the normalized traceless H-self-adjoint native involutions N,J square to I. Let sc denote the normalized scalar trace, matching NT-1's scalar-part operation in the faithful two-dimensional real representation. Then directly

\[
\boxed{w(P,Q)=\tfrac12(1+\operatorname{sc}(NJ)).}
\tag{6}
\]

This is a dimensionless invariant of the cut relationship, not an extra fit coefficient. In normalized H-orthonormal coordinates it is cos²(theta) for unit directions of the two cuts (theta the angle between their lines). It does not assign the cosine of an uncalibrated geometric diagram. Both the native involution trace and complete projection transform covariantly.

The relation to the ordered seam is exact:

\[
\boxed{\|[P,Q]\|^2_{HS,H}=2w(1-w)=\tfrac12-2(w-\tfrac12)^2.}
\tag{7}
\]

**Proof.** For rank one, PQP=w P, QPQ=w Q. Expand the trace of (QP-PQ)(PQ-QP) and use those identities; it is 2w-2w². The maximum is w=1/2, where the two complementary strengths are equal and the line angle is 45 degrees in H. In this rank-two realization the corresponding traceless involutions anticommute (their anticommutator is Tr(NJ)I). Thus the diagonal/equal-recognition cut has both a rigorous maximum noncommutation property and a balanced visible/hidden transfer. It is not a theorem that all physical observers choose the 45-degree cut. At w=0 and w=1 the commutator vanishes for different reasons (orthogonal vs identical rank-one cuts), so a zero seam norm alone is not a separating observer.

For the 2D H-skew generator line, take R_0^*=-R_0, R_0²=-omega² I. For D=dR_0 the cost (3) becomes

\[
\mathcal E_{Q\leftarrow P}(D)=\tfrac12\omega^2 d^2 w(P,Q).
\tag{8}
\]

The common factor omega² cancels from stationary selection. Therefore the weights in the NTO-14 rank-two joint law are exactly the invariant transfers for its three declared edges. This conclusion is not valid as a single scalar stiffness for arbitrary rank. There (3) gives the positive Gram operator on the skew space by polarizing D→DQP; the general normal block of NTO-13 must be used. Example: on R³ the rank-one transfers onto e1 and e2 both have strength 1; a rotation in the (e2,e3) plane annihilates e1 but not e2, so they yield different stiffness operators. Moreover, D may reunite intermediate orthogonal branches, and a merged untagged error ||DP||² need not equal ||DQP||²+||D(I-Q)P||². The missing signed seam cross term is 2 Re Tr((DQP)^*D(I-Q)P); it vanishes in the rank-two skew case because D^*D is scalar, or when the images are orthogonal. Equation (5) is the transfer ledger itself, not permission to erase a general later seam. The earlier CF-2/U31 retention discipline remains necessary.

## 5. NTO-22 — Joint selection without fitted edge strengths, on the actual λ source

At each of the four boundary/internal nodes of the NTO-14 graph declare its recognized subspace. For the particular two-port experiment, the source boundary and source internal node share the first stationary source-response cut P; the observer internal and its memory boundary share the second cut Q. This retains memory-generator values separately from their recognized subspace. The three transfers are then P,QP,Q. Choosing these roles is part of the experiment (the normalized source and receiver port labels are the actual TLM readings f=-lambda_V,-lambda_S); the invariant formula does not secretly identify membership of the memory cut with a numerical generator.

For rank-one P,Q, (4) gives sigma=1, c=w(P,Q), nu=1. Therefore by NTO-14 the stationary loading fractions are selected without adjustable edge multipliers:

\[
\boxed{a=\frac{1+c}{1+2c},\quad b=\frac{c}{1+2c},\quad
 X_s=M+a(K-M),\quad X_o=M+b(K-M).}
\tag{9}
\]

The lag fraction is a-b=1/(1+2c). The determinant 1+2c>0 even if the recognized interface vanishes. If c=0 the source retains its drive and the observer retains its memory: the alignment/load interface is absent. The independent paired kinetic receive operation of NTO-9 remains a separate measurement, so vanishing of this comparison strength does not prove all physical source–receiver interactions vanish. Identical rank-one cuts give c=1, fractions 2/3 and 1/3. At the balanced 45-degree cut, c=1/2, fractions 3/4 and 1/4. With complete full-carrier cuts, all three strengths equal the carrier rank, also fixing fractions 2/3 and 1/3.

**Actual source derivation.** Use TLM-T5's source family u_m=10s-10v+s²+sv+(5/2)v²+(m/2)s²v. In its stable patch,
\[
H=\begin{pmatrix}a&b_H\\b_H&5\end{pmatrix},
\quad a=2+mv,\quad b_H=1+ms,\quad\Delta=5a-b_H^2,
\quad S=1+s,\quad V=1+v.
\]
The actual NTO-8 readouts are f=(Sa,5V) with C=df=[[a,mS],[0,5]]. Set P and Q to the H-orthogonal spans of the first and second actual columns of B=H^{-1}C^T respectively. Their Gram matrix G_0=C H^{-1}C^T has entries
\[
(G_0)_{11}=\frac{a[\Delta+(mS-b_H)^2]}{\Delta},\quad
(G_0)_{22}=\frac{25a}{\Delta},\quad
(G_0)_{12}=\frac{5a(mS-b_H)}{\Delta}.
\]
Multiplying the two rank-one projectors gives c=(G_0)_{12}²/((G_0)_{11}(G_0)_{22}). Since mS-b_H=m-1,
\[
\boxed{\displaystyle
c(s,v)=\frac{(m-1)^2}{\Delta(s,v)+(m-1)^2},
\qquad
c(0,0)=\frac{(m-1)^2}{(m-1)^2+9}.}
\tag{10}
\]

This is an exact source-layer prediction of contact, not inferred from kinetic coefficients or fitted alignment angles. The point values of all six Lambda entries are the same for all m, and the NT curvature at p depends on m². In particular m=1 and m=-1 have identical curvature but recognize different source/observer overlaps. The first Lambda layer distinguishes them.

Use NTO-15's existing selected response, with reference memory M=0, gamma=q=1, R_0=F^H_sv for m=1, omega²=25/11664, k=m², x=ak,y=bk. The invariant loading then predicts
\[
(L_a)_{12}=\frac{25}{81}\frac{AB}{A^2+\omega^2 B^2},
\qquad
A=1+xy\omega^2,\quad B=x-y .
\tag{11}
\]
Here the TLM identity (C R_0 H^{-1} C^T)_12=25/162 is from NTO-10/15. The full response uses relative ordered source/observer Cayley maps, with the two independently declared reference branches of NTO-9; neither gamma nor q nor branch choice is derived from overlap. Exact witnesses:

| source m | c | predicted (L_a)_12 |
|---:|---:|---:|
| 0 | 1/10 | 0 |
| 1 | 0 | 3600/11689 |
| -1 | 4/13 | 158031905850/828067184093 |
| 2 | 1/10 | 11367108000/11340213001 |
| -2 | 1/2 | 9391200/15441169 |
| 4 | 1/2 | 40200/19981 |
| 5 | 16/25 | 385922974500000/168009442279681 |

The decisive contrast is m=1 versus -1: identical point H, point Lambda and selected curvature, different recognized port relationship and hence different source loading under the same invariant cost. One cannot infer the kinetic coefficient from the curvature scalar alone; the actual source response sensitivities must be retained. This is a dimensionless synthetic prediction for the specified protocol, not an assertion about a material's measured conductivity. For m=0 with a compatible previously retained M=R_0/2, the selected interface still has c=1/10 and the prior-memory mechanism gives L_a,12=-5804990496000/45158249910121 under this protocol, whereas M=0 gives zero. Current flatness and erased history remain distinct.

## 6. NTO-23 — Higher λ layers and ordered recognition change the coupling

**Finite tower compatibility.** On TLM's J_N store actual j^(N+1)Lambda and recover j^N H,C,K via NTO-7/11. Use the columns of the contextual B=H^{-1}C^T to construct P and Q over J_N. For a locally constant-rank normalized subspace choose an independent column basis with invertible point Gram, then the projector inverse exists because the positive-degree ideal is nilpotent. On rank-changing strata no such full-rank projector inverse is inferred from a zero point gram. The projection construction is independent of a compatible invertible change of spanning basis, by the same algebraic cancellation; positivity/orthogonal decomposition is a pointwise assertion on the admitted actual source, not a new positive Hilbert structure on the formal nilpotent algebra.

Construct c=Tr(PQ) in J_N, then loading (9) with denominator 1+2c whose point term is positive, and perform the actual source/observer Cayley and readout. Truncation preserves products, transposes and existing inverses, and the lambda derivative consumes the one extra input layer. Thus the complete selection/response satisfies the typed NTO-17 commuting zero-specialization at every lower output order j, with corresponding source input order j+1. Even when c(p)=0, the graph/contact protocol is not singular: one may have higher contact derivatives and other anchored edges still select the generators. Full cut, source and ordered memory information is retained in the output packet.

**Structural vs merely visible zero.** In the source family (10), m=1 imposes an actual structural identity c(s,v)=0 throughout its stable chart. This is stronger than merely c(p)=0. A different stable germ u_1+s²v², admissible near p, preserves the point H, C, Lambda and NT curvature and even the first H jet at p, so it has the same point coupling zero. But differentiating its actual potential gives
\[
c(s,v)=\left(\frac65s+\frac43v\right)^2+\text{terms of total degree at least 3}.
\tag{12}
\]
Proof: at p its G_0,11=2, G_0,22=50/9 and G_0,12=0. The independently differentiated mixed Gram entry has linear term 4s+(40/9)v. Dividing the square by the positive constant product 100/9 gives (12). Thus one point zero and even its first contact derivative are blind to the new second contact layer. The two germs have the same source-dependent point curvature and local cross-response, but can be separated by higher source λ layers. This is a direct native recognition distinction, not an identification of the deformation parameter with time.

**Word invariance versus different interaction.** A new admissible chronological word is a new recognition interaction, not a change of probe basis. For rank-one cuts PQP=cP implies (QP)^n=c^{n-1}QP for n>=1. Hence the same normalized trace cost applied to an admitted n-pass alternating transfer selects

\[
w_n=\|(QP)^n\|_{HS,H}^2=c^{2n-1}.
\tag{13}
\]

For example c=1/2 gives w_1=1/2 and w_2=1/8. No hidden weight was changed; the ordered word changed. The full earlier/later ledger must keep the actual word and the rejected complementary channels. A memory update based on a new recognized word may therefore select different coupling even if source geometry and endpoint labels agree. Equation (13) is a finite operator statement, not a Markov assumption about repeated independent trials or a claim that unobserved channels were dissipated. It supplies an exact protocol discriminator.

## 7. NTO-24 — What is still not forced by algebra?

The new result proves cost uniqueness up to common normalization **and** invariant edge strengths for the declared complete span-normalized one-pass cut-comparison class. It removes the previously free numerical stiffnesses in (9); even in the explicit TLM family the strength function is now fixed by the actual source layers and the recognized ordered interface.

Three non-selection boundaries are equally important:

- **No preferred rank-one cut in a wholly isotropic carrier.** If no orientation data beyond H are retained, any natural choice P(H) of a rank-one H-self-adjoint projector would have to commute with every H-isometry. In an H-orthonormal frame a reflection/rotation can send its line to its orthogonal complement, contradicting this invariance. Only scalar projectors 0 or I commute with the full orthogonal family. Thus actual source port labels/earlier memory or another symmetry-breaking selection law are required to choose a distinguished observer. A 45-degree maximum of a specified comparison is not evidence that every observer chooses that cut.
- **Invariance does not choose the chronological word or cost axioms.** (13) supplies two different values from the same P,Q under different admitted words, each covariant and obtained from the same normalized trace rule. Also the invariant quartic alternative violates the chosen additive ledger; abandoning that ledger permits it. The equilibrium source, without an ordered recognition protocol, cannot uniquely select a universal physical interaction cost. The result selects among costs using the explicitly imposed complete-cut additivity and common cost unit, not by guessing a material coefficient.
- **No absolute physical coupling from common scaling.** Multiplying all edge costs by the same positive constant leaves (2) of NTO-13 and its stationary generators unchanged. Even perfect measurements of all such stationary selection ratios cannot recover that common absolute scale. The dimensionless overlaps are invariant, but an absolute energy, time/rate scale, NTO-9 gain and protocol parameter require a physical adapter and additional independent evidence. The quadratic cost is the unique specified recognition cost, not automatically a microscopic kinetic law or physical thermodynamic free energy.

**Prospective discriminator.** Independently reconstruct the Lambda source layers and calibrate H; predeclare source/observer port subspaces and permitted chronological transfer. Normalize by their actual spans; predict c and all three overlap-based strengths before measuring coupled generator motions. Test the NTO-18 current-balance residual and both individual returns, not only L (which can be blind to joint loading). Compare two actual sources with equal calibrated curvature and differing contact, a balanced 45-degree case, an orthogonal-contact case, and altered memory. Compare a repeated-transfer word with the one-pass word, with complete complementary records. A mere probe relabel, scale, or duplicate should change neither predicted normalized projector nor contact; a physical repetition with new evidence is a separate protocol, not a relabel. Control gain, clocks, direct reference branches, uncertainty, parity and field reversal separately. If predicted strengths/loading and held-out kinetic response disagree, the selected normalized recognition rule or its calibration is rejected. No refit of a per-edge multiplier to the tested coefficients is permitted in this class.

This is a concrete candidate for the next material experiment. It does not establish Onsager-Casimir violation in actual graphene. One must validate conjugate forces/fluxes, actual observer/source dynamics and the role of the ordered recognition law in a material before making that claim.

## 8. Exact Python certificate and source boundary

[Verifier](verify_invariant_coupling.py), [deterministic certificate](INVARIANT_COUPLING_CERTIFICATE.json). The verifier imports only the preserved NTO-7 and NTO-13 reference verifiers and standard-library Fraction/rational jets. It evaluates actual TLM sources m=-5,-2,-1,0,1,2,4,5 and an independently differentiated quartic perturbation. It tests idempotence, complementary strength, duplicate/scale/basis invariance, nonorthogonal common frame covariance, native involution trace, maximum noncommutation, repeat-word contact, independent Gram normal solve and energy excess, actual relative return and signed kinetic response, higher-rank zero-direction and seam controls, source/observer fixed roles, higher source jets and their truncation. It checks the actual analytical contact germ (10) as well as the point values. It does not claim finite fixtures prove the written general theorems; the proofs and hypotheses are supplied above.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/verify_invariant_coupling.py --check

Python 3.12.16 generation then byte-for-byte check: **947 exact controls passed**. SHA-256 330eaeba71c7c7b04bced505d9ae0ff8e38ff89a568e6fad4f670389f9d67ca5. The certificate commits the sorted unique check names by SHA-256; all controls execute on every replay. No upstream certificate or engine changed.

Application-first Python replay (pinned global_applications.py): 15 challenges, 30 examples, 30 reversals, 30 missing-input rejections, 90 portable transitions, commitment 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5. The cold-chain fixture retains the six-minute excursion excess from an 18-minute event against a 12-minute allowance; independent real loggers/custody validation still required. NTO-13–18's prior 1926-check certificate was also replayed successfully without changing it. Neither replay is physical data for this development. No main-branch merge or CI execution is claimed.

Sources at Publications 6f8c92b33da4589bde995cf7dfa1ba651c68a1bf:
- [CF-1/2](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/coherence-first-thermodynamics/THEOREM.md), native involutions, complementary cut, ordered recognition and seam retention.
- [U28](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md), native connected form-classification with independently declared control family.
- [U30–U32](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md), positive response norm, frame covariance, complementary/seam ledger.
- [U36](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/SOURCE_RESPONSE_AND_GRAVITY_TESTS.md), local quadratic cost and stationary graph balance, no general relaxation.
- [NT-1/3](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-thermodynamic-curvature/THEOREM.md), native scalar trace and selected stable response pairing/curvature.
- [TLM](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-tvsp-lambda-matrices/THEOREM.md), actual source/context jets and cubic family.
- NTO-7–12 and NTO-13–18 at 1f8060668d324b0bde218493339c88c9f4beec63, preserved parent source Jacobian, joint normal selection, relative Cayley response, and retained-memory gate.

| Gate | Status |
|---|---|
| Positive invariant complete orthogonal residual cost | Unique up to common unit, written proof under explicit recognition axioms |
| Span-normalized cut transfer strength | Derived exact native trace/involution invariant, no fitted scalar edge weights in specified class |
| Equal complementary contact and maximum cut noncommutation | Exact rank-two theorem, not universal observer selection |
| Joint source/observer selection from actual Λ-source layers | Explicit coupling (10), response prediction (11), exact finite controls |
| Higher contact layer at a point-zero reading; repeated-word weights | Written identities and exact counterexamples |
| Unique protocol/cut-word/physical interaction and absolute dimensional constants | Open; explicit non-selection and common-scale obstruction |
| Experimental graphene/Onsager-Casimir test, external review and priority | Not performed |

Linear projection, trace norms, relative angle identities and quadratic minimization are established mathematics. The research contribution claimed here is their source-bound, additive recognition selection of the **dimensionless coupling ratios**, exact distinct equal-curvature predictions and a typed experimental non-selection boundary. All earlier certificates are frozen.

