# RRP-4 — Bifiltered proof transport and analytic tower identity

9 December 2026. Written extension of RRP-1–3. It proves precise necessary-and-sufficient criteria for **finite grid-path independence**, **finite linear target determination**, and **analytic tower identity** under their declared hypotheses. It gives a conditional joint-completion rule. It does not claim a necessary-and-sufficient method for every mathematical theorem or that a thermodynamic response tower is an infinite proof by itself.

## 1. Two indices, typed before completion

The TVSP lambda/Jacobian source T42 defines a response section Lambda and covariant layers L_1=Lambda, L_(r+1)=nabla L_r, with L_r in E tensor (T*M)^(tensor (r-1)). The source label r has differential order r-1; it is neither elapsed time nor approximation precision. Our vertical coordinate r can correspond to T42's L_(r+1) only through an explicit adapter. A different integer n can label rational enclosure precision, partition refinement or observer resolution. Raw L_r belong to different tensor types and need not converge or even have bounded norms. A common value must be constructed through declared graded observations and typed normalization.

Let D=N_0 x N_0 with coordinatewise order. For each (n,r), let X_(n,r) contain a complete typed packet: source, target, observer, complementary record, any phase/scale and lawful memory. Declare horizontal resolution arrows H_(n,r):X_(n,r)->X_(n+1,r), vertical tower arrows V_(n,r):X_(n,r)->X_(n,r+1), including their actions on the whole packet. Noninvertible arrows are allowed. Their indices are formal stages, not physical time. Actual response derivatives enter only through an explicit map from T42's tensor bundle to the chosen X_(n,r). Iterating the tensor-valued covariant derivative requires a declared tangent connection as well as the response-bundle connection; §5 supplies both in its analytic setting.

## 2. RRP-4a: exact path independence iff every elementary square closes

Require unit arrows and lawful same-direction composition. The complete lifted square equation is

    V_(n+1,r) H_(n,r) = H_(n,r+1) V_(n,r)                 (1)

as maps between the same typed source and target records. If using MR-03 memory lifts, equation (1) must hold for the chosen memory labels as well as the underlying arrows; a valid abstract cocycle alone is insufficient.

**Theorem.** Every monotone grid path between fixed stages has exactly the same full-record transport if and only if every elementary square obeys (1).

Proof: necessity compares the two paths of length two around each square. Conversely any finite monotone path is a word in H and V. Two words with the same endpoints have the same counts of each step and are related by adjacent swaps HV<->VH. Each swap is an instance of (1), including its surrounding lawful transports. Therefore all path composites agree. This is a finite categorical coherence theorem; it requires no metric, clock or assumption that arrows have inverses.

A nonzero square defect need not be declared zero by changing charts. If the target category is additive, define the *typed* defect as the difference of the two maps in (1), retain its ordered path and propagate it through subsequent arrows. A predeclared memory ledger can make a larger lifted diagram commute. For a particular target observer Pi, path-independent target readings may hold even when full records differ. On additive records with a linear Pi, this requires Pi to annihilate every **transported** square defect in its full context. For a nonlinear Pi, require direct equality of its readings after both paths and every subsequent lawful transport. Equality of scalar endpoints alone does not establish full-record path identity.

**Exact negative control.** Let H replace a differentiable scalar function on [0,1] by linear interpolation of its endpoint values, V=d/dx, and f(x)=x². Then V(Hf)=1 while H(Vf)=2x; at x=1/4 the square defect is 1/2. Both horizontal and vertical operations are defined, but their square does not commute. If one claims the defect tends to zero on finer meshes, the interpolation derivative-error bound and a declared topology are separate obligations.

## 3. RRP-4b: when a target is actually determined by a finite tower

Let W be a finite-dimensional declared perturbation space, A_(<=r):W->Y the stacked typed readings through tower order r, and Pi:W->Z a linear target. Use the corrected NJC-T7 target-blind image Pi(ker A_(<=r)), rather than the historical support-intersection shorthand.

**Theorem.** A linear decoder C:im A_(<=r)->Z with Pi=C A_(<=r) exists if and only if

    ker A_(<=r) subset ker Pi.                             (2)

Proof: a decoder implies that any vector invisible to A has zero target. Conversely define C(Aw)=Pi(w); if Aw=Aw', then w-w' is in ker A, so the condition makes C well defined. Linearity follows from the linear maps. This is necessary and sufficient for target determination in this declared finite linear class; it says nothing about every possible theorem.

For a noninjective horizontal or vertical arrow T, an inverse-frame quadratic formula is unavailable. Forward preservation P(x)=>P(Tx) does not allow backward recovery unless the target factors through T or the lost kernel is retained as an additional channel. Projection T(x,y)=x loses a target Pi(x,y)=y: equal outputs have different targets.

The QG-H85 two-component control illustrates (2): A_1(s)=diag(1,s), A_2(s)=diag(0,1), Pi(v_1,v_2)=v_2. At s=0 the first reading has blind target image R; stacking A_1,A_2 removes it. This is an exact selected source-observer example, not a claim that the thermodynamic and gravitational carriers are identical.

## 4. RRP-4c: joint completion in a chosen common target

