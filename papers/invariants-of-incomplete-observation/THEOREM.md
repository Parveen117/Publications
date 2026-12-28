# Invariants of incomplete observation

**22 December 2026 · Exact results for positive mixtures of two-mode rotations**

The question is how long a rotation experiment must run to distinguish one visible response from several. The quantity counted is the number of distinct nonzero **response strengths**. Several underlying systems can have the same strength. The cost is the **maximum number of rotation blocks in any one measured word**. The number of settings, shots, optical losses, total rotation angle and cost of maintaining coherence are separate resources.

[Overview](README.md) · [Conventional comparisons](PRIOR_ART.md) · [Exact checks](certificate.json) · [Measure theory](../../MEASURE_THEORY.md)

## 1. Observations and assumptions

Let A and B be traceless anti-Hermitian unit generators in the two-mode algebra,

    A² = B² = −I,     AB + BA = −2μ I,     −1 ≤ μ ≤ 1.
    U = cos α I + sin α A,     V = cos β I + sin β B.
    H = V† U† V U,      sc(W) = Tr(W)/2,     χ(W) = (1 − sc(W))/2.

SU(2) parameters α, β are half the corresponding Bloch-sphere angles. The input from [NAC-1 §4, equations (8)–(11)](../native-angular-calibration/THEOREM.md) is

    x = χ(H) = t K,      t = sin²α sin²β,      K = 1 − μ².

A common basis change leaves the scalar trace unchanged. The axis overlap μ can have either sign. The target forgets that sign. For the separate orientation question see [QG-R2 F2](../native-loop-concentration/THEOREM.md).

Let E be a positive normalized average over fixed components. For finite mixtures use masses pᵢ > 0 summing to one. Ordinary positive Borel probability on the compact overlap interval also works. Section 7 gives the bounded native simple-function version without needing that assumption. For any one trial the same component experiences every block. The ensemble weights remain fixed. The readout is a linear mixture of trace defects, with a common gain g > 0 and a measured blank b. For consecutive passes,

    Fₙ = rawₙ − b = g E χ(Hⁿ),     F₀ = 0,     F₋ₙ = Fₙ.

Keep the same angles and gain through each series. Use t > 0 for inference. A new series may change both. Powers of H repeat the whole loop. In general H² and H(U²,V²) differ. Coherent superpositions between components, arbitrary input states, re-sampling after each block, affine drift and nonunitary losses require separate models.

## 2. IO-1. Three readings and the exact single-strength test

Put Mⱼ = E Kʲ. For M₂ > 0 define

    D = [F₁F₃ − (F₂ − F₁)²] / (4F₁ − F₂)².

Then D = M₁M₃/M₂² − 1 ≥ 0. It is invariant under changes in the two common phase parameters and gain. D vanishes exactly when there is one distinct positive strength, up to zero weight. Arbitrary mass at zero is invisible.

**Proof.** If the eigenvalues of H are exp(±iψ), then x = sin²(ψ/2) and χ(Hⁿ) = sin²(nψ/2). The first three readings are

    F₁ = g t M₁
    F₂ = 4g (t M₁ − t² M₂)
    F₃ = g (9t M₁ − 24t² M₂ + 16t³ M₃).

Substitution gives the ratio. For independent copies K and L,

    M₁M₃ − M₂² = E[K L (K−L)²]/2.

Equivalently, weighting the law by K/M₁ makes D the variance of K divided by the square of its new mean. This proves the equality criterion. If M₂ = 0 or t = 0 every reading vanishes and the statistic is undefined. ∎

**Geometric reading.** For a finite mixture put the two coordinates
√(g pᵢ) (cos nψᵢ, sin nψᵢ)/2 in mutually orthogonal planes of one real vector vₙ. Its squared chord distances satisfy ‖vⱼ−vₖ‖² = F_{|j−k|}. Ptolemy's inequality for v₀ through v₃ in the two relevant orderings bounds |F₂−F₁| by √(F₁F₃). The numerator is the product of the two slacks. A single visible strength traces a circle, possibly with repeated points. The algebra above also covers degenerate chords. This links the partial-arc question to a classical distance test.

**Example.** At α = β = π/4 the first two observations agree in these two models.

