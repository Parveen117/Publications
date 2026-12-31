# SHBU-1–8 — Śūnya heat boundary and arithmetic uniformity

31 December 2026 IST · Author: Monty.

Follow-up to [SAAP-1–9, PR #452](https://github.com/Monty-Dabas/Publications/pull/452),
at cce03df10aeb4699167b6cba7ec49aaa313a9c66, theorem blob
f154bf6005657c0ffbbcdd48b6cb41d4ff43301e; SAAI interval-code
blob 7cdc037d67f0ba0847a42172b3a874b9352c3566. The actual
folded divisor, dynamic cut, signed moment form, normalization,
and inherited verified height remain exactly those of the
pinned SAAP/SAAI/SRCA chain. No new fundamental assumption.
**RH OPEN.**

The direct attempt to make the large-anchor arcsine approximation
uniform across all moment orders has a rigorous obstruction
EVEN IF RH IS TRUE: at any finite anchor, original moments
decay geometrically in order, whereas their large-anchor
limiting moments decay algebraically. Instead, the simultaneous
order-anchor scaling n/a→t has a different, actual limit:
the folded zero heat trace. We prove an explicit uniform O(1/a)
bound on compact positive time intervals and derive its
exact prime–Gamma Gaussian representation. Dyadic heat
Hankel positivity at all degrees and scales is equivalent
to RH; fixed-shape positivity as t tends to zero is proved
unconditionally. This identifies the unresolved sector without
pretending the change of representation closes it.

## 0. Actual source

Use the fixed actual folded divisor mu=c+id=(gamma-i delta)^2,
with gamma>0, |delta|<1/2, c>0, positive finite integer
multiplicity nu and conjugate symmetry. Set a=(s-1/2)^2,
s>29 for previous anchors, u=a/(a+mu). Then 0<|u|<1 and

    h_n(a)=sum_mu nu u^n=-n[z^n]log P_a(z),
    A(a)=h_1(a)=a q(a)>0,    q=X'/X,
    P_a(z)=X(a(1-z))/X(a).

The absolute summability sum nu |u|<infinity at any fixed
positive anchor is inherited. In addition, |mu|=gamma²+delta²
=c+2delta²<c+1/2. Thus

    S=sum_mu nu/(1+c)<infinity.                          (1)

Indeed at a reference anchor a_*>1,

    1/(1+c) ≤ (1+1/(2a_*)) |u(a_*)|,

by |a_*+mu|≤a_*+c+1/2≤(a_*+1/2)(1+c). With SRCA's
inherited height T=3*10^12 and c_T=1-1/(2T²), the existing
bound sum nu |u(a_*)|≤A(a_*)/c_T gives

    S ≤ (1+1/(2a_*)) A(a_*)/c_T.                         (2)

This is a usable SOURCE bound (A from legitimate prime
arithmetic), not an estimate requiring unknown zero inputs.

## SHBU-1. Unconditional obstruction to uniform relative arcsine matching

SAAP proved, for each FIXED n,

    h_n(a)/A(a) → b_n=binom(2n-2,n-1)/4^(n-1).

At every finite anchor a the maximum radius r_max<1:
summability and positive multiplicities imply only finitely
many marks with radius ≥1/2, each strictly less than one.
The central binomial coefficient is the largest of the
2n-1 coefficients of (1+1)^(2n-2), hence b_n≥1/(2n-1).
Consequently

    |h_n(a)|/[A(a)b_n]
       ≤ (sum nu |u|/A)(2n-1) r_max^(n-1) →0              (3)

as n→infinity at EVERY fixed finite anchor. In particular

    sup_(n≥1) |h_n(a)/(A(a)b_n)-1| ≥1.

This forbids uniform relative convergence to the arcsine
moments over all n as a→infinity. It also forbids a lower
Loewner comparison with any positive multiple of the
arcsine Gram matrix simultaneously in all degrees at a
fixed anchor: test just the coordinate for the monomial
z^D, with actual entry h_(2D) versus limiting b_(2D).
The ratio tends to zero by (3).

This is not an obstruction to actual positivity, and
does NOT disprove RH. A positive real source itself has
the geometric decay (3). It is an obstruction to this
specific uniform comparison proof strategy. Absolute
entrywise convergence or some other positive comparison
might behave differently.

## SHBU-2. Simultaneous degree-anchor scaling: actual heat trace

Define for t>0

    H(t)=sum_mu nu exp(-t mu).                             (4)

Absolute locally uniform convergence on Re t>0 is NOT
asserted for arbitrary complex t without qualification.
For real t>0 convergence is immediate from c>0 and (1).
Indeed H is real by conjugacy. Derivatives on compact
positive real intervals can be taken termwise to all
finite orders since |mu|<c+1/2 and exponential decay
dominates every polynomial in c. It is also holomorphic
locally about any positive real t: |d|²<c+1/4, so
on a small complex neighborhood the Re t times c term
dominates the Im t times d term.

For 0<t0≤t≤t1 and k integer with at most two units of
downward rounding, 0≤a t-k≤2, take a≥max(4,4/t0). Then

    |h_k(a)-H(t)| ≤ S C(t0,t1)/a,                         (5)

where the following explicit positive rational expression
works for rational t0,t1:

    B_p(lambda)=sum_(j=0)^p binom(p,j) j! /lambda^j,
    lambda=t0/3,
    C(t0,t1)=2 B_2(lambda)+t1 B_3(lambda)+144/t0².

Proof: for |mu|≤a/2, put v=k Log(1+mu/a) on the branch
analytic on Re(1+mu/a)>0. The log Taylor remainder has
absolute value at most |mu|²/a². Hence
|v-t mu|≤(2|mu|+t1|mu|²)/a. Since k≥a t0/2 and
c/a≤1/2, Re v≥ k log(1+c/a)≥t0 c/3. Also Re(t mu)≥t0 c.
Integrate the exponential along the segment between
the exponents to bound the error by

    (2|mu|+t1|mu|²) exp(-lambda c)/a.

Multiply and divide by 1+c, use |mu|<1+c, expand
(1+c)^p, and use c^j exp(-lambda c)≤j!/lambda^j
from the exponential series. The contribution of this
set is at most S[2B_2+t1 B_3]/a.

For |mu|>a/2, c>a/2-1/2≥a/4≥1. Since k≥a t0/2 and
k-1≥a t0/4, the binomial lower bound
(1+c/a)^k≥binom(k,2)(c/a)²≥t0² c²/16 gives
|u^k|≤16/(t0² c²). Also exp(-tc)≤2/(t0² c²).
Using c≥a/4 and c≥1, their sum is at most
144/[a t0²(1+c)]. Sum proves (5), without exchanging
an uncontrolled high-order Taylor series and infinite sum.

Thus h_floor(at)(a)→H(t) uniformly for t in every compact
positive interval, with explicit O(1/a) error. This is
UNNORMALIZED: H(t) is a different scaling limit, not the
fixed-order normalized arcsine limit (which uses A(a)→infinity).
For finite positive time points t_i, take
k_i=floor(a t_i). Then h_(k_i+k_j)(a) converges, with
the same uniform bound (5), to H(t_i+t_j). This is a
direct connection of actual prime arithmetic banks at
simultaneously growing anchor and degree to finite
heat-kernel banks. It does not assert uniformity at t=0,
infinite matrices, or arbitrarily large index dimension.

For D time points whose pairwise sums are in [t0,t1], the
spectral norm of the difference of the two real symmetric
banks is bounded by D S C(t0,t1)/a (entrywise bound and
Cauchy). Consequently any strictly positive lower heat
eigenvalue margin lambda>0 transfers to the actual sparse
arithmetic bank whenever a>D S C/lambda (and the earlier
a lower bound holds). Likewise any negative heat direction
of Rayleigh quotient at most -lambda transfers to a
negative actual prime-moment direction at the same
threshold. This quantitative transfer works for finite D
or a growing family with an independently supplied margin.
It is not uniform positivity: no lower margin across all
shapes and degrees is established. The explicitly bounded
error can be very large at small t0; sharpness is not
claimed.

## SHBU-3. Exact actual prime–Gamma Gaussian representation

For a>1/4, the actual normalized log derivative has
the convergent Stieltjes-type partial fraction sum
q(a)=sum nu/(a+mu). The identity extends from the
previous large anchors to Re a>0 by normal convergence
and uniqueness there, since all folded divisor points
are at -mu with c>0. (It is not asserted to be a Stieltjes
transform of a positive REAL measure.) Absolute
integration by (1) gives

    q(a)=int_0^infinity exp(-a t) H(t) dt.

More generally the elementary Gamma integral gives the
exact smoothing bridge, for every integer n≥1,

    h_n(a) = a^n/(n-1)! int_0^infinity
                       t^(n-1) e^(-a t) H(t) dt.          (5a)

Indeed absolute interchange follows by integrating
sum nu exp(-tc)t^(n-1)e^(-at), giving
(n-1)! sum nu/(a+c)^n<infinity. The complex Laplace
integral is (n-1)!/(a+mu)^n, by repeated integration
by parts. The averaging density in (5a) is the gamma
density of shape n and rate a, of mean n/a and variance
n/a² (integrate two successive powers). This is an
exact transfer of the original arithmetic, not a
probabilistic model of zeros. It explains why fixed n
samples the singular t=0 boundary, whereas n/a
fixed samples the heat trace.

Using s=1/2+sqrt(a), the exact arithmetic normalization
from SRCA is

    q(a) = 1/(2 sqrt(a)) [
      1/(sqrt(a)+1/2)+1/(sqrt(a)-1/2)
      - log(pi)/2 + psi(1/4+sqrt(a)/2)/2
      - sum_(n>=2) Lambda(n) n^(-1/2) exp(-sqrt(a) log n)].

Here Lambda(n)=log p for n=p^ell, ell≥1, else zero.
In this formula s>1 exactly when a>1/4. The two
reciprocal terms after multiplication combine to
1/(a-1/4). For psi, subtract at x=1/4 using its
reciprocal defining series and integrate each difference
of positive exponentials to get

    psi(1/4+sqrt(a)/2)-psi(1/4)
       = int_0^infinity e^(-y/4)(1-e^(-sqrt(a)y/2))
                      /(1-e^(-y)) dy.

Use the elementary Gaussian Laplace identity for b≥0:

    int_0^infinity e^(-a t-b²/(4t)) dt/sqrt(pi t)
         = e^(-b sqrt(a))/sqrt(a).

For proof differentiate the integral without 1/sqrt(pi)
in b>0: substitution t=b²/(4a v) in the derivative
gives derivative -sqrt(a) times the integral. At b=0
the Gaussian integral gives sqrt(pi/a); continuity at
zero gives the identity. It follows that

    H(t) = e^(t/4)
        + [psi(1/4)-log(pi)+I(t)-2 P(t)]/[4 sqrt(pi t)],   (6)

where

    I(t)=int_0^infinity e^(-y/4)/(1-e^(-y))
                        (1-e^(-y²/(16t))) dy,
    P(t)=sum_(n>=2) Lambda(n) n^(-1/2)
                       exp(-(log n)²/(4t)).

To justify (6), everything is finite at each t>0 by
the integrable small-y cancellation and Gaussian
prime decay. Separate the positive integral and prime
sum in the Laplace transform; Tonelli applies to each,
and the resulting integrals for a>1/4 are finite by
the legitimate psi difference and Euler series. Constants
and e^(t/4) have finite transforms too. Both (4) and the
right side of (6) are continuous and integrable against
e^(-a t) for any a>1/4. Laplace uniqueness then equates
them. For an elementary uniqueness argument take the
difference times e^(-A t), A>1/4, and push the resulting
finite signed measure forward by x=e^(-t) into [0,1].
All its integer moments vanish; density of polynomials
among continuous functions implies the signed measure
is zero, hence continuous original functions agree.

This is an explicit Gaussian trace identity derived by
standard transform mechanisms from the already admitted
actual source. It is not a claim of discovering a new
general explicit-formula principle. The negative prime
term is not discarded or assumed nonnegative.

## SHBU-4. Unconditional small-time positivity at every fixed shape

For 0<y≤1, use 1-e^(-y) between y/(1+y) and y, and
1-y/4≤e^(-y/4)≤1. Thus the gamma weight g(y)=e^(-y/4)/
(1-e^(-y)) differs from 1/y by a bounded quantity.
For y≥1 it is integrable. Substitution v=y/(4 sqrt(t))
in the singular part gives, as t↓0,

    I(t)=int_0^1 (1-e^(-y²/(16t)))dy/y + O(1)
        = (1/2) log(1/t)+O(1).

The last inference follows by splitting the v integral
at 1; (1-e^(-v²))/v≤v for 0<v≤1 and e^(-v²)/v is
integrable on [1,infinity). For the prime term, for
each fixed B>2 and sufficiently small t, one half of
the Gaussian exponent bounds n^(-B), the other half
bounds exp(-log(2)^2/(8t)), so P(t) is exponentially
small as t↓0 by comparison with sum n^(1/2-B).
Equation (6) now gives the actual unconditional result

    H(t) = log(1/t)/(8 sqrt(pi t)) + O(t^(-1/2)).         (7)

As a cross-check and second derivation of SAAP's fixed-order
limit, put y=a t in (5a). Equation (7) gives for each fixed n

    h_n(a)=sqrt(a) log(a) Gamma(n-1/2)/
              [8 sqrt(pi) Gamma(n)] + O_n(sqrt(a)).

The integrals of y^(n-3/2)e^(-y) and of that weight
times |log y| are finite. For the remainder away from
a fixed small t, H is bounded by its absolute heat
sum at that small t, so the exponentially small
gamma-density tail contributes a negligible error.
At n=1 the leading coefficient is 1/8, and the
Gamma half-integer recurrence gives precisely b_n
as the limiting ratio. The two scaling regimes
are therefore analytically compatible, not a
redefinition of the original moment sequence.

In particular H(t)>0 for sufficiently small t, and
H(epsilon v)/H(epsilon)→v^(-1/2) for any fixed v>0.
For pairwise distinct fixed t_i>0, the symmetric
kernel with entries (t_i+t_j)^(-1/2) is strictly
positive definite: it is the Gram integral of
exp(-t_i x) under dx/sqrt(pi x) on x>0. A nontrivial
finite linear combination of distinct real exponentials
cannot vanish identically (order the t_i and multiply
successively by the smallest exponential's inverse,
taking x→infinity). Strictness and finite-dimensional
continuity therefore imply

    [H(epsilon(t_i+t_j))] is strictly positive definite
    for all sufficiently small epsilon>0                (8)

for EVERY fixed finite shape of distinct positive times.
No global assertion in time, number of nodes, or
conditioning of the shape follows. Equation (8) is an
actual arithmetic heat-kernel starting regime, rather
than an assumption of positive trace at all scales.

## SHBU-5. Exact dyadic heat positivity criterion and alias control

For a dyadic step eta=2^(-r), r≥0 integer, define
v_mu=exp(-eta mu). Then 0<|v|<1 and sum nu |v|<infinity
by (1), with conjugacy and strictly positive integer
multiplicities. Combine any equal images by adding
multiplicities. There can be only finitely many
nodes in one nonzero image fiber by summability.

SAAI's signed moment inertia proof applies to these
transformed nodes as well: with fixed L≥1,
K_(eta,L,D)[i,j]=H(eta(2L+i+j)), 0≤i,j<D,
is the real analytic-square form on powers of v.
If all v are real every bank is positive semidefinite.
Conversely select any distinct nonreal pair; the
finite interpolation and radial suppression proof
in SAAI-2 furnishes a negative direction at some finite
D, even with the prescribed leading exponent L.
This argument only requires nonzero conjugacy-symmetric
nodes of modulus <1 and positive absolute-summable
weights. No Re v>0 assumption is needed in that proof.

A given nonreal mu=c+id may be projected to a real v
at one step if eta d is in pi Z. It cannot be projected
to real at EVERY dyadic step: for sufficiently large r,
0<2^-r |d|<pi. Thus at any fixed L,

    RH iff K_(2^-r,L,D) is PSD for every r≥0 and D≥1.       (9)

Equivalently the continuous real heat kernel
[H(t_i+t_j)] is PSD for all finite positive time sets:
RH gives a positive sum of real exponential outer
products, conversely the dyadic tests are a subset.
The original Abel detector vanishes exactly in the
same event. This is a new scaling representation of
the existing closure gate, NOT proof of its positivity.
The step limits cannot be swapped with arbitrary degree.
The finite actual arithmetic identity (6) removes a
zero oracle from evaluating heat data, but its signed
prime/Gamma expression does not provide all those
inequalities.

For a precise alias counterexample, at the coarse
step choose a synthetic conjugate pair with eta d=pi.
Its v pair is the same negative real point. At half
the step it produces ±i exp(-eta c/2), and the
first bank L=D=1 is negative since the square of
each is negative. The folded geometry can accommodate
this with sufficiently large c>d² and c>T²; it is
not asserted as an actual xi pair. A rational
exponential-coordinate instance is tested by the
verifier: coarse both -1/16, fine ±i/4.
This is why the full resolution scale is essential.

## SHBU-6. Fresh exact arithmetic Gaussian trace certificate

The new Python executable imports the pinned SAAI
outward-rational routines without replaying the old
certificate. It evaluates the actual heat trace (6)
at the five positive dyadic times j/4096, j=2,...,6.
Two independently truncated arithmetic enclosures
use distinct prime-power cutoffs and numbers of
panels per dyadic band for the Gamma integral.

All new interval operations are outward on a rational
2^-112 grid. For exp(-x), x>=0, when x>=112 use
0≤exp(-x)≤2^-112 (e>2). Otherwise reduce x by powers
of 2 to [0,1], enclose the alternating exponential
series by the even and following odd partial sums,
then square intervals back. Positive square-root
bounds use integer square roots of scaled endpoints.
Log(pi) and psi(1/4) use the already justified
rational formulae in SAAI (fresh psi recurrence
shifts 128,256 at x=1/4).

For I(t) write g(y)=e^(-y/4)/(1-e^(-y)) and f_t(y)=
1-e^(-y²/(16t)). The first is positive decreasing,
the second nonnegative increasing. For each rational
panel [l,u] with l>0 bound the integral by

    (u-l) g(u) f_t(l) ≤ integral ≤ (u-l) g(l) f_t(u).

To tighten these enclosures, also intersect with the
trapezoidal estimate. For F(y)=g(y) f_t(y), the error on
[l,u] is at most (u-l)^3 sup|F''|/12 (integrate by parts
twice against (y-l)(u-y)/2). Write q=e^(-l), v=1-q.
The geometric series gives the positive decreasing
quantities

    |g'(l)|=g(l)(1/4+q/v),
    g''(l)=g(l)(1/16+q/(2v)+q(1+q)/v²).

On the panel |f_t'|≤u e^(-l²/(16t))/(8t) and
|f_t''|≤(1/(8t)+u²/(64t²))e^(-l²/(16t)).
Since g, |g'|, g'' decrease (positive exponential
sums), an upper bound for |F''| is
g''(l) f_t(u) + 2|g'(l)| sup|f_t'|+g(l)sup|f_t''|.
All these upper bounds use the same outward rational
exponential operations. Their intersection with the
monotone bounds gives the improved certificate.

