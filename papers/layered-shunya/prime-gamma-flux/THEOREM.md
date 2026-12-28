# PGF-1–6 — Prime–Gamma seam flux, invariant exterior orientation and a certified 64-return barrier

28 December 2026 (IST). Continuation of [LSG-1–5](../LI_SEAM_GEOMETRY.md) at Publications commit `beb22bf5d23e967d79f5af64af8af3f97f9e5355`; RH only.

**Status.** An exact all-order *absolute* transport bound and an exact signed exterior-sector flux identity are proved. The stronger signed relative-flux barrier is equivalent to RH and is independently verified for every order 2 through 64 at the actual anchor from the complete prime–Gamma source, including all omitted prime powers and Gamma remainders. Neither a global signed wedge estimate nor the all-order relative barrier has been proved. The finite results are new arithmetic evaluations, not re-labelled old 16- or 20-layer certificates.

Sources: [CWR-T2–3](../../../RH_CUT_WAVE_RETURN.md), [RBP-T1](../../../RH_RELATIONAL_BANK_POSITIVITY.md), [ILC source evaluator and remainder proof](../../native-infinite-layer-cut/SOURCE_EVALUATION.md), [LDC-T1](../../native-layer-depth-compatibility/THEOREM.md), [SGC-3–5](../GENERATOR_CLOSURE.md), [EMK-C1](../../emk-ugd-algebra/CONNECTION_CALCULUS.md), [EMK Cut Topology](../../../EMK_CUT_TOPOLOGY.md), [RRC scope](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/main/RECOGNITION_RESIDUE_CALCULUS.md). In particular EMK distinguishes retained and complementary readings; LSG identifies the boundary residue explicitly. We use its exact finite-source congruence/flux representation and induced exterior powers. This is not a claim that every EMK curvature tensor has the same formula or is globally flat. No spacetime, clock or physical mass is introduced. Standard determinant, Cauchy–Binet, complex logarithmic derivative, Euler–Maclaurin and Laguerre algebra are reused.

## Source and normalization

Write b=s_0−1/2>0, a=b², τ=log a, Q(s)=ξ'(s)/ξ(s), q(a)=Q(s_0)/(2b), s_0=1/2+b. The LSG normalized real wave s_k (subscript k, not the ordinary source coordinate s) satisfies

    Q(1/2+b(1+z)/(1−z))/Q(s_0)=1+2Σ_(k≥1) s_k z^k,
    s_(-k)=s_k, s_0^wave=1.

Define the *raw* wave coefficients g_k=Q(s_0)s_k, including g_0=Q(s_0)>0, the bank G_m=(g_(i−j))_(0≤i,j<m) and determinant Δ_m=det G_m=Q(s_0)^m D_m, where D_m is LSG's normalized determinant. This rescaling is a congruence by a positive scalar square root and does not change inertia.

## PGF-1. Raw source flux removes the scalar normalization exactly

LSG (7) and ∂_τ log Q(s_0)=s_1/2 give

    g'_k=((k+1)g_(k+1)+(1−k)g_(k−1))/4.          (16)

Let L⁰_m be LSG's tridiagonal connection with its diagonal set to zero, e the last basis vector, v^g_j=g_(m−j). Then

    G'_m=L⁰_m G_m+G_m (L⁰_m)^T+(m/4)(e(v^g)^T+v^g e^T).
    Δ'_m=(m/2) e^T adj(G_m) v^g.                  (17)

Proof: insert (16) in the entry equation, exactly as LSG (8). The two interior trace terms vanish in the determinant derivative because Tr L⁰_m=0. Jacobi's polynomial determinant formula works even at a singular bank. The raw integrated curvature residue is therefore the exact endpoint difference

    Φ_m(a0,a1)=(m/2)∫_(log a0)^(log a1) e^T adj(G_m) v^g dτ
               =Δ_m(a1)−Δ_m(a0).                 (18)

The normalized LSG flux is Φ_m/Q(s_0(a0))^m. Thus a positive bound on Δ_m at the reference anchor is an exact integral margin, not a discretized path estimate. A positive endpoint difference (as observed here) is not a proof that the instantaneous integrand is positive along the path.

## PGF-2. The EMK-oriented exterior return has an invariant source factor

Use the actual canonical product with distinct zeros t=−i(ρ−1/2), including both signs, and multiplicity ν_t. The set is conjugation and sign symmetric; its only accumulation is at infinity. Let

    z_t=(it−b)/(it+b),  y_t=a/(a+t²),  ω_t=b ν_t/(a+t²).

