# Native thermodynamic return and Onsager reciprocity — NTO-1 to NTO-6

20 December 2026. Written research continuation of NT-2/3/5/6/7 and the Nyquist–Onsager/typed-vector audit. Not a replacement of a frozen paper or certificate. The finite theorems below use a declared transport/readout adapter; the kinetic law of a specific material is not derived or measured here.

## 1. The missing relation

Which comparison is being formed? Two routes start in the same state and end at the same calibrated state; the earlier cut retains the order of the two routes, and a later crossed force/flux reading can distinguish them. The question is not whether an antisymmetric array can be called curvature. It is whether a return defect measured **before and separately from** the kinetic coefficients predicts their antisymmetric part.

NT-7 already proves, for constant L, that the central process form beta=(Lx)^T dx has F_ij=L_ji-L_ij. That equivalence is valid but uses L to construct its curvature; it cannot independently predict L. NT-3 instead selects A^H=(1/2)H^(-1)dH and F^H_ij=-[H^(-1)d_i H,H^(-1)d_j H]/4. NT-5 allows a prior ordered memory connection C=A-M. NT-6 and V4 retain the distinction between full transport, observer compression and a finite face defect. The new question is to connect these latter, **independently specified** geometrical inputs to a kinetic experiment.

## 2. Native packet and admitted return

Start with an admitted finite stage of the lambda/compass hierarchy carrying its typed vertices, ordered word, winding, Smriti and complete-state cut ledger, plus a declared transport functor on that stage. Retain these channels even when a returned matrix is I. This continuation does not construct a universal lambda carrier or make an arbitrary word an RKF12-admissible cut.

For a selected pair of paths p,q from a common source o to target v, let P,Q:V_o->V_v be their independent invertible ordered transport maps (later arrows multiply on the left). They must be calibrated on the transport carrier without using the kinetic coefficients under test. The source pairing g and target pairing g_v are positive definite; the particular model assumes both maps preserve these pairings. In the smooth NT-3 adapter this follows from metric-compatible transport. In an open NT-5 adapter C=A-M it requires M to be skew for the transported pairing when A is compatible. Otherwise this paper's isometric theorems do not apply.

Define the return and its finite defect at the source:

\[
U=Q^{-1}P,\qquad D=U-I.
\]

Then U is g-orthogonal, U^* = g^{-1}U^Tg=U^{-1}. For a V4 triangle choose Q=U_02 and P=U_12 U_01; the existing F_012=Q-P gives D=-Q^{-1}F_012. Reversal exchanges p and q, giving U^{-1}. Here U is an endomorphism of the source, not a flux map. This is independent information, not a name for L-L^T. U=I means **relative return flatness for this pair**; it does not prove all loops are flat or that the full native record has returned. The usual contractible-loop curvature condition additionally needs a sufficiently rich family of loops; winding and seam periods remain distinct.

The force space X and its flux dual X* are separately typed. Let B:X->V_o be a predeclared linear probe/transduction, S:X->X* symmetric, and mu>0 a common calibration coefficient after dimensionless normalization. The two orientations must use the same S,B,g,mu. Define the observer's proposed flux reading by adding an orientation-even background to a returned, paired probe:

\[
J_\pm(x)(y)=S(x)(y)+\mu\,g(By,U^{\pm1}Bx).
\]

Equivalently, in calibrated dual coordinates J_\pm=L_\pm x and

\[
L_\pm=S+\mu B^TgU^{\pm1}B.
\tag{1}
\]

This is a **constitutive measurement hypothesis**, specified before observing crossed kinetic coefficients. It is not forced by the existence of a connection. It may be physically wrong; Sections 6–7 specify what would falsify it. It is also not a definition of what physical time reversal does. Both the complete input and the output packet retain the paths, ledger, geometric comparison and flux matrices. A conventional kinetic matrix in this paper is the additional projection of that packet.

## 3. NTO-1: paired response and the finite Onsager sector

Let K=(U-U^*)/2 and E=(U+U^*)/2-I. They are respectively g-skew and g-self-adjoint.

**Theorem NTO-1.** For the admitted packet and measurement hypothesis (1),