| Model | Strengths and weights | Gain | F₁ | F₂ | F₃ | D |
|---|---|---:|---:|---:|---:|---:|
| A | K = 5/8 | 512/5 | 16 | 54 | 361/4 | 0 |
| B | K = 1/4 and 3/4, equally weighted | 128 | 16 | 54 | 91 | 3/25 |

Both have gM₁ = 64 and gM₂ = 40. Their first two readings agree at **every** common angular setting. The different gains represent alternative explanations of uncalibrated observations. Section 5 also constructs equal-gain ambiguities when a silent population is allowed.

## 3. IO-2. Leg repeats and full-loop repeats identify different quantities

If only U and V are powered, the one-traversal signal is

    F(Uᵐ,Vⁿ) = g M₁ sin²(mα) sin²(nβ).

Thus an unlimited scan of these settings sees only gM₁ besides the angles. For a second measurement set sharing the original gain, put P = F(U²,V) and Q = F(U,V²). Whenever F₁ > 0,

    a = 1 − P/(4F₁) = sin²α,       b' = 1 − Q/(4F₁) = sin²β,
    K_eff = 4F₁ (4F₁−F₂)/[(4F₁−P)(4F₁−Q)] = M₂/M₁.

**Proof.** Powering a fixed generator rescales its phase. Apply sin²(2α) = 4 sin²α cos²α, then substitute F₂ from IO-1. ∎

For a single visible strength, K_eff determines the acute angle between unoriented axes. Both examples have K_eff = 5/8. D distinguishes them. Neither quantity recovers the sign of μ or a winding number.

## 4. IO-3. Rank from finitely many loop powers

For k ≥ 1 define the following measured linear combination.

    Sₖ = 4^(1−k) Σ_{j=1}^k (−1)^(j+1) binom(2k,k−j) Fⱼ
       = g E xᵏ = g tᵏ Mₖ.

The second equality follows by expanding sin^(2k)(ψ/2) in cos(jψ) using the binomial theorem and replacing cos(jψ) by 1−2χ(Hʲ). For example S₂ = (4F₁−F₂)/4 and S₃ = (15F₁−6F₂+F₃)/16. The map is triangular with nonzero diagonal.

For r ≥ 1 set Bᵢⱼ = S_{i+j+1}, 0 ≤ i,j < r. If s is the number of distinct positive support points, possibly infinite, rank B = min(r,s). In particular det B > 0 if and only if s ≥ r. For nonzero signal, det B divided by the product of its diagonal entries is independent of g and t. At r = 2 it equals D/(1+D).

**Proof.** With v(x) = (1,x,…,x^(r−1))ᵀ, B = g E[x v(x)v(x)ᵀ]. A null vector corresponds to a polynomial of degree below r vanishing on the positive support. The result follows from the root count or Vandermonde independence. The factorization B = g t diag(tⁱ) [M_{i+j+1}] diag(tʲ) gives the normalization. ∎

With known gain S₀ = g, the unshifted matrix S_{i+j} counts **all** support points including zero. If zero is excluded as a populated component, this saves one pass. A full-rank finite test certifies a lower bound. To infer exactly r visible strengths without a prior upper bound one needs the next rank deficiency. No numerical rank threshold is implied.

## 5. IO-4. Sharp depth and the calibration boundary

For every integer r ≥ 2, decide whether there are at least r distinct positive strengths. At least one repeatable setting with t > 0 must be available. The following worst-case thresholds are exact.

| Allowed ensemble | Highest power of H required | Minimum worst-case maximum number of blocks among balanced queries |
|---|---:|---:|
| Unknown gain, even if K > 0 always | 2r−1 | 8r−4 |
| Known gain and no mass at K = 0 | 2r−2 | 8r−8 |
| Known gain and arbitrary silent mass | 2r−1 | 8r−4 |

The first column of costs permits many settings and arbitrary queries Hⁿ of the indicated depth or less. The second is stronger. A **block** is one rotation about either A or B by a chosen signed phase. A **balanced query** is any finite product for which signed phases on each axis separately sum to zero modulo 2π. Each block may have a different phase, common across components. Each query returns only the ensemble-averaged scalar defect with the same gain. Later phases and words may depend on earlier responses. There is no access to individual components, auxiliary axes, additional reference signals that calibrate gain, or intermediate measurements in a word. The number of blocks counts direction factors after combining adjacent same-axis rotations. Powers Hⁿ have a representation with 4n blocks.

