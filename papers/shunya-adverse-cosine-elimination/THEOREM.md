# SACE-1–4 — Śūnya adverse-cosine phase elimination

31 December 2026 IST · Author: Monty.

Direct continuation of [PR #476](https://github.com/Monty-Dabas/Publications/pull/476)
(SDPI) at head `cdf00ee32f24892dbc8a8dcb321e97ac35fec030`.
Pinned theorem, verifier and certificate blobs respectively:
`73c3d7a658b087a7112b6d31201a1b190be8d12d`,
`8cfe8728cf435c32c0ba4f5e99cc20097a63f767`,
`46bb6fd5728c49e73d5849eb353d9ec1b61f17bc`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.
No added assumptions, numerical zero height or replacement source.

**Result.** Reflection-pair cancellation in the actual completed
prime–Gamma Poisson readout gives a local source witness in any FIXED
ordinate radius L>1/2 at all sufficiently large heights (SDPI: L>1).
Within an explicit unbounded fine-scale sector, adverse cosine
contributions ARE allowed; their total negative weight is nevertheless
too small to reverse the positive core if the local displacements
are sufficiently small. Concretely, log R>=2^41, m=R²,
0<b<=m/(256 log m):

    K_b(m)<=0 ==> exists actual zero rho with
        |gamma-R|<13/16 and |beta-1/2|>5b/(4m).

SDPI previously gave radius 3/2 and displacement b/(2m) in a
broader sector and at a lower sufficient height threshold.
The parametric radius approaches 1/sqrt(2) from above and
displacement coefficient approaches pi/2 from below.
These are unconditional NECESSARY conditions on any nonpositive
point (and so any negative minimum), not a proof that no such zero
exists. Large-displacement configurations and RH remain OPEN.

## Source and notation

Retain exactly SDPI-1 and the actual joint contour identity

    J(s)=xi'(s)/xi(s)
        =1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    P_sigma(R)=Re J(sigma+iR)
        =sum_rho (sigma-beta)/[(sigma-beta)^2+(R-gamma)^2],
    sqrt(4pi b) K_b(m)=sum_mu nu exp[-(m-mu)^2/(4b)].

Here rho=beta+i gamma runs over the entire actual divisor in the
Poisson readout; the latter Gaussian identity uses the inherited
folded marks mu=(gamma-i delta)^2=c+id, gamma>0,
delta=beta-1/2, c=gamma²-delta², d=-2 gamma delta.
Inherited bounds: c>=0, |delta|<1/2, d²<=c+1/4,
sum_mu nu/(1+c)<32. All sums are counted with multiplicity.
Conjugate marks make the Gaussian sum real; its real terms are

    w(a,d)=exp[(d²-a²)/(4b)] cos(ad/(2b)), a=c-m.

The symmetry rho -> 1-conjugate(rho) preserves ordinate and
multiplicity. This follows from the functional equation and
conjugation of xi, not from RH. No separate prime or Gamma
positivity assertion is used.

## SACE-1. Paired exterior cancellation at radius L>1/2

Put a=sigma-1/2>1/2, x=R-gamma, Delta=beta-1/2,
u=a-Delta, v=a+Delta. The reflection-pair Poisson kernel is

    G(a,Delta,x)=u/(u²+x²)+v/(v²+x²).

Use pairs with their common multiplicity; an on-line zero has the
half-pair kernel G/2 and its own multiplicity. In particular, no
assumed pairing between unequal ordinates and no deletion of
off-line zeros occurs. Differentiate with respect to a. Then

    dG/da = N/[(x²+u²)^2 (x²+v²)^2],
    N=(x²-u²)(x²+v²)^2+(x²-v²)(x²+u²)^2.

For p=x²-a², expansion gives the exact identity

    N=2p³+(8a²+2Delta²)p²
      +(8a⁴+24a²Delta²-2Delta⁴)p
      +2Delta²(12a⁴-Delta⁴).

All coefficients are nonnegative for |Delta|<a. Thus in the
exterior |x|>=a the derivative is nonnegative even when the
individual unpaired derivatives have different signs.

Fix ANY L>1/2. Choose 1/2<a1<a2<min(L,3/2), h=a2-a1.
For |x|>=L and a in [a1,a2], the numerator is >=2p³,
p>=x²(1-a2²/L²), and the denominator is
<=x^8[1+(a2+1/2)^2/L²]^4. In particular,

    dG/da >= C_*/x²,
    C_* = 2(1-a2²/L²)^3/[1+(a2+1/2)^2/L²]^4 >0.

Also G(a2,Delta,x)<=2a2/x². Choose 0<lambda<1 with

    2a2(1-lambda)<=h C_*/2.

The mean value integral now gives

    G(a1,Delta,x)-lambda G(a2,Delta,x)
      <= -h C_*/(2x²)<0        (|x|>=L).                (1)

This works for every actual reflected pair, including half pairs.
Apply (1) to the actual arithmetic difference

    D(R)=P_(a1+1/2)(R)-lambda P_(a2+1/2)(R).

As in SDPI-1, writing sigma_i=a_i+1/2 and
C_sigma=(sigma-1)^-2+(sigma-1)^-1, for R>=2 we have

    P_sigma(R)>=log R/2-(4+C_sigma),
    P_sigma(R)<=log R/2+3+1/sigma+1/(sigma-1)+C_sigma.

These bounds use the actual Dirichlet series for zeta'/zeta
and reciprocal series for digamma, not a zero-distribution
postulate. Therefore eventually D(R)>=(1-lambda)log R/4.
Every exterior pair contributes negatively. Each local zero
contributes at most 1/(sigma1-1) to D (the term subtracted is
nonnegative). Hence, unconditionally,

    # {rho: |gamma-R|<L}
      >= (sigma1-1)(1-lambda)log R/4.                    (2)

The radius 1/2 is approached but never used as a limiting filter.

Concrete parameters:

    L=9/16, a1=33/64, a2=17/32,
    sigma1=65/64, sigma2=33/32, lambda=1-2^-25,
    C_*=343000/49213429281.

All inequalities in (1) hold by rational comparison.
The lower-bound constant for P_sigma1 equals 4164; the
upper-bound constant for P_sigma2 is <1092. For log R>=2^41,
(1-lambda)log R/4>=2^14>4164+1092. Thus (2) implies

    # {rho: |gamma-R|<9/16} >= 2^-33 log R.            (3)

This is an actual arithmetic local witness at every sufficiently
large location, not an assertion that these zeros lie on the line.

## SACE-2. Adverse-phase penalty and exact positive-core budget

For a Gaussian mark, write x=|ad|/(2b). If d=0 there is no
negative part. If d!=0 and cos x<0 then x>pi/2. With
v=x-pi/2>=0, (-cos x)_+ <= min(1,v) and
x²>=pi²/4+pi v. Using max_(v>=0) v exp(-qv)=1/(e q)
for q>0 gives the universal termwise penalty

    (-w(a,d))_+
      <= exp[d²/(4b)-pi² b/(4d²)]
         min(1,d²/(e pi b)).                            (4)

This includes all adverse phase bands, not only the first.
It does NOT assert that this bound is small for arbitrary d.
For the quantitative theorem below we use a separate coupled
spatial-phase exponent gap relative to an actual positive core;
it is crucial not to discard the factor exp(d²/(4b)).

Fix m=R², log R>=2^41, 0<b<=m/(256 log m),
L=9/16, M=13/16, C=5/4. For contradiction to the announced
necessary condition suppose every actual zero with
|gamma-R|<M satisfies |delta|<=Cb/m. This is the negation of
the consequent, solely for the particular (m,b), not an added
global hypothesis. Then on this local window,

    |d|<=2Cb(R+M)/m <= (13/5)b/R,                       (5)

where R>=128. In the smaller window |gamma-R|<L,

    |a| <= B0=2LR+L²+1/4 <= (23/20)R,
    |ad|/(2b) <=299/200<3/2.

Since cos(3/2)>=1-(3/2)^2/2!+(3/2)^4/4!-(3/2)^6/6!>1/16,
and cos decreases in [0,3/2], any mark in the core has
positive real contribution >W0/16 where

    W0=exp[-B0²/(4b)].

By (3) there is at least one actual mark in the core.
The remaining local window M need NOT have nonnegative
cosines. An adverse term there has |ad|/(2b)>pi/2, so using
(5) and pi>78/25,

    |a|>pi b/|d| >= (5pi/13)R > (6/5)R.

Since b<=m/32, d² <= (169/25)b²/m <= (169/25600)m.
Consequently each local adverse term satisfies the uniform gap

    a²-d²-B0² >
       [36/25-529/400-169/25600]m > m/16.              (6)

In particular, (-w)_+ <= W0 exp[-m/(64b)]. There can be many
such terms, but their total multiplicity is bounded from the
actual folded divisor budget: c<=(R+M)^2<=4m implies

    sum_local nu < 32(1+4m)<=160m.

Thus the entire local adverse sum in units of W0 is bounded by

    T_ad <= 160m exp[-m/(64b)] <= 160/m³.               (7)

The last comparison follows directly from b<=m/(256 log m).
No sign assumption on the adverse outer-local terms was made.
This is the improvement over simply requiring every local
cosine to be positive.

## SACE-3. Remote cancellation and strict sign exclusion

Take kappa=1/8, and reuse the SDPI-2 completed-square argument,
now with L=9/16 and M=13/16:

    A0=2MR-M²-(1+kappa)/2-1/4,
    B0=2LR+L²+1/4.

For any remote folded mark (|gamma-R|>=M), gamma>0 and
|delta|<1/2 imply
|c-m-(1+kappa)/2|>=A0. Since d²<=c+1/4,

    (c-m)²-d²-kappa c
      >= A0²-(1+kappa)m-(1+kappa)^2/4-1/4.

The quadratic A0²-B0²-(1+2kappa)m-(1+kappa)^2/4-1/4
equals R²/8-3103R/512+5249/4096. At R=128 its value
is 5216385/4096>0 and its derivative is positive.
Its leading coefficient is positive, so for all R>=128,

    (c-m)²-d²-B0² >= kappa(m+c).                       (8)

Using sum nu/(1+c)<32, and
(1+c) exp[-kappa c/(4b)] <= 1+4b/kappa, the absolute
remote mass in units of W0 is bounded by

    T_rem <= 32(1+32b) exp[-m/(32b)] <= 32/m³.          (9)

Indeed 1+32b<=m at these heights and exp[-m/(32b)]<=m^-8.
Combine the actual core witness with (7) and (9):

    sqrt(4pi b) K_b(m) / W0
       > 1/16 - 192/m³ > 1/32.                        (10)

Thus K_b(m)>W0/(32 sqrt(4pi b))>0, proving the announced
contrapositive. This excludes not simply positive-phase
configurations, but also all the adverse-phase configurations
that satisfy the specified local small-displacement envelope.
The threshold (5) is not established universally.

## SACE-4. Parameter limits, exact arithmetic contracts, and scope

Fix M>1/sqrt(2) and 0<C<pi/2. Choose L>1/2 sufficiently
close to 1/2 that L²<M²-1/4 and 2LC<pi/2; then L<M.
Apply SACE-1 to this fixed L. Choose kappa_r>0 with
4(M²-L²)>1+2kappa_r. The remote quadratic in SACE-3 has
strictly positive leading coefficient, giving (8) with
kappa_r for sufficiently large R.

Under the contradiction hypothesis |delta|<=Cb/m throughout
|gamma-R|<M, the core phases have magnitude <=2LC+o(1),
so a source witness has a fixed strictly positive cosine
margin. The same hypothesis gives |d|<=(2C+o(1))b/R.
Any adverse local phase implies
|a|>(pi/(2C)+o(1))R, whereas B0=(2L+o(1))R.
Because pi/(2C)>2L, the square gap is strictly positive.
For b<=m/log m, d²/m=O(1/log²m) uniformly in that b
sector and in the local marks. There is consequently a fixed
kappa_a>0 such that a²-d²-B0²>=kappa_a m for all sufficiently
large R and all local adverse marks. Choose

    0<b<=min(1,kappa_a/16,kappa_r/16) m/log m.

The total adverse and remote terms, normalized by W0, are
O(m^-3) using the same mass budget (the remote prefactor
is O(m)). The core margin exceeds the tails eventually.
Consequently for every such fixed M,C and all sufficiently
large R in this uniform fine-scale sector,

    K_b(R²)<=0 ==> exists actual zero satisfying
        |gamma-R|<M AND |beta-1/2|>Cb/R².

The sufficient height and b coefficient can depend on M,C.
For each fixed b>0 the sector includes all sufficiently
large locations. Neither limiting endpoint is asserted.

**Exact Python controls.** The accompanying verifier pins all
three SDPI source blobs, uses Fraction/directed interval
arithmetic, checks the paired derivative and rational
budgets and tests the actual J difference at round ordinates
14,21,25,30,32,64,128 by two independently truncated
Euler–Maclaurin/digamma enclosures. Positive filter values
certify local source existence via (1); nonpositive values
provide no conclusion. These finite checks do not evaluate
the high-height Gaussian positivity statement. The exact intervals are
positive at 14, 21, 25, 30 and negative at 32, 64, 128. The 414
checks pass under normal and optimized Python with byte-identical
receipts. Remote CI is not claimed. The synthetic
adverse cosine at phase 13/8 verifies that the algebraic
penalty can be applied with a genuinely negative cosine;
it is NOT evidence of an actual off-line zero. The continuous
theorems are proved above, not inferred from the sample grid.

**Remaining obstruction.** SACE cannot exclude local marks
whose displacement exceeds Cb/m. The factor exp(d²/(4b))
can outgrow the adverse-phase suppression in (4). Neither
(1) nor (2) proves that the actual local zeros have small
displacement; assuming this globally would be circular.
We have not established global positivity at fixed fine
resolution, nor ruled out arbitrary adverse cosine minima.
The next attack must couple the actual signed phase and its
displacement amplification above this threshold, rather
than infer positivity from finite contracts or freeze a new
definition of Śūnya. RH remains open.