\[
L_-=L_+^T,\quad
(L_+)_a=\mu B^Tg K B,\quad
(L_+)_s=S+\mu B^Tg(I+E)B.
\]

The exchanged orientation has the negative skew and the same symmetric part. If U=I then (L_+)_a=0 and L_+=L_-=L_0:=S+\mu B^TgB. For any x the scalar production candidate is x^T(L_+)_s x=x^T(L_-)_s x. If S - mu B^TgB is positive semidefinite, both orientations have nonnegative production. Strict positivity follows when that difference is positive definite.

**Proof.** Orthogonality gives gU^{-1}=U^Tg, and S is symmetric. Substitute into (1). For x, Cauchy–Schwarz in g and ||U Bx||_g=||Bx||_g bound g(Bx,U Bx) below by -||Bx||_g^2. The skew form evaluates to zero on equal arguments. This proves every assertion, including the sign bound, without assuming microscopic reversibility. The latter is an additional physical hypothesis, not an inference from the sign of production.

The result is covariant. With independent source and force frames G,F, transport maps transform by source/target conjugation, U'=GUG^{-1}, g'=G^{-T}gG^{-1}, B'=GBF^{-1}, S'=F^{-T}SF^{-1}. Substitution gives L_\pm'=F^{-T}L_\pm F^{-1}. This is the dual force/flux congruence in N2, not an identification of an endomorphism with a bilinear form.

**Restricted zero-specialization.** On admitted packets with U=I, let pi_0 on inputs retain S,B,g,mu but forget the ordered/ledger channels, and pi_0 on outputs retain the force/flux law. The classical construction C_0(S,B,g,mu)=S+mu B^TgB gives pi_0(C_lambda(packet))=C_0(pi_0(packet)) exactly by (1). The equality is about this declared specialization, not all zero-readings or the completed universal hierarchy. The full output retains the forgotten channels. In particular L_a=0 is a zero **recognition** of the alternating readout, and is not automatically the zero-specialization domain U=I.

## 4. NTO-2 and NTO-3: how much curvature does an asymmetry reading see?

Use operator and Hilbert–Schmidt norms induced by g (equivalently conjugate matrices by a square root of g); the notation below is for endomorphisms on the source. Assume first that B is an isomorphism (full calibrated probes). Then K is exactly recovered from L_a by conjugate unpairing, K=mu^{-1}g^{-1}B^{-T}L_a B^{-1}.

**Theorem NTO-2 (exact finite detectability).** If ||D||_op <= r < 2 then

\[
\sqrt{1-r^2/4}\,\|D\|_{HS}\ \le\ \|K\|_{HS}\ \le\ \|D\|_{HS}.
\tag{2}
\]

In this near-return sector, L_a=0 is equivalent to U=I for a *single admitted pair* with full probes. No sampling limit is needed. Outside this sector K=0 exactly when U^2=I. In particular U=-I has a nonzero defect but a zero skew.

**Proof.** K=(U-I)(I+U^*)/2. For T=(I+U^*)/2, TT^*=I-D^*D/4 (multiply out using U^*U=I and normality of D). Hence (1-r^2/4)I <= TT^* <= I. Taking the trace of DTT^*D^* proves (2). K=0 iff U=U^{-1}, equivalent to U^2=I. In an orthogonal carrier those involutions have eigenvalues +/-1. A half-turn is a counterexample even on an oriented two-dimensional carrier. The bound correctly degenerates at r=2.

**Theorem NTO-3 (complementary readout and exact balance).** Skew alone is not a separating observer, whereas keeping the orientation-even change relative to the flat calibration together with the skew recovers D exactly:

\[
D=E+K,\quad \|D\|_{HS}^2=\|E\|_{HS}^2+\|K\|_{HS}^2,\quad
D=\mu^{-1}g^{-1}B^{-T}(L_+-L_0)B^{-1}.
\tag{3}
\]

In addition

\[
E=-\tfrac12D^*D,\qquad U=I+E+K.
\]