### A. Sufficient readings

Use the shifted or unshifted Hankel test in IO-3. The largest index used is 2r−1 or 2r−2 respectively. This gives the two upper bounds.

### B. Exact pairs that agree below the stated depths

Take d = 2r−2 and nodes kⱼ = (j+1)/(2r) for 0 ≤ j ≤ d. Split even and odd indices into two laws, giving r versus r−1 distinct positive strengths. For any polynomial of degree below d,

    Σⱼ (−1)ʲ binom(d,j) P(kⱼ) = 0.

This is the dth finite difference on an equally spaced grid. For degree d the sum is nonzero if the leading coefficient is nonzero.

* **Unknown gain.** Assign unnormalized masses wⱼ = binom(d,j)/kⱼ. In each law take g to be its total mass and pⱼ = wⱼ/g. The two laws agree on gMₗ for 1 ≤ l ≤ d and differ at l = d+1. This uses P(k) = k^(l−1).
* **Known gain, no silent mass.** Use wⱼ = binom(d,j). The two totals both equal 2^(d−1), so g is common. The scaled moments agree for 0 ≤ l < d and differ at d. A shared rescaling gives any prescribed positive gain.
* **Known gain, silent mass allowed.** Take the first construction. Add mass at K = 0 to the lighter side until the totals agree. This changes no positive-order scaled moment and preserves the positive support counts. Rescale together if necessary.

Every node is physically realizable in the model by axes with dot product ±√(1−kⱼ). Positive weights are rational, so finite equally weighted cells with repeated labels suffice. Because χ(Hⁿ) is polynomial of degree n in x = tK with zero constant, changing t in any number of shorter runs cannot break the ambiguity. Its leading coefficient is (−4)^(n−1). The first separating index really separates for t > 0.

### C. Why other balanced words cannot beat the bound

For the lower bound use the allowed subfamily splitting each node equally between the two signs of μ. The target counts K values, so the split adds no strength.

For a word of L blocks expand each as cos θ I plus sin θ times its generator. A monomial is a product of at most L letters A,B. Cancel adjacent equal letters with A² = B² = −I. A remaining alternating string of odd length has zero trace by cyclic cancellation down to a single traceless letter. At even length 2j the scalar trace is, up to a sign, the half-trace of (AB)ʲ or (BA)ʲ. Since sc(AB) = −μ and det(AB) = 1, this is Tⱼ(−μ), the Chebyshev polynomial of degree j. The scalar defect polynomial therefore has degree at most floor(L/2) in μ.

Averaging the two signs keeps only even powers. Substitution μ² = 1−K gives a polynomial in K of degree at most floor(L/4). For balanced queries the two commuting cases B = ±A give identity, hence zero constant term. At lengths strictly below the tabulated block cost, part B makes every such average identical. Inductively the entire adaptive transcript is identical, including any fixed random seed. Thus some query must reach the stated maximum depth. ∎

**Boundary.** This is a worst-case theorem for this observable class. An unbalanced known rotation can itself reveal g. Component-resolved readout, coherent auxiliary probes, priors on orientation or a different cost model can alter the answer. A twenty-block experiment may be less practical than a calibrated shorter one.

## 6. IO-5. A conservative error certificate

Suppose each blank-subtracted reading has absolute error at most ε, including uncertainty in the blank. Write a,b,c for the reported F₁,F₂,F₃. If

    a > ε,     4(a−ε) > b+ε,
    (a−ε) max(0,c−ε) − (|b−a|+2ε)² > 0,

then every compatible ideal model has at least two positive strengths. This follows by bounding each factor in the numerator of IO-1 and bounding the denominator away from zero. Existence of a compatible model must be checked separately. Failure of this sufficient condition leaves the result unresolved.

At (16,54,91) and ε = 1/25 the lower bound is 1022/625. At ε = 1/20 this bound no longer suffices. An increase of 3/4 in only the third reading of model A gives the exact readings of B. The derivative with respect to F₃ is F₁/(4F₁−F₂)² = M₁/(16 g t³ M₂²). Small angles can therefore be severely ill-conditioned despite exact invariance. For r > 2 the code applies exact determinants only. Finite-precision experiments require their own uncertainty analysis.