Then the actual raw Toeplitz coefficients are

    g_k=Σ_t ω_t z_t^k,   k∈Z.

Indeed t and −t give reciprocal z and equal ω; the average of z and 1/z is 1−2y. The canonical product gives Q(s_0)=Σ_t ω_t. All products here are bilinear, including for a hypothetical nonreal t; no complex modulus is substituted.

For an unordered subset S of m distinct source nodes define

    V_S=Π_(t∈S)ν_t Π_(t,u∈S,t before u)(u−t)²,
    W_S(a)=2^(m(m−1)) b^(m²) V_S / Π_(t∈S)(a+t²)^m.

The arbitrary ordering cancels in the squares. Then at every finite m and real a≥3249/4,

    Δ_m(a)=Σ_(|S|=m) W_S(a),
    ∂_τ W_S=[m²/2−m Σ_(t∈S)y_t] W_S.           (19)

Proof: truncate the exact source to a finite sign- and conjugation-symmetric set. Factor the resulting matrix into the Vandermonde columns z_t^i, diagonal ω_t, and rows z_t^(−j). Cauchy–Binet gives the product of the two Vandermondes. For each distinct pair,

    (z_u−z_t)(z_u^(-1)−z_t^(-1))
      =4b²(u−t)²/((a+t²)(a+u²)).

Multiplying all factors and the m weights gives (19), including its sign. Pass to the full source: on any compact anchor interval both z and z^(-1) are uniformly bounded (they tend to 1 at high |t|), and Σ|ω_t| is finite, locally uniformly by the actual source product. Hadamard's determinant bound makes the subset expansion absolutely and locally uniformly convergent. Since 0<Re(t²) (verified low zeros lie on the line; all possible off-line heights far exceed 1/2), y_t lies inside the complex disk with center 1/2 and radius 1/2: |(a−t²)/(a+t²)|<1. Hence the logarithmic differentiation factor in (19) has magnitude ≤m²/2. This provides a common summable derivative majorant and justifies termwise differentiation. No positivity assumption entered.

Interpretation in the admitted cut representation: the rank-one boundary directions in LDC change the exterior occupancy as the cut depth increases. Each exterior term retains its orientation V_S rather than declaring a positive projected norm. Within a fixed m, changing anchor acts by the displayed rational scale factor, while V_S is unchanged. Thus the exterior connection separates source orientation and transported scale without asserting a global positive master on the unacquired infinite tower.

## PGF-3. All-order absolute transport and the exact signed barrier

Let R=a1/a0≥1 and A_m(a)=Σ_|S|=m |W_S(a)|. Equation (19) gives the unconditional inequalities

    R^(−m²/2)|W_S(a1)| ≤ |W_S(a0)| ≤ R^(m²/2)|W_S(a1)|,
    |Φ_m(a0,a1)| ≤ (R^(m²/2)−1) A_m(a1).        (20)

The first follows by integrating the absolute bound on the real logarithmic derivative. For the second, integrate |W'_S|≤(m²/2)|W_S| and the first estimate, then sum. Both statements hold for every m without RH. They are absolute flux bounds, NOT the strict signed bound required in LSG (14).

There is even an actual-source bound on phase change independent of the length of the anchor interval. Retain the independent verified-height theorem of Platt–Trudgian, https://doi.org/10.1112/blms.12460, T=3×10^12. For a nonreal t=γ−iδ with |δ|≤1/2 and |γ|>T,

    |arg(a+t²)| ≤ arctan(|γ|/(γ²−1/4)) ≤ T/(T²−1/4).

The argument of a+t² has constant sign and moves monotonically toward zero as a increases. Real t have zero denominator phase. Thus the change of phase of any W_S along ANY positive anchor interval in the admitted range is bounded by m² T/(T²−1/4). This is an actual-source phase-transport bound, not a sign theorem. The invariant V_S can have negative orientation: for the possible conjugate pair t=γ±iδ, their squared separation is −4δ² even if γ is arbitrarily high. Small phase movement does not make such an invariant factor positive. That is exactly the complementary sign distinction which an absolute-square replacement would erase.

If all W_S are nonnegative (in particular under RH), the first estimate in (20) can be summed *without* absolute-value loss:

    Δ_m(a0) ≥ R^(−m²/2) Δ_m(a1),
    Φ_m(a0,a1) ≤ (1−R^(−m²/2)) Δ_m(a1).         (21)

