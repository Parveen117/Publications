# SANM-1–6 — Śūnya arithmetic negative-minimum exclusion

31 December 2026 IST · Author: Monty.

Direct continuation of [SLCD, PR #474](https://github.com/Monty-Dabas/Publications/pull/474)
at head `db1690b34c9fe67d3426eb3fc23caa6d3095cde4`, with pinned theorem,
verifier and certificate blobs `0454b80300668c89f0db853b8b9d305fb93d9c15`,
`91eb757d6e45c15300deefcadcf6290e79269b10`,
`052e8b0b81d81b501cf63244ce091262e91c6e5f`.
The entire product, actual prime–Gamma contour, all earlier certificates
and frozen dynamic complementary cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`)
are unchanged. No new assumptions or verified zero height.

**New results.** From the same arithmetic logarithmic derivative J
on Re s=2, derive a positive Poisson readout and an explicit local
source count in every sufficiently high ordinate window (without
assuming the marks are real). It then yields a new contradiction
for a whole class of putative negative minima: for m=R², log R>=16,
and 0<b<=m/(16 log m), a nonpositive K_b(m) requires an ACTUAL
zeta zero with |gamma-R|<66 and |beta-1/2|>b/(1056 m).
This is an unconditional necessary localization and displacement
bound, not an assertion that such zeros exist. Exact local signed
value, derivative and curvature restrictions quantify the remaining
negative-minimum gate. A direct actual arithmetic complex-disk
jet also certifies a strict stationary minimum at a tiny positive
margin in [320,321], with an enclosed unique root of the actual
first derivative, not merely positive sampled values. **Global
fixed-fine positivity and RH remain OPEN.**

## 0. Source, coordinate discipline, and target

Keep the exact original joint contour and recentred kernel of SLCD-0:

    J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s)
        =xi'(s)/xi(s),
    K_b(m)=(p_b/2) integral_(R+i sigma)
                         exp[-(m-z²)²/(4b)] J(1/2-iz) dz,
    p_b=1/(pi sqrt(4pi b)), sigma>1/2,
    K(t,b;xi)=exp(-t xi+bt²)K_b(xi-2bt).

Its actual folded divisor representation is

    sqrt(4pi b) K_b(m)=sum_mu nu exp[-(m-mu)²/(4b)],
    mu=(gamma-i delta)^2=c+id,
    delta=beta-1/2, gamma>0, |delta|<1/2,
    c=gamma²-delta²>0, d=-2gamma delta,
    d²<=c+1/4, sum_mu nu/(1+c)<32.                         (1)

Positive integer multiplicities and conjugacy are retained. A mark is
real iff its corresponding positive ordinate zero is on the line.
No conjecture about the unknown real parts beyond the strip is added.
Throughout, a hypothetical negative minimum is a local minimum of the
RECENTERED real function m -> K_b(m) at fixed b. A negative value of
K(t,b;xi) is equivalent to a negative K_b at m=xi-2bt, but the positive
factor can change the stationary point, so we do not equate the minima
in those two coordinates.

The new proof below first excludes negative VALUES away from a precisely
localized class of off-line marks. This is stronger than excluding
negative minima on that same domain. It then uses the stationary
conditions to state additional signed constraints inside the remaining
localization domain.

## SANM-1. Exact local Poisson readout from the actual prime–Gamma contour

Use the pinned SUCI-3 entire product as explicitly reproduced in
[SMMC-0](../shunya-mixed-moment-cancellation/THEOREM.md) (blob
`2b0a02b0dcdf0156a4ce735a14ce3db406d014e8` at the parent head):

    Xcal((s-1/2)^2)=xi(s),
    Xcal(v)/Xcal(a)=prod_mu (v+mu)^nu/(a+mu)^nu

for real a>=3249/4, with the product understood as the individual
factors (v+mu)/(a+mu). It is the actual entire product of the
arithmetic germ, not a finite fitted product. Since sum nu/(1+c)<32,
its logarithmic derivative converges locally normally away from poles.
Differentiating, with q=s-1/2, gives on Re s>1

    J(s)=sum_mu nu 2q/(q²+mu)
        =sum_mu nu [1/(s-rho)+1/(s-(1-rho))],              (2)
    rho=1/2+delta+i gamma.

In the second identity use q²+mu=(s-rho)(s-(1-rho)). The reflected
pair covers negative ordinate zeros as well, exactly once with their
multiplicities. In particular for real t,

    P(t)=Re J(2+it)
        =sum_rho (2-beta)/[(2-beta)^2+(t-gamma)^2],        (3)

where the sum now ranges over ALL nontrivial zeros, positive and
negative ordinates counted with multiplicity. All terms are positive,
independently of RH. Equation (3) follows from the inherited exact
product and the actual same J as in the prime–Gamma contour; no
zero-count formula or conjectural real-part restriction was introduced.
It is not a claim that the original *Gaussian* kernel is positive.

We bound P directly from the arithmetic formula for J. For real u,

    Re psi(1+iu)=-gamma_E+sum_(n>=1) u²/[n(n²+u²)].

The summand as a function of positive n is nonnegative decreasing;
its integral from 1 to infinity equals (1/2)log(1+u²). Thus using
0<=gamma_E<=1 and first summand <=1, its digamma range is

    (1/2)log(1+u²)-1 <= Re psi(1+iu)
                         <= (1/2)log(1+u²)+1.

On Re s=2 the absolutely convergent signed Euler-product derivative
has modulus <=sum_(n>=2) log(n)/n²<2. For instance use the first
term and the integral from 2 to infinity of the decreasing function
log(x)/x². The two rational real parts in J are nonnegative and sum
to <=3/2; also 0<log(pi)/2<1. Consequently

    P(t) >= (1/4)log(1+t²/4)-7/2,
    P(t) <= (1/4)log(1+t²/4)+4.

In the convenient weaker form used here,

    P(t) >= (1/2)log(|t|)-4             (|t|>=2),
    P(t) <= (1/2)log(2+|t|)+4          (all real t).        (4)

We used log 2<1 for the first line and sqrt(1+t²/4)<=2+|t|
for the second. This is a direct location-uniform estimate from the
actual completed prime–Gamma derivative, with no zeta-zero data.

## SANM-2. Unconditional local source density: every high ordinate window

For 1<=a<=2 and |x|<=1, a/(a²+x²)>=2/5. Indeed
5a-2(a²+1)=(2a-1)(2-a)>=0. Each zero in [v-1,v+1] thus
contributes at least 2/5 to (3). The multiplicity count satisfies

    # {rho: |gamma-v|<=1} <= (5/2)P(v)
                            <= (5/4)log(2+|v|)+10.         (5)

Fix a real R with log R>=16 and take L=65. We now bound the total
Poisson mass of zeros with |gamma-R|>=L, including negative ordinates.
For integer n>=L split this exterior into the two shells of width 1
at distances from R between n and n+1 (make one endpoint open to
avoid double counting). Each shell has count at most
(5/4)log(R+n+4)+10 by (5), and each term is <=2/n².
Hence the entire exterior mass is bounded by

    sum_(n>=L) [40+5log(R+n+4)]/n²
      <= [40+5(log(R+4)+log(L-1)+1+log3)]/(L-1).           (6)

Proof: log(R+n+4)<=log(R+4)+log(n+1),
sum_(n>=L)n^-2<=1/(L-1). For the other sum use the integral on
[n-1,n] of log(x+2)/x², then log(x+2)<=log x+log3 for x>=1,
which integrates to [log(L-1)+1+log3]/(L-1).
For L=65, log(L-1)<6, log3<2, log(R+4)<log R+1. Thus (6)
is less than

    [90+5log R]/64 <= (85/512)log R < (3/16)log R.         (7)

By (4) for log R>=16, P(R)>=(1/4)log R. Subtract (7):
there is more than (1/16)log R of Poisson mass at |gamma-R|<65.
Each summand of (3) is at most 1, so the multiplicity count obeys

    # {rho: |gamma-R|<65} > (1/16)log R.                    (8)

All these ordinates are positive, since R>=exp(16)>65. Therefore
at least one actual folded mark, and in fact the indicated local
count, exists in this window. This proves a uniform high-ordinate
local witness independently of finite verified zero height.
Unlike the coarse-scale positive-window transfer, (8) is a local
source witness with CONSTANT ordinate radius (O(sqrt(m)) folded
coordinate radius at m=R²). It does not assert these marks are real.

## SANM-3. Contradiction for negative values without locally displaced source

Let L=65, M=66, m=R², log R>=16, and let

    0<b<=m/(16 log m).                                     (9)

Define the local window by |gamma-R|<M. The following necessary
condition is unconditional:

    K_b(m)<=0 implies that some ACTUAL zero satisfies
       |gamma-R|<66 and |beta-1/2|> b/(1056 m).             (10)

In particular this holds at every hypothetical negative local
minimum in this full large-location, fine-scale region. It is
proved by contradiction with the local opposite condition; that
local condition is NOT being assumed at every location.

**Exact distance and phase estimates.** Suppose every actual mark
in the local window has |delta|<=b/(16 M m). As R>=M, for any such
mark

    |m-c|<=M(2R+M)+1/4<=4 M R,
    |d|=2 gamma |delta|<=4 R |delta|.

Writing theta=(c-m)d/(2b), we have |theta|<=8 M m |delta|/b<=1/2.
Thus the real part of its normalized Gaussian weight is

    exp[(d²-(c-m)²)/(4b)] cos(theta),
    cos(theta)>=1-theta²/2>=7/8>1/2.                      (11)

By SANM-2 there is an actual mark inside the inner window
|gamma-R|<L; it need not be real. For it

    |c-m|<=D_real=2LR+L²+1/4.

Its positive real contribution to (1) alone is at least
(1/2) W0, W0=exp[-D_real²/(4b)]. All other local contributions
are nonnegative under the same local displacement premise.

**Remote tail.** For a mark with |gamma-R|>=M,

    |c-m-1|>=2MR-M²-5/4 = D_far.

For gamma>=R+M this follows by increasing gamma² and subtracting
at most 1+delta²; for gamma<=R-M it follows by decreasing gamma².
Since d²<=c+1/4,

    (c-m)²-d²-c >= (c-m-1)²-2m-5/4.

We have R>=exp(16)>2^16>M²+L²+2. Then

    D_far-D_real=2R-M²-L²-3/2 >=R,
    D_far+D_real=2(M+L)R+L²-M²-1 >=4R.

It follows that D_far²-D_real²>=4m, so

    (c-m)²-d² - D_real² >= m+c                           (12)

because 4m-2m-5/4>=m. Consequently the total ABSOLUTE remote
contribution to (1), relative to W0, is bounded by

    T0=32(1+4b)exp[-m/(4b)].                               (13)

Use sum nu/(1+c)<32 and (1+c)exp(-c/(4b))<=1+4b.
By (9), e^(-m/(4b))<=m^-4, 1+4b<=m, so T0<=32/m³<1/4.
This bound is uniform over all b in (9), not a statement only
for a single resolution. Combining the local witness (11) and
remote absolute bound gives the explicit strict margin

    K_b(m) >= W0/(4 sqrt(4pi b)) > 0.                       (14)

This contradicts K_b(m)<=0 and proves (10). Note the necessary
displacement is quantitative and resolution-dependent, tending
to zero as b/m->0; it does not require the local actual source
to be exactly real in order to prove positivity. Its contrapositive
excludes all negative minima outside this localized, displaced-mark
alternative. It does not show that the alternative is impossible.

## SANM-4. Actual local negative-minimum jet, remote errors, and phase obstruction

Attempt the remaining contradiction via differentiated prime–Gamma
contour at an arbitrary putative negative minimum. Define the actual
moments (real by conjugacy)

    S_k(m,b)=sum_mu nu (mu-m)^k exp[-(m-mu)²/(4b)].

Equivalently by differentiating the contour under the locally normally
convergent integral (negative quartic decay), use the full actual
J multiplied by the corresponding polynomial (z²-m)^k. In particular

    S0=sqrt(4pi b) K_b(m),
    S1=2b sqrt(4pi b) K_b'(m),
    S2-2b S0=4b² sqrt(4pi b) K_b''(m).                     (15)

The second and third identities follow by differentiating the Gaussian;
there is no term-by-term sign claim for the prime or Gamma pieces.
If K_b(m)<0 and m is a local minimum, then

    S0<0,  S1=0,  S2-2b S0>=0.                            (16)

For the actual pair mu=c+id, c-id, take d>0 for the chosen
representative and a=c-m, theta=ad/(2b), Z=exp[(d²-a²)/(4b)].
With pair multiplicity nu on each mark, its contributions are

    S0_pair=2nu Z cos(theta),
    S1_pair=2nu Z [a cos(theta)+d sin(theta)],
    (S2-2b S0)_pair=2nu Z [(a²-d²-2b)cos(theta)+2ad sin(theta)].

Real marks have the ordinary real Gaussian polynomial moments.
These exact trigonometric expressions display the sign obstruction:
the stationarity condition couples the phase sine term, which is
not determined by the value and curvature alone.

The remote gap (12) DOES NOT require the local displacement premise.
Keep the same W0, m and b as in SANM-3 and restrict sums to the local
window |gamma-R|<66. With subscript loc for these sums, set A0=m+1,

    T1=32 exp[-m/(4b)] [(m+1)+(m+3)4b+2(8b)^2],
    T2=32 exp[-m/(4b)] [A0²+2b+(A0²+2b+4A0)4b
                              +(4A0+4)(8b)^2+4(12b)^3].

Since |mu-m|<=m+2c+1 and |(mu-m)^2-2b|<= (m+2c+1)^2+2b,
apply (12) and the inherited source bound after multiplying by
(1+c). Expand the polynomials and bound c^j exp(-c/(4b)) by
(4bj)^j (its maximum is smaller by exp(-j)). This proves respectively
absolute tail bounds W0 T1 and W0 T2 for S1 and S2-2b S0.
At a negative minimum (16) we therefore necessarily have

    S0_loc/W0 < T0,
    |S1_loc|/W0 <= T1,
    (S2_loc-2b S0_loc)/W0 >= -T2.                           (17)

Any actual local arithmetic configuration inconsistent with ANY of
these three inequalities is rigorously excluded as a negative minimum.
They are exact finite-local necessary conditions, with explicit remote
errors that become small for fixed b at unbounded m. They do not
imply that every local trigonometric configuration is inconsistent.

A further alternative follows already from the first inequality.
If all local cosines are nonnegative, every inner-window mark
|gamma-R|<65 contributes at least W0 nu cos(theta) to S0_loc.
At a negative value we then must have

    sum_(inner marks) nu cos(theta) < T0 <=32/m³.           (18)

By (8) there are more than (log R)/16 inner marks with multiplicity.
Thus unless some local phase has negative cosine, every inner
cosine must be nonnegative and at most this tiny bound (a near-zero
cosine cluster); at a negative minimum (17) requires its remaining
first and second phase moments to satisfy the signed constraints as
well. This is a stricter structural description of the unresolved
negative-minimum alternative, not a proof that such phase cancellation
cannot occur in the actual arithmetic.

In particular there is no contradiction merely from (16) or from
coarse positive smoothing. The prior synthetic folded deck with
c=n^4+T²+1, T=3*10^12, n>=2, one real mark of multiplicity three
and a conjugate pair c+/-in of unit multiplicity, gives at b=1 the
factor 3+2 exp(n²/4)cos(n(y-c)/2) multiplying a positive Gaussian.
At y=c+6/n it is negative since cos3<-3/4 and e>2; at y=c+2/n
and y=c+10/n it is positive (cos1,cos5>0). Its actual function has
a negative interior minimum on that closed interval, of course
satisfying (16). Yet its coarse B>=n² kernel is positive everywhere
since 3>2 exp(1/4). This is a synthetic logical control, NOT a zero
deck claimed for the true arithmetic. It explains why the missing
contradiction must use the actual locally displaced source of (10),
not just heat flow and the usual calculus minimum test.

## SANM-5. Direct complex-disk stationary-minimum certificate

The next finite contract tests a true small-margin stationary
minimum, not only the function at samples or positive endpoint
coefficients. Fix b=32, m0=641/2, r=1/2, let y=m0+r*s and normalize
at anchor m0:

    W(s)=exp[(y-m0)²/(4b)] K_b(y)/(p_b exp(C0)),
    C0=m0 sigma²/b+2sigma⁴/b.

Use the exact analytic paired contour polynomial and complex-disk
error proof SLCD-5 on |s|<=2. Its requirement m0-Rr>=a0 was used
only to maximize the normalization exponent on the right endpoint.
Here a0=m0 and the maximum over real endpoints is (2r)²/(4b),
so replace extra with (2r)²/(4b)-C0. All the other bounds in SLCD-5
apply as written: the extra complex phase modulus exp(kap |x|),
kap=2r(sigma+d)/b, full-strip boundary estimate, omitted-grid
tails, and Taylor tail of the paired analytic whole-line grid.
Use the exact rational negative-exponential error upper bound of
SLCD-5 rather than a fixed ulp floor. Node weights and signed bracket
are evaluated only by the actual Euler–Maclaurin zeta derivative,
digamma, pole and Srsp's exact scaled operations.

Let P(s) be the actual finite polynomial with outward coefficient
intervals, and e the proved disk error |W-P|<=e for ALL complex
|s|<=2. For every real |s|<=1, the Cauchy derivative estimates on
the radius-one disk centered at s give

    |W-P|<=e, |W'-P'|<=e, |W''-P''|<=2e.                  (19)

Set ell(s)=r² s/(2b). The signs of the true y-derivative and
second y-derivative are exactly the signs of

    D1(s)=W'(s)-ell(s) W(s),
    D2(s)=W''(s)-2ell(s) W'(s)+(ell(s)²-r²/(2b))W(s),      (20)

respectively. Indeed K_b(y)=p_b exp(C0) exp(-r²s²/(4b))W(s), so
K_s' is that same positive factor times D1, and K_ss'' times D2;
y derivatives introduce just 1/r and 1/r². These are the original
kernel's stationary conditions, not those of the normalized W.

Cover the entire closed s interval [-1,1] by 128 consecutive
closed cells of width 1/64. For each cell, exact outward Horner
intervals of P,P',P'' and the errors (19) give true enclosures for
W,D1,D2. Require ALL W lower endpoints AND ALL D2 lower endpoints
strictly positive. Also require D1(-1)<0 and D1(1)>0 from point
intervals. The intermediate value theorem and strict positive
curvature prove existence and UNIQUENESS of an actual stationary
minimum in [320,321], with strictly positive value even at its
exact (not preselected) stationary location.

To isolate the root use signed dyadic bisection. If a derivative
interval contains zero before the requested iteration count,
retain the previous proved bracket. Refine it by the mean value
theorem applied to g(s)=exp(-r²s²/(4b))D1(s), whose derivative
is exp(-r²s²/(4b))D2(s). From the full-cell curvature enclosures
a certified lower slope is

    kappa=(1-r²/(4b)) min_cells lower(D2)>0.

If g(mid) is unresolved, |g(mid)|<=absupper(D1(mid)); the unique
root must be within distance absupper(D1(mid))/kappa of mid.
Intersect that exact rational interval with the previous bracket.
This avoids claiming an unjustified sign or root localization
when the interval derivative is too small. The final bracket
must have width <1/64 in s and the actual minimum value and
curvature enclosures must be strictly positive. Restore the
positive prefactor and the derivative scale to obtain an enclosure
of K_b, K_b'' at the root itself. The first derivative is EXACTLY
zero there by the strict convexity and endpoint proof.

**Actual independent results.** Use sigma=3/4, d=1/8, L=27/2,
U=43/2, X=26, Taylor degree 96, EM order 24 in both configurations.
The two grids, cutoffs and digamma shifts are

| h | EM cutoff N | Digamma shift M | Complex-disk scaled error upper |
|---|---:|---:|---:|
| 1/224 | 104 | 104 | 7.123e-63 |
| 1/256 | 112 | 112 | 7.123e-63 |

Both independently certify all 128 full cells as positive and strictly
convex; the exact first derivative at the left endpoint is negative and
at the right endpoint positive in each. The first configuration uses
signed bisection followed by the rigorously bounded MVT refinement;
the second uses entirely signed bisection. An initial trial that
required deciding every bisection derivative sign was inconclusive
at a late bisection step and is not claimed as a root certificate.
The refined exact root brackets and actual jet enclosures overlap.
Outward decimal summaries of the exact receipts are

| h | Unique root location enclosed in | Minimum K_b value | K_b'' at minimum |
|---|---|---|---|
| 1/224 | [320.85830235, 320.85830284] | [1.84879e-51, 1.85242e-51] | [6.58696e-51, 6.59986e-51] |
| 1/256 | [320.85830265, 320.85830272] | [1.84879e-51, 1.85241e-51] | [6.58696e-51, 6.59986e-51] |

The whole continuous interval [320,321] has K_b>1.83805e-51
in both configurations. The stationary point is enclosed, not
claimed equal to the displayed decimal approximation. In particular
its derivative is exactly zero by the analytic stationary-point
proof, and its true value and curvature have strictly positive
lower bounds on the entire isolated bracket. This directly rules
out a negative minimum even at this tiny actual signed arithmetic
margin. The normal receipt has 15,843 exact checks.

Both direct arithmetic configurations use fixed parameters selected
as round arithmetic locations, not a known zero coordinate or an
assumed sign of a spectral term. The interval arithmetic is at
Re s>1, and the contour is the actual joint signed source. No
finite verified zero height is used for these finite numerical
minimum contracts. A local positive minimum is of course not
an all-location certificate.

## SANM-6. Verification and the remaining actual contradiction

The analytic estimates establish a **locality and displacement
necessity** for hypothetical negative minima at every sufficiently
large fixed fine b (indeed the whole region (9)), from the actual
Poisson readout of J and the explicit Gaussian remote-tail gap.
The direct finite contract uses the same J to test the value,
stationary derivative and curvature together at an extreme small
margin. Exact rational controls check the folded resolvent, positive
Poisson count, tail constants, distance / phase inequalities and
synthetic negative-minimum countercontrol; additional actual J
samples on Re s=2 check the arithmetic readout against its proved
bounds. The samples are not needed for (3)–(10).

The attempt at an arbitrary negative-minimum contradiction therefore
has a precise remaining obstruction: a candidate minimum must have
an actual nearby off-line zero displaced by more than b/(1056 m),
and a local phase configuration satisfying (17). No actual off-line
zero has been exhibited, and we cannot derive that its local phase
configuration is impossible from the present inequalities. In
particular the tiny displacement alternative cannot be excluded by
merely invoking local zero density or stationary curvature. Global
fine-resolution sign remains unproved and RH remains OPEN. No new
assumption, altered definition, or new verified height is claimed.