## 7. IO-6. Native refinement and completion

Use the [T01 source and corrections guide](../../MEASURE_THEORY.md). Work on a fixed finite union X of cells with content ν(X) > 0. Average simple real rational readings by the normalized cell sum E = Σ ν(cell)·reading / ν(X). The external real numbers used for limits and the compact interval below are explicit comparison assumptions. The working domain is the completion of simple strengths 0 ≤ K ≤ 1 in normalized tail distance δ(K,L) = E|K−L|, using common refinements.

**A. Transport.** Copying a label to every child keeps E Kʲ unchanged by T01-E1/E3. Translation of the labelled domain and common subdivision preserve all the moment matrices. For simple K,L,

    |Mⱼ(K)−Mⱼ(L)| ≤ j δ(K,L).

Factor the difference of powers on [0,1] and average. Each moment therefore extends uniquely to the completion. Any finite moment polynomial, including the Hankel determinants, is continuous there. For M₂(K), M₂(L) ≥ b > 0,

    |D(K)−D(L)| ≤ (4/b² + 4/b³) δ(K,L).

Indeed the numerator M₁M₃ changes by at most 4δ and 1/M₂² changes by at most 4δ/b³. Uniform control at zero is impossible. On two equal cells the labels (1,1) and (1,3), each scaled by 1/(4·2ⁿ), converge to the same zero class. Their D values stay 0 and 3/25. The completed quotient alone does not preserve the limiting normalized shape there.

**B. A rank criterion that uses only simple averages.** For r ≥ 1 take the matrix Cᵢⱼ = M_{i+j+1}, 0 ≤ i,j < r. A completed strength with simple representatives Kₙ satisfies det C = 0 if and only if there exists a fixed finite set Z ⊂ [0,1] containing zero and at most r−1 positive values such that

    limₙ E dist(Kₙ,Z) = 0.

This is a statement about approximability by a fixed alphabet of strengths. No full countably additive native measure is assumed.

**Proof.** C is positive semidefinite by passage from finite sums. A singular C has a nonzero null polynomial p of degree at most r−1 with lim E[Kₙ p(Kₙ)²] = 0. Take Z to contain zero and the roots of p in (0,1]. For each η > 0 the compact subset at distance ≥ η from Z, if nonempty, has a strictly positive minimum cη of u p(u)². Thus E dist(Kₙ,Z) ≤ η + E[Kₙ p(Kₙ)²]/cη. Let n tend to infinity and then let η decrease to zero. Conversely choose p to be the product of u−z over positive z in Z, taking 1 for an empty product. The polynomial u p(u)² vanishes on Z and is Lipschitz on [0,1]. Its average tends to zero by the assumed approximation, giving a nontrivial null vector. The distance averages are independent of representatives because distance to a fixed set is 1-Lipschitz. ∎

This gives a direct interpretation of IO-3 in the completed finite-content setting. It neither constructs a physical population from the framework nor establishes the general continuous native measure or Haar/Jacobian programme.

## 8. A discriminating experiment

Use a coherent reference and a signal arm implementing the full SU(2) word. For reproducible relative phase and a balanced splitter, average the dark-port probability ‖(I−W)e‖²/4 over two orthonormal input polarizations e. The result is (2−Re Tr W)/4. Keep the reference phase, optical path and throughput matched across passes. A single ordinary intensity detector without a reference generally lacks this trace information.

1. Record the identity blank. Interleave a fixed intensity reference to bound gain drift. Randomize pass order. Avoid t close to zero.
2. With one axis pair and its orientation fixed, predict F₃ = (F₂−F₁)²/F₁ before viewing the third-pass readout. Vary common phase settings, for example (π/4,π/4) and (π/6,π/3).
3. Pick one of two axis pairs at random for each entire trial. Keep it fixed through all repetitions. For equally weighted strengths 1/4 and 3/4 the ideal prediction is D = 0.12 at both settings. Unknown common gain cancels in each set.
4. Check IO-5 and compare the conventional cosine estimator on the same readings. Verify pulse inverses, offset error, shot statistics and differential loss separately. Significant phase-dependent variation in D contradicts at least one assumption. The experiment tests the model and its controls. A discrepancy alone cannot identify new physics.