**Proof.** Symmetric and skew operators are orthogonal in the g-HS pairing. Expand D^*D=2I-U-U^* to give the even readout and use the invertible B in (1). Therefore the two channels form a separating packet for the matrix defect, although they still cannot recover arbitrary distinct ordered histories with the same U. The quadratic even channel is negative semidefinite for the source pairing. This is an exact finite identity and an additional predicted sign, not a dissipative entropy theorem. A loop-independent positive background can keep total production positive.

If B is not onto, the compressed map K -> B^Tg K B can annihilate nonzero K. Its exact separating condition on an admitted defect class is trivial kernel of this linear observation on the differences of the class (or on all admitted skew directions for a flatness test). A rank-one force probe cannot detect *any* alternating two-form on its own, no matter how precise it is. The full rank assumption cannot be replaced by one zero scalar. No universal observer separation is claimed.

## 5. NTO-4: source curvature enters the predicted crossed coefficients

For a triangle let F=Q-P as in V4. Since D=-Q^{-1}F, the following is exact at finite resolution:

\[
(L_+)_a=-\frac{\mu}{2} B^Tg
\left(Q^{-1}F-(Q^{-1}F)^*\right)B.
\tag{4}
\]

This is the typed geometric-to-kinetic bridge under (1). In particular it is not the NT-7 curvature defined from a measured L. The difference is experimentally consequential: (4) is capable of failing if an independently calibrated path defect and response disagree.

**Proof.** Substitute D into K=(D-D^*)/2 from NTO-2 and then NTO-1. No continuum or infinitesimal assumption.

An optional smooth adapter uses the NT-2 orientation +i,+j,-i,-j, with U=I-epsilon^2 F^C_ij+o(epsilon^2), and metric compatibility so (F^C_ij)^*=-F^C_ij. Then at the base

\[
(L_+)_a=-\mu \epsilon^2 B^Tg
(F^A_{ij}-(D_AM)_{ij}+[M_i,M_j])B+o(\epsilon^2).
\tag{5}
\]

In the particular NT-3 strain connection with M=0, (5) becomes

\[
(L_+)_a=\frac{\mu\epsilon^2}{4}B^Tg
[H^{-1}\partial_iH,H^{-1}\partial_jH]B+o(\epsilon^2).
\tag{6}
\]

Here g is the independently calibrated base metric of that adapter. A physically calibrated equilibrium Hessian and connection selector are inputs, not the tested kinetic coefficients. The leading order follows from NT-2 and NTO-1; it is not the definition of the finite zero cut. The source convention and order fix the sign. With memory a metric-compatible C can be flat even when A is not; only the chosen relative connection is read by this model. An unrestricted native M need not be metric compatible and must not be inserted without checking that condition. Global relative flatness and winding/complete-state return still have separate gates.

**Non-identifiability boundary.** Without (1) or another physical bridge, no law taking only F^H (or any freely supplied transport) as input determines L_a. For the very same independently declared flat U=I, choose ordinary kinetic L=I or L=I+tR, t nonzero and R=[[0,-1],[1,0]]. Both have identical positive production, different skew, and are admissible as abstract response arrays; the second is outside (1) with symmetric background. Conversely the curved cubic NT-4 fixture and its quadratic deletion share the same symmetric positive point Hessian, and one can attach a symmetric kinetic matrix to either without violating any of N2's algebra. Therefore neither reciprocity implies all native curvature vanishes nor arbitrary native curvature implies nonreciprocity. Equation (4) is a predictive **conditional model**, not a universal identity of two previously independent carriers.

## 6. NTO-5: exact hand controls, parity and zero as cut

Use rational two-dimensional g=B=I, S=2I, mu=1, R=[[0,-1],[1,0]], so R^2=-I. Admit a finite graph pair Q=I, P=U, e.g. direct identity and two-edge path with first edge I and second U. These are mutually isometric and are declared *before* forming any L. (The path embedding into a physical thermodynamic apparatus remains open.)

| Return U | Defect D | L_+ | L_- | Skew of L_+ | Distinction |
|---|---|---|---|---|---|
| I | 0 | 3I | 3I | 0 | flat reference |
| (3I+4R)/5 | (-2I+4R)/5 | (13I+4R)/5 | (13I-4R)/5 | 4R/5 | signed pair |
| (3I-4R)/5 | (-2I-4R)/5 | (13I-4R)/5 | (13I+4R)/5 | -4R/5 | opposite order |
| -I | -2I | I | I | 0 | hidden half-turn |

