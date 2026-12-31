# PGS-T1–7 — Prime–Gamma origin of directed strain and the multi-anchor cancellation hierarchy

29 December 2026 (IST). Continuation of PML PR #380, exact head
b5f9f26161ba266d128c1a1c9c3233179b202259. Uses the existing
thin-seam audit, RPT, FSO, PML and actual original prime–Gamma source.
Question: does source faithfulness plus native curvature force
directed strain to cancel? We separate the zero-free Gamma and pole
contributions exactly, derive a multi-anchor, increasingly localized
arithmetic fractional-resolvent contrast for the retained directed
strain, prove positivity of its divided differences through a
large explicit order and bound the actual residual with a rapidly
improving tail. We evaluate the complete Euler side with rigorous
rational intervals at four real anchors; we do not claim to have
evaluated the full critical-line logarithmic integral or proved its
equality to the Euler side. RH remains open.

## 0. Scope and prior inputs

Use [PML](PRIME_MASS_LOCAL_GENERATOR.md), [FSO](FIXED_ORIGIN_SHUNYA_METRIC.md),
[RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md),
[thin seam](THIN_SEAM_CLOSURE_AUDIT.md),
[PSC](PRIME_SEAM_COHERENCE.md),
[DGT](DIAGONAL_GENERATOR_TRANSPORT.md), and SIF/SSFT pinned therein.
The full completed source xi(s)=(s(s-1)/2) pi^(-s/2) Gamma(s/2) zeta(s)
is unchanged. Write rho=1/2+delta+i gamma, with multiplicity nu.
All source sums labeled delta>0 include BOTH positive and negative
heights, and multiplicities. Imported finite-height theorem
T=3*10^12 and count N(Y)<=Y log Y (positive heights with multiplicity,
Y>=T) are as in ACT/PSC; |delta|<1/2. Every off-line gamma has |gamma|>T.
No new zero verification. Actual anchor b0=57/2 (a0=3249/4),
source archive SHA-256
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.

For b>0, put s_b=1/2+b and

    h_b(delta,gamma)
      = (1/2) log(((b+delta)^2+gamma^2)/((b-delta)^2+gamma^2)),
    B(b)=sum_(delta>0) nu h_b(delta,gamma).

This is precisely the thin-seam integrated missing complementary
readout, and at b0 relates to RPT's paired calibrated generator H
with eigenvalues ±z_mu=±2h_b0/log 2 (with both reflected signs).
B(b) is nonnegative and converges absolutely for each b; by
functional equation/conjugation symmetry, B(b)=0 iff RH. At b0
the norm exponent d=||H|| obeys d<=B(b0)/log 2: for each positive
height right zero, the negative-height partner contributes the
same h_b0, and the corresponding left zero gives the negative
signed h. This uses the actual comparison channel, not positivity
of the original signed source. PML already proves that local
prime-mass steps recover that same H and that their directed
variation does not cancel.

## PGS-T1. Zero-free Gamma separation and the exact Euler anchor

In the analytic half-plane Re s>1/2 define

    F(s)=(s-1) zeta(s)/s,    G(s)=F(s)/s,
    E_Gamma(s)=s² pi^(-s/2) Gamma(s/2)/2.

The pole at s=1 is removable in F and G, F(1)=1.
E_Gamma is holomorphic and zero-free on this half-plane and
across its finite boundary; xi=E_Gamma F exactly. Thus the
Gamma/polynomial contribution to the logarithmic derivative
can be separated on the complete actual source:

    Q(s)=xi'(s)/xi(s)
        =2/s - log(pi)/2 + digamma(s/2)/2 + F'(s)/F(s).

For Re s>1, the exact convergent Euler source gives

    F'(s)/F(s) = 1/(s-1)-1/s-sum_(n>=2) Lambda_vM(n) n^-s,
    log F(s_b) = log((s_b-1)/s_b)
                     +sum_(p,k>=1) p^(-k s_b)/k,  b>1/2. (1)

Here log F(s_b) is real; all factors of F(s_b)>0.
Equation (1) follows directly from the absolutely convergent
Euler logarithm, with the rational pole correction retained.
No Euler series is analytically extrapolated by summation inside
the critical strip. E_Gamma has no zeros in this domain, so it
cannot provide an opposing Blaschke zero factor for a hypothetical
off-line xi zero. It does, of course, supply the zero-free part
of the completed source. This is the exact limited sense in
which the Gamma contribution cancels from the directed strain.

