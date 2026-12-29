# ICT-T6–T10 — Actual Riemann-source positivity over a verified-height flux frontier

28 December 2026. Continuation of [ICT-T1–T5](THEOREM.md) (reviewed PR #355 head `52204e522e5631cd4ef889c51e3ef1013c74c321`). No change to the frozen ILC, CWR, LAT, or SGC results.

## Main theorem

Use the ICT unnormalized generalized Li coefficients defined by
```
log[ξ(1/2+b(1+t)/(1−t))/ξ(1/2+b)] = Σ_(n≥1) λ_n(b)t^n/n.
```
For every real 1/2 ≤ b ≤ 30 and every integer n≥1, put p=nb. Then
```
                 0 < p ≤ 37(3·10^12)^2
                      ⇒ λ_n(b)>0.
```
This implies the following finite, but very large, actual-source consequence of ICT's exact generator and seam flux:
```
1 ≤ N, (N+1)b ≤ 37(3·10^12)^2
                     ⇒ ∂_(log b) E_N(b)=λ_N(b) λ_(N+1)(b)>0.
```
Here E_N=Σ_(k=1)^N λ_k²/k, exactly as in ICT-T2. The flux identity extends to b=1/2 by the same analytic germ differentiation (ξ is regular and nonzero at s=1). The ordinary Li coefficients are recovered at b=1/2, since 1/2+b(1+t)/(1−t)=1/(1−t) there.

| Anchor b | Every λ_n strictly positive through n | Every seam flux strictly positive through N |
|---|---:|---:|
| 1/2 (ordinary Li) | 666000000000000000000000000 | 665999999999999999999999999 |
| 57/2 (native anchor, s=29) | 11684210526315789473684210 | 11684210526315789473684209 |
| uniformly 57/2 ≤ b ≤ 30 | 11100000000000000000000000 | 11099999999999999999999999 |

These integer cutoffs are obtained analytically, not by individually evaluating those coefficients. The proof includes **every possible off-line high zero** in the adverse tail; it does not assume RH above the independently verified height. It supplies finite actual-source positivity, not the all-depth flux sign, a new zero-height verification, or a proof of RH.

## External inputs and source lineage

Retain the actual product in
[ILC](https://github.com/Parveen117/Publications/blob/a44237e93c5c32e74bb5d09e5d7338f24ae93f1b/papers/native-infinite-layer-cut/THEOREM.md)
and the finite-height/counting input in
[RH_VERIFIED_HEIGHT_FRONTIER](https://github.com/Parveen117/Publications/blob/a44237e93c5c32e74bb5d09e5d7338f24ae93f1b/RH_VERIFIED_HEIGHT_FRONTIER.md).
We use the following published results:

1. D. Platt and T. Trudgian, *The Riemann hypothesis is true up to 3·10^12*, Bull. London Math. Soc. 53 (2021), 792–797, [Theorem 1](https://arxiv.org/abs/2004.09765), [DOI](https://doi.org/10.1112/blms.12460). Every zero with 0 < γ ≤ H=3·10^12 has β=1/2.
2. E. Hasanalizade, Q. Shen and P.-J. Wong, *Counting zeros of the Riemann zeta function*, J. Number Theory 235 (2022), 219–241, [paper](https://arxiv.org/abs/2107.06506), [DOI](https://doi.org/10.1016/j.jnt.2021.06.032). For N(t) counting all positive-height zeros with multiplicity, its stated explicit bound implies the deliberately weaker
```
F(t)=t/(2π) log(t/(2πe)),
|N(t)−F(t)|≤log t+10             (t≥e).
```
Indeed 0.1038 log t + 0.2573 log log t + 9.3675 ≤ log t + 10 for t≥e. No off-line zero is discarded from N(t).

Generalized Li generating functions and the classical criterion are prior art; see [Sekatskii](https://arxiv.org/abs/1411.6209) and [Bombieri–Lagarias](https://websites.umich.edu/lagarias/doc/bombieri.pdf). The source decomposition below is the paired zero sum in these coordinates. The contribution here is the explicit baseline-minus-complete-tail bound, its logarithmically enlarged finite positivity region and its implication for the actual ICT flux. No claim of global literature priority or independent reproduction of the external computations is made.

## ICT-T6. Exact separation of the positive angular baseline and off-line penalty

Write w_ρ=δ+iγ, δ=β−1/2, γ>0, including multiplicity. The retained entire, even product for ξ(1/2+w) is locally uniformly convergent when paired as the factors 1−w²/w_ρ² (each positive-height zero is paired with its negative w_ρ). Constant normalization cancels. The logarithm at the real anchor b is regular since b≥1/2; the completed factor at s=1 is nonzero. Put
```
u_ρ=(w_ρ+b)/(w_ρ−b)=exp(α_ρ+iθ_ρ),  α_ρ=log|u_ρ|.
```
Substitution of w=b(1+t)/(1−t) in each normalized paired factor gives exactly
```
(1−u_ρ t)(1−u_ρ^(-1)t)/(1−t)^2.
```
Thus coefficient comparison gives
```
λ_n(b)=Σ_(γ>0) [2−u_ρ^n−u_ρ^(−n)]
      =Σ_(γ>0) 2[1−cosh(nα_ρ) cos(nθ_ρ)].
```
The latter equality takes real parts of an absolutely convergent sum: the individual paired coefficient is O_(n,b)(γ^−2) as γ→∞, because the two first-order terms cancel, and the zero-count bound gives summability. Conjugation/reflection make the complete sum real. Equivalently, the paired product converges locally uniformly near t=0, its normalized logarithms converge there, and coefficients may be taken by a small-circle Cauchy integral. This uses no RH assumption.

The horizontal displacement is bounded as follows. With d=|δ|≤1/2,
```
|α_ρ|=(1/2)log[1+4bd/(γ²+(b−d)²)]
     ≤2bd/(γ²+(b−d)²) ≤ b/γ².
```
This follows from log(1+x)≤x. With p=nb, define the **nonnegative** angular baseline
```
A(p,b)=Σ_(γ>0) 2(1−cos(nθ_ρ)).
```
Every γ≤H has α_ρ=0 by the cited verification. For γ>H the absolute adverse correction is at most 2(cosh(p/γ²)−1). Hence the entire actual source satisfies the exact inequality
```
λ_n(b) ≥ A(p,b) − B(p,H),
B(p,H)=Σ_(γ>H) 2(cosh(p/γ²)−1).
```
Both sums converge absolutely: for the large γ tail use θ=O(b/γ) and cosh(p/γ²)−1=O(p²/γ⁴). No differentiated finite zero list is substituted for the actual ξ-function. In particular, high zeros may furnish positive angular readings even if their real parts are not known.

## ICT-T7. Uniform lower bound from four disjoint height bands

### Large p

For p≥10000 use the four half-open slabs (p/2,p], (p,2p], (2p,4p], (4p,8p]. Each has length Δ≥p/2. On them γ≥500 and b≤30, so
```
tan|θ_ρ| = 2bγ/(γ²+δ²−b²),   0<|θ_ρ|<π/2.
```
The real part of u is positive there. Since b≥1/2≥|δ|, the denominator is at most γ²; since b/γ≤30/500 it is at least (1−(30/500)²)γ². With z=2b/γ≤3/25, arctan z≥z−z³/3 and arctan z≤z imply
```
(99/100)(2p/γ) ≤ n|θ_ρ| ≤ (101/100)(2p/γ).
```
The rational factors follow respectively from 1−(3/25)²/3>99/100 and 1/(1−(30/500)²)<101/100.

Bound the nonnegative baseline on each slab using cos monotonicity on [0,π] and cos x≤1−x²/2+x⁴/24:

| Slab | lower bound for 2(1−cos(nθ_ρ)) |
|---|---:|
| (p/2,p] | 5/2 |
| (p,2p] | 7/8 |
| (2p,4p] | 23/100 |
| (4p,8p] | 3/50 |

For the first band n|θ|∈[1.98,4.04]. Reduction to [0,π] gives an angle at least 49/25=1.96 since 2π>6. The cosine upper polynomial at 49/25 is <−1/4. For the other three bands all angles are below π and respectively at least 99/100, 99/200, and 99/400. The lower bound x²−x⁴/12 for 2(1−cos x) verifies the listed constants. These are not approximations to the actual zero phases.

The counting theorem gives, in each interval (A,A+Δ] with p/2≤A and A+Δ≤8p,
```
F'(x)=(1/(2π))log(x/(2π))
     > (7/44)(log p−3) ≥ (7/66)log p,
```
using 2π<44/7, log(4π)<3 and log p>9. The two endpoint errors are less than (44/9)log p: indeed 2log(8p)+20<2log p+26<(44/9)log p. Dividing by Δ≥5000 makes this error <(1/1000)Δ log p. Since 7/66−1/1000>1/10, each slab contains more than Δ log p/10 zeros, counted with multiplicity, regardless of real parts.

Combining the four lower bounds and dropping the nonnegative contributions from every other height yields
```
A(p,b) > (p log p)/10 · ( (1/2)(5/2)+7/8+2(23/100)+4(3/50) )
       > p log p/4.                         (p≥10000)
```

### Small p

For 0<p≤10000 and 1/2≤b≤30, take any zero in (10000,20000], which exists by the same count estimate at p=10000. This is below H, and the angular baseline bound does not require it to be off- or on-line. In that height range
```
p/20000 ≤ n|θ_ρ| ≤ 8p/(3·10000) ≤ 8/3<π.
```
Indeed arctan(2b/γ)≥b/γ when 2b/γ≤1, and the denominator in the tan formula is at least (3/4)γ². Since p/20000≤1/2 and 2(1−cos v)≥2v²/3 for v∈[0,1/2], this single positive term yields
```
A(p,b) ≥ p²/(6·10^8).                       (0<p≤10000)
```
All other angular terms are nonnegative.

## ICT-T8. Control the full high-zero tail, including exponential amplification

For shorthand define g(t)=2(cosh(p/t²)−1), t≥H, and x=p/H²>0. The two elementary inequalities
```
2(cosh z−1)≤z² exp(z),    2(cosh z−1)≤exp(z)       (z≥0)
```
follow respectively by twice integrating cosh z≤exp(z), and by exp(−z)≤1. The first inequality is good at small z, the second at large z. Keeping both, rather than bounding the entire tail by p² exp(x), is essential to the larger region.

**Coarse bound.** For t≥1000, F(t)≤t log t/6 and log t+10≤(1+10/6)log t<t log t/30. Thus N(t)≤t log t/5. Partial summation gives
```
Σ_(γ>H) γ^(-4) ≤ 4∫_H^∞ N(t)t^(-5)dt
              ≤ 4/(15H³)(log H+1/3).
```
At H=3·10^12 we have 28<log H<29, making the last bound <8/H³. Hence
```
B(p,H) < 8p² exp(x)/H³.                     (H=3·10^12)
```

**Amplification-sensitive bound.** Put E(t)=N(t)−F(t), |E(t)|≤log t+10. Partial summation on (H,∞) uses g(t)→0 as t→∞ and g'(t)≤0. The endpoint generator permits a separate smooth-density and counting-error estimate:
```
B(p,H) ≤ ∫_H^∞ g(t) F'(t)dt
         + 2(log H+10)g(H) + ∫_H^∞ g(t)/t dt.
```
For example, the error bound follows from |−g(H)E(H)−∫g'E|≤g(H)(log H+10)+∫(−g')(log t+10), and integration by parts. The integrals converge because g(t)=O(t^−4).

Use F'(t)≤log t/6 and u=H/t to get
```
∫_H^∞ g(t) F'(t)dt ≤ H/6 ∫_0^1
       2(cosh(xu²)−1) u^(-2)(log H−log u) du.
```
On 4/5≤u≤1, use 2(cosh(xu²)−1)≤exp(xu²), u^(-2)≤(125/64)u<2u, log H−log u<log H+1. Integrating u exp(xu²) bounds this contribution *inside the factor H/6* by (log H+1)exp(x)/x. On 0<u<4/5, use 2(cosh(xu²)−1)≤x²u⁴ exp(16x/25). Extending the resulting log integral to u=1 gives
```
x² exp(16x/25) ∫_0^1 u²(log H−log u)du
 = x² exp(16x/25)(log H/3+1/9).
```
Finally g(H)≤exp(x) and ∫_H∞g(t)/t dt≤p² exp(x)∫_H∞t^(-5)dt=x²exp(x)/4. Dividing by p=xH² establishes the explicit general bound
```
B(p,H)/p ≤ Ψ_H(x),
Ψ_H(x) =
 (log H+1)/(6H) · exp(x)/x²
 +(log H/3+1/9)/(6H) · x exp(16x/25)
 +[2(log H+10)/x+x/4] exp(x)/H².
```
This is valid for any H≥1000 below which all zeros have been verified on the line. It is a bound on the actual adverse *whole* high-zero sum, not merely its nearest potential pole.

## ICT-T9. Positivity and positive flux through an explicit finite depth

At H=3·10^12 the last estimate gives
```
B(p,H)/p < 5 exp(x)/(H x²)
           +2x exp(16x/25)/H
           +(78/x+x/4)exp(x)/H² = U(x).
```
Each summand of U increases for x≥2 (differentiate exp(x)/x², x exp(16x/25), and exp(x)(78/x+x/4)). Exact rational exponential enclosures give
```
exp(36)<44·10^14, exp(16·36/25)<27·10^9,
exp(37)<118·10^14, exp(16·37/25)<2·10^10,
U(36)<7, U(37)<149/10,
log H>28, log(36H²)>60.
```
No binary floating-point tests decide these margins. The replay uses the positive Taylor sum for exp(z) with the remaining positive terms bounded by a geometric series with ratio at most z/(m+2).

Four overlapping cases now prove the theorem:

1. **0<p≤10000:** x<1 and exp(x)<2 by the exact enclosure. The coarse bound is B<16p²/H³. The small-p baseline gives λ_n>p²/10^9.
2. **p≥10000, x≤2:** coarse B/p<16 exp(2)/H<1/4. Baseline A/p>log p/4>9/4. Thus λ_n>p/10.
3. **2≤x≤36:** B/p≤U(36)<7 while A/p>log p/4>56/4=14. Thus λ_n>p/10.
4. **36≤x≤37:** B/p≤U(37)<149/10 while A/p>log p/4>60/4=15. Thus λ_n>p/10.

This proves strict positivity throughout p≤37H² and, for p≥10000, the explicit lower margin λ_n>p/10. In the p≥10000 portion of the flux region, if Nb≥10000 and (N+1)b≤37H², ICT-T2 also gives ∂_(log b)E_N>b²N(N+1)/100. Taking integer floors at the stated anchors yields the main table. Uniformity on a genuine open interval b∈(57/2,30) holds through the table's finite N, not at every N.

### General height-scale consequence

Suppose a height H is verified on the line and H is sufficiently large. The same four-band baseline is independent of H. On the x≥2 portion the three summands of Ψ_H(x) increase, and for
```
X_H=log H+2 log log H
```
we have Ψ_H(X_H)/log H→1/6. Indeed exp(X_H)=H(log H)^2, X_H/log H→1, and the last two contributions divided by log H tend to zero (the factor H^(−9/25) in the second contribution dominates fixed log powers). On x≥2 the baseline per p is >log p/4≥(log H)/2. At x≤2 the coarse bound gives a vanishing relative penalty for p≥10000, and a vanishing coefficient of p² for small p. Hence, at any such independently verified height H and uniformly for 1/2≤b≤30, positivity holds at least throughout
```
n b ≤ H² (log H + 2 log log H)
```
for all sufficiently large H. This is an asymptotic *verified-height-to-depth transfer law*; it does not supply arbitrary verified heights. The explicit H=3·10^12 bound is the preceding rational calculation, not an invocation of this asymptotic.

## ICT-T10. The verified-height/counting data alone cannot close the remaining gate

This obstruction preserves far more than a finite polynomial fixture. It does **not** replace the actual arithmetic source, but tests exactly the class of assumptions used in T6–T9.

Let (γ_j) be the multiset of actual positive zero ordinates, including multiplicity, without any assumption about their real parts above H. Define the even real entire comparison product
```
P_0(w)=Π_j (1+w²/γ_j²).
```
The zero-count theorem gives Σ γ_j^(-2)<∞, so the product converges locally uniformly and is nonzero off its indicated zeros. It has growth log max_(|w|≤r)|P_0(w)|=O(r log r): the γ≤r part is bounded using log(1+r²/γ²)≤log 2+2log(r/γ), partial summation and N(t)=O(t log t); the γ>r part is bounded by r²Σ_(γ>r) γ^(-2)=O(r log r). Consequently its order is at most one.

Choose any Γ>H and a fixed 0<d<1/2. Form
```
P_1(w)=P_0(w) (1−w²/(d+iΓ)²)(1−w²/(−d+iΓ)²).
```
It is another even real entire product of order at most one. It has exactly the same zeros as the actual source below H, because the actual zeros there have δ=0. It retains the strip and reflection symmetries and has a genuine off-line quartet above H. Its positive-height counting function is N_1(t)=N(t)+2·1_(t≥Γ). For t≥Γ, the stronger cited bound has sufficient slack:
```
0.1038 log t+0.2573 log log t+9.3675+2
 ≤0.3611 log t+11.3675 < log t+10    (log t>28).
```
Thus P_1 still satisfies **the same coarse counting theorem, the same verified finite-height zeros, and the same entire-product structure** used in T6–T9. For real positive w, P_1(w)>0; moreover its logarithmic derivative is positive, since line factors have positive derivative and Re[1/(w²+(Γ−id)²)]>0 for the quartet. All the finite positive depth and flux conclusions of T6–T9 consequently hold for P_1 as well (replace ξ(1/2+w) by P_1(w) in the source definition).

Nevertheless P_1 does not have all-depth Li positivity. Its two interior Cayley poles at (d±iΓ−b)/(d±iΓ+b) have common modulus R<1; all line zeros map to |t|=1 and the left-half-plane off-line pair maps outside. The log-derivative residues of the two interior poles are one. Thus for R<R'<1 the coefficient extraction of ICT-T3 proves
```
λ_n(P_1;b) = −2R^(−n) cos(nθ) + O_b((R')^(−n)),
```
where θ is the nonzero argument of one of the conjugate interior poles. Integer rotation on the circle returns arbitrarily close to its origin at arbitrarily large indices (periodicity if θ/(2π) is rational, the elementary pigeonhole recurrence otherwise), so cos(nθ)>1/2 for infinitely many n. Along these indices λ_n(P_1;b)<0 eventually, at each fixed b>0. This contradicts all-depth positivity but not the finite theorem.

In fact all-depth nonnegative boundary flux fails on every open real positive-anchor interval for P_1. Its coefficients λ_n(P_1;b) are real analytic there. Near b=0, the product logarithm has expansion log P_1(w)=S w²+O(w⁴), S>0 (sum the positive line contributions and twice the positive real part of 1/(Γ−id)²). For each fixed n, substituting w=b(1+t)/(1−t) gives λ_n(P_1;b)=4n²Sb²+O_n(b⁴), since the coefficient of t^n in ((1+t)/(1−t))² is 4n. Thus no λ_n is identically zero. On any open anchor interval choose a b outside the countable union of their discrete zero sets. At that b λ_1>0 and some later λ_n<0, so some adjacent product λ_Nλ_(N+1)<0. ICT's exact flux identity gives a negative derivative of E_N. The obstruction is to deducing universal positivity solely from the verified height, zero count and constant-generator structure.

This comparison is **not ξ**: it generally lacks ξ's exact prime-power logarithmic derivative and need not preserve the actual archived moments. It therefore pinpoints the source-specific missing input rather than excluding a proof using the full retained arithmetic. In particular, repeating the height/count envelope at higher n without additional arithmetic cannot logically exclude this control.

## Exact replay and obstruction to extension

`verify_flux_frontier.py` reproduces the exact rational constants (45 checks), integer depth floors, and Gaussian-rational negative controls. An even real finite polynomial has a low critical-line pair at height 1 and a reflected off-line quartet with positive height 3 and δ=±1/4, so its zeros below mock height 2 are on-line. The matched all-on-line polynomial has the same heights and multiplicities. On that synthetic source at b=1:
- the matched on-line source has 180/180 positive tested coefficients;
- the off-line source has λ_1>0, first negative coefficient n=20, first negative flux N=19;
- the very same ICT generator and flux law hold on 99 exact rows.

This control is **not** a counterexample to the actual-source finite theorem (in particular it does not satisfy the actual zeta zero-count input); it excludes an inference from a finite verified height or conservation law alone to all-depth positivity. Moreover the explicit envelope constants fail to certify x=38, which does not mean that any actual λ_n there is negative. No off-line actual zero is found or asserted.

Run:
```sh
python3.12 -IB verify_flux_frontier.py --output FLUX_CERTIFICATE.json
```
The Python program proves the numerical rational margins and checks the finite controls; the analytic derivation above, together with the cited external theorems, proves the enormous finite interval. It neither evaluates each λ_n nor independently reproduces the external zero verification.

**Closure boundary.** ICT-T4 would finish RH if all N had nonnegative flux on one open anchor interval. For the first time in this ICT flux representation we have an explicit very deep finite interval of actual positivity and an analytic height-to-depth transfer law. The all-depth inequality is still open. No finite height theorem can by itself send H to infinity; doing so would silently assume the result to be proved. The missing step remains an unconditional control of the actual horizontal defects (or an independent all-depth source argument), rather than another constant generator.
