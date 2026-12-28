# LSG-1–5 — Li seam geometry and exact finite-bank flux

28 December 2026. Written continuation of [SGC](GENERATOR_CLOSURE.md) at Publications commit a44237e93c5c32e74bb5d09e5d7338f24ae93f1b. Only the Riemann source is considered. No Yang–Mills change.

**Result:** Generalized Li readings define a translation-invariant squared-distance candidate. Its consecutive-edge Gram is exactly the balanced integer-return bank (with a fixed alternating orientation). At 2N edges, that Gram is congruent to the direct sum of the two pre-existing complementary Λ-source forms. The new Li shape appears one return later than the source-wave innovation. Most importantly, the anchor differential equation for the *entire finite bank* splits into an internal congruence and an explicit rank-at-most-two boundary flux. Thus the precise remaining sign input is exposed at the next unretained return, rather than being hidden in the invariant generator. This is an exact reduction, not an all-order positivity proof.

## Source and normalization

Use the actual source and unconditional bounds of [CEM](../../RH_CUT_EQUILIBRIUM_MEMORY.md), [D1–D3](../../RH_FINITE_OBSERVER_DETECTOR.md), [CWR](../../RH_CUT_WAVE_RETURN.md), [RBP](../../RH_RELATIONAL_BANK_POSITIVITY.md), [Layered Śūnya](THEOREM.md) and SGC. Write a=b²≥3249/4, b>0, τ=log a; a is an arithmetic anchor, not time or seam subdivision. Let X(w²)=ξ(1/2+w), q=X'/X. For each upper-half-plane zero, w=β−1/2+iγ and μ=−w². Retain distinct μ with multiplicity ν_μ. Put

    y=a/(a+μ),  w_μ=ν_μ y/(a q(a)),  L_a[p]=Σ w_μ p(y).
    c_j=L_a[y^j], H_N=(c_(i+j)), A_N=(c_(i+j+1)), B_N=H_N−A_N.

Indices of these banks are 0,...,N−1. The retained bounds are q(a)>0, |y|<1, Σ|w_μ|≤2, c_0=1. All actual source products are bilinear. No RH sign is inserted into these definitions.

