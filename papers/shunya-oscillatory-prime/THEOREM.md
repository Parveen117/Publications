# SHOC-1–7 — Śūnya oscillatory prime cancellation and the exact angular threshold

31 December 2026 IST · Author: Monty.

Continuation of [SHPC, PR #459](https://github.com/Monty-Dabas/Publications/pull/459),
head 50f9f20c76e624013c8e41938084a8ebd69dd2bc, frozen theorem
blob 5ac9830cb9778c2f68dff69b2bba3b50542b19f8. The interval verifier
blob bf96be16fc86e3b449e691a2423a00ad7fd507ec is reused.
The folded source, dynamic cut definition, and earlier proofs stay fixed.
No new foundational assumptions. **RH OPEN.**

## 0. Source and goal

Use SHPC's genuine folded marks mu=c+id=(gamma-i delta)^2,
c>0, gamma>0, |delta|<1/2, conjugacy and positive multiplicities nu.
S=sum nu/(1+c)<32 from the pinned arithmetic proof.
In particular |d|<gamma and |d|<=sqrt(c+1/4).
The inherited verified-height premise is T=3*10^12, so every
nonreal mark has gamma>T; it is not reverified here.
All results below except the explicit numerical cone are independent
of that height premise. No unknown off-real count is evaluated.

For Re z>0 use the principal square root and the SHPC identities

    H(z)=sum_mu nu exp(-z mu),
    P(z)=sum_(n>=2) Lambda(n)n^(-1/2) exp(-log(n)^2/(4z)),
    C(z)=integral_0^infinity exp(u/2-u²/(4z)) du,
    E(z)=P(z)-C(z),
    4 sqrt(pi z) H(z)=c_g+I(z)+2R(z)-2E(z).       (1)

Here c_g=psi(1/4)-log(pi), R is the same C integral
over (-infinity,0), and
I(z)=integral_0^infinity exp(-v/4)/(1-exp(-v))
             * (1-exp(-v²/(16z))) dv.
SHPC proves |I|<=257/(16|z|), |R|<=2 and
limsup_(y->infinity) log^+|E(t+iy)|/y=d_*,
where d_*=sup |d|, possibly infinite, for every t>0.

We now remove all prime-power corrections by elementary actual
prime arithmetic, and determine exactly which fixed angular
rays admit unconditional cancellation. These analytic results
do not replace the vertical growth gate.

## SHOC-1. Exact separation of prime powers

Split P=P_1+P_2+P_>=3, where

    P_k(z)=sum_p log(p) p^(-k/2) exp(-k² log(p)^2/(4z))
    P_>=3=sum_(k>=3) P_k.

All sums converge normally for Re z>0 by the Gaussian
envelope in SHPC. Since Re(1/z)>0,

    |P_>=3(z)| <= sum_p log(p) p^(-3/2)/(1-p^(-1/2))
       <= (1-2^(-1/2))^(-1) sum_(n>=2) log(n)n^(-3/2)
       <20.                                                   (2)

For the last estimate the prefactor is <4 and the sum
is bounded by log(2)/2^(3/2) plus the integral from 2
to infinity of log(x)x^(-3/2), which is <5.
The integrand decreases for x>=2.
Dominated convergence also gives
P_>=3(z)->sum_(p,k>=3) log(p)p^(-k/2) as |z|->infinity
in the right half-plane. This finite constant is positive;
no claim that the higher-power component itself vanishes is made.

## SHOC-2. Elementary square-prime renormalization

Define A(u)=sum_(p<=exp u) log(p)/p for u>=0.
We prove -5<=A(u)-u<=3, including all real cutoffs.

Let psi_P(X)=sum_(n<=X) Lambda(n). For positive integer m,
every prime power in (m,2m] contributes one to its prime's
exponent in binomial(2m,m): the term
floor(2m/p^k)-2floor(m/p^k) is 1 there and nonnegative
elsewhere. Therefore psi_P(2m)-psi_P(m)<=2m log2.
For N>=2 choose 2^(j-1)<N<=2^j, sum the dyadic differences
starting from psi_P(1)=0, and obtain psi_P(N)<4N log2<3N.
The same upper bound holds at N=1.

The factorial identity log(N!)=sum_(n<=N) Lambda(n)floor(N/n)
follows by prime factorization. Also
log N-1<=log(N!)/N<=log N by integral comparison.
Replacing floor(N/n) by N/n introduces a nonnegative error
bounded by psi_P(N)/N<3. Thus
-1<=sum_(n<=N) Lambda(n)/n-log N<=3.
For real X>=1 take N=floor X; log X-log N<1,
so the corresponding bound is [-2,3].
Finally
sum_(p,k>=2) log(p)p^(-k)<=2 sum_(n>=2) log(n)n^(-2)<3,
by the decreasing-integrand comparison at 2.
Subtracting these terms proves the asserted bounds on A.

Let B(u)=A(u)-u, |B(u)|<=5. Since A(0)=0,
Stieltjes integration by parts against f(u)=exp(-u²/z)
yields

    P_2(z) = sqrt(pi z)/2 - integral_0^infinity B(u)f'(u)du,
    |P_2(z)-sqrt(pi z)/2|<=5 |z|/Re z.                         (3)

The Gauss integral follows by analytic continuation from
positive real z (normal convergence); the integration
boundary vanishes because B is bounded and Re(1/z)>0.
Indeed integral |f'|=|1/z|/Re(1/z)=|z|/Re z.
No prime number theorem and no zero hypothesis were used.

## SHOC-3. True-prime discrepancy and inherited exact growth

Define

    F(z)=P_1(z)-C(z)+sqrt(pi z)/2.

The sign of the square-prime counterterm is positive because
the prime-square contribution was subtracted from P. Equations
(2)–(3) prove the pointwise unconditional bound

    |F(z)-E(z)|<=5 |z|/Re z+20.                               (4)

Along z=t+iy at fixed t>0 this is O_t(1+|y|). Consequently,
using log^+ of magnitudes and the two triangle inequalities,

    limsup_(y->infinity) log^+|F(t+iy)|/y=d_* .               (5)

For every b>0, multiplication of (4) by exp(-by)
is integrable in L1 and L2 on y>=0. Thus the infima of
nonnegative exponential weight thresholds for F and E coincide
in each space (an endpoint at b=0 may differ). SHPC identifies
both thresholds with d_*. In particular RH iff (5) is zero:
all higher power terms have been removed without altering the
remaining gate. This does not assert the actual rate is zero.

## SHOC-4. Exact angular growth indicator

Fix real kappa>=0 and set z=r(1+i kappa), r>0.
For each mark define alpha=c-kappa d, beta=d+kappa c.
Since |d|<=sqrt(c+1/4), alpha tends to infinity as c does.
Each bounded c-prefix is finite by S<infinity and integer
multiplicities. Hence m(kappa)=min_mu alpha is attained
(the source is nonempty), with a finite minimizing set.

There is a positive gap eta between m and the next alpha,
if any. Absolute convergence at r=1 gives, for r>=1,

    H(r(1+i kappa))=exp(-m r)[L(r)+O(exp(-eta r))],
    L(r)=sum_(alpha=m) nu exp(-i beta r).                    (6)

The error follows by bounding exp[-(alpha-m)r] for the
nonminimal marks by exp[-eta(r-1)]exp[-(alpha-m)].
If all marks are minimal the error is zero.
The beta of distinct minimal marks are distinct because
(c,d)->(alpha,beta) is invertible. The mean square of L
over any interval of length U equals sum nu²+O(1/U),
uniformly in the starting point: each cross integral is
bounded by 2/|beta_i-beta_j|. Thus limsup |L|>0, and L is
uniformly bounded. This proves limsup log|H|/r=-m
(with log 0=-infinity), including m=0.

The nonnegative angular indicator is consequently

    G(kappa)=limsup_(r->infinity) log^+|H(r(1+i kappa))|/r
            =max(0,-m(kappa))
            =max(0,sup_mu (kappa d-c)).                       (7)

Equations (1) and (4) imply the same indicator for E and F
on this ray, since the multiplicative sqrt factor is
polynomial in r, |I|=O(1/r), |R|<=2 and F-E is bounded.

By conjugacy only d>=0 need be used in the supremum.
G is convex, nondecreasing and locally piecewise linear:
for kappa in any bounded interval, kappa d-c tends uniformly
to -infinity as c increases, so only finitely many marks can
contribute to the positive envelope. Moreover

    lim_(kappa->infinity) G(kappa)/kappa=d_*                   (8)

in the extended nonnegative reals. The upper bound follows
from G<=kappa d_* if d_* finite; for each mark with d>=0,
G/kappa>=d-c/kappa, so the lower limit is at least every d.
Neither G nor d_* need count all nonreal pairs.
The result is symmetric under kappa->-kappa.

## SHOC-5. First angular threshold and an unconditional infinite ray cone

Use the exact extended critical slope

    kappa_* = inf_(d>0) c/d, with inf(empty)=infinity.

For any d>0, c/d>gamma-1/(4gamma); this tends to infinity
as gamma increases. Thus if any nonreal mark exists, the
infimum is attained in a finite prefix. The inherited finite
height gives strictly

    kappa_* > T-1/(4T) if kappa_* is finite.                  (9)

For kappa<kappa_* we have m(kappa)>0 by the attained
minimum. Equation (6) gives exponential decay of H.
As |z|->infinity, R(z)->2 by dominated convergence on the
negative real integration axis and I(z)->0 from its bound.
Equation (1) therefore proves the exact limit

    E(r(1+i kappa)) -> (c_g+4)/2,
    F(r(1+i kappa))=O_kappa(1).                              (10)

Equivalently the actual true-prime sum satisfies

    P_1(z)=C(z)-sqrt(pi z)/2+O_kappa(1)
    as r->infinity, z=r(1+i kappa), |kappa|<kappa_*.          (11)

In particular (10)–(11) hold on every fixed ray with
|kappa|<=T-1/(4T), unconditionally relative to the inherited
verified height. They are uniform over compact slope
intervals [-K,K] with K<kappa_*: c-K|d| has positive
attained minimum and summable exponential majorants at r=1.
Thus H decays uniformly exponentially for r>=1, and
(4) is bounded uniformly there. Independently of the
numerical height, the existence of some open cone follows
from positive c, finite bounded prefixes, and the strip.

If kappa_* finite, at kappa=kappa_* the minimum is zero.
By (6), (1) and (4),

    F(r(1+i kappa_*))
      = -2 sqrt(pi r(1+i kappa_*)) L(r) + O(1)+o(1).

It follows that
limsup |F|/sqrt(r)=2 sqrt(pi)|1+i kappa_*|^(1/2) limsup |L|
is positive and finite. Thus F is unbounded on the boundary
even though G there is zero. For kappa>kappa_*,
m<0, and (7) gives G>0. If kappa_* is infinite every finite
slope satisfies (10). We have the exact equivalence:

    RH iff kappa_*=infinity
       iff F is bounded as r->infinity on every finite-slope ray
       iff G(kappa)=0 for every finite kappa>=0.             (12)

This is a new angular reduction, not a proof of the
infinite critical slope. A nearly vertical ray of finite
slope remains fundamentally different from the vertical
line Re z=t, whose slope y/t grows without bound.

## SHOC-6. Actual absolute mass versus oscillatory cancellation; controls

SHPC's elementary Chebyshev estimate gives, for
a=Re(1/(4z))->0+, log P_abs(z)=1/(16a)+O(log(1/a)).
On z=r(1+i kappa), a=1/[4r(1+kappa²)].
Absolute prime powers k>=2 have mass bounded by
sqrt(pi/(4a))/2+5+20 by (2)–(3) at the real z=1/(4a).
Subtracting this polynomial from the positive P_abs
does not change its exponential rate. Therefore

    lim_(r->infinity) log P_1,abs(r(1+i kappa))/r
                         = (1+kappa²)/4.                    (13)

On the entire cone in (11), the renormalized true-prime
discrepancy is bounded despite exponential growth of the
absolute true-prime mass. This is unconditional actual
arithmetic oscillatory cancellation over an infinite range,
not extrapolation of finite samples.

Negative control: artificial marks c0+/- i/2, c0=T²+1,
together with any finite real deck obeying the fold
constraints, have kappa_*=2c0 and thus the complete cone
in (9) but positive G beyond 2c0. Their d and c obey
the actual strip restrictions (gamma²=(c+sqrt(c²+d²))/2,
delta²=d²/(4gamma²)); they are not the genuine prime source.
At kappa_* the envelope is zero but the unique minimal
positive-d mark gives |H| tending to its multiplicity,
hence unbounded sqrt(r) discrepancy in the formal
identity (1). Adding c0+1 +/- i/2 leaves G unchanged
on every angle while adding an off-real pair: a supporting
line lying below another cannot affect the upper envelope.
These controls distinguish a growth detector from a count,
a finite cone from all slopes, and exponential rate zero
from boundedness on its threshold. No artificial deck is
declared a counterexample to actual prime arithmetic or RH.

## SHOC-7. Certificates and remaining obstruction

The verifier uses pinned SHPC/SAAI outward rational and
integer interval routines, not numerical unknown zeros.
It checks actual Mertens bounds at integer cutoffs, integer
factorial/prime-power and central binomial identities, and
fresh complex true-prime/square/higher-power arithmetic at
two sample points, two cutoffs and two continuum partitions.
All omitted prime tails have explicit bounds; decomposition
and renormalization intervals overlap. The synthetic
angular controls use exact rational comparisons only.
Finite samples support the arithmetic implementation;
(2)–(13) are analytic results. The inherited height is not
recomputed, and no actual unknown angular threshold is fit.

The exact remaining obstruction is to exclude any finite
kappa_* for the genuine source, equivalently to extend
bounded renormalized actual-prime cancellation to EVERY
finite-slope ray, or subexponential cancellation on one
fixed vertical heat line. In the language of the frozen
recognition program, all higher prime-power corrections
have been separated from the residual; the completed
nonreal correction budget still requires that exact gate.
No change to the dynamic cut, no inferred thermodynamic
principle, no numerical extrapolation. RH OPEN.

Python 3.12.16 normal and optimized replays agree byte for byte:
1,075 checks (73 new arithmetic/control checks; 1,002 pinned log-unit
interval-domain checks). No remote CI result is claimed.