Choose for every m≥2 the explicit endpoint b_m=512m and a_m=b_m². RBP-T1 proves (2 log(b_m/(2π)))^(-1) I ≤ Tcal_m(a_m) ≤ 2 I. Its hypothesis holds: m≤κ b_m since 2π e^4<512 (e<3, π<22/7); b_m≥64. The **signed relative-flux barrier** (21) with a0=3249/4 and a1=a_m for all m is equivalent to RH. The forward implication was just proved. The reverse gives Δ_m(a0)>0 at every m by the positive endpoint theorem, so Sylvester and CWR-T3 give RH. This is a strictly quantitative target, not just positivity in different notation: it specifies a relative leftover budget R^(−m²/2). No argument has excluded all negative or complex exterior contributions in (19).

An explicit sufficient finite-order test avoids evaluating the enormous endpoint anchor. For ordinary s=1/2+b≥64, the prime term ζ'/ζ is nonpositive, ψ(s/2)≤log(s/2), and the two rational reciprocals sum to <1. The digamma bound follows e.g. by comparing Σ_(j=0)^(N−1)1/(v+j)≥∫_0^N dx/(v+x) in the defining digamma limit. Thus Q(s)≤1+0.5 log b<log(2b) for b≥64. Put B_m=bit_length(2b_m), an integer upper bound on log(2b_m) (log2<1). RBP-T1 gives

    0<Δ_m(a_m)<(2 B_m)^m.

Therefore the strict rational test

    Δ_m(a0) > (57/(2 b_m))^(m²) (2 B_m)^m       (22)

certifies the full interval barrier (21) at that order. No path sampling or huge-anchor derivative evaluation is needed. The bound is intentionally conservative; as m grows its right side is extremely small. A large surplus factor over (22) must not be interpreted as an RH proximity percentage.

## PGF-4. An actual prime–Gamma cancellation that any all-order estimate must retain

In the ordinary source variable s, for Re s>1 the complete formula is

    Q(s)=1/s+1/(s−1)+(ψ(s/2)−logπ)/2
         −Σ_(n≥2) Λ(n)n^(−s).                   (23)

Here Λ(n) is the von Mangoldt function, not the native Λ tower. The source Taylor expansion at s_0 and Cayley map in PGF-1 are exact, not an approximation to zeros.

A direct absolute bound of the separate prime and rational contributions cannot prove the all-order return bound. The rational pole at s=1 maps to z*=−(b−1/2)/(b+1/2), strictly inside the unit disk. Its Taylor coefficients for n≥1 are (r−1)r^(n−1)/(b−1/2), r=1/z*=−(b+1/2)/(b−1/2). They grow exponentially. The Euler logarithmic derivative ζ'/ζ has the exactly opposite simple pole at s=1. This follows from the elementary pole of ζ; neither RH nor a numerical zero evaluation is used. No other singularity of ζ'/ζ is nearer the origin in this chart: Re(s−1/2)≤1/2 for the nontrivial zeros, and the Cayley modulus is minimized at real s=1 in that closed half-strip (trivial zeros are outside the right half-plane). Thus the uncombined prime series also has radius exactly |z*|. The raw Q has no pole there. This is why using an absolute sum of bounds for the separate arithmetic channels cannot yield subexponential all-order returns even if RH is true.

Keep the complementary correction analytically. Let Ψ_P(x)=Σ_(n≤x)Λ(n), E(x)=Ψ_P(x)−x. Abel summation and the ordinary integral of x^{−s} give, exactly in Re s>1,

    Q(s)=1/s+(ψ(s/2)−logπ)/2−1 − s∫_1^∞ E(x)x^(−s−1) dx. (24)

Indeed Σ Λ(n)n^(−s)=s∫Ψ_P(x)x^(−s−1)dx, and the subtracted smooth density contributes s/(s−1). In the Cayley chart s(z)=s_0+2b z/(1−z), define the ordinary Laguerre polynomial L_n(u)=Σ_(j=0)^n binom(n,j)(−u)^j/j!, L_(-1)=0. Its generating function, or direct formal composition, gives

    [z^n] s(z) x^(−s(z)−1)
      =x^(−s_0−1)[s_0 L_n(2b log x)+(b−1/2)L_(n−1)(2b log x)]. (25)

For each fixed n interchange is justified by a logarithmic-power majorant near z=0 where Re s>1. Here E(x) is the *actual signed prime discrepancy*, not independent noise. Equations (24)–(25) supply an explicit compensated prime kernel for every g_n; gamma and remaining rational terms are explicit Taylor coefficients. They expose a possible next arithmetic inequality: control this *joint signed* residual inside the exterior determinant flux rather than separately estimating the cancelled pole. There is no proof of such a uniform signed bound in this note.