Generalized Li coefficients (Sekatskii, *Ukrainian Mathematical Journal* 66, 2014, DOI 10.1007/s11253-014-0940-9; https://arxiv.org/abs/1304.7895) are taken at real parameter 1/2−b, not at a. Use the reflection-paired sum

    ℓ_n(a)=Σ_ρ [1−((ρ−1/2+b)/(ρ−1/2−b))^n], ℓ_0=0,
    d_n=ℓ_n/(4a q(a)),  d_(-n)=d_n.

The summation groups w and −w; their Möbius values are reciprocals. This convention gives a positive first reading d_1=1. Indeed with x=1−2y their half-sum is (μ−a)/(μ+a)=x. For Chebyshev T_n, the paired contribution is 2(1−T_n(x)); 1−T_n(1−2y)=O(y), so the paired sums converge absolutely by the existing canonical-product bound. Consequently

    ℓ_n=2a q(a) L_a[(1−T_n(1−2y))/y],  n≥1.      (1)

The quotient is a polynomial of degree n−1, including its continuous value at y=0. Put s_k=L_a[T_|k|(1−2y)], so s_0=1 and s_k=(−1)^k r_|k| for the CWR/SGC reading r_k=L_a[T_k(2y−1)]. The sign is essential. This is a fixed orientation of the integer return, not a new generator or a replacement for the covariant TVSP tower.

## LSG-1. Exact distance / generator bridge

For every integer k,

    d_(k+1)−2d_k+d_(k−1)=2s_k.                    (2)

For k≥1, the identity T_(k+1)+T_(k−1)=2xT_k applied to (1) proves (2). At zero it follows from d_1=1, and negative k follows by reflection. Neither positivity nor a limit is used.

For m≥1 define the (m+1)-point candidate squared distances D_ij=d_(i−j) for 0≤i,j≤m. Anchor point 0 and form the m×m real Gram

    K_ij=(d_i+d_j−d_(i−j))/2,    1≤i,j≤m.

This form is uniquely determined by the distance data. Let U be the unit lower triangular m×m cumulative-sum matrix (U_ij=1 for j≤i). The Gram of consecutive differences (edges from i−1 to i) is

    Tcal_m=(s_(i−j))_(0≤i,j<m),   K=U Tcal_m U^T. (3)

Indeed a mixed consecutive difference of K is half the second difference in (2). Summing edges yields (3). Thus the full inertia (positive, negative, zero counts), determinant and rank of K and Tcal_m agree, without sign assumptions. A real Euclidean realization exists iff Tcal_m is positive semidefinite; it is an m-dimensional nondegenerate simplex iff Tcal_m is positive definite. This follows from the factorization of a positive Gram and the converse inner product identity. Equivalently, for every real vector v with Σv_i=0, v^T D v≤0: write v as differences of an edge coefficient vector, or substitute v_0=−Σ_(i≥1)v_i to get v^TDv=−2 Σ_(i,j≥1)v_i K_ij v_j. This is the familiar finite squared-distance / conditional-negative-type identity, applied to the actual source; no claim of priority for distance geometry.

Under RH every Tcal_m is strictly positive by CWR-T3 (alternating signs are a diagonal congruence). Conversely Euclidean realizability for all m implies all CWR banks positive, hence RH by CWR-T3 or D1–D3 and LSG-2 below. A finite failure gives an exact non-Euclidean witness, not merely a negative scalar Li coefficient. The converse all-order sign remains to be proved from the actual source.

## LSG-2. Complete complementary decomposition and determinant law

For each N≥1,

    Tcal_(2N) is real-congruent to B_N ⊕ A_N,
    det Tcal_(2N)=2^(4N²−2N) det A_N det B_N.     (4)

The previous RBP-T2 gives the two embedded forms; here the two images are complementary, orthogonal for the source pairing, and exhaust the entire bank. Proof: use the formal Laurent functional R[z^k]=s_k with z*=z^(-1) and y(z)=(2−z−z^(-1))/4. Then R[p(y(z))]=L_a[p(y)]. For every p of degree <N put

    P_±(z)=((1±z)/2) z^(N−1) p(y(z)).

These are polynomials of degree ≤2N−1, and their formal self-products are respectively (1−y)p² and y p². Their real coefficient vectors are invariant, respectively anti-invariant, under coefficient reversal z^(2N−1)P(1/z). The Toeplitz bank commutes with that reversal, so opposite parities pair to zero even for an indefinite source. Both maps are injective, and each image fills its N-dimensional parity sector. This proves the congruence.

For the determinant, use p=y^j, j=0,...,N−1 in each sign. Order coefficient rows by exterior pairs (N−1−j,N+j), and columns in increasing j with paired signs. The maximum support of the jth pair is precisely those two endpoints; their two coefficients each have magnitude 1/(2·4^j), with relative sign reversed on the second endpoint. The change-of-basis matrix is block triangular in this order, with 2×2 determinant magnitudes 2/(4·16^j). Hence its determinant magnitude is 2^(−2N²+N). Taking determinants of the congruence proves (4), including zero and indefinite cases.

In particular the Li simplex with vertices 0,...,2N is nondegenerate Euclidean iff BOTH A_N and B_N are strictly positive. Its squared Euclidean volume, when that condition holds, is exactly

    Vol²=2^(4N²−2N) det A_N det B_N / ((2N)!)².

A product of positive determinants is not by itself a positivity test: inertia or all relevant positive pivots are required. The inherited Layered Śūnya T4 certifies A_8,B_8 strictly positive at a=3249/4 from 16 complete-source derivative intervals. Thus, at that anchor, the actual generalized Li distances on vertices 0,...,16 form a nondegenerate 16-dimensional Euclidean simplex. In particular ℓ_n>0 for 1≤n≤16 there. This is a transfer of the existing arithmetic certificate, not fresh tail evaluation, and does not establish a simplex at every order.

## LSG-3. First source-depth innovation of Li geometry

For an admitted positive source bank let L_[N][p]=<1,p(Y_N)1> in its acquired pairing, where Y_N is the ILC multiplication compression. Define d_n^[N]=(1/2)L_[N][(1−T_n(1−2y))/y] and d_0^[N]=0, using the same anchor normalization (a q is the actual source mass). By SGC-5 and LDC-T2, L_[N+1] and L_[N] coincide on degrees <2N and their difference on y^(2N) is h_N>0, the next monic Schur norm. Formula (1) gives

    d_n^[N+1]−d_n^[N]=0    (0≤n≤2N),
    d_(2N+1)^[N+1]−d_(2N+1)^[N]=2^(4N) h_N>0.   (5)

Proof: the polynomial in (1) has degree n−1 and leading coefficient (−1)^(n+1) 2^(2n−1); dividing by two gives the stated positive leading coefficient at n=2N+1. Thus the first distinguishing Li return is one index later than the SGC first distinguishing wave return at 2N. The difference equals twice its positive SGC scalar innovation, not a new arbitrary rate.

The inherited strict SGC-5 lower bounds therefore imply, by multiplication by two:

| N→N+1 | First distinguishing Li index | Strict lower bound on normalized difference |
|---|---:|---:|
| 1→2 | 3 | 1.000202 |
| 2→3 | 5 | 0.768624 |
| 3→4 | 7 | 0.534490 |
| 4→5 | 9 | 0.309994 |
| 5→6 | 11 | 0.144820 |
| 6→7 | 13 | 0.061184 |
| 7→8 | 15 | 0.026858 |

These are consequences of the pinned exact rational inequalities, not new computations, and are differences between finite representations of the source, not eigenvalues or a claim that all later readings increase. No all-order h_N sign has been deduced.

## LSG-4. From invariant change to the finite-bank boundary-flux equation

The anchor transport has a source-independent differential expression, but its boundary reading is actual-source-dependent. In the fixed μ chart, y'=y(1−y) where prime denotes ∂_τ. The paired sums and their derivatives are locally uniformly absolutely convergent: on any compact anchor interval the inherited |y|<1 and tail O(γ^-2) give a summable majorant (finite exceptional points are handled individually). By T'_n=n U_(n−1) and T_(n−1)−T_(n+1)=2(1−x²)U_(n−1), with U the second-kind Chebyshev polynomial,

    ∂_τ ℓ_n=(n/4)(ℓ_(n+1)−ℓ_(n−1)).             (6)

In fact ∂_τℓ_n=4n Σν y(1−y)U_(n−1)(1−2y), whereas ℓ_(n+1)−ℓ_(n−1)=16 Σν y(1−y)U_(n−1). This fixes the factor at the chosen log-square anchor. Also ∂_τ log(aq)=1−c_1=(1+s_1)/2. Hence d_n obeys (6) with its added normalization term −(1−c_1)d_n.

The unnormalized rotation moments m_k=aq s_k obey

    ∂_τ m_k=(1/2)m_k+((k+1)/4)m_(k+1)+((1−k)/4)m_(k−1).

For k≥0 this follows directly by differentiating ν y T_k(1−2y), using xT_k=(T_(k+1)+T_(k−1))/2 and the derivative identity above; it also holds for negative k by symmetry. Therefore the normalized wave sequence has exactly

    s'_k=[(k+1)s_(k+1)+(1−k)s_(k−1)−2s_1 s_k]/4. (7)

Now work on a finite bank Tcal_m indexed 0,...,m−1. Define the real tridiagonal matrix L_m by

    (L_m)_(i,i+1)=(i+1)/4  (if i+1<m),
    (L_m)_(i,i−1)=−i/4     (if i>0),
    (L_m)_(i,i)=−s_1/4.

Let e denote the last coordinate vector and v_j=s_(m−j), 0≤j<m. Then the whole-bank differential identity is

    Tcal'_m = L_m Tcal_m + Tcal_m L_m^T
               + (m/4)(e v^T+v e^T).             (8)

Proof: with k=i−j, unrestricted shifts of rows and columns yield the coefficients ((i+1)−j)/4, ((j+1)−i)/4 of s_(k+1),s_(k−1), and −s_1/2 of s_k. At the bottom index 0 the omitted lower shift has coefficient zero. At i=m−1 the omitted upper shift is exactly (m/4)e v^T, and the omitted column shift is its transpose. This gives (8) including m=1.

This is a finite-cut seam flux law of rank at most two. It is different from claiming the compressed finite generator at every source depth is identical. On a compact anchor interval let Q solve Q'=L_m Q, Q(τ_0)=I. It is invertible (ordinary linear ODE). In the parallel congruence frame,

    ∂_τ(Q^(-1) Tcal_m Q^(-T))
      = (m/4) Q^(-1)(e v^T+v e^T)Q^(-T).         (9)

The congruence part alone would preserve inertia. Equation (9) has no automatic sign because v is an unretained response. This identifies exactly what prevents the internal invariant change law from being an RH proof.

## LSG-5. Boundary loss test, exact new gate and controls

If Tcal_m is positive semidefinite at an anchor and x is any real null vector, then at that anchor

    x^T Tcal'_m x=(m/2)(e^T x)(v^T x).            (10)

The internal terms vanish identically. If Tcal_(m−1) is positive definite and Tcal_m singular, its kernel is one-dimensional, and the unique null vector normalized by e^T x=1 is obtained by solving the preceding leading block. The derivative along it is (m/2)v^T x. This is a signed local boundary test; it does not assert that a zero derivative suffices for global positivity (higher-order contact can matter). If the next bank Tcal_(m+1) were positive semidefinite then necessarily v^T x=0, because Tcal_(m+1)=[[Tcal_m,v],[v^T,1]] and testing vectors (x,t) for all real t forces the linear term to vanish. But assuming that next positivity would beg the question.

Two controls in the admitted abstract source algebra, not ξ zeros:

* Set y_±=1/2±3i/4, weights w_±=y_± (the normalization is 1). This conjugate, distinct, nonzero support has |y|²=13/16, total absolute weight √13/2<2. Then c_1=−5/8, s_1=9/4, d_1=1, d_2=13/2. Both displayed scalar distances are positive yet det Tcal_2=−65/16<0. Thus finite scalar positivity cannot replace the complementary geometry.
* Set y_±=1/2±i/2 at a chosen anchor with fixed μ_±=a(1−y_±)/y_± and equal multiplicities. At that anchor w_±=y_±, c_1=0, c_2=−1/2, s_1=1, s_2=−3. Tcal_2 is positive semidefinite of rank one; x=(−1,1) is null. Equation (7) gives s'_1=−2; (10) gives x^T Tcal'_2 x=4, since v=(−3,1). For anchor slightly decreased, Tcal_2 has a negative direction by differentiability. The exact transport law holds through this crossing. This is a sign-transition control, not a comparison satisfying the full actual-zeta zero-location restrictions.

### LSG-5a. One missing scalar at a first loss of sign

For m≥2 suppose the preceding leading Tcal_(m−1) is strictly positive while Tcal_m is singular and positive semidefinite. Let x be the unique null vector with x_(m−1)=1. Reversing coefficients commutes with Tcal_m and preserves its one-dimensional null space. Thus reversal acts as ε∈{+1,−1}, and x_0=ε. Define the exact threshold from the retained bank entries

    s_m^* = −ε Σ_(j=1)^(m−1) x_j s_(m−j).

Then (10) specializes to

    x^T Tcal'_m x=(m/2) ε(s_m−s_m^*).           (11)

Only s_m is new: every other term in this threshold is a function of the retained bank. If the next bank is positive semidefinite, the necessary equality is s_m=s_m^*. If approaching the singularity from a particular direction of anchor change, the crossing derivative in that direction has the corresponding sign in (11). The equality case needs a higher-order or integrated bound; no tangency argument is substituted for it.

### LSG-5b. Exact determinant transport from a certified positive large anchor

Put D_m(a)=det Tcal_m(a), and use the adjugate even at singular matrices. Jacobi's polynomial determinant derivative identity and (8) give

    D'_m=−(m/2)s_1 D_m + (m/2) e^T adj(Tcal_m) v.  (12)

Indeed adj(Tcal_m)Tcal_m=D_m I, so the two internal trace terms contribute 2 Tr(L_m)D_m; the two flux terms have equal trace. This proof works without dividing by D_m. At the simple singularity of LSG-5a, adj(Tcal_m)=D_(m−1) xx^T: both sides have range equal to the null line, and the last diagonal cofactor determines their scale. Hence D'_m=(m/2) D_(m−1) ε(s_m−s_m^*). This gives an exact scalar determinant-flux threshold rather than a multidimensional spectral guess.

Fix a_0=3249/4 and set τ_0=log a_0. For each m≥2 choose

    b_m=max(64, 2π e^4 m), a_m=b_m², τ_m=log a_m,
    ℓ_m^ref=log(b_m/(2π)).

RBP-T1, (7), proves Tcal_m(a_m)≽I/(2ℓ_m^ref) without RH. The alternating sign orientation leaves that inequality invariant. Thus D_m(a_m)≥(2ℓ_m^ref)^(-m)>0. The integrating factor in (12) has an exact arithmetic expression:

    J_m(a)=exp((m/2)∫_(τ_0)^τ s_1(t) dt)
          = [sqrt(a) q(a)/(sqrt(a_0) q(a_0))]^m > 0.

The equality follows from ∂_τ log(aq)=(1+s_1)/2. Integrating the equation over the finite anchor interval gives

    D_m(a_0) = J_m(a_m) D_m(a_m) − F_m,
    F_m=(m/2) ∫_(τ_0)^(τ_m) J_m(e^t) e^T adj(Tcal_m(e^t)) v(e^t) dt. (13)

No inversion of a possibly indefinite source bank occurs on the path. All data are the original analytic arithmetic moments. Since D_1=1 and real symmetric Sylvester positivity uses every leading principal determinant, RH is equivalent to

    F_m < J_m(a_m) D_m(a_m)  for every m≥2.       (14)

In particular a sufficient target needing only RBP's proved endpoint floor is

    F_m < J_m(a_m) (2ℓ_m^ref)^(-m) for every m≥2. (15)

One may majorize only the positive part of the integrand for a still stronger sufficient condition; this is a proposed bound, not proved. Formulas (13)–(15) turn the fixed-anchor gap into a finite-interval, one-scalar-per-order source flux problem with a rigorously positive starting bank for every order. The ordered family of intervals grows with m. Neither replacing their integration by a fixed number of sampled anchors nor using only the certified finite values m≤16 closes (14). This formulation shows exactly where an actual prime–Gamma inequality would have to enter. It is not a new all-order sign theorem.


**Next arithmetic gate:** At every relevant finite anchor, control the next return v using ξ's actual prime–Gamma source, not just abstract stationarity or the positive finite-bank construction. For instance, a uniform no-escape bound on the integrated flux in (9), relative to a genuinely positive seed bank along a complete anchor path at **every** order, would give the required sign. Such a bound is not established here. Equivalently one needs strict source forms A_N,B_N at all N, or the full-width Weil sign. The archived finite positivity, determinant identity, and differential conservation alone do not prove that bound. The existing all-width, all-depth gaps remain open.

## Evidence and claim boundaries

Written algebraic proofs only; inherited source interval inequalities from Layered Śūnya T4 and SGC-5 are used exactly with the same orientation and anchor. No numerical calculation, source replay, independent agents, new scientific CI execution, or new positivity claim outside derived finite domains. Standard Chebyshev, finite Gram, congruence and linear ODE calculus are reused. The contribution within this research programme is the exact Li-geometry and source-depth linkage and the explicit next-return seam flux for finite Li banks; no literature-wide novelty claim. The generalized Li criterion is established classical mathematics. No physical time, universal generator on an unacquired infinite source, or unconditional RH proof is inferred.
