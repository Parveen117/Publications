# SDPI-1–5 — Śūnya local displacement–phase incompatibility

31 December 2026 IST · Author: Monty.

Direct continuation of [SANM, PR #475](https://github.com/Monty-Dabas/Publications/pull/475)
at head `655fb5bdfff8f374af6a865ef9d942c2b4ed1700`, with pinned SANM theorem,
verifier and certificate blobs `fe918a296a8dd69bd2c6fcc63c86fc5c41f868ea`,
`ea6405400ae72f65401b0e04bd188269cf1eacd6`, and
`cd7c31a8469853be4f366e3e3da9c2f15811ff19`.
All prior actual source identities and frozen dynamic complementary cut
(blob `3cedf966451918128152d254ccd5cbe645aa4b7f`) remain unchanged.
No new assumption or verified zero height.

**New results.** A signed difference of the same actual completed
prime–Gamma logarithmic derivative on two lines Re s>1 has a
rigorously nonpositive contribution FROM EVERY zero outside a short
ordinate window. This proves local actual source multiplicity in
any fixed ordinate radius L>1 at all sufficiently large ordinates,
independently of inherited verified height. For a concrete explicit
region log R>=2^17, m=R², 0<b<=m/(32 log m), any NONPOSITIVE K_b(m)
requires an actual zero with |gamma-R|<3/2 and |beta-1/2|>b/(2m).
This strengthens SANM's radius 66 and displacement b/(1056m), with a
narrower upper b region and larger sufficient height threshold.
Parametrically the localization radius can approach sqrt(5)/2 from
above, with displacement coefficient approaching pi/(2 sqrt(5))
from below. At an actual hypothetical negative minimum with all
local cosines nonnegative, both sine orientations must be present,
and their signed centroids obey a quantitative ordering restriction.
This excludes particular local phase configurations, not every
configuration. New direct actual arithmetic signed-filter contracts
certify finite source witnesses without locating zeros. **RH OPEN.**

## SDPI-1. Signed Poisson filter from the original arithmetic J

Use the actual same SANM-0 and SANM-1 identities, with the entire
product and actual folded marks, mu=(gamma-i delta)^2=c+id,
|delta|<1/2, d²<=c+1/4, sum nu/(1+c)<32. For every sigma>1,
logarithmic differentiation of the pinned SUCI product as in
SANM-1(2) yields the absolutely convergent real Poisson readout

    P_sigma(R)=Re J(sigma+iR)
        =sum_rho (sigma-beta)/[(sigma-beta)^2+(R-gamma)^2],
    J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s).

