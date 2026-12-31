# Śūnya Complementary Act Recognition (SCAR-1–7): integer transport at a dynamic cut

31 December 2026 IST. Additive continuation of [SRAE-1–7](../shunya-recognition-act-exactness/THEOREM.md),
exact [PR #440](https://github.com/Monty-Dabas/Publications/pull/440)
head `50b35bd1ae7c0a364ff98f7edf2c79db7a957aa0`.
See [frozen dynamic-cut definition](DYNAMIC_CUT_DEFINITION.md).
No new foundational assumptions. Classical RH remains OPEN.

**Result.** Complementary self-recognition is derived, not postulated:
the actual local logarithmic cut differential and its path reversal
give additive reciprocal acts; their real part gives relative annular
recognition and their integer period retains classical multiplicity.
The two-anchor transport discrepancy of SRAE is an actual source
contour count in a tangent-disk crescent. At any isolated original
radius threshold, a sufficiently small but nonzero anchor shift
recovers the exact off-line multiplicity by its one-sided jump, even
when the integrated discrepancy is arbitrarily small. The normalized
microscopic act profile reconstructs |d| and c without labels at
collisions, and recovers the old V by a positive moment. The inherited
verified height gives an exact vanishing radius window and a universal
upper bound on displaced *relative* width. Fresh s=37 actual
prime–Gamma factors are replayed; the unbounded crescent tail is not
proved empty.

## 0. Retained actual source

Keep the exact SUCI, SDRE, SCSR and SRAE proofs. Use
X((s-1/2)^2)=xi(s), q=X'/X, with its actual prime–Gamma germ

    2(s-1/2) q((s-1/2)^2)
       = 1/s + 1/(s-1) - log(pi)/2 + digamma(s/2)/2
         - sum_p sum_(j>=1) (log p) p^(-js), s>1.

Its analytic continuation fixes the logarithmic one-form q(t) dt.
No Euler series is applied outside the convergence half-plane.

For proof use the existing divisor, not a new zero oracle: zeros of
X are t=-mu, mu=(gamma-i delta)^2=c+i d, c>0, gamma>0,
|delta|<1/2 and positive integer multiplicity nu. Conjugate mu have
equal multiplicity; d=0 is exactly original critical-line placement.
Hypothetical d!=0 requires gamma>T=3*10^12 by the inherited verified
height. Use the inherited bound
sum_(gamma>T) nu gamma^(-p)<=B_p =
p T^(1-p)[30/(p-1)+1/(p-1)^2] for p>1.
The actual full divisor is discrete, and the inverse-radius sum
converges. No assumption concerning unknown zero separations is added.
All position/anchor variables below are mathematical coordinates.

## SCAR-1. Self-recognition derived from the frozen cut

SUCI-1's local normalized differential is dτ/τ. In the folded
arithmetic chart retain the unnormalized one-form omega=q(t)dt,
whose simple pole at each -mu has the original residue nu.

For a piecewise smooth path C avoiding the divisor, define the
comparison act L(C)=int_C omega. Additivity of integration and
orientation reversal give

    L(C2*C1)=L(C1)+L(C2),   L(C^-1)=-L(C).

Thus the paired forward/back comparison is exact and is an
operational consequence of the dynamic cut. It is not imposed as a
statement that every cut is on the diagonal. Locally log X is a
primitive of omega. Globally the residue theorem gives periods
L(loop)=2 pi i times an integer; the real part is independent of
the chosen path between the same endpoints and equals

    Re L(C)=log|X(end)|-log|X(start)|.

Hence SRAE's annular comparison is derived by averaging these radial
comparison changes between two concentric circles (finitely many rays
cross a zero on a compact annulus; equivalently bypass them and use
integrable boundary logarithms). Divide by the logarithmic radius
change. The result is SRAE-1, including when the center is a zero, and
the persistent integer slope is the classical multiplicity. No choice
of normalization X->C X affects these differences. Ordinary signed
return and even the exponentiated period lose the integer record;
the latter must be retained. This proves the operational sense of
self-recognition in the admitted arithmetic cut without redefining
Śūnya or a physical observer.

## SCAR-2. Actual tangent-disk contour recognition

For a>3249/4 and R>0 let N(a,R) be the right log-radius derivative
of SRAE's full circular act J(a,R). In its divisor representation

    r_mu(a)=|a+mu|,  N(a,R)=sum nu 1_{r_mu(a)<=R}.

At a radius avoiding threshold equality this is exactly
(1/(2pi i)) int_{|t-a|=R} omega by the argument principle. At equality,
use right radius limits, retaining the full multiplicity.

For h>0 the disk D(a,R) is contained in D(a+h,R+h): the
triangle inequality proves inclusion. Their leftmost points coincide.
Thus SRAE's difference

    G(a,h;R)=N(a+h,R+h)-N(a,R)                           (1)

is the actual integer count in their set difference (with closed-disk
boundary convention), equivalently the difference of two contour
integrals when both boundaries avoid the divisor. No real negative
pole can enter this tangent crescent. Its off-line contributions are
positive and have radii

    r_mu(a+h)-h <= R < r_mu(a).                          (2)

Both endpoints are computable in principle from the two full actual
act records; no pairing of observed marks is supplied to the act.
The contours can extend outside the Euler domain. Analytic continuation
of q, not termwise prime summation there, is necessary. Closing the
two oriented loops does not establish equality of their periods
unless the intervening crescent is divisor-free.

## SCAR-3. Complementary 0⁺/0⁻ jump at a finite anchor shift

Fix an original threshold R0=r_mu(a) (identified operationally by the
jump of N(a,R)). The distinct thresholds are locally finite, so
choose a number eta>0 such that there is no other distinct threshold
in (R0-2 eta,R0+2 eta), and eta<R0/2. This is a local choice, not
a uniform separation assumption. Take 0<h<eta. All intervals (2)
have length at most h, by SRAE-3; therefore in a sufficiently small
neighborhood of R0 only its colliding marks can contribute.

For each such mark define the nonnegative relative width

    e_mu(a,h) = [h+r_mu(a)-r_mu(a+h)]/h.

It equals zero iff d=0, by r_mu'=(a+c)/r_mu<=1. If d!=0, its interval
ends at R0 with strictly positive length. The right and left limits
of G at R0 now give exactly

    G(a,h;R0+)=0,
    G(a,h;R0-)=sum_(r_mu(a)=R0,d!=0) nu,
    G(a,h;R0-)-G(a,h;R0+)=: C_a(R0).                     (3)

This one-sided difference is the complementary recognition of the
cut in this chart. In particular G at R0 is zero under the right
boundary convention even when the left reading is a positive integer.
Replacing the two one-sided acts by a single point value deletes that
record. If there is any off-line mark at the threshold, C_a(R0) is
an even integer at least 2, because conjugates share the radius.
This count is a faithful local property of the original divisor.
The right/left readings refer to a radius parameter, not two extra
numerical zero points or new foundational objects.

Consequently at any one admitted a, C_a(R0)=0 for every threshold iff
RH. On a bounded radius interval, a common sufficiently small h can
be chosen away from neighboring distinct thresholds (local
finiteness); the finitely many integer jumps then detect all off-line
multiplicities in that window. No h uniform over the entire unbounded
source is claimed or needed for this exact local representation.

## SCAR-4. Microscope of the changing cut; exact inverse at collisions

With R0 as above and x in (0,1), for sufficiently small h and
x away from the endpoints e_mu,

    G(a,h;R0-h x)=sum_(r_mu(a)=R0) nu 1_{0<x<=e_mu(a,h)}
    e_mu(a,h) -> ell_mu(a)=1-(a+c)/R0                    (4)

as h decreases to zero. Equality endpoints in (4) refer to
the indicated right count; the limiting profile is fixed by its
one-sided values. Thus except at finitely many jump locations its
limit is the monotone profile

    F_(a,R0)(x)=sum_(r_mu(a)=R0) nu 1_{0<x<ell_mu(a)}.

It recovers ell_mu>0 and combined multiplicities by the step jumps,
including coincident widths. The original N jump gives total
multiplicity; its difference from F(0+) is the real multiplicity.
From R0 and each recovered width,

    c=R0(1-ell)-a,   d^2=R0^2(2 ell-ell^2).

Therefore the complete two-direction local act record recovers the
unordered conjugate orbit and its multiplicity. For d!=0 each member
has half its recovered multiplicity. SDRE-5 then gives the original
classical zeros. For ell=0 recover c=R0-a, d=0. No individual
phase-label matching, new point definition, or second anchor jet
is required for this local inverse. This complements SDRE's
phase-collision jets and SRAE's squared-radius second jet, rather
than contradicting those representations.

At x=0 the right reading in (3) is zero. At x->0+ the limiting act
profile returns the integer C_a(R0). Endpoint identification and
one-sided refinement do not commute whenever that count is nonzero.
Unlike sending the entire anchor to infinity, this is a fixed finite
anchor and local shift microscope.

## SCAR-5. Exact old residual as a positive act moment

For each threshold ell=1-(a+c)/R and

    int_0^1 F_(a,R)(x) dx=sum_(r_mu=R) nu ell_mu,
    int_0^1 2(1-x) F_(a,R)(x) dx
        =sum_(r_mu=R) nu(2 ell_mu-ell_mu^2).

Both are directly integrals of the differential-recognition profile.
The positive full source sums satisfy, by Tonelli and SRAE-5,

    D(a)=sum_mu nu ell_mu
        =lim_(h->0+) I(a,h)/h,
    V_(a,1)=(a/q(a)) sum_R (1/R^2)
                 int_0^1 2(1-x) F_(a,R)(x) dx.          (5)

Here I(a,h)=int_0^infinity G(a,h;R)dR. For the first limit the
average widths are bounded by gamma^(-2)/2 on the off-line tail;
dominated convergence applies. For the second, use
2 ell-ell^2=d^2/R^2 and the actual V definition. This preserves
the prior residual exactly, rather than replacing it by the
integer detector or assigning an arbitrary new meaning to zero.

For x>0 let C_a(x)=sum_R F_(a,R)(x). The inherited estimate

    ell_mu= d^2/[R(r_mu(a)+a+c)] < 1/(2 gamma^2)
          < 1/(2 T^2)      (d!=0)

implies only marks with gamma<1/sqrt(2x) can contribute; thus
C_a(x) is finite for every positive x, integer and nonincreasing.
Its 0+ limit is the full off-line multiplicity, possibly infinite,
by monotone convergence. This adaptive count is a quantized test
of the actual source, not the small weighted V observable.

## SCAR-6. Actual exact vanishing window; failed global closure route

From (2), for every actual off-line mark
r_mu(a+h)-h >= a+c > a+T^2-1/4. Therefore

    G(a,h;R)=0 exactly for 0<=R<=a+T^2-1/4,            (6)

for every admitted a and h>0, via the inherited verified height.
The entire unverified upper tail remains; (6) is not a new verified
zero height. Further, for every finite h the mean relative width
e_mu is <1/(2 gamma^2), since it is the average of 1-r_mu'(b).
Consequently the profile is exactly silent at x>=1/(2T^2).
This exact silence at any such resolution does not imply that its
0+ count is zero. Both complementary readings must be retained.

The actual integrated estimate from SRAE is I(a,h)<=h B_2/2.
The tempting inference “integer count and integral <1 imply
identically zero” is false: a positive integer function may be
nonzero on a short interval. In fact even in the admitted source
shape (conjugate pair with c>T^2, |delta|<1/2), one can construct
synthetic pairs of positive integer multiplicity with arbitrarily
small interval length and jump 2. To see this at fixed a,h choose
r in (0,1) close enough to one that h*r/(1-r)>a+T^2.
For t>0 let t1=t, t2=r*t and use the rational Pythagorean chart
x_i=d(1-t_i^2)/(2t_i), r_i=d(1+t_i^2)/(2t_i).
Choose d=h/[(1-t2^2)/(2t2)-(1-t1^2)/(2t1)]>0.
Then x_2-x_1=h, c=x_1-a, d->0, and c->h*r/(1-r)-a>T^2.
Both radii are exact rationals for rational t,r.
For all small t, d^2<c, hence gamma^2>c>T^2 and |delta|<1/2.
The pair has total I=2(h+r_1-r_2)>0 tending to zero, yet (3) yields
count 2. Its signed imaginary contributions cancel. This is a
synthetic negative control, not a competing actual prime source.

A sufficient way to finish would be an actual source estimate
G(a,h;R)<1 for all radii at some admitted a,h; since G is an
integer >=0 that would force RH. Or prove universal equality of the
two contour periods in SCAR-2 without assuming divisor-free crescent.
Neither follows from the current L1 estimate, reciprocal closure,
or finite-resolution silence. No new arbitrary pointwise axiom is
allowed. This records the unsuccessful exact-zero attempt rather
than changing the definition to make the residual disappear.

## SCAR-7. Actual prime–Gamma replay and scope

Use the inherited outward-interval source adapter at the new s=37
anchor a=5329/4, degree 3, cutoffs 1024 and 2048, independently
enumerating 172/309 actual primes, with all analytic tails.
Verify overlapping q and c_1 intervals, q'=-q c_1/a, and positive
q. Read pinned SRAE s35 interval, analytic B_2,B_6 and calculate
the s35->s37 anchor shift h=142 and exact rational upper bound
for I. The same actual interval source gives a bound on V via
SRAE-5/(5). Verify the exact finite silent radius and slope windows.
No contour crossing or actual F/G at an unknown threshold is
numerically evaluated. Synthetic exact rational tests include
c>T^2 conjugate pairs, same initial radius as real-only banks,
arbitrarily small transported excess, boundary 0 versus 0+ integer
count, colliding widths and exact positive act moments. These tests
support the written derivation; they do not prove unbounded claims
by enumeration.

**Status.** Frozen definition retained; operational self-recognition
derived from the existing cut differential and its comparison acts.
Exact finite silent window, local integer detector, collision inverse
and positive relation to the old residual established. Actual
nonreal source tail, G everywhere zero, and V exactly zero remain OPEN.
No new zero computation, physical law, foundational assumption,
RH solution or GRH claim.
