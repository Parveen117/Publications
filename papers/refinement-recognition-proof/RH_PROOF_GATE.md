# RRP-RH — A falsifiable proof gate for the RH programme

9 December 2026. This is a proof-system application contract, not an RH proof. The source is the actual arithmetic functional and the admitted waveform profile spaces of Publications, not a chosen comparison source. The hypotheses below say exactly what a future universal certificate would need to establish.

## 1. Inherited result and unreached quantifier

At Publications commit 0abd7a7e920d485c3e9fd9903a82e141b5c81f1c, BRT-T74 reports the working computer-assisted, all-admitted-profile estimate

    q_L[g] >= 4.0 x 10^(-33) ||g||^2
    for 0<L<=1 and g in D_L.                              (A)

Its derivation and computational evidence have their own stated scope and await external review. It does not cover all finite L>0.

ASM-1 equations (2)–(4) define the actual arithmetic form q_L, its admitted form domain D_L, and the precise equivalence RH iff q_L[g]>=0 for every L>0 and g in D_L. The separate closure audit CLA-T1 gives the actual-source moment formulation: positivity of M_a(p,p) for every real polynomial p, equivalently every actual moment bank D_N(a) positive semidefinite. The audit also records why source-independent cut-flow invariants and an arbitrary finite moment prefix do not close those universal quantifiers.

## 2. Compact-exhaustion gate (proposed target)

For each integer K>=1 and each integer j>=1, provide a written, source-specific algorithm/certificate C(K,j) proving *uniformly* that

    q_L[g] >= -2^(-j) ||g||^2
    for every 0<L<=K and every g in D_L.                   (B)

The algorithm must be proved to terminate and its soundness must hold for *every* K and j. It needs the actual arithmetic source, its exact prime-power activation regimes and boundary terms, sound basis/complement and operator-tail transfer, and an explicit way to compare the changing spaces D_L. The bounds need not have a single positive margin independent of K, nor a single finite computation covering all K.

**Conditional exhaustion theorem.** If the actual source admits C(K,j) for all positive integers K,j, then the all-width nonnegative inequality and RH follow by ASM-1 equation (4), for precisely its q_L and D_L.

Proof: fix any finite L>0 and admitted g; choose K>=L. If q_L[g]<0 and g is nonzero, select j so that 2^(-j)||g||^2<-q_L[g]. This contradicts (B). If g=0, the quadratic reading is zero. Hence q_L[g]>=0 for every L,g. Apply the stated equivalence. The proof of this implication is elementary; producing C(K,j) is the entire unsolved source-specific step. Replacing it by repeated finite sampling would be circular.

A second possible route would need to prove the actual moment-bank statement by a *uniform written induction in N* with a sound base case and source-specific transition, plus the source/tail hypotheses of the inherited equivalence; no such induction is supplied here. A list of PSD banks for N<=N_0, regardless of N_0, is not such an induction.

## 3. Proof packet obligations and rejection controls

For each claimed C(K,j), record separately:

1. SOURCE: actual arithmetic q_L and its exact domain, not an artificial positive or indefinite replacement.
2. LOCAL: a finite set of width regimes and a cover of (0,K], including boundaries 2L=log(p^m) where the active prime-power family changes; give the rule generating the cover for arbitrary K.
3. PROFILE: how each infinite-dimensional D_L is reduced or enclosed, with a complete complement bound and justified transport between width-dependent domains.
4. SIGN: exact lower form bound after all source terms, Schur/complement costs, truncation, arithmetic enclosures and tail errors have been charged. This bound must establish (B) uniformly on each declared regime.
5. DEPTH: for every K,j the algorithm chooses admissible finite banks, precision and tails, with a proved termination/inequality margin; a selected successful run is not a proof of this quantifier.
6. HISTORY: typed source, complementary channels and recovered identity across reference changes; the zero reading must be compatible with the constructed full carrier before a native lifting claim is made.
7. AUDIT: the claim, assumptions, sources, negative controls and exact status are predeclared. A numerical PASS for selected K,j means only that selected packet passed.

Mandatory adversarial controls:

- CLA-T2 supplies a faithful comparison source with the native flow identities and a negative direction. A proof that uses only those identities to assert positivity must reject itself.
- CLA-T3 gives, for every fixed finite moment depth, positive and indefinite comparison sources with the same finite prefix. A rule that declares an unbounded sign from such a prefix must reject itself.
- CLA-T5 shows that invertible frame changes preserve the existence of a negative direction. A moved observer or 45-degree chart cannot supply an arithmetic sign without a new valid source inequality.
- A native lift beyond the scalar RRP-1 theorem requires lawful memory transport; scalar endpoint equality alone does not certify a native limit.

These controls cannot replace the positive arithmetic argument; they stop a false promotion before publication.

## 4. What the current packet can certify

Equation (A) supplies the bounded-width entry K=1 of the sign programme and, by weakening the positive lower bound, satisfies (B) for K=1 and every j. This is a mathematical implication within the reported working result, not a new RH advance. The source-specific C(K,j) construction for arbitrary K>1 is OPEN. No proof of uniform termination across all widths, all finite banks, or all prime-power activation regimes is supplied here. The present note establishes only the conditional exhaustion implication and a concrete schema for rejecting unsupported claims.

A proof system for multiple open problems should make this distinction routine: it can transport a correct theorem and expose a missing bridge; it cannot manufacture the bridge from a new word for convergence.

Sources:
- Publications/RH_BOUNDARY_REGULAR_TRIAL.md@0abd7a7e920d485c3e9fd9903a82e141b5c81f1c (BRT-T74 and Scope/continuation).
- Publications/RH_ARITHMETIC_SEAM_REDUCTION.md@0abd7a7e920d485c3e9fd9903a82e141b5c81f1c (ASM-1 equations (2)–(4): actual q_L, D_L, all-width RH equivalence).
- Publications/RH_CLOSURE_AUDIT.md@0abd7a7e920d485c3e9fd9903a82e141b5c81f1c (CLA-T1--T5 and source-specific universal gate).
- Recognition-Kernel-Framework/theorum/morphic_recognition/RNKE_PROOF_PROTOCOL.md@744ec1882d65a32f15fb732109c9f8c42350640b (obligation states and negative controls).
- Publications/papers/refinement-recognition-proof/COHERENCE_THEOREM.md@codex/refinement-recognition-proof-20261209 (conditional path-completion interface).
