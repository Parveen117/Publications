# Śūnya recognition gap: moving inverse energy, integer winding and actual arithmetic contour certificates

29 December 2026 IST. Follow-on to [prime winding geometry](https://github.com/Parveen117/Publications/pull/396) and [actual zero winding bridge](https://github.com/Parveen117/Publications/pull/397). Use the actual pole-removed Hardy source and complementary inverse from [SCI](https://github.com/Parveen117/Publications/blob/1e660c318abdca6deb156518d1fdcd90f3f4b44d/papers/layered-shunya/prime-gamma-flux/SHUNYA_CONSTRUCTIVE_INVERSE.md), the paired native EMK comparison of [SIF](https://github.com/Parveen117/Publications/pull/377), and the actual pole-count extraction in [RHS](https://github.com/Parveen117/Publications/pull/392). The underlying Hardy and residue inputs are inherited; Jensen mass, integer argument-principle counts and the Euler summation formula are standard mathematics. The conjunction with the moving recognition and prime winding readings is the development here.

**Result.** A fixed weighted winding energy can be arbitrarily small in the geometric mode class, even with integer multiplicities. We obtain a genuine integer recognition gap via the logarithmic radial growth of the source-selected minimum inverse cost, and a height-independent gap under adapted moving cuts. The original arithmetic supplies an exact finite contour test for this integer charge. The attached rational replay independently counts one simple critical-line zero in a small symmetric rectangle near height 14, and zero in a nearby off-line rectangle. A uniform cancellation theorem over all moving cuts is still missing. RH remains open.

## T1. Why the fixed tiny bound cannot by itself imply a gap

Write b0=57/2, a=b0², q0=q(a)>1/100. On an actual positive-height zero mode rho=1/2+delta+i gamma with multiplicity nu, the preceding theorem gives

    mu=(gamma−i delta)^2, H=a+gamma²+delta²,
    w=nu/[q0(a+mu)], t=2 b0 delta/H,
    d_2(delta)=8 sinh²(delta log 2), 0<=d_2<=4 delta²<=1,
    E_2=sum |w| 16 a d_2/[H²(1−t²)^2].

E_2=0 iff RH, and the inherited verified-height argument gave E_2<2e−55. This is an **upper bound**, not a measured small positive number.

In the admissible paired geometric mode class take a synthetic conjugate pair of atoms with gamma=G, fixed delta=±1/4, nu=1 each, and any positive normalization q0 kept fixed. Their E_2 contribution is strictly positive yet at most

    2/q0 · 64 a delta²/[G^6(1−a/G^4)^2]

for G sufficiently large. Indeed |a+mu|>=G² and H>=G². It tends to zero as G tends to infinity. Even at fixed G, continuity in delta gives arbitrarily small nonzero energies. Thus integer multiplicity alone, or the stipulated modal geometry, cannot furnish an absolute positive lower gap for E_2. This is a countermodel to an inference from the mode inequalities; these synthetic modes are not asserted to be zeros of xi or to realize the full Euler source. A gap specific to the actual arithmetic would require new information.

## T2. Source-selected radial cost and the integer gap

The actual pole-removed source on the right half-plane is

    F(s)=(s−1) zeta(s)/s²,  Re s>1/2.

It is bounded analytic there and its interior zeros are exactly the right-of-critical-line Riemann zeros, with multiplicities. The prior source theorem proves its inner factor is Blaschke, with no singular inner part. At the base disk center s=1 the normalized form has f(0)=1.

Let the moving Śūnya be a center c=1/2+b+i t0 (b>0), F(c)≠0. Use the disk chart

    s_c(z)=1/2+i t0+b(1+z)/(1−z),
    f_c(z)=F(s_c(z))/F(c),   f_c(0)=1,
    z_rho=(rho−c)/(rho+conj(c)−1).

The chart is a biholomorphism onto Re s>1/2. The original zero labels are retained. The normalized f_c is bounded in its own disk and the inner part remains Blaschke: a disk automorphism sends each Blaschke factor to its transformed factor up to constant phase, and the convergent modulus product is preserved. Outer factors remain outer under disk automorphism, by transformation of harmonic measure in the Poisson integral. No uniform upper bound on the normalization 1/F(c) is assumed.

For 0<r<=1 set f_(c,r)(z)=f_c(rz), and define the source-selected minimum complementary inverse energy

    V_c(r) = inf_{p polynomial, p(0)=1} ||1−f_(c,r) p||_(H²)^2.

This is the same minimum-cost recognition used in SCI with a radial cut. For r<1 the function extends analytically past the unit circle. Its inner factor consists of the finitely many interior zeros, hence is finite Blaschke; any boundary zero factor is outer (the factor 1−conj(z0)z at |z0|=1 has the Poisson log representation, or follows by radial limits), and the remaining zero-free factor is analytic and nonzero on a neighborhood of the closed disk. At r=1 use the inherited factorization. In each case write f_(c,r)=I O with I(0)=e^(−B)>0, O(0)=e^B. Multiplication by I is isometric, O is cyclic in H², and

    closure(z f_(c,r) C[z])=z I H².

Consequently e^B I is the closest normalized output to the constant one: it belongs to f_(c,r)+z I H² (their difference lies in z I H² since O(0)=e^B), and 1−e^B I is orthogonal to z I H². Its residual norm squared is e^(2B)−1 by expanding and using I(0)=e^(−B). The zero product gives the exact identity

    B_c(r)=(1/2) log(1+V_c(r))
          =sum_(|z_rho|<r) nu log(r/|z_rho|).              (1)

Zeros on |z_rho|=r give zero contribution at the boundary. Convergence at r=1 follows from the inherited Blaschke factor; no zero at z=0 is allowed by the center condition.

As a function of v=log r<0, (1) is continuous, convex, piecewise affine on every compact subinterval with finitely many slope jumps. The right derivative is the inclusive zero count at r and the left derivative the strict count. In particular away from the jumps,

    (r/2) d/dr log(1+V_c(r)) = N_c(r)
        =sum_(|z_rho|<r) nu ∈ {0,1,2,...}.                (2)

At a real center, conjugate zeros at nonzero heights give an even count (the actual nontrivial zeros have no real ordinates zero). Thus a genuine minimum recognition gap exists in the normalized **growth reading**. It is 1 for general centers and 2 for real centers, with multiplicities. It does not quantize V_c(1) itself. No differentiability at a crossing is required.

For 0<r1<r2<=1 the piecewise slopes give

    [1+V_c(r2)]/[1+V_c(r1)] >= (r2/r1)^(2 N_c(r1)),

where N_c(r1) counts strict interior zeros. Equality holds if no zero has radius in [r1,r2), since a zero exactly on the first boundary enters immediately afterwards. For example a uniform bound on the logarithmic growth reading strictly below 1 at every non-crossing radius implies that there is no zero in the whole half-plane, using exhaustions r→1. This is an exact sufficient criterion, still requiring proof from the actual source. A bound on the terminal value of V alone cannot imply this derivative bound because the first affine segment with positive slope may have arbitrarily short length near r=1.

## T3. Moving-origin amplification, without height or displacement loss

For a zero rho=1/2+delta+i gamma on the right (delta>0), the mode inside the chart of §T2 has

    |z_rho|² = [(b−delta)^2+(t0−gamma)^2]/
               [(b+delta)^2+(t0−gamma)^2].

At r=1, the minimum energy is determined by the nonnegative Green sum B(c)=B_c(1):

    B(c)=sum_right nu h_c(rho),
    h_c(rho)=(1/2) log{[(b+delta)^2+(t0−gamma)^2]/
                         [(b−delta)^2+(t0−gamma)^2]}.

This generalizes the prior real-anchor directed-strain sum to all mobile origins. For t0=gamma and 3delta/2<=b<=2delta, |z_rho|<=1/3. The interval has eligible centers because F has isolated zeros. One summand gives

    B(c)>=nu log 3,     V_c(1)>=3^(2nu)−1>=8.            (3)

The threshold 8 is a uniform nonzero recognition cost for an adapted origin. It is independent of the ordinate, displacement and all other zero modes, since all terms have the same sign. More strongly, by approaching rho from nonzero centers, |z_rho|→0, so the supremum of V_c(1) over eligible centers is infinite if any right zero exists. If RH holds, I is constant and V_c(1)=0 at every center. Thus the actual mobile inverse family satisfies an exact dichotomy:

    RH  => sup_c V_c(1)=0,
    not RH => sup_c V_c(1)=infinity (and some V_c(1)>=8).

Centers with F(c)=0 are excluded from the normalization. Nonzero rational centers are dense among eligible centers, and (3) with a slightly relaxed constant, or arbitrarily large V, persists in open neighborhoods by the continuous one-mode lower bound. The same dichotomy holds over those centers.

This produces the requested height-independent minimum gap by a comparative moving cut. It does **not** give a lower bound for the single fixed anchor of the original 2e−55 estimate. That estimate uses decreasing spectral weights, whereas the adaptive cut normalizes with the local displacement. The earlier fixed-anchor positivity cannot be extrapolated to (3) without controlling the complementary inner factor. In particular there is no presumption that F(c) is bounded away from zero near arbitrary c; treating it as such would assume the desired conclusion.

## T4. A quantized recognition curvature flux tied to the actual prime winding

Use the coordinates (b,t0) of §T3. On a compact subset of b>0, the log product defining B(c) converges locally uniformly away from zeros, with derivatives on compact zero-free sets. One may see this directly by expanding each far-height summand as O_K(nu/gamma²), whose sum converges by the Riemann zero count, and differentiating the harmonic tails locally by the mean-value property. Equivalently by §T2, B(c)=log|O(c)|−log|F(c)| in half-plane outer coordinates. The first term is harmonic (the outer function has no interior zeros). At an actual zero rho, B(c)=−nu log|c−rho| plus a harmonic function on a sufficiently small neighborhood. It follows in distributions that

    −Delta B = 2 pi sum_right nu Dirac_rho.               (4)

Here Delta is the ordinary two-dimensional Laplacian of this chart, not a declaration that this is the EMK tensor or spacetime curvature. For a bounded piecewise smooth domain Omega compactly contained in b>0 with no boundary zero, integration of the normal derivative (or excision of disjoint small disks about every zero) gives

    −(1/(2 pi)) integral_boundaryOmega partial_n B dl
      = sum_(rho in Omega) nu ∈ {0,1,2,...}.             (5)

Since the outer term is harmonic this is equivalently (1/(2 pi i)) contour integral F'/F ds. Each right zero's reflected prime-winding loss L_X(delta)=1−product_(p<=X)(1−d_p(delta)) tends to 1 from the previous winding theorem; all zeros in Omega have delta>0 and the number is finite. Therefore the left side of (5) also equals

    lim_(X→infinity) sum_(rho in Omega) nu L_X(delta).

This is the discrete integrated winding defect in relative recognition coordinates. It avoids the weakening weights of E_2 and does not require a positive displacement lower bound. The charge is an exact finite integer, not a limit observed numerically to be close to an integer. A single nonzero contour charge would disprove RH. Conversely vanishing of charges of all rectangles compactly contained in the right substrip would prove RH by exhaustion and reflection. The contour integral is a local arithmetic witness, not a computable proof about all rectangles from finitely many probes.

## T5. Exact finite arithmetic contour recognition

The actual source is accessible independently of a zero list. For Re s>0 the Euler summation identity is

    F(s)=1/s−(1−1/s) integral_1^infinity {x} x^(−s−1) dx.

For Re s>1 it follows by summing the counting function floor x and integrating. Absolute convergence of the displayed integral for Re s>0 gives the analytic continuation with the pole removed. Hence for any integer M≥2 one has the explicit arithmetic reading

    F_M(s) = (s−1)/s² sum_(1<=n<M) n^(−s)
             + M^(1−s)/s² + (s−1)/(2s²) M^(−s),
    |F(s)−F_M(s)| <= |s−1| |s+1|/[8 |s|(Re s+1)] · M^(−Re s−1).    (6)

To prove the bound, at Re s>1 split the Dirichlet sum into its head and tail. Integrate the tail counting function floor x−M+1 against s x^(−s−1) to get M^(1−s)/(s−1) + M^(−s)/2 − s integral_M^infinity ({x}−1/2)x^(−s−1) dx. The periodic primitive P(x)=({x}²−{x})/2 is continuous, P(M)=0, and |P|≤1/8. Integration by parts bounds the last integral by |s+1| M^(−Re s−1)/(8(Re s+1)). Multiply by (s−1)/s². The integral form extends to Re s>0, establishing (6) there.

For a rectilinear closed polygon in Re s>0, exact enclosures for the finite sum (6) at a finite sample of boundary points and a bound for intermediate interpolation give a certified polygonal image of F. In detail, write sigma=Re s>0. From the original integral I(s), |I^(j)(s)|≤j!/sigma^(j+1), by differentiation under its convergent integral. Hence

    |F''(s)| ≤ 2/|s|³(1+1/sigma)+2/(|s|² sigma²)
                  + 2 |1−1/s|/sigma³.

On a straight segment of length h the deviation of F from the linear interpolation of its two exact endpoint values is at most h² sup|F''|/8. This follows by integrating the second derivative against the Dirichlet Green function of the interval (whose integral at parameter u is u(h−u)/2). If the rational polygon joins centers of endpoint enclosures with errors bounded by e, then the actual image is within e+h² sup|F''|/8 of the rational polygon. If the latter stays strictly farther than this distance from the origin, the straight-line homotopy never crosses zero. Its winding number, computed by exact signed ray crossings, is the actual zero count inside by the argument principle. The procedure terminates for any fixed rectangle free of boundary zeros if cutoff, arithmetic precision and mesh are refined, because the boundary has positive minimum |F|. This is a complete finite recognition test, including a failure mode when separation cannot yet be certified.

### Actual arithmetic certificate, not only synthetic controls

The accompanying Python replay implements (6) for M=256 with integer outward-rounded interval endpoints at 1/2^52. On the rectangle [2/5,1] × i[14,57/4] the proof bounds |s|>=14, |s±1|<=16, |F''|<36, and tail error <1/1000 using 256^(-7/5)<1/2048. The mesh is at most 1/100 and each rational image point encloses its finite sum within 1e−8. The verified uniform error for the linear homotopy is

    1/1000 + 36/(8*10000) + 1/100000000.

The exact polygon distance and winding numbers are recorded in [RECOGNITION_GAP_CERTIFICATE.json](RECOGNITION_GAP_CERTIFICATE.json). Arithmetic for log p uses the positive atanh series after binary reduction; logs of composite n are built by summing prime log intervals with their integer winding multiplicities, and independently cross-checked against direct log enclosures. Thus each n^(-s) in the finite Dirichlet reading carries its full prime combination, while the analytic error in (6) retains the omitted source. Complex exponentials use Taylor at argument divided by 256, then eight outward-rounded squarings. The scaled argument L1 bound is 1/2 and the degree-16 Taylor tail is at most 2/(2^17 17!)<2^−52. All interval calculations use integer arithmetic or exact fractions.

Independent actual-source results:

| Rectangle | Certified count |
| --- | ---: |
| [2/5,3/5] × i[14,57/4] | 1 |
| [3/4,4/5] × i[141/10,283/20] | 0 |

The first rectangle is symmetric under s→1−conj(s), and contains exactly one zero counted with multiplicity, so the zero is simple and lies exactly on the critical line. The second is compactly contained in the right substrip; (5) certifies its zero charge. These are independent low-height checks from finite arithmetic; they do not extend the inherited verified height T=3e12. They demonstrate an actual positive integer winding count and an actual off-line zero-charge certificate. The first rectangle crosses the critical line, so its count is the ordinary argument-principle winding, not the right-half recognition charge of (5).

## T6. Status of the rigidity attempt

There are three different conclusions.

- Fixed normalized native strain E_2: arbitrarily small positive in synthetic geometric controls, with actual upper bound inherited. Integer multiplicity and continuity of the source readings do not enforce its quantization.
- Relative moving recognition: an exact nonzero cost gap of 8 under an adapted cut, and infinite supremum in the presence of a right zero. Radial growth and local curvature flux have discrete multiplicity gaps.
- Actual arithmetic: exact finite contour charge, with certified low-height examples. No all-domain uniform bound on V_c(1) or all-rectangle vanishing has been established.

A uniform finite upper bound on the moving inverse energy from actual arithmetic would contradict the second alternative of T3. A bound strictly below 1 on every radial growth reading would also suffice. Any proposed proof must retain the normalized source and the complementary memory all the way to arbitrarily small b and arbitrarily large t0, or otherwise obtain all-rectangle cancellation. The small fixed weighted estimate cannot substitute for such a bound. No new high-zero exclusion or RH proof is claimed.

Run python -B verify_recognition_gap.py --check in this directory. Replay certifies the integer growth identities in synthetic examples, rational moving-origin amplification, the fixed scale counterexamples, and both actual arithmetic contour counts. It does not turn finite tests into an infinite theorem; the analytical proofs are above.
