# Prime winding geometry: relative cuts, complementary turns and the critical strip

29 December 2026 IST · [Exact certificate](certificate.json) · [Replay](verify.py)

We model every prime as an independent winding direction, with the Euler weights retained exactly. In this model the normalized reflected winding states at s and 1−conj(s) have a unique nonorthogonality axis, Re s=1/2. More precisely, for cutoff X and σ=1/2+c/log X their squared overlap obeys

    F_X(σ) → exp(−J(c)),
    J(c)=4 ∫_0^1 sinh²(c u) du/u.

The total squared local EMK turn tends to 4J(c). These are arithmetic geometry theorems about the Euler winding states. They do not prove that the completed zeta zeros occur on that axis. The distinct positive comparison norm and signed source of the previous RH programme are not identified with this winding norm.

Dependencies: [RPT relative cuts](https://github.com/Parveen117/Publications/pull/378), [SIF comparison geometry](https://github.com/Parveen117/Publications/pull/377), [RCS curvature](https://github.com/Parveen117/Publications/pull/387), [prime innovations](https://github.com/Parveen117/Publications/pull/394), [moving prime arithmetic](https://github.com/Parveen117/Publications/pull/395). Only their explicitly scoped constructions are used; in particular no all-depth source positivity premise.

## T1. Winding is a faithful arithmetic coordinate

Let G be the direct sum over primes of copies of Z, and G+ its nonnegative cone. For a positive rational x let v(x)=(v_p(x))_p be its signed prime exponents. Unique factorization gives a group isomorphism from positive rationals under multiplication onto G under addition. Integers correspond exactly to G+. A change of cut from a to b gives

    v_b(x)=v(x)−v(b)=v_a(x)−v_a(b).

All differences and each oriented path sum survive; compositions telescope. A fixed prime step e_p is carried to itself. Its log displacement is log p. The homomorphism L(v)=sum v_p log p is injective because exp L(v)=product p^v_p and unique factorization. L(G) is dense in R: log 2/log 3 is irrational by unique factorization, and pigeonhole approximation gives nonzero arbitrarily small elements (consider the fractional parts of j log 2/log 3); integer multiples of such elements approximate every real number. Thus a single ordered real coordinate has no discrete unit that represents all prime windings. Equal winding indices and equal ordinary distances are different data.

On a finite set P of prime directions use the Hilbert space with orthonormal basis indexed by Z^P. Translation by v(b)−v(a) permutes this basis, so relative cuts are exact unitaries. The nonnegative cone is an arithmetic boundary and must travel with the cut. Clipping negative coordinates at a new origin would lose information. Prime generators commute. The model requires additional complementary observations to produce noncommuting cuts.

## T2. The Euler weights fix a winding state and its metric

For Re s=σ>0 and prime p put z_p=p^(−s) and in the nonnegative sector define

    u_p(s)=(1−|z_p|²)^(1/2) sum_{k>=0} z_p^k |k>.
    U_X(s)=tensor_(p<=X) u_p(s).

The normalization follows by summation of a convergent geometric series. The orthonormal winding basis and the choice to normalize its amplitudes are part of this representation; no claim that they are uniquely prescribed by the original signed source.

For finite X the unnormalized tensor coefficients are exactly n^(−s) for integers having prime factors <=X, with zero elsewhere. Summing them is the Euler product zeta_X(s) for σ>0 because the finite product of absolutely convergent prime ladders is absolutely convergent. For σ>1 these sums converge to the actual zeta(s), by absolute convergence and unique factorization. In particular d/ds log zeta_X(s)=−sum_{p<=X,k>=1} log p p^(−ks); adding 1/s+1/(s−1)−(log pi)/2+digamma(s/2)/2 gives the completed xi log derivative in the half-plane σ>1 as X increases. No change to the original Euler or Gamma input. Complex amplitudes, the normalization and the winding labels are preserved. Probabilities alone would discard phases.

On one prime disk, for z,w with |z|,|w|<1, summing the overlap yields

    |<u(z),u(w)>|² = (1−|z|²)(1−|w|²)/|1−conj(z)w|²,
    1−|<u(z),u(w)>|² = |z−w|²/|1−conj(z)w|².

The second equality follows by expanding both sides. The infinitesimal projective information metric (loss of squared overlap to second order) is |dz|²/(1−|z|²)². For s=σ+it it is

    g_X(σ)(dσ²+dt²),   g_X(σ)=sum_(p<=X) (log p)² p^(−2σ)/(1−p^(−2σ))².

This follows from z'(s)=−log(p)z, and multiplication of overlaps on tensors. It is independent of a common moving cut because a common unitary translation preserves inner products. The radial and phase directions have equal local squared costs in this complex parameter chart. This is the derived metric for the chosen normalized winding states; it is not the SIF comparison metric of spectral zeros.

The infinite sum converges if σ>1/2 by comparison with sum_{n>=2} (log n)² n^(−2σ). It diverges if 0<σ<=1/2, using divergence of sum_p 1/p (proved in T4). Correspondingly the global unnormalized winding amplitudes n^(−s) are square summable exactly when σ>1/2, by the ordinary p-series test. These thresholds are about the Hilbert realization, rather than analytic continuation of zeta.

## T3. Complementary cuts and EMK squared turn

For 0<σ<1 reflect s to s'=1−conj(s). The two states have the same t, opposite radial deviations from 1/2. Set r=p^(−σ), q=p^(−(1−σ)), so r q=1/p. From T2,

    d_p(σ)=1−|<u_p(s),u_p(s')>|²
           =(r−q)²/(1−1/p)²
           =4 sinh²((σ−1/2)log p)/(p(1−1/p)²).
    F_X(σ)=|<U_X(s),U_X(s')>|²=product_(p<=X)(1−d_p).

Here 0<=d_p<1, and d_p=0 iff σ=1/2. Relative phases cancel in this particular same-height comparison. Let P and Q be the orthogonal projections onto the two normalized local rays. Their reflections Z=I−2P, J=I−2Q are self-adjoint involutions. On their real two-plane after phase alignment choose basis with first ray (1,0) and second (cos θ,sin θ), θ=arcsin sqrt(d_p). Direct multiplication gives JZ a rotation through 2θ, and

    ||[J,Z]||=2|sin(2θ)|,
    K_p²=(2θ)²=4 arcsin² sqrt(d_p).

Use the same squared-turn map F(x)=4 arcsin² sqrt(x) as the earlier EMK curvature theorem, applied here to a rank-one pair of orthogonal Hilbert-space cuts. At d=0 the span is one-dimensional, the reflections agree, and the turn vanishes. At each finite prime cut d<1 so positive d gives noncommutativity. Both reflections preserve the norm exactly, even off the axis. Nonzero turn and norm preservation coexist. This is a distinct geometry from the signed comparison-order strain. No embedding of these projections into the completed-source zero space has been assumed.

On the tensor ray pair the turn squared is K_X²=4 arcsin² sqrt(1−F_X). The sum of K_p² is instead a sum of local turns over orthogonal coordinate directions. They are different measurements. In particular the tensor angle saturates at pi as the local budget grows. The RCS positive-cost minimum rule can be used for specified response fibres here, but is not needed to infer a scalar interaction between different prime planes.

## T4. Infinite-depth axis without a zero-location hypothesis

For σ=1/2 every factor in F_X equals one. For fixed σ≠1/2, let α=min(σ,1−σ), ε=|σ−1/2|. Then for p large enough, p^(−2ε)<=1/2 and

    d_p >= (1/4) p^(−2α) >= 1/(4p).

To verify prime harmonic divergence: product_(p<=X)(1−1/p)^−1 >= sum_{n<=X} 1/n ≥ log(floor(X)+1) because every such n occurs in the product expansion. For p>=2, −log(1−1/p)<=1/p+2/p², whose second term sums to a finite absolute constant. Thus sum_{p<=X}1/p≥log log(floor(X)+1)−C. Since log(1−d_p)<=−d_p, F_X→0, and for fixed ε>0 it is at most C_ε (log X)^−1/4 for X≥2. This elementary bound needs neither PNT nor RH. Also sum_p K_p² diverges (arcsin t≥t) whereas the tensor turn approaches pi. Hence

    lim_X F_X(σ)=1 on σ=1/2, and 0 otherwise.
    lim_X K_X²=0 on σ=1/2, and pi² otherwise.

This is an unconditional critical-line selection by the chosen reflected normalized winding states. It holds at every point in the strip, with no test for being a zero. Incomplete infinite tensor interpretation: with the first state as reference, embed finite reflected tensors by appending the first-state factors. Their overlap with the reference is sqrt(F_X) (phases already aligned). Away from the axis the overlap of a fixed finite tensor with these enlarged tensors tends to zero, since its head is fixed and its tail overlap tends to zero. Density of finite tensors gives weak convergence to zero, while their unit norms prevent norm convergence. No infinite unit vector is claimed in that reference sector.

## T5. The natural width and full transition law

An elementary weighted prime estimate suffices:

    A(x)=sum_(p<=x) log(p)/p=log x+O(1) for x>=2.

Proof. For integer n, the identity sum_{d|m} Lambda_vM(d)=log m gives log(n!)=sum_{d<=n} Lambda_vM(d) floor(n/d). The Chebyshev weight psi(2j)−psi(j) is bounded by log(binomial(2j,j))<=2j log 2, since the prime-power terms in (j,2j] each contribute once to the logarithm of that binomial, and every other floor difference is nonnegative. Sum over dyadic j and use monotonicity to get psi(x)=O(x). Consequently sum_{d<=n} Lambda_vM(d)/d=log(n!)/n+O(1)=log n+O(1) by integral bounds for the factorial. Contributions of higher prime powers are bounded by sum_p log p/[p(p−1)]<infinity; comparison with sum_{m>=2} log m/m² suffices. Extend to real x by floor.

Let L=log X and u_p=log p/L. For continuous differentiable f on [0,1] partial summation gives

    (1/L) sum_(p<=X) (log p)/p f(u_p) = ∫_0^1 f(u) du + O_f(1/L).

Indeed A(exp(Lu))/L differs uniformly from u by O(1/L) (also for exp(Lu)<2), and integrate the cumulative error against f' including the endpoint. Take δ=σ−1/2=c/L with fixed real c and X large enough to lie in the strip. The reflected defect is

    d_p = 4 sinh²(c u_p)/(p(1−1/p)²).

Uniformly for fixed c, sinh²(c u)≤C_c u² on 0<=u<=1, so max_p d_p=O_c(L^-2), since (log p)²/p is bounded. Dropping (1−1/p)^−2 introduces at most O_c(L^-2 sum_{n>=2} (log n)²/n²)=O_c(L^-2). With f(u)=4 sinh²(cu)/u and f(0)=0, the weighted formula gives

    sum_(p<=X) d_p = J(c)+O_c(1/L),
    J(c)=4∫_0^1 sinh²(cu) du/u
        =2 sum_(k>=1) (2c)^(2k)/[(2k)!(2k)].

The series follows by expansion of 2(cosh(2cu)−1) and termwise integration on a compact interval by uniform convergence. Because sum d_p=O_c(1), also sum d_p²=O_c(L^-2). For all sufficiently large X, |−log(1−d_p)−d_p|<=2d_p². Hence

    −log F_X = J(c)+O_c(1/log X).
    F_X → exp(−J(c)).

Moreover 4 arcsin² sqrt(d)=4d+O(d²) uniformly near d=0 by the Taylor expansion. Therefore

    sum_(p<=X) K_p² → 4 J(c),
    K_X² → 4 arcsin² sqrt(1−exp(−J(c))).

This determines the transition profile along the actual arithmetic cutoffs. If δ_X log X→c finite the same limits follow by squeezing between fixed |c|±ε, using monotonicity of each d in |δ| and continuity of J. If |δ_X|log X→infinity (within the strip), F_X→0 by comparison with any fixed c>0 and J(c)≥2c². If |δ_X|log X→0, F_X→1. Close to c=0, J(c)=2c²+c⁴/3+O(c⁶). Thus the width is of order 1/log X in the original sigma coordinate, with the same law in a transported parametrization when the physical parameter displacement is retained.

## T5b. Exact information metric generates the complementary defect

Let A_X(σ)=log zeta_X(2σ), real for σ>0. By direct differentiation of its finite sum of Euler logarithms A_X''(σ)=4g_X(σ). The reflected product from T3 now gives an exact finite-depth identity with no approximation:

    B_X(δ)=−log F_X(1/2+δ)
          =A_X(1/2+δ)+A_X(1/2−δ)−2A_X(1/2),
    B_X''(δ)=4[g_X(1/2+δ)+g_X(1/2−δ)].

Since B_X(0)=B_X'(0)=0, integrating twice expresses B_X as the integral of this positive complementary metric with triangular weight |δ|−u over 0<=u<=|δ|. In particular the local defect is a cost accumulated under actual radial change, not a postulated stiffness. At δ=0 its leading coefficient is 4g_X(1/2).

The metric itself has the arithmetic scaling law

    g_X(1/2+c/log X)/(log X)^2 → G(c)=∫_0^1 u exp(−2cu) du.
    G(0)=1/2; G(c)=[1−(1+2c)exp(−2c)]/(4c²) for c≠0.

To prove this, write p^(−2σ)=p^−1 exp(−2cu_p); for fixed c and X large, σ≥1/4 and the denominator (1−p^(−2σ))^−2 differs from 1 by O_c(1/p), since exp(−2cu_p)≤exp(2|c|). The resulting error after dividing by L² is O_c(L^−2 sum_p (log p)²/p²). Apply the weighted prime estimate in T5 to f(u)=u exp(−2cu). Direct integration gives G. Consequently J''(c)=4[G(c)+G(−c)] by differentiating its integral, with J(0)=J'(0)=0. This recovers the whole transition law from the complementary information metric. The curvature map of T3 and this Hessian are related through the overlap, but they are different functions, and neither is identified with Riemannian spacetime curvature.

## T6. The precise RH obstruction and what is new

Theorem T5 depends on prime arithmetic and the exact winding weights, not on zero locations, spectral positivity, phase randomization, a fixed absolute observer, or a fitted interaction. It makes the distinction between the winding index, the log displacement and the induced metric explicit.

A neutral or flat *reflected winding* observation is equivalent to sigma=1/2. It does not imply that every zero is neutral in this observation. For the actual completed source the missing implication is

    xi(s)=0  =>  lim_X reflected winding overlap = 1.

Nothing in the proof establishes this implication. The Gamma/pole factor and analytic continuation enter the completed complex scalar; multiplying or cancelling a nonzero scalar factor does not change a normalized ray. In fact the two individual sectors have square-summability thresholds on opposite sides under reflection, so a global invariant Hilbert overlap across the strip cannot be obtained by the same elementary Euler-product norm argument. The Riemann functional equation gives equality of the continued scalars at reflected arguments (up to conjugation), not equality of their uncontinued winding rays. PR #395 also shows that signed Euler increments have indefinite quadratic readings. Hence no positive identification with the full signed moment forms or with the eta_X metric follows from this geometry alone.

The next research gate is a source-faithful complementary reconstruction of the Gamma and pole corrections and the analytically continued signed Euler source in a winding representation, with an independently proved relation between actual zero modes and the winding cut. A proof of that relation, rather than just a geometric axis, is needed to advance the RH endpoint.

## Replay

Run python -B verify.py --check here (standard library). Exact rational controls include arithmetic windings and cut differences, overlap and reflection formulas, dyadic enclosures of actual prime products, and enclosures of the limiting profile. The finite product computations test the theorem against actual prime values; they do not prove convergence by numerical extrapolation. All interval bounds are outward-rounded integers or exact fractions. No independently computed zeta zeros or new RH proof.
