# SDAC-1–5 — Śūnya displacement–amplification cancellation

1 January 2027 IST · Author: Monty.

Direct continuation of [SACE, PR #477](https://github.com/Monty-Dabas/Publications/pull/477)
at head `ba7700179577c6f1ffce6a455470c5f35d3569cd`.
Pinned theorem, verifier, certificate blobs:
`66a53a4dc29aa243d36aa91766881c5647a7803a`,
`69919ecdf45434459aa66c92ac5db90516427747`,
`f0a90105cb75d17452d997eb2314e3e714cf4971`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.
No new assumptions, zero-height imports, or source replacement.

**Results.** A self-contained classical zero-free-region argument
using the ACTUAL Euler product and completed Gamma derivative
excludes the most displaced strip-edge marks and multiple
extreme-edge marks in a short window. It enables a new direct
local descent of the ORIGINAL joint prime–Gamma contour into
Re s<1, without crossing any actual pole. The resulting signed
contour and independent full adverse-Gaussian mass bound
both save an exponential factor of order exp(-c m/(b log m))
against the strip-only extremal amplification. In the explicit
unbounded sector b<=m/(1024 log²m), the relative signed-kernel
bound is at most m^-5 and the relative adverse mass at most
m^-13, in units of exp[(m+1/2)/(4b)]. These are relative to a
potentially enormous envelope, NOT absolute positivity
margins. The SACE necessary condition now also has an actual
upper displacement bound. Interior off-line configurations
remain unexcluded. Global fixed-fine sign and RH remain OPEN.

## 0. Actual signed source

Retain SDPI/SACE and the original identities

    J(s)=xi'(s)/xi(s)=A(s)+zeta'(s)/zeta(s),
    A(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2,
    P_sigma(t)=Re J(sigma+it)
        =sum_rho (sigma-beta)/[(sigma-beta)^2+(t-gamma)^2],
    K_b(m)=(p_b/2) integral_(R+i sigma')
                   exp[-(m-z²)^2/(4b)] J(1/2-iz) dz,
    p_b=1/(pi sqrt(4pi b)), sigma'>1/2,
    sqrt(4pi b) K_b(m)=sum_mu nu exp[-(m-mu)^2/(4b)].

The folded marks mu=(gamma-i delta)^2=c+id, gamma>0,
delta=beta-1/2, c=gamma²-delta², d=-2 gamma delta, obey

    c>=0, |delta|<1/2, d²<=c+1/4, sum_mu nu/(1+c)<32.

All marks and zeros are actual, counted with multiplicity.
By reflection/conjugation the last sum is real; its real terms
are w(a,d)=exp[(d²-a²)/(4b)] cos(ad/(2b)), a=c-m.

## SDAC-1. Arithmetic exclusion of extreme displacement

Write D_sigma(t)=-Re zeta'/zeta(sigma+it), sigma>1. The
absolutely convergent Dirichlet series has terms
Lambda(n)n^-sigma cos(t log n). The exact identity

    3+4cos theta+cos(2theta)=2(1+cos theta)^2>=0

gives, on the ACTUAL Euler product,

    0<=3D_sigma(0)+4D_sigma(t)+D_sigma(2t)
      =3Re A(sigma)+4Re A(sigma+it)+Re A(sigma+2it)
       -3P_sigma(0)-4P_sigma(t)-P_sigma(2t).             (1)

All P terms are nonnegative by the source identity on sigma>1.
This uses the arithmetic prime and Gamma terms jointly;
it imposes a real constraint on possible actual displacements.

For 1<sigma<=2 put eta=sigma-1. On the real axis,
psi(sigma/2)<=psi(1)<=0 by the reciprocal series, so
Re A(sigma)<=1/eta+1. For t>=2, compare psi(sigma/2+it/2)
to psi(1+it/2) using the same reciprocal-series estimates as
SDPI-1:

    |psi(sigma/2+it/2)-psi(1+it/2)|<=3,
    Re psi(1+it/2)<=(1/2)log(1+t²/4)+1.

Each rational real part is <=1/(2t) since
x/(x²+t²)<=1/(2t). Therefore
Re A(sigma+it)<=log(t)/2+5/2
(use 1+t²/4<=t² and -log(pi)/2<0).
The same bound at 2t yields from (1),

    4P_sigma(t)<=3/eta+(5/2)log t+16.                   (2)

For T=log t>=16 choose sigma=1+1/(8T). Then
4P_sigma(t)<=(55/2)T, or P_sigma(t)<=(55/8)T.

If an actual zero has ordinate t, its summand is
1/(sigma-beta). Applying (2) to this term proves

    1-beta >= (8/55-1/8)/log t = 9/(440 log t)
             > k/log t,       k=1/50.

Reflection gives the corresponding left-edge bound.
For every actual zero at |gamma|>=exp(16),

    |beta-1/2| <= 1/2-k/log |gamma|.                   (3)

This is an explicit classical de la Vallee Poussin type
zero-free estimate derived here from the inherited actual
source; it is not a new proof of RH or a claimed novel
classical zero-free-region theorem. We have made no
assumption about zeros in the remaining interior strip.

**A local extreme-edge cluster exclusion.** With the same t,
sigma and T, suppose beta>=1-1/(16T) and
|gamma-t|<=1/(8T). Write u=T(sigma-beta) in [1/8,3/16],
x=T(t-gamma), |x|<=1/8. Then u/(u²+x²) decreases with u
when u>=|x|, and decreases with |x|, so each such zero
contributes at least (48/13)T to P_sigma(t).
But 2*(48/13)>55/8. Consequently the window

    |gamma-t|<=1/(8 log t), beta>=1-1/(16 log t)

contains at most ONE right-edge zero, with multiplicity.
By reflection the corresponding left window has at most one.
Thus even a multiple cluster of near-extremal displacements
in this small window is arithmetically forbidden. This
constraint does not exclude a single interior pair.

## SDAC-2. Actual joint contour descent

Let R=sqrt(m), log R>=18, ell=log(4R), and set

    h=k/(2 ell)=1/(100 ell), y*=1/2-h.

For |t| in [R/2,2R], 1-h<=sigma<=3/2 and
any actual zero with R/4<=|gamma|<=4R, (3) applies since
log(R/4)>16. It gives beta<=1-2h, hence
|sigma+it-rho|>=h. All other zeros have
|t-gamma|>=R/4 (including the opposite ordinate where
applicable), so again |sigma+it-rho|>=h.
No poles of J occur in the two corresponding rectangles.

We also need an actual uniform analytic bound, not merely a
pointwise pole exclusion. From the pinned logarithmic
derivative product (SANM-1), differences are absolutely
summable, and for s=sigma+it,

    J(s)-J(2+it)
      =(2-sigma) sum_rho 1/[(s-rho)(2+it-rho)].

Using |2+it-rho|<=|s-rho|+2 and the lower bound h,
the modulus of this difference is <=
2(1+2/h) P_2(t), since 2-beta>=1.
By SANM-1, P_2(t)<=log(2+|t|)/2+4<=ell.
For completeness, the elementary bound
|Im psi(1+iu)|<=pi/2<2 follows by comparing
sum_(n>=1) |u|/(n²+u²) with its integral from zero
(and u=0 gives zero). Combining this with the real
digamma estimate and the absolute Euler derivative bound
at sigma=2 gives |J(2+it)|<=log(2+|t|)/2+6<=2ell.
We obtain

    |J(s)| <=4(1+1/h) ell <=404 ell².                   (4)

Start from the EXACT original contour Im z=1. On the
positive-ordinate and negative-ordinate sections
R/2<=|Re z|<=2R, descend to Im z=y*, joining the endpoints
with vertical segments. For s=1/2-iz the descended
horizontal segments are on Re s=1-h<1, within the
pole-free rectangles above. Cauchy's theorem proves
the new contour equals the original integral exactly;
there are NO residue terms or assumed small displacements.
Outside those sections the contour is unchanged.
This is a genuine deformation of the signed prime–Gamma
contour; the Dirichlet series is NOT used below Re s=1.

For z=x+iy, u=x², the exact modulus exponent is

    4b log|exp[-(m-z²)^2/(4b)]|
       = F_y(u) = 4uy²-(m-u+y²)^2
       = 4my²+8y^4-(u-m-3y²)^2.                       (5)

On the new horizontal pieces, use (4) and (5). Their total
length is 3R, so the integral modulus is bounded by

    1212 R ell² exp[(4my*²+8y*^4)/(4b)].

For u<=m/4 or u>=4m, y in [y*,1], and m>=16,

    |m-u+y²| >= (m+u)/2,
    4u <= (m+u)^2/8,
    F_y(u) <= -(m+u)^2/8 <= -(m²+u²)/8.

This bounds the summed vertical segments (length <=4)
by 1616 ell² exp[-m²/(32b)]. On the exterior real-coordinate
sections (Im z=1), the fixed Re s=3/2 arithmetic bound
|J(3/2-ix)|<=log(2+|x|)/2+13<=16+|x| holds directly
from the Euler derivative bound 6, rational terms and
the same digamma comparisons. With U=(32b)^(1/4),

    integral_R (16+|x|) exp[-x^4/(32b)] dx
          <=64U+4U².

For example scale by U, split at 1, and bound
exp(-v^4)<=exp(-v) for v>=1, so the two one-sided
integrals of exp(-v^4) and v exp(-v^4) are <=2.
Consequently for ALL b>0 in the stated height range,

    sqrt(4pi b)|K_b(m)| <= (1/(2pi))[
      1212 R ell² exp[(4my*²+8y*^4)/(4b)]
      +(1616 ell²+64U+4U²) exp[-m²/(32b)] ].            (6)

Here the integral deformation, including all vertical and
exterior terms, is essential: simply substituting a
contour below Re s=1 in the prior truncated formula would
not justify (6). No prime/Gamma sign separation is asserted.

Because 0<h<1/4, 4y*²<=1-3h and 8y*^4<=1/2.
Hence the dominant strip-only exponent m+1/2 loses
at least 3hm=3m/(100 ell). This is an actual arithmetic
exponential saving, unbounded for fixed b as m grows.
The remaining magnitude can still grow exponentially.

## SDAC-3. Full adverse mass bound, independently of phase

The same prime–Gamma edge estimate controls the entire
actual folded divisor, without replacing it by a positive
real spectral model. Put q=(1-4h)^2. For c in [m/2,2m],
the corresponding gamma is in [R/4,4R]. By (3),

    d²=4gamma² delta² <= q(c+1/4).

Therefore with a=c-m we have the exact completion

    d²-a² <= q(m+1/4)+q²/4-(c-m-q/2)^2.               (7)

Recall the SACE adverse weight (-w(a,d))_+; it is always
<=exp[(d²-a²)/(4b)] irrespective of the phase, including
all large displacements. The bound (7) and the actual mass
budget give the local adverse mass at most

    32(1+m+q/2+sqrt(2b)) exp[(q(m+1/4)+q²/4)/(4b)].

Indeed (1+c)<=1+m+q/2+|c-m-q/2| and
sup_(x>=0) x exp[-x²/(4b)]<=sqrt(2b).
For c outside [m/2,2m] use instead the inherited strip
d²<=c+1/4. Since |c-m-1/2|>=m/2 for m>=1,

    d²-a² <= m+1/2-m²/8-(c-m-1/2)^2/2.

An analogous weighted supremum is <=1+m+1/2+2sqrt(b).
Thus the total adverse mass, all local and remote marks, is

    N_b(m):=sum_mu nu (-w(c-m,d))_+
       <=32(1+m+q/2+sqrt(2b)) exp[(q(m+1/4)+q²/4)/(4b)]
        +32(1+m+1/2+2sqrt(b))
                          exp[(m+1/2-m²/8)/(4b)].       (8)

This bound does not assume every cosine is nonnegative.
The exponent in its first term obeys
q(m+1/4)+q²/4<=m+1/2-(1-q)m<=m+1/2-6hm
since 1-q=8h-16h²>=6h for h<=1/8.
The second, spatial-tail term is smaller in exponent.

For every fixed b>0, compared to the maximal strip-only
exponent exp[(m+1/2)/(4b)], both (6) and (8) therefore
decay by exp[-Omega(m/(b log m))], up to polynomial
prefactors. This directly removes the extreme allowed
displacement amplification. The positive core in SACE,
however, is not of this magnitude.

## SDAC-4. Explicit fine-sector saving and strengthened gate

Keep log R>=18 and additionally take

    0<b<=m/(1024 (log m)^2).

Write E=exp[(m+1/2)/(4b)] for the strip-only envelope, a
strictly positive normalization of magnitudes, not K_b.
Since ell<=log m and h=1/(100 ell),

    3hm/(4b)>7 log m,     6hm/(4b)>15 log m.

For clarity, all prefactors can be absorbed into m².
For log R>=18, ell²<=R: with v=log R>=18,
(v+2)^2<=exp(v), verified at v=18 (e.g. use the
positive fourth term in the exponential series), then
by differentiation of exp(v)/(v+2)^2. In particular
1212 R ell²+1616 ell²+64U+4U²<=2896m<=m² since
U<=m^(1/4), m>=2896. Similarly each prefactor inside
32(...) in (8) is <=128m, so their sum <=256m<=m².
The remote exponent in (8) is also <=m+1/2-6hm.
The remote exponent in (6) is negative and hence no
larger than m+1/2-3hm. It follows uniformly that

    sqrt(4pi b)|K_b(m)|/E <= m^-5,
    N_b(m)/E <= m^-13.                                 (9)

No limit b->0 was interchanged with an infinite prime series.
These are explicit relative exponential suppression statements
on an unbounded fine-resolution sector. The factor E still
grows extremely fast; (9) cannot be compared to an actual
positive-core lower bound without additional control.

Finally in SACE's original sector log R>=2^41,
0<b<=m/(256 log m), combine its proved necessary condition
with (3) for the actual witness gamma>R-13/16:

    K_b(m)<=0 ==> exists actual zero satisfying
      |gamma-R|<13/16,
      5b/(4m)<|beta-1/2|<=1/2-k/log gamma
                            <=1/2-k/log(4R).           (10)

The edge part of the obstruction has been excluded, and the
two-sided remaining displacement band is now proved from
arithmetic. The upper bound approaches 1/2, not 0.

## SDAC-5. Certificates, negative control and remaining obstruction

The exact verifier pins all three parent source blobs and
checks algebraic exponent identities, rational constants,
edge multiplicity and contour geometry. It evaluates (1)
on the actual Euler–Maclaurin continued zeta logarithmic
derivative and digamma at sigma=65/64, t=14,21,32,64 using
two separate truncations N=M=128 and N=M=144. All four
contract intersections for the signed prime budget are
strictly positive; the independently formed Gamma-minus-J
budget gives overlapping intervals. In addition it evaluates
the ACTUAL J on Re s=255/256 at these same ordinates,
with two overlapping complex interval boxes at each.

The latter are finite POINT checks, not whole-rectangle
zero-free certificates and not evaluations at exp(18).
For 0<a<1 the verifier independently extends the inherited
Euler–Maclaurin remainder: the periodic Bernoulli bound
4/6^q for |B_q|/q!, q=2p, and integrals of x^(-a-q)
and x^(-a-q) log x give the same remainder expression as
SJPG with N^(-q) enlarged by N, since
N^(1-a-q)<=N^(1-q). The derivative bound uses the product
rule and the same integrated logarithm. Both zeta and its
derivative are enclosed before division; the modulus of
zeta is certified nonzero at each sample. The digamma
evaluation is the pinned exact shifted reciprocal
Euler–Maclaurin series. No below-one Euler product is
used. The 1,021 exact checks pass under Python 3.12.16 in normal
and optimized modes with byte-identical JSON receipts. Remote CI
is not claimed. These checks support the arithmetic and algebra;
the high-height results are the analytic proofs above.

**Negative control.** At arbitrarily large synthetic gamma,
delta=1/4 passes (3), although no such actual zero has been
asserted. Put c=gamma²-delta², d=-2gamma delta, and choose
m=c-4b/d. Then ad/(2b)=2 with cos 2<0, while the modulus
factor is exp[d²/(4b)-4b/d²]. For fixed b it grows without
bound as gamma grows, and it satisfies the proved edge gate.
This single-term control explains why the extreme-edge
exclusion and relative envelopes cannot exclude every
interior adverse phase. It is NOT a counterexample from
the actual zeta divisor.

The remaining task is to derive an arithmetic interior
displacement restriction or a signed prime–Gamma cancellation
of this residual amplification relative to an actual positive
core. Neither an unsigned estimate nor an extrapolation of
finite certificates proves that. No claim of global fixed-fine
positivity, arbitrary negative-minimum exclusion, or RH.