Each row follows by matrix substitution. In the middle pair D^*D=(4/5)I, hence ||D||_HS^2=8/5, ||K||_HS^2=32/25, ||E||_HS^2=8/25. Equation (2) is attained with r^2=4/5, since 1-r^2/4=4/5. The equal production in the two middle rows is (13/5)||x||^2; the cross-coefficients reverse sign. A one-dimensional compression B=e_1 gives the identical response 13/5 for both. The half-turn has skew zero but even channel E=-2I, distinguished by (3) from I. The finite example -I can also be obtained from the ordered EMK KIR paths RK and KR of V1, since RK=-KR and both are isometries with g=I. That witness concerns the finite admitted graph, not a claim that a smooth oriented two-dimensional compatible connection permits orientation-reversing edges.

This gives an operational meaning to **zero as cut**: a zero skew can be a true relative return, a half-turn lost by the alternating observation, or an orientation lost by the chosen probes. A return with an extra full turn or an inserted cancelling word is still another full record even when U=I. Equation (3) repairs only the matrix distinction. It does not identify arithmetic zero with a new physical entity. The ordered native ledger must separately recognize actual complete-state return.

**Physical reversal check.** Onsager's original microscopic-reversibility assumptions and Casimir's reversal/parity conditions are independent physical content (Onsager I/II, DOI 10.1103/PhysRev.37.405, 10.1103/PhysRev.38.2265; Casimir, DOI 10.1103/RevModPhys.17.343). If an identified physical reversal acts as inverse path transport, preserves g,S,B,mu after calibrating frames/parities, then (1) gives the transpose relation in those parity-corrected frames. In fixed physical force coordinates with parity matrix Pi=diag(±1), the hypothesis that the reversed preparation's calibrated response is Pi L_- Pi yields L_rev=Pi L_+^T Pi. Path reversal in this proof is not automatically time/field reversal. A nonzero fixed-oriented skew can coexist with this generalized reversal identity; calling every skew an Onsager–Casimir violation would be false. To challenge the conventional physical law rather than supply a new adapter compatible with it, one must independently establish its premises and test the full parity/field-reversal residual.

## 7. NTO-6: a prospective separation experiment and error gate

Falsifiable target: a calibrated two-force/two-flux device, initially in a reproducible reference state. Graphene or another thermodynamic material may be a candidate after specifying actual conjugate variables and a safe, realizable state-space loop. No specific sample or measurement result is supplied here.

1. Declare the normalized force coordinates, flux duals, parity under physical reversal, loop orientation, protocol state variables, B,g, and the common response/calibration model before observing held-out crossed coefficients. Measure the connection/transport on independent probe runs with enough independent directions to estimate U and the error in it. For the strain adapter, derive connection predictions from independently measured state-Hessian jets; do not infer U by inverting the very response matrices it is meant to predict.
2. Calibrate a no-loop reference L_0 and mu on separate training/reference runs. Freeze them and the independent geometry estimator. Use a full force basis, small perturbations about each matched prepared state, both orientation orders, and repeated randomized runs. Collect both cross-coefficients and the even diagonal/background change; log thermal drift, preparation, elapsed clock time if relevant, hidden bias fields, response nonlinearities and uncertainties. Match reversal and reference conditions rather than treating two different temperatures as the same state.
3. Predict, before held-out response observations, Delta L_+=mu B^Tg(U-I)B, Delta L_-=mu B^Tg(U^{-1}-I)B, their skew signs, equal symmetric changes and the complementary even-channel sign from NTO-3. Compare the complete matrices including their parity-corrected physical reversal. A held-out prediction failure rejects (1) for that preparation; neither redefining F from L nor fitting a fresh mu to each reversal is a repair.
4. In orthonormal, full calibrated probes (B=I,g=I after fixed normalization), with S,mu fixed and deterministic independently established bounds ||Uhat-U||_HS<=eta_U, ||L_a,meas-L_a,true||_HS<=eta_L, the triangle inequality and contractivity of taking skew give
\[
\|L_{a,\mathrm{meas}}-\mu\,\mathrm{skew}(\widehat U)\|_{HS}
\le\eta_L+\mu\eta_U.
\]
Exceeding this predeclared allowance falsifies the adapter or its error budgets. The same argument for the whole matrix change adds the baseline error eta_0 to eta_Lfull+mu eta_U. If mu has error at most eta_mu, add eta_mu||appropriate estimated return channel||_HS when using mu_hat and a bound on the true mu in the eta_U term. General B,g further require propagated calibration uncertainty; a fit residual alone is not independent evidence. If a certified upper bound r<2 on ||U-I||_op is available, (2) gives the quantitative inference ||D||_HS <= (||L_a,meas||_HS+eta_L)/(mu sqrt(1-r^2/4)) for the true adapter. A measured zero within error is a band, not exact equality.
5. Compare ordinary equilibrium reciprocal and Onsager–Casimir-compatible controls, non-geometric asymmetric kinetic controls, altered memory/reversal history, and blind/compressed probes. To connect the Nyquist signal variation audit, an independently calibrated Q_readout (not the path Q above) must map actual fluxes into the sample carrier and preserve the distinctions, accounting for acquisition aliasing and errors. No S1 score or sample count is rebranded as a curvature observation.