A declared graded accumulator j_(n,r):X_(n,r)->Z sends whole packets to one complete metric space Z. It is a constructed representation/adapter; do not sum tensors of different types or assert convergence of raw covariant derivatives. For approximate readings z_(n,r) in Z suppose that for each k there are N(k),R(k) and a predeclared eta_k->0 with

    d_Z(z_(n,r),z_(n',r')) <= eta_k                     (3)

for all n,n'>=N(k), r,r'>=R(k). This is a **joint** full-record Cauchy modulus. Let F:Z->Y be continuous into a normed space. For a desired predicate P on Z, call F target-faithful when F^(-1)({0}) is contained in {z:P(z)}; for a claimed unique identity z=z_*, this demands F^(-1)({0})={z_*}. If for the same eventual quadrant a sound source-specific estimate satisfies

    ||F(z_(n,r))|| <= epsilon_k,  epsilon_k->0,           (4)

then the product-directed net has a unique z in Z and F(z)=0. If instead q(z_(n,r))>=-epsilon_k and q is continuous, then q(z)>=0.

Proof: directedness plus (3) makes the net Cauchy in the complete metric space. Every monotone cofinal two-depth schedule, or any schedule eventually inside every quadrant, shares its limit z. Continuity and (4) imply ||F(z)||<=epsilon_k for every k, so F(z)=0; the one-sided inequality proves the sign statement similarly. Faithfulness permits the claimed full-target conclusion; without it the conclusion is only an observer equality. The source hypotheses (3)–(4) are not generated by the word 'tower'.

A cofinal diagonal schedule and its modulus alone prove that schedule's value only. For f(n,r)=1 when r>=n and 0 otherwise, both n=r and r=2n give 1, whereas n=2r gives 0, and the two iterated limits disagree. Joint condition (3) fails. Conditional algebraic completion is not a universal method to derive arbitrary physics signs.

## 5. RRP-4d: a genuine restricted analytic if-and-only-if theorem

Let M be a connected real-analytic manifold, E a finite-rank real-analytic bundle, and Lambda_1,Lambda_2 analytic sections. Choose analytic connections on E and on TM; let nabla denote their induced tensor-product connection on every E tensor (T*M)^(tensor r). Let x_0 be an interior point. Then

    Lambda_1 = Lambda_2 on M
    iff nabla^r(Lambda_1-Lambda_2)(x_0)=0 for every r>=0. (5)

Proof: equality gives the zero jets. Conversely, in an analytic local frame, each covariant derivative at order r equals the ordinary order-r derivative plus terms in strictly lower derivatives and analytic connection coefficients. Induction on r makes all ordinary Taylor coefficients of the difference vanish at x_0. Real analyticity makes its local germ zero. The analytic identity principle on a connected analytic manifold extends equality throughout M.

This is a theorem about **analytic identity from a complete typed tower**, using the standard analytic identity principle; it is not a new universal completeness result for proof theory. A finite proof packet establishing the infinite right-hand side must give a lawful induction, generating identity or certified analytic tail, not a list of sampled jets. For each finite R, the analytic function x^(R+1) is nonzero but all its derivatives through order R vanish at zero. Analyticity is essential: the smooth function equal to exp(-1/x²) for x>0 and zero for x<=0 has every derivative zero at 0 yet is nonzero elsewhere.

## 6. Thermodynamic nonreciprocity and source types

For a real response operator L=L_s+L_a with L_s symmetric and L_a skew, entropy production satisfies X^T L X=X^T L_s X. The exact nonreciprocal example L=[[1,a],[-a,1]] with a!=0 has positive entropy production ||X||² independent of a. A skew constitutive response is **not** an assertion that a proof arrow is noninvertible, that two refinement routes have holonomy, or that an arithmetic source has the required sign. Those are distinct typed statements. A physical TVSP construction must select its actual response coordinates and connection; the old four-component T42 section and later six-response normalized carrier require an explicit bridge.

## 7. Status, sources and next obligations

RRP-4a, 4b and 4d are PROVED_ALGEBRAICALLY under the displayed categorical, finite-linear and analytic hypotheses, respectively. RRP-4c is PROVED_ALGEBRAICALLY as a conditional metric-completion rule. Its use on a full native lambda/compass carrier is INCOMPLETE until the common graded accumulator, square compatibility/memory ledger, target faithfulness and source-specific joint bounds are constructed. Finite exact controls are COMPUTATIONALLY_CALIBRATED separately; no formal-assistant verification or universal proof-theory completeness is claimed.

Sources:
- Recognition-Kernel-Framework/theorum/42_cut_graded_lambda_jacobian_tower_theorem.md@744ec1882d65a32f15fb732109c9f8c42350640b: typed covariant response layers and their stated physical boundary.
- Recognition-Kernel-Framework/theorum/thermodynamics/05_onsager_compass_and_constitutive_no_go.md@744ec1882d65a32f15fb732109c9f8c42350640b: symmetric/skew entropy split and source no-go.
- Publications/papers/native-jacobian-cut-certification/THEOREM.md@46f102c804189988e0f0d01df85a5aec33abf08e: corrected target-blind observer criterion.
- Publications/papers/native-moving-lambda-gravity-response/THEOREM.md@46f102c804189988e0f0d01df85a5aec33abf08e: typed two-component tower control and observer-motion distinction.
- Publications/papers/refinement-recognition-proof/COHERENCE_THEOREM.md@46f102c804189988e0f0d01df85a5aec33abf08e: RRP-2 exact directed path descent and conditional completion.
