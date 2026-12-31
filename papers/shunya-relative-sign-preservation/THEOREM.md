# SRSP-1–7 — Śūnya relative sign preservation at vanishing arithmetic margins

31 December 2026 IST · Author: Monty.

Direct continuation of [SLUC, PR #471](https://github.com/Monty-Dabas/Publications/pull/471)
at head `815b1bd73c32dca182bd50055d3a13695c4547b5`,
theorem blob `a85cf1e808dcd22b0d5547961ec61fea6e99185d`,
verifier blob `5acb91d6c9357335e0109d3c066b4e7ed8093fd4`,
certificate blob `3ddacf4986bbf87f85ec12c6718fcaba06e780c5`.
The actual signed prime–Gamma kernel, frozen dynamic
complementary cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`),
and all previous proofs and certificate data remain unchanged.

**New result:** an exact arithmetic Gaussian scale-transfer
law, an explicit relative surplus bound for the fine-scale
signed kernel over location windows whose relative width
tends to zero, and hence *unconditional positive points and
nonempty positive intervals at fixed arbitrarily fine b>0
at unbounded locations.* This does not use the inherited
finite verified zero height to prove that existence result.
There is also a simultaneous shrinking-b family for which
one can prove such unbounded positive windows. It is an
existence theorem, not a pointwise global sign theorem.
New actual-arithmetic relative enclosures resolve extremely
small positive margins at b=1, m=212,214 by exact exponent
rescaling and coefficient-weighted digamma terms.
**RH OPEN.** No new foundational assumption.

## 0. Source and notation

Use the exact recentred kernel of SLUC-0, writing

    K_b(y)=K(0,b;y),
    K(t,b;xi)=exp(-t xi+bt²) K_b(xi-2bt),
    G_D(x)=exp(-x²/(4D))/sqrt(4pi D).

For b>0 the t=0 kernel is defined by the actual joint
arithmetic contour

    K_b(y)=(p_b/2) integral_(R+i sigma)
                    exp[-(y-z²)²/(4b)] J(1/2-iz) dz,
    p_b=1/(pi sqrt(4pi b)), sigma>1/2,

with J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+
zeta'(s)/zeta(s). The full pole, Gamma difference and
signed prime sum are included exactly as in SJPG-1.
As in the preceding proofs, the same actual kernel has
the folded divisor form

    K_b(y)=1/sqrt(4pi b) sum_mu nu exp[-(y-mu)²/(4b)],
    mu=c+id, c>0, d²<=c+1/4, sum nu/(1+c)<32.

This uses the inherited source-summability bound of SHDC/SHPC,
not a hypothesis on where the unknown folded marks lie.

## SRSP-1. Exact arithmetic scale transfer, before any sign assumption

For ALL b,D>0 and all real m,

    K_(b+D)(m)=integral_R G_D(m-y) K_b(y)dy.                (1)

This is the Gaussian semigroup at fixed recentred coordinate,
now proved directly on the original joint arithmetic contour.
For z complex, entire Gaussian integration gives

    integral_R G_D(m-y) exp[-(y-z²)²/(4b)]dy
        = sqrt(b/(b+D)) exp[-(m-z²)²/(4(b+D))].

Complete the square for real z² and extend by holomorphy
(the y integral converges normally on compact subsets
of the z² plane). For absolute Fubini on the shifted
line z=x+i sigma choose, for example, sigma=3/4.
Integrating over y the absolute Gaussian product gives

    sqrt(b/(b+D)) exp[(Im z²)²/(4b)
                           -(m-Re z²)²/(4(b+D))].

Here Im z²=2sigma x and Re z²=x²-sigma²; its negative
quartic dominates the positive quadratic as |x| tends
to infinity. Since SJPG-2 bounds |J| by a linear
function of |x| on this line, the iterated absolute
integral is finite. The prefactor identity
p_b sqrt(b/(b+D))=p_(b+D) proves (1).

In particular (1) combines the entire signed arithmetic
before averaging; it does not assume that the fine-
resolution kernel has a positive measure.

## SRSP-2. Location-uniform absolute envelope for the original fine kernel

For any b>0 and any real y,

    |K_b(y)| <= (32/sqrt(4pi b)) exp[(y+1/2)/(4b)]
                        [1+|y+1/2|+sqrt(2b)].             (2)

Proof. In the inherited folded representation, the
absolute factor is exp[(d²-(c-y)²)/(4b)]. The strip
bound d²<=c+1/4 and exact completion of the square give

    d²-(c-y)² <= y+1/2-(c-y-1/2)².

Write z=|c-y-1/2| and use 1+c<=1+|y+1/2|+z.
The maximum of z exp(-z²/(4b)) is
sqrt(2b) exp(-1/2)<sqrt(2b).
Apply sum nu/(1+c)<32 to the resulting envelope.
This works for positive or negative y, without
using RH or the inherited finite verified height.

Fix m>=0, D,b>0, and choose w with

    w>=max(2D/b, 3sqrt(D(m+1)/b)).

The absolute omitted contribution to (1) outside
the window W=[m-w,m+w] has bound

    T_b(m,D,w)=integral_(|y-m|>w) G_D(m-y)|K_b(y)|dy
      <= U_tail
      =(32/sqrt(4pi b))
           [2(m+3/2+sqrt(2b))+8sqrt(D)] exp[-5m/(16b)].   (3)

Proof. Put s=y-m. For |s|>=w>=2D/b,
s/(4b)<=|s|/(4b)<=s²/(8D). Thus after (2) the
tail Gaussian product is at most its constant
exp[(m+1/2)/(4b)] times exp(-s²/(8D))/sqrt(4pi D).
Extract exp(-w²/(16D)) and integrate the remaining
Gaussian with its linear factor
m+3/2+sqrt(2b)+|s|. On the whole line the two
integrals of exp(-s²/(16D))/sqrt(4pi D) and its
|s| moment are respectively 2 and
8sqrt(D/pi)<=8sqrt(D). Finally

    (m+1/2)/(4b)-w²/(16D)
       <=(m+1/2)/(4b)-9(m+1)/(16b)
       <=-5m/(16b).

This is an unconditional absolute envelope used
only to discard distant tails in a *relative sign*
argument. It is not used to claim fine-kernel
pointwise positivity.

## SRSP-3. Relative sign surplus in windows at FIXED arbitrarily fine b

Let m be sufficiently large, B_m=m/(2 log log m),
and put D=B_m-b>0. By the explicit proven SLUC-2
bound at alpha=2, for log m>=2^56,

    K_(B_m)(m) >= ell(m)=log m/(768 sqrt m)>0.             (4)

Indeed SLUC gives K_(B_m)(m)/(p_(B_m) I)>=
(log m)/8-4. Its real mass estimate
I>=sqrt(B_m/m)/3 and pi<4 imply
p_(B_m)I>=1/(48 sqrt m).
Also log m>=64 implies (log m)/8-4>=log m/16.
Equivalently apply SLUC at any positive t with
xi=m+2B_m t, then recenter exactly.

For every fixed b>0 take

    w(m,b)=max(2D/b, 3sqrt(D(m+1)/b)).

Since D/m<=1/(2 log log m), we have w/m->0.
Moreover U_tail/ell(m)->0 by (3), because the prefactor
is at most polynomial in m at fixed b while the
exponential factor decays exponentially in m.
For any fixed eta in (0,1), therefore, all sufficiently
large m satisfy U_tail<=eta ell(m) and m-w>1.

Define the genuine fine arithmetic's local weighted
positive and negative masses by

    P_W=integral_W G_D(m-y) max(K_b(y),0)dy,
    N_W=integral_W G_D(m-y) max(-K_b(y),0)dy.

These definitions are used for a mathematical estimate,
not as an assumption of either sign. Equations (1),(3),(4)
give the exact signed-surplus lower comparison

    P_W-N_W >= (1-eta)ell(m)>0.                            (5)

In particular, since the integrating weight has mass
<=1 on W and K_b is continuous,

    max_(y in W) K_b(y) >= (1-eta)ell(m)>0.                (6)

This proves unconditionally that every sufficiently
large relative location window W (whose width is o(m))
contains a strictly positive location at *the fixed
resolution b*, however small the fixed b is. Taking
m->infinity also takes every location in W to infinity.
For any fixed physical parameter t>0, the exact
recentering translates these windows to xi=y+2bt
without changing the signs.

We can quantify the relative, not uniform absolute,
margin. By (2) for m-w>1,

    U=(32/sqrt(4pi b)) exp[(m+w+1/2)/(4b)]
                           (m+w+3/2+sqrt(2b))

bounds |K_b(y)| throughout W. Then P_W+N_W<=U, so

    (P_W-N_W)/(P_W+N_W) >= (1-eta)ell(m)/U.               (7)

This positive relative surplus may tend to zero.
If estimates of P_W and N_W incur relative errors
of at most tau=(1-eta)ell(m)/(2U) each, their signed
difference is still strictly positive: the total
absolute error is at most tau(P_W+N_W), at most
half of the proven positive lower surplus.
Equivalently one can integrate the joint signed
contour directly to that absolute error budget,
without estimating the two parts separately.

There is also a positive-measure estimate:

    integral_(W intersect {K_b>0}) G_D(m-y)dy
                 >= (1-eta)ell(m)/U,

obtained from P_W>= (1-eta)ell(m) and K_b<=U.
Neither existence, positive measure, nor (7) says
K_b is nonnegative at *every* point of W.

**Simultaneous shrinking fine scale.** The same proof
applies along any positive b=b(m) bounded above by a
fixed b_max, with b(m)log log m->infinity.
Indeed D>0 eventually, w/m->0, and b>=1/log log m
for sufficiently large m. The prefactor in (3) is
then polynomial in m times sqrt(log log m), whereas
the exponential is <=exp(-5m/(16b_max)).
For example b(m)=(log log m)^(-1/2) tends to zero
and satisfies these conditions. Thus some positive
locations exist unconditionally at simultaneously
unbounded locations and resolutions tending to zero.
This still does not establish the common-sequence
all-location nonnegativity required by SHSF-4.

No new zero height is used in SRSP-1–3. The only
outer-region positivity input is the actual
large-location coarse-scale theorem of SLUC-2.
Its explicit sufficient threshold is deliberately
conservative and no numerical test at m=exp(2^56)
is asserted.

## SRSP-4. Effective relative point and interval certificates

For a fixed b>0 the derivative of the original fine
kernel obeys, for every real y,

    |K_b'(y)| <= (16/(b sqrt(4pi b))) exp[(y+1/2)/(4b)]
         [A(A+1/2)+(3A+1/2)sqrt(2b)+8b],
    A=1+|y+1/2|.                                        (8)

Differentiate the normally convergent folded Gaussian
series. Its extra factor is |mu-y|/(2b). With
z=|c-y-1/2|, we have 1+c<=A+z,
|c-y|<=z+1/2, |d|<=sqrt(c+1/4)<=1+c<=A+z.
Consequently (1+c)|mu-y| <=
(A+z)(A+1/2+2z).
Use the square-completed exponential of SRSP-2 and
the maxima z exp(-z²/(4b))<=sqrt(2b),
z² exp(-z²/(4b))<=4b. This proves (8).
The strip-based envelope does not require RH.

If actual arithmetic gives an interval [l,u] with
l>0 at a rational y0, and L is any upper bound from
(8) throughout [y0-1,y0+1], then

    rho=min(1,l/(2L)) gives K_b(y)>=l/2
                         for |y-y0|<=rho.                (9)

The certified relative half-width at the point is
(u-l)/(2l): the midpoint has error relative to the
actual positive value no larger than that ratio.
The ratio is valid no matter how small l is, not
a fixed absolute tolerance.

For the unbounded-window existence proof fix eta=1/4.
For sufficiently large m, (6) gives a point y0 with
K_b(y0)>=3ell/4. Bound the derivative on the
window extended by one on both sides via (8),
taking A=m+w+5/2 and exponential evaluated at
m+w+3/2; call this bound Lbar. On a radius
min(1,ell/(4Lbar)) around y0 the fine kernel is
>=ell/2. Thus the theorem yields not just a
positive point, but an explicit lower radius for
some positive interval at each large location window.

For rational b and m this is also an effective
finite search contract. Compute conservative
rational enclosures for the window, ell and Lbar
(using any rational outer interval and lower bound
ell0>0); a rational mesh finer than
min(1,ell0/(8Lbar)) in the slightly enlarged
window has a node with value at least ell0/2.
Evaluate each node to absolute enclosure radius
<=ell0/16. At least one node then returns a
strictly positive enclosure, and apply (9).
Such interval evaluation is effective at every
finite rational point: the SJPG analytic strip
trapezoidal bound tends to zero with the grid
step, the omitted quartic tails tend to zero
with the truncation, and the Euler-product
Dirichlet and digamma/Euler–Maclaurin series admit
rigorous arbitrarily small evaluation error
on Re s>1. Alternatively a direct prime series
can be enumerated to a finite cutoff with the
pinned tail bound. Arbitrary-precision rational
interval rounding controls roundoff; no
uniform finite runtime or fixed bit depth
is asserted as m->infinity.

This guarantees termination for finding a positive
node in each proved sufficiently large window.
It does NOT guarantee that an arbitrary requested
node will yield a positive certificate (or even a
decisive sign if the true value is zero). A finite
search at the huge explicit asymptotic threshold
is not performed in this work.

As a finite illustration using an exact frozen margin
rather than replaying an earlier numerical proof,
SLUC's pinned actual m=16384, B=1024 enclosure
has normalized lower endpoint >1/8. Because its
normalization is 2pi sqrt(m)K_B(m), it gives
K_1024(16384)>1/8192. Take b=1, D=1023, w=12283.
The exact integers satisfy w>=2D and
w²>=9D(m+1), and (3) gives

    U_tail <16(2m+7+8*32)/2^5120 <1/(4*8192).

Therefore some positive K_1(y)>3/(4*8192)
occurs in y in [4101,28667]. This is a relative
window transfer of the frozen actual certificate,
not an evaluation of a new individual point in
that window. The unbounded-location theorem
SRSP-3 uses SLUC analytically, not this example
or any zero-height restriction.

## SRSP-5. Exact exponent and coefficient rescaling for tiny direct margins

The joint contour can be used directly even when
the absolute arithmetic margin is very small.
Two avoidable numerical conditioning losses were
found during work: restoring a large positive weight
at each node by the reciprocal of a tiny dyadic
exponential enclosure, and rounding small digamma
inverse powers *before* multiplying large Bernoulli
coefficients. These are numerical losses, not
changes in the prime–Gamma identity.

At t=0, location m, shift sigma>1/2, put

    m_sigma=m+3sigma²,
    C_sigma=m sigma²/b+2sigma⁴/b.

The actual joint contour factors exactly as

    K_b(m)=p_b exp(C_sigma) Re integral_0^infinity
       exp[-(x²-m_sigma)²/(4b)] *
       exp[i x sigma(m-x²+sigma²)/b] *
       J(1/2+sigma-ix) dx.                               (10)

This is the same contour as SJPG. All node weights
in the scaled integral have magnitude <=1. The exact
factor exp(C_sigma) is positive and is restored only
after obtaining the signed enclosure. The SJPG strip
quadrature and omitted-grid error bounds scale
by exp(-C_sigma), which is implemented by replacing
Cmax with Cmax-C_sigma in the strip L1 bound and
removing C_sigma from the real-axis grid tails.
Accordingly the enclosure and its error budget refer
to exactly the same signed integral. We never decide
sign from a rounded-away small signed term.

For positive rational x, evaluate exp(x) by halving
to r in [0,1], summing its positive Taylor series
through degree 64, and bounding the remaining sum
by (66/65) r^65/65!. Indeed after the first omitted
term the ratios are at most 1/66. Then square the
outward enclosure the required number of times.
Negative exponents retain the pinned alternating
Taylor enclosure. This avoids unnecessary inverse
tiny-exponential conditioning loss.

For digamma we retain the same finite formula and
analytic remainder from SJPG-3. At each rational
complex shifted argument Y=y+iv, form its reciprocal
and every even power of that reciprocal as exact
Gaussian rationals (integer numerator pair and
positive integer denominator). Multiply each term
by B_(2k)/(2k) as an exact rational before rounding
the two coordinates to the dyadic scale. This
keeps the full coefficient-weighted term, instead
of magnifying a sub-ulp rounding of its inverse
power. All other complex arithmetic remains the
pinned 224-bit outward interval scheme. The
Bernoulli remainder is unchanged. This is an exact
evaluation improvement, not an altered Gamma law.

The verifier includes controls that (i) the two
exp(67) interval methods overlap and the new
enclosure has smaller width; (ii) multiplying a
rounded sub-ulp 2^-300 by 2^64 is less accurate
than enclosing the exact product 2^-236. These
are finite conditioning checks, not sign assumptions.

## SRSP-6. New direct relative arithmetic contracts

At b=1, two additional round recentred locations
m=212 and m=214, with t=1/8192 and xi=m+2bt,
are evaluated using (10), two independent
quadrature grids and Euler–Maclaurin cutoffs.
The locations were chosen beyond the earlier
round m=200 arithmetic test, not computed from
any zero position. No spectral summation or
finite verification height is used to certify
these direct arithmetic values.

The verifier establishes that both full enclosures
have strictly positive lower endpoints and overlap,
and that the intersection's relative half-width
is below one percent. It then obtains a strictly
positive interval radius around each location using
(8)–(9), and also reports the optional positive
rescaling exp[(m-200)²/(4b)] of K_b(m) using the
earlier round ARITHMETIC reference m=200 (not a
claimed zero coordinate).

The resulting outward decimal summaries of the exact
rational intersections and certified relative half-widths are

| m | b | K_b(m) interval | Relative half-width upper bound |
|---:|---:|---|---|
| 212 | 1 | [1.84077404061e-17, 1.84077404065e-17] | 7.42e-12 |
| 214 | 1 | [3.37417733279e-23, 3.37417737601e-23] | 6.41e-9 |

The relative half-widths refer to the more precise
rational certificate endpoints, not to re-rounding
the displayed decimals. The certified radii from
(9) exceed 2.86e-46 and 3.12e-52 respectively.
They are conservative analytical radii, not an
estimate of the actual widths of positive intervals.

The previous unscaled trial evaluation at these
two m values did not exclude zero; those trial
results are not claimed as positivity certificates.
The new conditioning steps are necessary in the
present fixed precision regime to resolve the
tiny actual signed margins. The normal and
optimized receipts contain the full rational
enclosures, not just the displayed approximations.
These contracts demonstrate relative numerical
sign certification at vanishingly small margins;
they do not extrapolate positivity to all m.

## SRSP-7. Scope and the remaining global fixed-fine sign gate

The arithmetic semigroup is positive in the forward
smoothing direction, but it cannot in general
transfer positivity of every smoothed point to
positivity of every fine point. To see the logical
scope, a synthetic folded deck consists of a real
mark c with multiplicity three and a conjugate
unit-multiplicity pair c+/-i/2 at the same real
coordinate (choose c>T²+1). It satisfies the
strip/norm/finite-height position constraints but
is NOT asserted to be the true prime source.
Its kernel is G_b(y-c) times

    3+2 exp(1/(16b)) cos((y-c)/(4b)).

It is strictly positive at all y for b>=1 since
3>2exp(1/16). At b=1/64 and y-c=1/5, the factor is
3+2exp(4)cos(16/5)<0, as checked by exact
interval arithmetic. Thus a pointwise reverse
sign inference from large smoothing is invalid;
the relative window-transfer theorem is instead
an actual positive-surplus statement.

The remaining RH gate is still to exclude *every*
negative patch of the actual kernel at sufficiently
fine resolutions, over all unbounded locations.
SRSP-3 proves positive fine points in relative
windows and a relative weighted excess, including
at arbitrarily large locations beyond inherited
height. SRSP-6 establishes two very small positive
pointwise margins and neighborhoods by direct
actual arithmetic. Neither excludes interspersed
negative intervals or proves global fine-resolution
sign. In fact the SLUC-5 actual gap obstruction
explains why one cannot demand a uniform positive
absolute pointwise margin even under RH.

**RH OPEN.** No new foundations, changed zero
definition, frozen proof alterations, reverified
zero height, zero localization or RH proof.