## PGS-T2. Exact boundary-prime gap from the whole actual source

We use the classical half-plane Poisson–Jensen/Blaschke
factorization, not a novelty claim about BSY. For provenance:
Balazard, Saias, Yor, Advances in Mathematics 143 (1999), 284–287,
at b=1/2 (English translation:
https://translations.thosgood.net/AIM-143-1999-284.pdf);
see also Burnol, arXiv:math/0001013, on the half-plane outer factor.
We give the general-anchor application and its cancellation
bookkeeping here, so no unverified absence of a singular
inner factor is inserted.

Euler summation gives, initially on Re s>1 and then on Re s>0
by continuation with the pole removed,

    zeta(s)/s=1/(s-1)-integral_1^infty {x} x^(-s-1) dx.

Consequently

    G(s)=1/s - ((s-1)/s) integral_1^infty {x} x^(-s-1) dx.

For Re s>1/2, |(s-1)/s|<=1, |1/s|<=2, and the integral
has modulus <=1/Re s<=2. Thus G is bounded by 4. It extends
analytically across every finite boundary point (including
boundary zeros, which have finite order). The standard
canonical factorization of a nonzero bounded analytic
function on a half-plane has an outer factor, a Blaschke
product and a possible singular inner factor. Holomorphic
continuation through each finite boundary point, with at
most an isolated finite-order zero there, excludes singular
inner mass on that part of the boundary: locally a
finite-order zero can be factored out, and log modulus of
the remaining nonzero analytic germ is bounded; the
boundary log singularity is only the integrable logarithm
of distance. Equivalently this follows from the local
Poisson–Jensen formula. Thus any singular inner factor must
be supported at infinity, of form exp(-c(s-1/2)), c>=0.
An outer factor of bounded G has modulus <=4, and the
other inner factors have modulus <=1. If c>0 then
|G(s_b)|<=4 exp(-cb) as b->infinity, contradicting
G(s_b)~1/s_b from the absolutely convergent Euler series.
Hence c=0. This establishes the applicable factorization,
independent of RH.

At a real anchor the Blaschke modulus for each interior
zero rho equals |(b-delta-i gamma)/(b+delta-i gamma)|.
Thus Poisson–Jensen for G with P_b(t)=b/[pi(b²+t²)] gives

    integral_R P_b(t) log|G(1/2+it)| dt - log|G(s_b)| = B(b).

The boundary log is integrable with that weight by bounded
analytic factorization. Since |(s-1)/s|=1 on the boundary,
log|G(1/2+it)|=log|zeta(1/2+it)|-log|1/2+it|.
The elementary harmonic Poisson formula
integral P_b log|1/2+it|=log(s_b) (e.g. by differentiating
with respect to the positive shift and integrating, using
the Poisson semigroup) cancels this explicit denominator.

For b>1/2, (1) now yields the exact actual-source balance

    B(b) = integral_R P_b(t) log|zeta(1/2+it)| dt
           - log((s_b-1)/s_b) - sum_(p,k>=1) p^(-k s_b)/k. (2)

At b=1/2 use F(1)=1, recovering BSY. This is not equality
of the two sides without the B(b) term. Rather (2) isolates
the retained directed strain as the positive gap between
a boundary logarithmic information channel and the
convergent prime anchor, AFTER zero-free Gamma removal.
The pure Gamma and elementary normalizations cancel
exactly; the unknown inner/Blaschke contribution does not.
No choice of a different equivalent comparison chart is
made. The full logarithmic boundary data, unlike the
zero-thickness Q trace, are retained.

## PGS-T3. Native strain is a positive high-height resolvent hierarchy

For u=b²>0 use f(u)=B(sqrt(u))/sqrt(u). For a right zero,
differentiate h_b with respect to delta, or integrate the
real parts of the two reciprocals at b±r. The exact identity is

    h_b(delta,gamma)/b
        = 2 integral_0^delta Re [1/(u+(gamma-i r)^2)] dr. (3)

Indeed 1/(b+r+i gamma)+1/(b-r-i gamma)
=2b/[b²-(r+i gamma)²]; integrating r gives the two
endpoint logarithms in h_b. The real expression is even in
gamma. This is the native shear written as an integrated
resolvent of the same EMK source parameter mu, with transverse
coordinate r from 0 to the actual displacement delta,
not an additional zero at intermediate r.

For distinct real anchors 0<u_0<...<u_m define the ordinary
divided difference [u_0,...,u_m] and

    D_m=(-1)^m [u_0,...,u_m] f.

For any c such that -c is not an anchor, elementary induction
using the divided-difference recursion gives

    (-1)^m [u_0,...,u_m] (u+c)^(-1)
                       = product_i (u_i+c)^(-1).

By linearity of the finite divided difference and absolute
convergence of (3), we obtain the exact hierarchy

    D_m = 2 sum_(delta>0) nu integral_0^delta
                    Re product_(i=0)^m [u_i+(gamma-i r)^2]^-1 dr.
                                                               (4)

The result holds for arbitrary positive distinct anchors and
also in the confluent limit (u_i=u) via derivatives divided
by m!. There is no sign assertion yet for unrestricted m.

Let k=m+1<=T/4=750000000000. For each off-line mode |gamma|>T,
0<=r<=delta<=1/2, the real part of each denominator is at least
gamma²-1/4>0 and the absolute argument of its reciprocal is
at most arctan(|gamma|/(gamma²-1/4))<=2/|gamma|.
Therefore the entire product has absolute argument <=2k/T<=1/2.
Its real part is strictly positive (cos(1/2)>=7/8). Thus (4)
is termwise nonnegative and is strictly positive if there is
any off-line source zero. This proves positive alternating
divided differences of the actual f through order m=T/4-1,
without assuming RH. The same proof applies to repeated
anchors by continuity. It is not an all-order Stieltjes
positivity theorem for the potentially complex source.

## PGS-T4. High-order explicit actual cancellation bounds

For the same k, each factor has modulus <=1/(gamma²-1/4).
By Bernoulli's inequality, (1-1/(4 gamma²))^k >=
1-k/(4 gamma²)>1/2. The product has modulus <=2/|gamma|^(2k).
Multiply by 2 delta<=1 in (4). At each positive height the
number of right zeros counted over both height signs equals
the number of all off-line zeros at that positive height,
by reflection/conjugacy including multiplicity. Hence

    0<=D_m<=2 sum_(gamma>T, positive heights) nu/gamma^(2k).

For p=2k>=2, partial summation of the imported count yields

    sum_(gamma>T) nu/gamma^p
      <=p T^(1-p)[log T/(p-1)+1/(p-1)^2]
      <=2(log T+1)/T^(p-1).

Drop the nonpositive endpoint term and use p/(p-1)<=2.
Using log T<30,

    0<=D_m<124/T^(2m+1).                         (5)

Thus each additional divided-difference order supplies two
further powers of the verified height in the absolute bound,
uniformly for every choice of positive anchors. It does not
supply a lower bound away from zero for hypothetical
off-line zeros at arbitrarily large heights. Specifically

    D_1 < 4.60e-36, D_2 < 5.11e-61, D_3 < 5.68e-86.

These are rigorous absolute residual bounds, not relative
or floating-point numerical claims. The positivity gate in
T3 is what makes them useful; unlike a signed difference of
arbitrary curvature terms, they cannot hide cancellation
between hypothetical modes.

## PGS-T5. Direct actual prime arithmetic and well-localized critical-line test

For u_i>1/4 (s_i=1/2+sqrt(u_i)>1), define

    A(u)=log F(1/2+sqrt(u))/sqrt(u),
    P_m=(-1)^m [u_0,...,u_m] A(u),
    I_m=(1/pi) integral_R log|zeta(1/2+it)|
                      /product_i (t²+u_i) dt.

From (2) divided by b and the same resolvent identity,

    I_m = P_m + D_m.                              (6)

P_m contains only the elementary correction and the absolutely
convergent actual Euler logarithm (1). The integral I_m is
increasingly local at the critical line: its weight decays
as |t|^(-2m-2). The integrated signed strain has thus been
made accessible through a finite number of real-anchor Euler
evaluations and ONE localized boundary integral, rather than
direct comparison of infinitely many absolute cut states.

Here is an unconditional absolute tail bound for evaluating
I_m. Choose u_0=a0=(57/2)^2 and the other anchors >=u_0.
By T2, integral P_b0 log|G|>=log G(29) and |G|<=4.
It follows that integral P_b0 |log|G|| <=2 log 4-log G(29).
Also |1/2+it|>=1/2 and its log has Poisson integral log 29,
so integral P_b0 |log|1/2+it|| <=log 29+2 log 2.
Since G(29)>=28/29² and elementary exponential estimates
give log 29<4, -log(28/29²)<4, log 2<1, these add to <14.
Therefore for any R>0,

    (1/pi) integral_(|t|>R) |log|zeta(1/2+it)||/
                                   product_i(t²+u_i) dt
       <= 14/(b0 R^(2m)).                         (7)

For each remaining denominator use t²+u_i>=R² and use
the first Poisson weight exactly. This controls even the
negative logarithmic spikes; no unjustified pointwise lower
bound for |zeta| near a zero is needed. At m>=1 the bound
is genuinely improving as R grows. Finite integration
would still need rigorous treatment of every boundary zero
within the truncated interval. We do not claim that such
integration has been completed, or that the estimate is
sufficient for cost-effective numerical equality testing
at the very small scales in (5).

## PGS-T6. Fresh exact prime-side interval certificates and predicted ranges

Take s_i=29,30,31,32, b_i=s_i-1/2 and u_i=b_i².
For each anchor, evaluate (1) on every prime power p^k<=4096.
The remaining positive terms are bounded by
sum_(n>4096) n^(-s_i)<=4096^(1-s_i)/(s_i-1), since 1/k<=1
and prime powers are distinct. The rational pole log is
bounded by the geometric remainder of the positive artanh
series for log(s/(s-1)). All terms and arithmetic round
outward to a rational grid of denominator 10^130.
Apply exact rational divided-difference weights to form
P_0,...,P_3 using prefix anchors. The resulting certified
Euler intervals are narrower than 10^-100; the exact
endpoints are in the JSON certificate. With (5) this proves
one-sided enclosures of the actual integral I_m without
numerically integrating it:

    lower(P_m) <= I_m < upper(P_m)+124/T^(2m+1). (8)

They are theoretical, source-driven target enclosures;
the certificate does not independently measure I_m.
This is not a numerical claim of equality of the gap.
The actual source archive and previous curvature pin are
checked independently of the fresh Euler evaluations.
Synthetic rational fiber controls check (3) via its
integrand and (4) via exact complex rational divided
differences; they are NOT actual off-line Riemann zeros.

## PGS-T7. Cancellation decision and next mathematical gate

There is an exact cancellation of the zero-free Gamma
normalization, the scalar pole correction is explicitly
accounted for, and the original signed source has exact
reflection coherence. However those identities yield
(6) with D_m present, not I_m=P_m. Native curvature and
source faithfulness control the size of D_m and ensure
that the positive gap cannot be legitimately erased.

A synthetic reciprocal quartet at gamma=T+1, delta=1/4
illustrates the unresolved obstruction: all the same
resolvent bounds and positive finite-order differences
apply, yet every D_m in the admitted range is strictly
positive. It is only a check of the geometric inference,
not alternative actual prime arithmetic nor a
counterexample to RH. Higher-order contrasts can approach
zero through the bounds while still retaining a positive
original gap. A proof of exact cancellation must add a
genuinely new arithmetic identity/bound for the complete
critical-line logarithmic integral, not a claim about
thinness, coordinate relativity or truncation alone.
In particular there is no deduction of D_m=0 from its
positive small upper bound.

This development's additions beyond classical BSY and the
prior thin-seam audit are the EMK transverse-resolvent
representation (3)–(4), explicit finite-order positivity
and sharper actual high-height hierarchy (5), direct
multi-anchor arithmetic contrast and certified Euler side
(6)–(8). It does not claim novelty of the Poisson–Jensen
formula, prove RH or introduce a physical geometry.

Replay: python -B verify_prime_gamma_directed_strain.py --check.