In fact the compensated prime logarithmic derivative is ((s−1)ζ(s))'/((s−1)ζ(s)); its analyticity in Re s>1/2 is equivalent to RH by the zero symmetry. Therefore an all-order subexponential Taylor bound for that compensated component in this Cayley disk would itself exclude off-line zeros. The change conservation law does not provide it. This prevents an apparent pole-cancellation argument from being misread as a proof of RH.

## PGF-5. Independent exact complete-source evaluation at s=29,31

The Python implementation evaluates ordinary source Taylor coefficients Q_k through degree 63 at each anchor using integer-rational outward arithmetic. It does not import floating-point ζ, use a zero catalogue, assume RH, or replace the source with a fitted positive quadrature.

From (23) the rational and Gamma coefficients are those of ILC. For k≥1 the Gamma coefficient is (−1)^(k+1) ζ(k+1,s/2)/2^(k+1). The Hurwitz tail is enclosed by the Euler–Maclaurin formula with shift 512, 44 Bernoulli terms and the bound on the periodic-Bernoulli remainder

    |R|≤ |B_(2K)|/(2K)! (r)_(2K−1) y^(−r−2K+1),

where y=s/2+512, r=k+1, K=44. The last term is included. The bound follows from |Btilde_(2K)|≤|B_(2K)| and integration of the absolute 2Kth derivative. For ψ(y), use log y−1/(2y)−Σ_(j=1)^K B_(2j)/(2j y^(2j)) with remainder magnitude ≤|B_(2K)|/(2K y^(2K)); this follows by the identical Euler–Maclaurin integral for 1/x and its defining logarithmic limit. Recur down the 512 shifts. The 185-place rational grid rounds every operation outward. Log uses a finite atanh series with geometric tail, π is enclosed by Machin's alternating arctan series, and Bernoulli numbers by their exact recurrence.

For each prime p≤C, u=p^(−s), use the nonnegative Eulerian polynomials P_k with Σ_(j≥1)j^k u^j=uP_k(u)/(1−u)^(k+1), P_0=1. Their constant term is 1 and their coefficient sum is k!. The exact contribution to the unsigned coefficient is (log p)^(k+1)uP_k(u)/(k!(1−u)^(k+1)). All powers of retained primes are included. For omitted primes use the sharper elementary inequality P_k(u)≤1+(k!−1)u for 0≤u≤1. With u0=(C+1)^(−s) the complete tail is bounded by

    [1+(k!−1)u0]/[k!(1−u0)^(k+1)] × ∫_C^∞(log x)^(k+1)x^(−s)dx.

The integrand decreases in the entire omitted range because s log C>k+1, checked using rational intervals. Replacing the omitted primes by integers only increases this bound. The integral equals C^(1−s) Σ_(j=0)^(k+1) (k+1)!/(k+1−j)! (log C)^(k+1−j)/(s−1)^(j+1), by repeated integration by parts. Both rational-pole terms, Gamma and signed prime tails are included BEFORE transforming to wave coefficients:

    g_0=Q_0,
    g_n=(1/2)Σ_(k=1)^n Q_k (2b)^k binom(n−1,k−1).

This finite composition is exact because the inner series has zero constant. No approximation at a nonzero z is asserted.

For degree 63, cutoff 65536 yields 6542 retained primes and all their powers at each anchor. Direct interval LDL certified only 46/64 pivots at s=29 and 49/64 at s=31 before interval-width loss. An inability to prove positivity of an interval is NOT a negative source determinant or a zero of ξ.

The exact repair exploits the EMK congruence in the retained source: construct a rational unit lower triangular basis R from midpoint LDL arithmetic as a *proposal*. Independently enclose every entry of R G R^T using the original raw intervals. Crucially, collect all repeated g_k coefficient occurrences as one coefficient before multiplying by its interval, preserving the Toeplitz correlations. The proposal cannot certify anything on its own. R has determinant 1 and every leading block is triangular with unit diagonal; hence the transformed leading determinants equal the original ones exactly. Independently enclose LDL pivots in this basis with outward arithmetic. Products of positive pivot bounds are kept as exact Fractions, not rounded to zero even for extremely small determinants. Overlap with each directly certified leading determinant is checked. The old archived 20 moments at s=29 and s=31 are also tested via the exact Chebyshev/return relation (40 overlaps); old source enclosures are not used to fit or produce any new entry.

