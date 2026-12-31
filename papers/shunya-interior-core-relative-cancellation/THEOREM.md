# SICR-1–4 — Śūnya interior displacement–core relative cancellation

1 January 2027 IST · Author: Monty.

Direct continuation of [SDAC, PR #478](https://github.com/Monty-Dabas/Publications/pull/478)
at head `998d47caa2581e821cc7029d475b0655b7323d1a`.
Pinned theorem, verifier and certificate blobs, respectively:
`7bfdf79231f38dc8f6c03658e81934c76412a3d4`,
`d7df83e2f3f1c17d4d3bb1a09db2684a7d87c988`,
`f703edc13bd2cc059b188a61d1aebf51771b5979`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.
No new assumptions, imported zero height, or replacement divisor.

**Result.** At each fixed fine b>0, every sufficiently high
location R has an actual strictly positive K_b point within
folded distance O_b(R log R) of m=R², equivalently an ordinate
distance O_b(log R). The proof compares the ACTUAL signed
prime–Gamma residues after a COMPACT positive test against
a positive reference constructed from an actual arithmetic
source count, rather than the huge strip-only amplification
envelope of SDAC-4. A dyadic family of uniform convolutions
cancels interior-displacement amplification even at all
allowed displacements, for this compact test. It is not a
Gaussian heat coarsening or an unbounded-tail transfer.
An explicit uniform parameter sector is given below.
Consequently a nonpositive island cannot cover this entire
window. Narrower islands and pointwise sign remain open;
the use of a compact test is essential. RH remains OPEN.

## Source and scope

Retain the pinned actual prime–Gamma identities

    J(s)=xi'(s)/xi(s)
        =1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    P_2(t)=Re J(2+it)
        =sum_rho (2-beta)/[(2-beta)^2+(t-gamma)^2],
    K_b(y)=sum_mu nu G_b(y-mu),
    G_b(z)=exp[-z²/(4b)]/sqrt(4pi b),
    mu=(gamma-i delta)^2=c+id, gamma>0, delta=beta-1/2,
    c>=0, |delta|<1/2, d²<=c+1/4, sum_mu nu/(1+c)<32.

The last formula for K_b is the exact residue evaluation of
the inherited ORIGINAL joint contour, not a modified kernel.
All marks correspond to actual zeros. Pair conjugacy makes
K_b(y) real, but does not imply positive real Gaussian terms.

We need two actual zero-count bounds from SANM-1–2 obtained
directly from the completed prime–Gamma derivative on Re s=2:

    # {rho: |gamma-v|<=1} <= (5/4)log(2+|v|)+10,       (1)
    # {rho: |gamma-v|<65} > log v/16  (log v>=16).      (2)

For context, (1) follows since every such Poisson term is
>=2/5 and P_2(v)<=log(2+|v|)/2+4. In (2) the source
P_2(v)>=log v/2-4 and the exterior shell bound from (1)
leave >log v/16 of positive Poisson mass at distance <65;
each term is <=1. Neither bound requires that the zeros
are on the critical line. They count with multiplicity
and include both signs of gamma; the high windows below
are entirely at positive ordinates. These inherited
arithmetic facts, not a hypothetical uniformly spaced
real spectrum, will provide the positive reference.

## SICR-1. Compact positive multiscale test

Let m=R², log R>=18, and 0<b<=m/log m. Set

    M=2^14, A=M R,
    J0 = least nonnegative integer with 2^(J0+2)>=2 A²/b,
    n_j=16*2^j, a_j=A/2^j   (j=0,...,J0),
    S=sum_j n_j a_j=16 A(J0+1), W=2S,
    H=W/R.

Require W<=m/4 (so H<=R/4). These are explicit
parameters of a test, not hypotheses on the divisor.
For each fixed b>0, W=O_b(R log R) and all of these
conditions hold for every sufficiently large R.

Denote by U_a the probability density (2a)^-1 on [-a,a]
and zero outside. Form real, nonnegative, compact densities

    psi = convolution_(j=0,...,J0) U_(a_j)^( * n_j ),
    phi = U_W * psi.

They are even, have total mass 1, and psi is supported on
[-S,S], phi on [-W-S,W+S]=[-3W/2,3W/2].
Every n_j is an integer (the construction is finite).
There is no computational need to expand the enormous
convolution. Moreover phi(x)=1/(2W) for |x|<=W-S=W/2,
since all of psi then fits inside the broad uniform factor.

In the Fourier convention hat f(omega)=integral f(x)
exp(-i omega x)dx, the transform of U_a is sinc(a omega)
with sinc(0)=1. Products give

    hat phi(omega)=sinc(W omega) prod_j sinc(a_j omega)^n_j.
    |hat phi(omega)|<=1/(W |omega|)  (omega!=0).

Write lambda=A |omega|. For 2<=lambda<2^(J0+2), select
the unique j with 2^(j+1)<=lambda<2^(j+2).
Then 2<=a_j|omega|<4, so
|sinc(a_j omega)|<=1/2. Because log 2>1/2 and
n_j=16*2^j, this single factor contributes at most

    2^(-n_j) <= exp[-8*2^j] <= exp[-2 lambda].

All other uniform factors have modulus at most 1.
For lambda>=2^(J0+2), instead use b omega²>=2A|omega|
by choice of J0. At all frequencies lambda>=2,

    exp(-b omega²) |hat psi(omega)|
        <= exp(-2A |omega|).                           (3)

For lambda<2 the left side is at most 1.
This is a finite, exact compact-filter construction,
not an assumed band limit or a claim that the signed
arithmetic has a bounded frequency spectrum.

## SICR-2. Uniform interior phase and amplification cancellation

Put F(z)=(G_b*phi)(z), an entire function of z by the
compact support of phi and the entire Gaussian.
It is a real nonnegative function on the real axis.
The absolutely convergent Gaussian Fourier identity,
extended to complex z by holomorphy, yields

    F(z)=(1/(2pi)) integral_R exp(-b omega²)
                               hat phi(omega) exp(i omega z)domega.

The transform is real and even before the complex shift.
In particular, for arbitrary real a,d,

    Re F(a+id)-F(a)
      = (1/pi) integral_0^infinity exp(-b omega²) hat phi(omega)
                         cos(a omega)(cosh(d omega)-1)domega.

Here the damping in (3) is performed BEFORE bounding
the interior amplification cosh(d omega). For |d|<=2R,
use cosh u-1 <= u² exp(|u|)/2 (from the integral of
its second derivative), the broad sinc estimate, and
lambda=A omega. We get uniformly in real a,

    |Re F(a+id)-F(a)|
       <= (2/(pi W M²)) [
           integral_0^2 lambda exp(2lambda/M)d lambda
          +integral_2^infinity lambda exp[-(2-2/M)lambda]d lambda
         ]
       <= 14/(pi W M²) < 5/(W M²).                      (4)

The first integral is <=6 since M>=4 and e<3; the second
is <=integral_0^infinity lambda exp(-lambda)d lambda=1.
No small-displacement premise occurs here. In particular
a mark with an extremely negative cosine in K_b itself
still satisfies (4) after applying the compact test.
This bounds the FULL combined Gaussian amplification
against a positive reference F(a), not against SDAC's
exponentially large envelope.

For |a|<=W/4 the positive real term has a lower bound.
Indeed W/4>=2sqrt(b) since W>=32R and b<=m.
On |x-a|<=2sqrt(b) we have |x|<=W/2, hence
phi(x)=1/(2W). The real Gaussian with variance 2b has
mass >=1/2 within distance 2sqrt(b) by Chebyshev's
inequality. Therefore

    F(a)>=1/(4W) for |a|<=W/4.                         (5)

Both the constant test plateau and actual compact
support are important; ordinary whole-line Gaussian
averaging would have large tails once it is paired
with the amplified fine kernel.

## SICR-3. Actual source and remote estimates, relative to the core

By compact support, the locally normally convergent
inherited Gaussian expansion can be integrated termwise.
Thus the ACTUAL signed arithmetic has the exact identity

    (phi*K_b)(m)
       =sum_mu nu F(m-mu)
       =sum_mu nu Re F(m-c-id).                         (6)

The last equality uses conjugacy. We do not identify
F(m-c) with the actual off-line residue; the error (4)
is what justifies comparing these after the compact test.

**Core count.** If |gamma-R|<=H/16, then using H<=R/4,

    |c-m|<=2R*(H/16)+(H/16)^2+1/4
          <= W/8+W/1024+W/16 < W/4.

Here W>=4 and |delta|<1/2. The ordinate interval
[R-H/16,R+H/16] has length H/8 and contains
floor(H/1040) disjoint open windows of radius 65.
The integer floor is >=H/2080 since H>=32M>=2080.
The centers v lie above R/2, so log v>=16 and
log v>=log R/2. By the actual prime–Gamma count (2),
their combined multiplicity is >H log R/66560.
Apply (5). The reference positive mass of just this
core is strictly greater than

    L_core = log R/(266240 R).                          (7)

**Local perturbation.** Call all marks with |c-m|<=2W
local. Since 2W<=m/2, we have d²<=c+1/4<=4m,
and |gamma-R|<= (2W+1/4)/R<=3H. To cover the
ordinate interval [R-3H,R+3H] use at most 8H unit-radius
intervals, with centers in [R-3H,R+3H+1] subset [0,2R].
From (1) each has multiplicity <=2 log R, since
log(2+2R)<=log R+2 and log R>=18. Thus

    N_local <=16H log R.

No phase or displacement restriction on any local mark
has been imposed. Using (4) for all local marks gives
their total deviation from the real positive reference as

    T_local <=16H log R * 5/(W M²)
             =80 log R/(R M²) < L_core/4.              (8)

Any local F(m-c) not counted in (7) is nonnegative and
can safely be discarded from the lower bound.

**Remote tail.** Let x=|c-m|>2W. The distance from c to
the support of the translated test is >=x-3W/2>=x/4.
Also d²<=c+1/4<=m+x+1/4. For W>=32R and x>=2W,
x²/32>=m+x+1/4, checked at x=64R then by monotonic
quadratic difference (R>=1). Thus

    |F(m-mu)| <= exp[-x²/(128b)]/sqrt(4pi b).

Splitting the exponent into two equal parts, one
<=exp[-W²/(64b)], and using the actual budget
sum nu/(1+c)<32 with 1+c<=1+m+x, gives

    T_remote <=32(1+m+16sqrt(b)) exp[-W²/(64b)]
                                  /sqrt(4pi b).

Indeed sup_(x>=0) x exp[-x²/(256b)] <=sqrt(128b)<16sqrt(b).
To ensure this estimate is uniform also as b->0, put
q=W²/(128b), and note b^(-1/2) exp(-q)<=12/W
because sqrt(q) exp(-q)<=1. Then

    T_remote <=32(12(1+m)/W+16) exp(-q)
              <=1280m exp(-q).

Since W>=32R and b<=m/log m, q>=8 log m. We obtain
T_remote<=1280/m^7 < L_core/4; the last inequality
holds already for R>=128 and log R>=18.

Combining (6)–(8) and the remote bound now proves

    (phi*K_b)(R²) > log R/(532480 R) >0.                 (9)

This is a strict signed positive margin relative to an
actual arithmetic source count, despite all allowable
local displacements. It holds at EVERY location in
the explicit parameter sector, not just along sampled
heights. The comparison has no exponential strip-envelope
factor. The reference uses the actual folded real
coordinates, not a presumed real divisor.

## SICR-4. Actual fine-sign consequence and limits

Since phi is a nonnegative probability density supported
on [-3W/2,3W/2], (9) implies at least one actual fine point

    |y-R²|<=3W/2,    K_b(y)>log R/(532480 R).

The b is the ORIGINAL b, not a larger scale. Since
W<=m/4, such y is positive, and

    |sqrt(y)-R|<=3W/(2R)=48 M(J0+1).

For every fixed b>0, J0=O_b(log R). Hence every sufficiently
high ordinate has a positive fine point at distance
O_b(log R), with a certified lower bound. Compared with
the O_b(m) folded-location transfer windows in SLCD-2,
this reduces the sufficient localization scale to
O_b(sqrt(m) log m). Constants here are deliberately
conservative (M=16384 and W/R at least 524288);
no small-window numerical claim is being made.

A connected nonpositive island at fixed b cannot contain
one whole compact window in (9). This is an exact exclusion
of long nonpositive configurations. It is stronger than
existence in an unspecified far-away Gaussian tail.
No claim is made about narrow islands or K_b(m) itself:
the compact positive average does NOT imply its center
is positive. We have not cancelled individual residue
phases pointwise. The next target is to shrink the
compact-test localization while retaining the relative
margin, or prove that an arbitrary interior negative
minimum contradicts the signed arithmetic.

**Exact certificates.** The verifier pins SDAC's source,
checks the rational damping/support/relative-tail constants
for representative exact parameters without expanding
the enormous convolution, and checks new actual P_2
intervals at t=37,52,76,92 with two separate Euler–Maclaurin
and digamma truncations. These finite arithmetic contracts
certify the inherited pointwise count-driver envelope at
the stated sample points only. They do not numerically
evaluate (9) at its high-height threshold or infer the
continuous proof from samples. All 1,353 exact checks pass in Python 3.12.16 in normal
and optimized modes with byte-identical receipts. Remote CI is
not claimed. The theorem rests on the
analytic compact-kernel and actual count estimates above.
The synthetic negative cosine control confirms that we
do not assume nonnegative phases. RH remains open.