Subdivide each dyadic band from start=2^-16 up to
Y=64 into the certificate's declared number of
equal panels. The omitted first interval contributes
between zero and (start²/2+start³/3)/(16t), from
g(y)≤(1+y)/y and f_t(y)≤y²/(16t). The final tail
contributes at most 4g(Y). For the prime sum,
enumerate integer prime powers n≤M; at t≤1/256,
log n≥1/2 for n≥2 so the Gaussian factor is bounded
by n^-32. Using Lambda(n)≤n, the omitted sum is
bounded by sum_(n>M) n^-31 ≤ M^-30/30.
No truncated sum is substituted for the exact source.

The heat trace intervals are intersected and finite
Hankel leading pivots are tested with outward Schur
complements. Any inconclusive pivot is recorded as
such; a mere midpoint is never a positivity result.
The certificate proves strict positivity for the two
leading degree-two banks at L=1 and L=2 and the degree-three
bank at L=1 with eta=1/4096. All five trace intervals are
strictly positive. This is finite source evidence, not any
unknown windings or zero locations. It also
freshly encloses A at s=43 to supply an explicit
actual S bound for (5).

## SHBU-7. Negative controls and exact remaining obstruction

The controls compare simultaneous scaling on a
finite rational conjugate bank against interval
exponential/cosine evaluation, check (5), the
coarse/fine alias counterexample, and elementary
arcsine coefficient bounds. These are exact finite
synthetic tests, not the actual xi divisor.

It is now proved that a uniform relative arcsine
approximation at fixed anchor across all degrees
cannot work, EVEN on an all-real source. The
heat boundary provides an effective uniform limit
on compact positive times, but its all-scale and
all-degree positivity is still an independent
arithmetic assertion equivalent to RH. Fixed
shape small-time positivity (8) and the finite
heat certificates do not prove (9). An actual
negative direction in (9) would contradict RH;
no such actual direction has been found or
certified here. Conversely no proof of positivity
across every scale and degree is obtained.

## SHBU-8. Evidence and status

[Verifier](verify.py) and [certificate](CERTIFICATE.json)
provide fresh actual Gaussian prime/Gamma arithmetic
and exact finite controls. Written arguments establish
the general nonuniformity, scaling error, trace
representation, asymptotic and equivalence. No new
foundational law, new zero height, unknown off-real
count, or RH closure. Frozen proofs remain untouched.

**RH OPEN.**