Results: **64/64 actual positive pivots at each anchor**. In particular at s=29 every order m≤64 has strictly positive D_m and Δ_m; LSG-2 therefore gives both complementary Λ-source forms A_32 and B_32 positive, and Li squared-distance geometry on 65 vertices is a nondegenerate 64-dimensional simplex. For m=64 the smallest raw preconditioned pivot at s=29 exceeds 10^(−30), raw determinant exceeds 10^(−664), and the normalized determinant exceeds 10^(−659). At s=31 the respective pivot floor is 10^(−27) and raw determinant floor 10^(−594). These are strict, downward rounded powers of ten, not eigenvalues or exact determinant values.

## PGF-6. Actual integrated-flux tests over both complete paths

For each m=2,...,64 (63 orders), independently check using the raw determinant enclosure at s=29:

* (22) against the exact rational bound derived from RBP at **b_m=512m**. Therefore the strengthened *signed integrated flux barrier* (21) is proved on the full corresponding finite anchor interval, from a0=3249/4 to a_m=b_m². No intermediate positive-bank assumption or sampled quadrature is used.
* On the common short path from ordinary s=29 to s=31, compare the exact determinant enclosure ratio to (57/61)^(m²), which certifies the same strengthened relative barrier directly at both evaluated endpoints.

Example strict remaining fraction of the short-path endpoint flux budget:

| m | D_m at s=29, strict lower bound | Δ_m(29)/Δ_m(31), strict lower bound |
|---:|---:|---:|
| 16 | 10^(-13) | 10^(-2) |
| 32 | 10^(-88) | 10^(-13) |
| 48 | 10^(-287) | 10^(-35) |
| 64 | 10^(-659) | 10^(-71) |

The ratio is the amount of budget that remains after subtracting net integrated raw flux. It is not a measured probability, nor an estimated chance that RH is true. In fact the m=64 ratio is certified extraordinarily small, so indiscriminately summing componentwise absolute estimates would be unsafe. The large-anchor power-floor test is conservative, and its large surplus does not imply all-order progress by extrapolation.

**Exact execution and reproducibility:** [PGF_SUMMARY.json](PGF_SUMMARY.json) records all 63 margins, hashes, 126 exact exterior/flux/kernel identity controls (including hypothetical off-line conjugate-pair controls) and the arithmetic bank checks. Run the three scripts in order in this directory:

    python3.12 -B verify_prime_gamma_flux.py --order 64 --cutoff 65536 --anchors 29 31 --output PGF64_CERTIFICATE.json
    python3.12 -B verify_flux_preconditioner.py PGF64_CERTIFICATE.json --output PRECONDITIONED_CERTIFICATE.json
    python3.12 -B verify_flux_identities.py --output PGF_SUMMARY.json

The first stage intentionally prints INCOMPLETE_INTERVAL_POSITIVITY because unpreconditioned LDL exhausts enclosure tightness; the second independently certifies all 64 directions. The third uses exact SymPy rational algebra (tested SymPy 1.14.0), archived moment overlaps, and rational comparisons against (22). The first two scripts require only Python's standard library. Full rational raw results are reproduced by the first and second scripts; compact summary and actual wave extract are committed rather than bulky generated JSON. For a quick independent sign/flux replay of the saved source extract use `python3.12 -B verify_compact_extract.py` (this checks the geometry and barriers, not new prime–Gamma arithmetic). If the full raw certificate exists, the quick replay also checks its digest and exact wave entries against the extract. The recorded SHA-256 hashes bind full generated outputs, source archive extracts, and executable verifiers. No random sampling, floating-point sign decision, or workflow dispatch is involved.

## Remaining all-order proof obligation

We have a rigorous all-order oriented transport formula, an all-order absolute flux cap, exact pole cancellation, a compensated prime-discrepancy kernel, and a stronger signed target that is verified at every order through 64. But neither a bound on A_m relative to Δ_m at every order nor an estimate of the signed exterior sum over the unknown high-zero sector is supplied by EMK invariance alone. For m arbitrarily large the signed curvature question is still open, and (20) cannot be substituted for (21). The next attack must bound the actual compensated prime discrepancy jointly with Gamma in (24)–(25), or prove a relative wedge-coherence inequality without assuming absence of off-line zeros. All-order RH and full-width Weil positivity remain open.

Classical reference points: NIST DLMF 5.11 (digamma asymptotic), 18.12.13 (Laguerre generating function), 25.2 (ζ product/expansions); Platt–Trudgian, *Bull. Lond. Math. Soc.* 53 (2021), DOI above. No claim of literature-wide priority for the classical individual identities.