The candidate result is stronger than a post-hoc symmetry classification: the proposed relation predicts signs, magnitudes, even response changes, and its own sensor blind spot from a different measurement. Its universality would require a native dynamical selection of the physical transduction and independent repeated data, not further algebraic relabeling.

## 8. Provenance and evidence ledger

Read at Publications commit 6f8c92b33da4589bde995cf7dfa1ba651c68a1bf:

- [Native thermodynamic curvature NT-2–7](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/native-thermodynamic-curvature/THEOREM.md): independent connection selection, memory balance, compression, constant process-form equivalence.
- [Typed calculus V1–V4](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/emk-typed-vector-factor-calculus/THEOREM.md): carrier/dual distinction, face defect, half-turn blindness, full record and admissible factorization.
- [Nyquist–Onsager N1–N6](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/nyquist-onsager-matrix-audit/THEOREM.md) and [S1–S5](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/nyquist-onsager-matrix-audit/SIGNAL_VARIATION.md): exact entropy/skew split, sampling blindness, typed conditional measurement and no-go.
- [Thermodynamic foundation bridge](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/THERMODYNAMIC_FOUNDATION_BRIDGE.md): equilibrium Schur complement and separate kinetic gate.
- [Thermodynamic response correction](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/thermodynamic-response-corrections/README.md): independently measured skew entries, not an identity built from reconstructed gradients.
- [RKF factorization 12](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/thermodynamics/lambda_geometry/12_admissible_factorization_and_primitivity.md), as pinned in V3, for complete-state return prerequisites.

| Gate | Status |
|---|---|
| Relative path defect -> paired readout, gauge covariance, reciprocal specialization | Written proof conditional on independent transport and (1) |
| Quantitative skew detection and sharp half-turn obstruction | Written proof, full probes and stated near-return norm |
| Even/skew recovery and exact rational controls | Written proof and hand-derived examples; no new computational certificate/replay |
| Native NT-3 and NT-5 reduction | Exact finite face formula; optional conditional small rectangle using existing NT-2; compatible connection required |
| Full lambda/compass construction, microscopic kinetics/transduction selection, field/parity measurements | Open inputs; no universal derivation |
| Graphene/Raman thermal data, actual Onsager–Casimir violation, universal new law | No new measurements or confirmation |
| External review, implementation, novelty search | Not performed |

Application-first note: the repository's synthetic cold-chain example retains an 18-minute excursion against a 12-minute allowance, while the terminal reading alone can agree. This is the same *type* of lost-history problem, not a thermal reciprocity experiment. The offline application script and published fixture descriptions were inspected; no application script, certificate replay, numerical experiment or CI run was performed for this written continuation. Field validation requires independent loggers and custody/assay evidence. No published certificate or workflow has been altered.

The operator identities used here are ordinary finite linear algebra. Their role in this continuation is a typed candidate bridge and falsification contract between the existing independent native transport sector and reciprocal/non-reciprocal readings. No general priority claim is made.
