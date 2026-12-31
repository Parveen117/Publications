# SHAI-1–8 — Śūnya absolute collision information and sharp harmonic-resolution threshold

31 December 2026 IST · Author: Monty.

Continuation of [SHCP, PR #464](https://github.com/Monty-Dabas/Publications/pull/464),
head 00d3be523681f29de93843e3e22a3523815c6ce5,
theorem blob 635c64fc56ff0b9db7f286f1f1156efb24f8c450,
verifier blob 8f4c06dbe7953a7a3030366b6734fec6d6dc222b.
The new absolute magnitude, harmonic averaging and resolution
estimates below use elementary actual prime arithmetic, Gaussian
integration and the frozen representation. In particular they
do not require the external zero-free theorem used in SHCP
or a new verified zero height. No new foundation, physical
information equivalence, EMK master tensor identification,
or change of frozen cut or Lambda tower.
**RH OPEN.**

## 0. Actual source and notation

Fix t>0, y>0, z=t+iy, and define

    a=t/[4(t²+y²)], b=y/[4(t²+y²)], u_p=log p,
    m_p(a)=log(p)/sqrt(p) exp(-a u_p²),
    M(a)=sum_p m_p(a), D(a)=sum_p m_p(a)^2,
    W_a(s)=sum_p m_p(a) exp(i s b u_p²), s real.

Each W_a(s)=P_1(1/[4(a-i s b)]) is an actual Gaussian
phase harmonic (SHCP); W_a(1)=P_1(t+iy) is the
distinguished true-prime sum. The Gaussian series are
absolutely convergent at each a>0. The exact vertical
growth theorem of SHPC/SHOC is

    limsup_(y->infinity) log^+ |W_a(1)|/y=d_*,
    d_*=sup_mu |Im mu| in [0,infinity].

It holds for every fixed t>0. RH iff d_*=0.
We seek to compare the absolute scale of W_a(1)
with the intrinsic information of the actual source.

Use SHOC's elementary true-prime weighted counting
function A(u)=sum_(p<=exp u) log(p)/p=u+B(u), |B(u)|<=5,
and SHAR's diagonal estimate

    D(a)=1/(4a)+O(a^(-1/2)), |D(a)-1/(4a)|<=5/sqrt(a).      (1)

## SHAI-1. Sharp positive-prime saddle normalization and collision information

By Stieltjes integration,

    M(a)=integral_0^infinity exp(u/2-a u²) dA(u).

For f(u)=exp(u/2-a u²), f(0)=1, f(infinity)=0,
the maximum is exp(1/(16a)) at u0=1/(4a).
Since B(0)=0 and B is bounded, integration by parts gives
|M(a)-integral f(u)du|<=5 integral |f'|
=5(2 exp(1/(16a))-1).
The full real Gaussian integral is sqrt(pi/a) exp(1/(16a)),
and the integral over negative u is <=2 using exp(u/2).
Consequently

    |M(a)-sqrt(pi/a) exp(1/(16a))|<=10 exp(1/(16a))+2,

    M(a)=sqrt(pi/a) exp(1/(16a)) (1+O(sqrt a)).              (2)

This sharper asymptotic does not require even the
prime number theorem, only the pinned elementary
Mertens bound. The normalized positive prime weights
p_p=m_p/M have exact squared collision mass

    C(a)=sum_p p_p²=D(a)/M(a)²
        = [1/(4pi)] exp(-1/(8a)) (1+O(sqrt a)).              (3)

Thus their Rényi-2 entropy (of the prime-label or
unwrapped phase distribution) satisfies

    H_2(a)=-log C(a)=1/(8a)+log(4pi)+O(sqrt a).

The unwrapped phases b u_p² are distinct because b>0.
The mod-2pi phases need not be assumed distinct.
For every fixed t>0, except possibly a countable set of
y>0, the wrapped phase atoms are also distinct: for
p!=q any collision satisfies b(y)(u_p²-u_q²)=2pi k
for a nonzero integer k. For fixed p,q,k the equation
b(y)=constant has at most two positive solutions since
b(y)=y/[4(t²+y²)]. The countable union is countable.
At such noncolliding y, (3) is exactly the wrapped
atomic collision probability as well; at a collision
the wrapped probability is the sum of squared class
masses and may be larger.

This is an intrinsic absolute information scale:
for fixed t, 1/(8a)=(t²+y²)/(2t).
It is not itself a bound on the first coherent phase
moment. The word entropy refers to the specified
discrete probability distribution, not a physical
thermodynamic entropy.

## SHAI-2. Absolute phase-preserving harmonic mean and exact monotone flow

For L>0 use the centered real Gaussian harmonic observation

    J_a(L)=(1/(sqrt(2pi)L)) integral_R
                |W_a(s)|² exp(-s²/(2L²)) ds.
    lambda=L b >0.

Every s uses the actual log-square phase and same prime
magnitudes, not auxiliary integer-index rotations.
By absolute convergence, Fubini, and the Fourier transform
of the Gaussian (which follows from its Gaussian integral
and first-order differential equation under integration
by parts),

    J_a(L)=sum_(p,q) m_p m_q
                   exp[-lambda² (u_p²-u_q²)²/2].           (4)

This is an exact nonnegative phase-gap pair energy.
For clarity write J(a,lambda)=J_a(lambda/b).
It satisfies

    J(a,0)=M(a)²,  J(a,lambda)>D(a) for finite lambda,
    lim_(lambda->infinity) J(a,lambda)=D(a),

    partial_lambda J(a,lambda) =
       -lambda sum_(p,q) m_p m_q (u_p²-u_q²)²
                            exp[-lambda²(u_p²-u_q²)²/2]<0
                            for lambda>0.                   (5)

Dominated convergence uses the finite M(a)².
Differentiation at lambda>0 is justified on compact
positive lambda intervals by the uniform boundedness
of x² exp(-c x²) and finite positive mass. Strictness
uses p=2,q=3, whose unwrapped phases differ.
Thus increasing the Gaussian harmonic variance
monotonically suppresses actual coherent cross-prime
correlations to exactly the polynomial diagonal energy.
The pair factors compose multiplicatively under
addition of variances, without deleting any prime label.
This is a rigorous source-preserving harmonic observation,
not a transport that preserves the original distinguished
value W_a(1).

As a separate exact fixed-y consequence, the normalized
SHCP integer harmonics h_m=W_a(m)/M(a) obey

    lim_(N->infinity) (1/N) sum_(m=1)^N |h_m|²
       =sum_classes (sum_(p in class) p_p)²,

where classes group b u_p² modulo 2pi.
Proof: expand absolutely and use the elementary
geometric sum average, which tends to 0 for a nontrivial
unit complex ratio and to 1 for ratio 1. For generic
(noncolliding) y the energy is exactly C(a) in (3);
the unnormalized integer-harmonic mean is D(a).
Neither the Gaussian nor integer mean is a pointwise
estimate at harmonic 1. The order of the averaging
limit and y->infinity must not be exchanged without proof.

## SHAI-3. Unconditional quantitative upper bound on absolute harmonic energy

For 0<a<=1 and lambda>=2 we prove

    0<J(a,lambda)-D(a)
      <= C a^(-3/2) exp(1/(8a))/lambda                       (6)

with an absolute constant C. Use 2 m_p m_q<=m_p²+m_q²
on the symmetric off-diagonal sum in (4). For any
prime p with u=log p>=log2 and integer n>=2,

    |log(n)^2-u²| >= u |log(n)-u|.

Put k=lambda u>=2 log2>1. The resulting bound
exp[-k²(log x-u)²/2] is increasing up to x=p,
then decreasing. Each integer n<p contributes no more
than its integral on [n,n+1], and each n>p contributes
no more than its integral on [n-1,n]. Excluding n=p,
the sum over all n>=2 is therefore bounded by

    integral_1^infinity exp[-k²(log x-u)²/2] dx
     <= p integral_R exp(v-k² v²/2) dv
      = p sqrt(2pi)/k exp(1/(2k²))
      <= C0 p/(lambda u).

We enlarged from primes q!=p to all integers n!=p
and used v=log x-u. Hence the pair sum is bounded by

    (C0/lambda) sum_p log(p) exp[-2a log(p)^2].             (7)

To estimate the latter, group all integers by
j<=log n<j+1; at most exp(j+1) terms and log n<=j+1.
Complete the square in
exp(j-2a j²)=exp(1/(8a)) exp[-2a(j-1/(4a))²].
For j grouped by integer k0<=|j-1/(4a)|<k0+1, there
are at most four choices and j+1<=1/(4a)+k0+2.
The sum of exp(-2a k0²) for k0>=0 is O(a^(-1/2))
by a decreasing Gaussian integral. The sum of
(k0+1) exp(-2a k0²) is O(a^(-1)) for 0<a<=1:
sum for k0>=1 bounded by integral_0^infinity
(x+2)exp(-2a x²)dx plus the initial term, since each
[k0-1,k0] has x+2>=k0+1 and exponent weight no smaller.
The grouped bound is consequently O(a^(-3/2))
times exp(1/(8a)), proving (6).
No pair-prime distribution assumption, minimum prime
gap conjecture, or unproved correlation estimate was used.

In particular if lambda>=exp(1/(8a)), then J(a,lambda)
is O(a^(-3/2)) uniformly. If lambda>=exp((1/8+epsilon)/a)
for fixed epsilon>0, the excess above D is at most
C a^(-3/2)exp(-epsilon/a).

## SHAI-4. Matched lower bound and sharp exponential resolution threshold

The upper bound can be complemented by an actual
prime lower bound that is independent of all Gaussian
phase cancellation. For small a choose the saddle
window u0-a^(-1/2)<u<=u0+a^(-1/2), u0=1/(4a).
The continuous M-integral over that window is at least

    2 e^(-1) a^(-1/2) exp(1/(16a)).

For the true prime Stieltjes integral over this window
the error is bounded by 10 exp(1/(16a)) using |B|<=5,
the two endpoint terms and the total variation of f
on the window. To see this, f at the two endpoints
equals exp(-1) times its maximum; the two endpoint
absolute bounds plus integral |f'| sum to at most
twice the maximum times 5. Therefore the total
true-prime magnitude in the window is >=c M(a)
for a fixed c>0 and all sufficiently small a by (2).

The width of the same window in the squared log variable is

    (u0+a^(-1/2))²-(u0-a^(-1/2))²=a^(-3/2).

Partition this squared-log interval into at most
1+lambda a^(-3/2) cells of length <=1/lambda
(if lambda a^(-3/2)<1 use one cell; endpoint
conventions may use half-open cells with the last
cell closed on the right, so the ceiling of the
ratio cells suffices). Use disjoint cells with total
width fixed. In each cell every phase
gap factor in (4) is >=exp(-1/2). If M_j is the
actual positive mass in the j-th cell, Cauchy–Schwarz
gives sum M_j² >= (sum M_j)² / number of cells.
Consequently for all lambda>0, small a,

    J(a,lambda) >= c1 M(a)²/(1+lambda a^(-3/2))
        >= c2 a^(-1) exp(1/(8a))/(1+lambda a^(-3/2)).        (8)

This uses actual prime mass in the window, not an
assumed continuous distribution of the phases.

Combination of (1), (2), (6), (8), and J<=M²
proves the SHARP exponential crossover: for any
lambda=lambda(a)>0 with a log lambda -> ell,
ell in [0,infinity],

    lim_(a->0+) a log J(a,lambda(a)) = max(0,1/8-ell).       (9)

For finite positive ell the denominator in (8)
has log equal to (ell+o(1))/a; for ell=0 it has
log=o(1/a). The diagonal gives lower rate 0.
For ell>0 eventually lambda>=2, so (6) gives the
matching upper rate from the sum of two nonnegative
bounds. For ell=0 use J<=M² (or (6) when applicable).
For ell=infinity the off-diagonal upper bound vanishes
faster than any exp(-c/a), and the diagonal determines
rate 0. These arguments also show that if J is bounded
by ANY fixed polynomial in 1/a, then

    log lambda >= 1/(8a)-O(log(1/a)).

Conversely lambda>=exp(1/(8a)) guarantees polynomial
absolute energy. Thus the necessary and sufficient
exponential resolution scale for this particular
positive centered Gaussian harmonic energy is exactly

    1/(8a)=(t²+y²)/(2t).

There can be polynomial or subleading differences near
that boundary. This is an actual arithmetic matched
rate result; not just an upper-bound method or an
RH-equivalent reformulation. It is also NOT a claim
about the smallest possible smoothing scale for
other, signed or off-centered observation kernels.
The huge required averaging window samples harmonics
far beyond 1 and cannot bound W_a(1) pointwise.
The absolute averaged energy becomes small only
relative to the positive square mass M²; the diagonal
D itself is polynomially large as a->0, not zero.

## SHAI-5. Exact distinguished information ratio and RH gate

Define the dimensionless absolute-to-intrinsic ratio

    R_t(y)=|W_a(1)|²/D(a)
          =|h_1(y)|²/C(a).                                 (10)

Because D(a)=(t²+y²)/t+O_t(1+y), removing it changes
no linear exponential rate, so the frozen growth theorem
gives limsup log^+R_t(y)/y=2 d_* (extended).

There is an exact boundedness criterion, stronger than
merely stating a rate equivalence:

    RH iff R_t(y)=O_t(1) as y->infinity (any fixed t>0).

If RH holds all genuine folded marks are real; hence
|H(t+iy)|<=H(t)<infinity. The frozen prime–Gamma trace
identity gives |E(t+iy)|=O_t(sqrt(1+y)). SHOC gives
|F-E|<=5|z|/t+20=O_t(1+y), and C and sqrt(pi z)/2
are O_t(sqrt(1+y)). Thus |W_a(1)|<=C_t(1+y)
and (1) gives bounded R_t. Conversely bounded R_t
implies polynomial |W_a(1)|, hence d_*=0. This uses
only prior genuine arithmetic equivalence, not a
new finite-rank spectrum or capacity axiom.
The ratio is the actual remaining pointwise gate.

## SHAI-6. Absolute smoothed Shannon information criterion

To examine the information-maximization intuition without
assuming a physical entropy identity, fix 0<r<1.
Let nu_y be the wrapped probability measure from SHCP
and smooth it by the Poisson kernel

    K_r(theta)=(1-r²)/(1-2r cos(theta)+r²)
              =sum_(m in Z) r^|m| exp(i m theta).

The expansion follows by summing geometric series.
With normalized Lebesgue lambda the smoothed density
f_r=nu_y*K_r has mean 1 and pointwise bounds
l_r=(1-r)/(1+r)<=f_r<=u_r=(1+r)/(1-r).
Define its relative Shannon information deficit
I_r(y)=integral f_r log f_r d lambda.
Taylor's formula for x log x-x+1 about x=1, whose
second derivative is 1/x, proves

    (1/(2u_r)) integral (f_r-1)² <= I_r(y)
                              <= (1/(2l_r)) integral (f_r-1)².

The Fourier coefficients of f_r are the actual h_m
times r^|m|. By absolute convergence of the geometric
series, Parseval gives integral (f_r-1)²=2 sum_(m>=1)
r^(2m)|h_m(y)|². Thus for the collision-rescaled
absolute information A_r(y)=M(a)² I_r(y)/D(a),

    [1/(u_r D)] sum_(m>=1) r^(2m)|W_a(m)|²
       <= A_r(y)
       <= [1/(l_r D)] sum_(m>=1) r^(2m)|W_a(m)|².          (11)

We prove the exact criterion RH iff A_r(y)=O_(t,r)(1).
The lower bound contains r² R_t(y)/u_r, giving one
direction via SHAI-5. Under RH, using the exact
harmonic map z_m=t_m+iY_m from SHCP,
H(z_m)<=S(1+1/t_m) in absolute value.
The same frozen prime–Gamma identity and square-prime
correction as in SHCP, together with
1/t_m<=m²/t, |z_m|<=|t+iy|, |z_m|/t_m=sqrt(1+(my/t)^2),
and 1/|z_m|=4 sqrt(a²+m² b²), yield

    |W_a(m)| <= C_t (1+m²)(1+y) for all m>=1,y>=1.

Indeed the H term is at most of order
(1+m²)sqrt(1+y), the square-prime remainder of order
1+my, and the Gamma remainder of order 1+m and
continuous term of order sqrt(1+y). The geometric
weight sum of (1+m²)² is finite, and D has order y²,
giving the other direction of (11).
Thus relative entropy tending to zero is insufficient:
the *rescaled* information deficit per intrinsic
collision energy must remain bounded. This is a
proved equivalence to RH, not a new proof of its
boundedness. Our earlier unconditional relative
equidistribution estimate falls short of this scale.

## SHAI-7. Exact certificates and scope

The verifier uses the pinned SHCP/SHDO/SHAR/SHPC/SAAI
outward rational interval machinery to check, at small
actual rational complex heat times, the true-prime
M and D, their collision ratio, and actual positive
Gaussian pair-gap energies at several rational lambda,
with independent prime cutoffs and explicit all-pair
tails. It also verifies the Gaussian pair expansion in
two finite forms, a phase-shift negative control,
exact monotonic ordering and finite
phase-gap composition, selected rational saddle-window
and scale identities, and the actual Poisson-smoothed
Fourier variance at finite smoothing order with an
explicit geometric omitted-mode bound.

A phase-shift negative control uses the SAME actual
weights and frequencies but changes the distinguished
harmonic: W_shift(s)=W_a(s-1). It has W_shift(1)=M(a).
Its centered Gaussian mean has pair expansion (4) with
the extra phase exp(-i b(u_p²-u_q²)). The mean is real
nonnegative and <=J(a,lambda) by the triangle inequality
on the positive pair coefficients. Thus it obeys the
same polynomial mean bound at lambda>=exp(1/(8a))
while the designated point has quadratic-exponential
growth from (2). In particular even the actual
collision scale and a small averaged absolute energy
cannot certify a designated point absent additional
phase-sensitive transfer. This is an auxiliary control,
NOT the original distinguished Gaussian phase, and not
a counterexample to RH.

No numerical quadrature over gigantic Gaussian harmonic
windows, numerical evaluation of unknown zeros, or
finite-data inference of the crossover is made.
The full matched upper/lower asymptotic and entropy
arguments are analytic proofs. The Poisson bound is
tested as an identity and interval enclosure; its
infinite-scale boundedness criterion is not verified.

## SHAI-8. Assessment of the remaining obstruction

There is now a genuine absolute information reference
scale and a sharp exponential resolution threshold for
centered phase-preserving Gaussian harmonic averaging.
The upper and lower bounds match on a quadratic-
exponential scale from actual prime arithmetic alone.
They show that this positive averaging method cannot
be extended to a pointwise bound via a modest averaging
window: it must average very widely even when RH holds,
because it includes the highly coherent zero harmonic.
This is a structural limitation of the observation,
not an independence or unprovability theorem about RH.

The precise remaining task is to bound the actual
distinguished ratio R_t or equivalently the rescaled
smoothed entropy A_r; neither harmonic mean energy
nor entropy near the ordinary uniform maximum supplies
that bound. No new foundational assumption, modified
frozen proof, or RH closure. **RH OPEN.**

Python 3.12.16 normal and optimized receipts agree byte for byte: 1,292
explicit checks (1,234 arithmetic/control checks, including 890 finite
Poisson denominator checks, and 58 pinned log-unit interval-domain
checks). The analytic crossover, asymptotic limits and distinguished
boundedness are not numerical estimates. Remote CI was not run.