The sum includes both positive and negative ordinates with
multiplicities. This is not a positive divisor hypothesis; it
is true of the full actual divisor since beta<1. The underlying
original Gaussian signed kernel remains

    K_b(m)=(p_b/2) integral_(R+i sigma')
                         exp[-(m-z²)²/(4b)]J(1/2-iz)dz,
    sqrt(4pi b)K_b(m)=sum_mu nu exp[-(m-mu)²/(4b)],
    p_b=1/(pi sqrt(4pi b)), sigma'>1/2.

Take 1<sigma1<sigma2<=2 and 0<lambda<1. Form the SIGNED filter

    D(R)=P_sigma1(R)-lambda P_sigma2(R).                    (1)

For an individual zero set a=sigma1-beta>0, z=sigma2-beta=a+h,
h=sigma2-sigma1>0, x=R-gamma. Its contribution to (1) is

    f(a,x)=a/(a²+x²)-lambda z/(z²+x²)
       =[(a-lambda z)x²+a z(z-lambda a)]/
                          [(a²+x²)(z²+x²)].               (2)

If lambda>sigma1/sigma2, then lambda z-a>0 uniformly for
0<=beta<=1. The ratio a z(z-lambda a)/(lambda z-a) is increasing
in a: the three positive numerator factors increase with a,
while the positive denominator decreases. Therefore for every
actual zero,

    |x|>=L and L²>sigma1 sigma2 (sigma2-lambda sigma1)/
                                      (lambda sigma2-sigma1)
       ==> f(a,x)<0.                                      (3)

This is a direct signed cancellation of the exterior source,
not a bound on an independently modeled zero distribution.
For ANY chosen L>1, choose 1<sigma1<sigma2<=2 so that
sigma1 sigma2<L². Then define

    lambda_* = sigma1(sigma2²+L²)/[sigma2(sigma1²+L²)].

One checks sigma1/sigma2<lambda_*<1: the second strict inequality
reduces to sigma1 sigma2<L². Choose lambda in (lambda_*,1).
This is exactly the sufficient inequality (3).
All parameters are fixed during each large-height statement.
No limiting choice of lambda=1 or sigma1=1 is made.

**Actual signed filter main term.** For sigma in (1,2], x=sigma/2,
u=R/2, compare psi(x+iu) to psi(1+iu) using the reciprocal
series. The modulus of the difference is at most

    (1-x) sum_(n>=0) 1/(n+x)^2 <= (1-x)(x^-2+x^-1)<=3.

By SANM-1's real-part digamma estimate at 1+iu, this bounds
Re psi(sigma/2+iR/2) within 4 of (1/2)log(1+R²/4).
Use the actual Dirichlet-series bound
|zeta'/zeta(sigma+iR)|<=(sigma-1)^-2+(sigma-1)^-1
(as in SLUC-1) and the bounded rational terms to derive

    P_sigma(R)=(1/2)log R+O_sigma(1), R->+infinity.

For specificity, writing delta0=sigma-1 and C_sigma=delta0^-2+delta0^-1,
for R>=2 one may use the explicit inequalities

    P_sigma(R) >= (1/2)log R-(4+C_sigma),
    P_sigma(R) <= (1/2)log R+3+1/sigma+1/delta0+C_sigma.   (4)

The rational real parts are nonnegative; log(pi)/2 is between
0 and 1. The lower bound uses log 2<1, and the upper bound uses
sqrt(1+R²/4)<=R+2 and log(R+2)<=log R+1. Thus

    D(R)=(1-lambda)log R/2+O_(sigma1,sigma2,lambda)(1)>0

for all sufficiently large R, indeed eventually
D(R)>=(1-lambda)log R/4. All the exterior terms in (1) are
nonpositive by (3). Each interior term is bounded above by
1/(sigma1-1). It follows that for EVERY such high R,

    # {rho: |gamma-R|<L}
      >= (sigma1-1)(1-lambda)log R/4.                     (5)

This is an actual arithmetic local source witness in every fixed
ordinate window of radius L>1, without invoking a zero gap theorem
or real-part hypothesis. It is much sharper than SANM-2's L=65
witness from the absolute Poisson tail; the signed comparison
eliminates the need for that tail mass estimate. The assertion
is not that all the local marks counted in (5) are real.

**Concrete rational parameters and threshold.** Choose

    sigma1=9/8, sigma2=5/4, lambda=255/256, L=5/4.

The exact maximal quotient in (3) is 3975/2624<25/16=L².
From (4), the lower bound for P_sigma1 is log R/2-76;
the upper bound for P_sigma2 is log R/2+28. Hence if
log R>=2^17,

    D(R)>=log R/512-76-28 lambda>log R/1024.

Since each local term is at most 8, we obtain the explicit

    # {rho: |gamma-R|<5/4} > log R/8192.                   (6)

The sufficient height threshold is very large and conservative;
it has not been numerically sampled at R=exp(2^17).

## SDPI-2. Sharpened local displacement exclusion, uniform fine-scale sector

Write m=R² and fix the concrete constants L=5/4, M=3/2,
kappa=1/2. Let log R>=2^17 and

    0<b<=m/(32 log m).                                     (7)

We prove the following unconditional necessary condition:

    K_b(m)<=0 implies that an actual zero satisfies
        |gamma-R|<3/2 and |beta-1/2|>b/(2m).                (8)

Proof by contradiction, using only the negation of the conjunction
in (8) for a particular m,b. It is NOT assumed that the local
negated condition holds globally. Suppose every zero in |gamma-R|<M
has |delta|<=b/(2m). For every such mark the normalized real
Gaussian phase is cos(theta), theta=(c-m)d/(2b); since
|d|=2 gamma |delta|, and R>=128,

    |theta| <= [(2MR+M²+1/4)(R+M)/m]/2
             <= (2M+(M²+1/4)/128)(1+M/128)/2
             <31/20.

Thus cos(theta)>1/100. The last inequality follows, e.g., from
cos decreasing on [0,31/20] and the alternating Taylor lower
bound 1-x²/2+x^4/24-x^6/720 >1/100 at x=31/20. By (6)
there is an inner-window mark |gamma-R|<L, for which

    |c-m|<=B0=2LR+L²+1/4; W0=exp(-B0²/(4b)).

Its real contribution to sqrt(4pi b)K_b(m) alone is >W0/100;
all other local contributions are nonnegative. The mark need
not be real. This part retains the actual phase, rather than
assuming off-line marks absent.

For every remote mark |gamma-R|>=M, including either side,

    |c-m-(1+kappa)/2| >= A0=2MR-M²-(1+kappa)/2-1/4,

because c=gamma²-delta² and |delta|<1/2. Complete the square:

    (c-m)²-d²-kappa c
      >= (c-m-(1+kappa)/2)²-(1+kappa)m-(1+kappa)²/4-1/4.

The inequality uses d²<=c+1/4. For R>=128, direct expansion
of the rational quadratic gives

    A0²-B0²-(1+2kappa)R²-(1+kappa)²/4-1/4>0.

For example its leading coefficient is 3/4; evaluating the
quadratic and its derivative at R=128 gives strictly positive
values, so both stay positive for R>=128. Hence the remote exponent
gap is now

    (c-m)²-d²-B0² >= kappa(m+c).                           (9)

The absolute contribution of ALL remote marks, relative to W0,
is bounded by

    T0=32(1+4b/kappa)exp(-kappa m/(4b))
      =32(1+8b)exp(-m/(8b)) <=32/m³ <1/200.                (10)

The inequality uses sum nu/(1+c)<32 and (7), log m>=1.
Subtracting this from the actual local witness gives the strict
sign bound

    K_b(m)>W0/[200 sqrt(4pi b)]>0.

This contradiction proves (8) for arbitrary nonpositive values,
and hence also for negative minima. It is a much sharper necessary
localization/displacement condition than SANM-3. The radius 66
becomes 3/2, i.e. 44-fold smaller; the displacement threshold
b/(1056m) becomes b/(2m), i.e. 528-fold stronger. The tradeoff is
a larger sufficient height threshold and smaller upper b sector
(m/(32 log m), rather than m/(16 log m)). For each fixed b>0 the
new sector includes all sufficiently large m. No finite verified
height is used to infer this exclusion.

**Limiting parameter form.** Let M>sqrt(5)/2 and 0<C<pi/(4M) be
arbitrary FIXED constants. Choose L>1 with L²<M²-1/4, and apply
SDPI-1 to that L. Choose a constant kappa>0 so small that
4(M²-L²)>1+2kappa. If every local mark |gamma-R|<M has
|delta|<=C b/m, the phase bound is

    |theta|<=C(2M+O_M(1/R))(1+M/R)<pi/2

for all sufficiently large R. Thus its cosine has a fixed positive
lower bound. The remote quadratic above, with the new constants,
has strictly positive leading coefficient 4(M²-L²)-(1+2kappa);
so (9) holds once R is sufficiently large. With
0<b<=kappa m/(16 log m), the remote bound is again <=32/m³,
eventually below the fixed local positive margin. Consequently
for every such M,C, at sufficiently large m in this sector,

    K_b(m)<=0 ==> exists actual zero with
        |gamma-R|<M and |delta|>C b/m.                     (11)

All thresholds are allowed to depend on M,C and the filter constants.
One may take M arbitrarily close to sqrt(5)/2 from above and C
arbitrarily close to pi/(2 sqrt(5)) from below in a sequence of
fixed-parameter theorems; no uniform assertion at the limiting
endpoint is made. The coefficient tends to approximately 0.70248.
In particular the previous very broad location condition is not
intrinsic to the joint arithmetic representation. These are
necessary conditions, not assertions that off-line zeros exist.

## SDPI-3. Stationary phase incompatibility in the nonnegative-cosine branch

Use the concrete constants of SDPI-2, but now with no local displacement
premise. The remote gap (9) is independent of that premise; the
inner actual witness still exists by (6). Define a local normalized
weight w=nu Z/W0 for a real mark and w=2nu Z/W0 for one representative
of a conjugate pair with d>0, where

    Z=exp[(d²-a²)/(4b)], a=c-m, theta=a d/(2b).

For real marks d=0 and cos(theta)=1. The local jet moments of
SANM-4 divided by W0 are precisely

    sum w cos(theta),
    sum [a w cos(theta)+w d sin(theta)],
    sum [(a²-d²-2b)w cos(theta)+2a w d sin(theta)].         (12)

The same actual derivative identities as SANM-4 imply at a negative
minimum the first total including remote terms is negative,
the second zero, and the third nonnegative. Put A=4MR, D=2R,
so |a|<=A, |d|<=D locally. Remote derivative budgets are obtained
exactly as in SANM-4 with the new exponent (9). Writing Q0=m+1,
q=4b/kappa and E=32 exp[-kappa m/(4b)], they are

    T0=E(1+q),
    T1=E[Q0+(Q0+2)q+2(2q)^2],
    T2=E[Q0²+2b+(Q0²+2b+4Q0)q
                       +(4Q0+4)(2q)^2+4(3q)^3].          (13)

These follow from |mu-m|<=m+2c+1, the same square-polynomial
bound as SANM, expansion of (1+c), and
c^j exp(-kappa c/(4b))<=(4bj/kappa)^j. They bound the absolute
remote parts of the three moments relative to W0, respectively.

**Sharper phase alternative.** Any negative value must either have
at least one local mark with cos(theta)<0, OR if every local cosine
is nonnegative, the sum of all normalized local value contributions
satisfies

    0<=sum w cos(theta)<T0.

In particular each inner mark has w>=1 and cos(theta)<T0<=32/m³.
Since (6) is nonempty, no real inner mark is possible in this
branch. At least one inner conjugate pair has |sin(theta)|>=1/2
and |theta|>=1 for R sufficiently large: T0<1/4, and cos(1)>1/2.
Since |a|<=4MR and |a d|>=2b, this pair has

    |w d sin(theta)|>= b/(4MR).                            (14)

Define s_i=w_i d_i sin(theta_i) for the local representatives,
and split into positive and negative totals

    P=sum_(s_i>0) s_i, N=sum_(s_i<0)(-s_i).

The stationary first derivative condition and (12),(13) yield

    |P-N|<=E1=T1+A T0.                                     (15)

For EACH fixed b>0, E1 is exponentially small in m times a
polynomial. Once R is sufficiently large,
E1<b/(8MR). Thus (14),(15) imply BOTH P>=b/(8MR) and
N>=b/(8MR): a one-orientation local sine configuration is
INCOMPATIBLE with a negative stationary minimum in this branch.
This excludes a class of signed phase configurations using the
actual localized arithmetic and stationary equation, not just
pointwise sign or a coarse smoothing argument.

There is also a necessary centroid ordering. Let

    a_+=sum_(s_i>0) a_i s_i /P,
    a_-=sum_(s_i<0) a_i(-s_i)/N.

The value bound and the curvature condition in (12) give

    2 sum_i a_i s_i >= - E2,
    E2=T2+(A²+D²+2b)T0.

But sum a_i s_i=P(a_+-a_-)+(P-N)a_-. Since |a_-|<=A, we obtain

    a_+-a_- >= -(E2+2A E1)/(2P)
              >= -(4MR/b)(E2+2A E1).                     (16)

The right side tends to zero exponentially up to polynomial factors
for fixed b as R->infinity. Thus an appreciably REVERSED centroid
ordering of the two local sine orientations is incompatible with
a negative stationary minimum in the all-nonnegative-cosine branch.
This is an exact quantitative condition, including the remote
arithmetic budget; it does not merely set the small remainder to zero.

There is no proof so far that the true source cannot have both sine
orientations with the permitted centroid ordering. And the branch with
a negative local cosine is not eliminated by this argument. The
synthetic stationary negative minimum of SANM-4 (not actual prime
arithmetic) already shows why stationarity alone cannot exclude that
branch. The local displaced mark alternative in (8),(11) remains
open. In particular the requirement |delta|>C b/m may still be
arbitrarily small at large m for fixed b.

## SDPI-4. Direct actual signed-filter arithmetic certificates

The verifier pins SANM and uses its actual certified Euler–Maclaurin
logarithmic derivative, exact scaled digamma, pole terms, and outward
interval arithmetic on Re s>1. No zero coordinates, finite-height
verification, or earlier receipt replays are used in these new
arithmetic calculations. Use the concrete rational filter from
SDPI-1 at the round ordinates R=14,21,25,30,32,64,128. Each
ordinate is evaluated independently with N=128, M_shift=128 and
N=144, M_shift=144 (EM order 24 in each), with exact overlap check
of the two actual signed filters. The filter is NOT replaced by a
finite fitted zero sum. The results are outward decimal summaries
of exact rational intervals in CERTIFICATE.json:

| R | Actual D(R) enclosed in | Conclusion of (3) |
|---:|---|---|
| 14 | [0.23431526,0.23431527] | local zero exists |
| 21 | [0.25492315,0.25492316] | local zero exists |
| 25 | [0.25245112,0.25245113] | local zero exists |
| 30 | [0.06222732,0.06222734] | local zero exists |
| 32 | [-0.06826465,-0.06826464] | no conclusion |
| 64 | [-0.07511268,-0.07511267] | no conclusion |
| 128 | [-0.01119014,-0.01119013] | no conclusion |

The four positive filters prove existence of at least one actual
nontrivial zero in each disjoint open ordinate interval
(12.75,15.25), (19.75,22.25), (23.75,26.25), (28.75,31.25),
respectively, without claiming its exact location or proving its real
part from the filter. These are finite arithmetic witnesses, not
an enumeration of zero ordinates or a new verified height. A negative
signed filter is simply inconclusive about local zero existence,
and is NOT a negative sign certificate for K_b. The asymptotic
proof of SDPI-1 uses (4), not these finite tests.

The analytic controls check the exact signed-filter numerator,
witness radius and parametric choice, uniform arithmetic bounds,
remote exponent polynomial coefficients, local phase margins,
and signed sine centroid identities by exact rational arithmetic.
The additional finite phase-error constants test is only an
illustration of the tail budgets, not an actual unbounded-location
sample (its log R is below the explicit asymptotic threshold). Both normal and optimized Python execution give byte-identical certificates with 588 exact checks.

## SDPI-5. Scope and remaining contradiction

We have a direct actual-arithmetic signed Poisson localization
mechanism and sharper local displacement/phase necessities, including
an incompatibility for one-orientation and reversed-centroid
near-zero cosine configurations at a putative negative minimum.
These are new positive mathematical results, independently of the
inherited finite zero verification height. They do not yet prove
that the actual off-line displaced configurations required by (11)
are impossible. In particular this work does not establish all-location
fine sign or eliminate the negative-cosine branch outright. No new
assumption, new zero definition, or new verified height is introduced.
**RH OPEN.**
