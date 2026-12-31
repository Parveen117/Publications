# Śūnya Recognition-Act Exactness (SRAE-1–7)

31 December 2026 IST. Additive continuation of the merged
[SDRE-1–8](../shunya-dynamic-relational-exactness/THEOREM.md),
[PR #438](https://github.com/Monty-Dabas/Publications/pull/438),
original head `14470bf6d62618593c3d281934dd664cb2a2c000`,
main merge `9b5248e1a12918110862729b33b3d291f2cc9bdd`.
No new foundational assumptions. Classical RH remains OPEN.

**Result.** Define the recognition act by the *change* of circular mean
log-modulus of the actual prime–Gamma source, not by assigning an object
at the center. Relative annular acts recover classical pointwise
multiplicity exactly. Under anchor translation, radius thresholds are
nonexpanding relative to the shift. The difference of two full radial
count-act records is pointwise nonnegative; its area is finite and
vanishes if and only if every folded mark is real. A single-anchor
first-jet transport identity has the same exact predicate; the second
jet recovers a positive transverse defect measure even at collisions,
without identifying individual atoms. Its weighted integral is exactly
the old mixed variance V_(a,1). A second, directly source-functional
identity uses a single circular log-mean integral and the actual
prime–Gamma derivative. Fresh s=35 outward interval certificates
verify the arithmetic factors, not the unknown integral or its
vanishing.

## 0. Actual source, not a new object

Use SDRE/SCSR/SMMC and their frozen prerequisites. Write X(t)=Xcal(t)
with X((s-1/2)^2)=xi(s), and q=X'/X, whose actual real anchor germ is

    2(s-1/2) q((s-1/2)^2)
      = 1/s + 1/(s-1) - log(pi)/2 + digamma(s/2)/2
        - sum_p sum_(j>=1) log(p) p^(-js), s>1.

For a>3249/4, X(a) is nonzero and q(a)>0. Unique analytic continuation
determines X up to a nonzero scalar from q. Every operation below is
independent of that scalar. No Euler series is evaluated outside its
convergence domain.

We use the **existing** classical marked divisor only to prove
faithfulness and derive the identities, not as an input to the act.
Zeros of X are t=-mu, where mu=(gamma-i delta)^2=c+i d,
gamma>0, |delta|<1/2, c>0, multiplicity nu>=1. Conjugate marks have
equal multiplicities, real marks have d=0. These are the frozen SDRE
conventions, with gamma>T=3*10^12 for any hypothetical nonreal mark.
Use the inherited actual tail estimate

    sum_(gamma>T) nu gamma^(-p) <=
      B_p = p T^(1-p) [30/(p-1) + 1/(p-1)^2], p>1.

In particular the relevant tail sums converge; on compact sets the
classical divisor is discrete. The arguments below use neither a
stationary physical observer nor a physical law of phase rotation.

## SRAE-1. Pointwise exactness as an act of comparison

For any complex center z and r>0 define the locally integrable mean

    M(z,r) = (1/(2pi)) int_0^(2pi) log|X(z+r exp(i theta))| dtheta.

Isolated boundary zeros give integrable logarithmic singularities.
For lambda>1 define the annular recognition act

    A(z;r,lambda) = [M(z,lambda r)-M(z,r)]/log(lambda).    (1)

It is unchanged by X->C X. It is defined even if X(z)=0; no division
by the object being recognized occurs. The unnormalized change
M(z,r2)-M(z,r1) composes additively along intermediate radii. Reversal
changes its sign; the signed return therefore closes for every source.

Let m be the actual order at z, including m=0. By local analytic
factorization X(t)=(t-z)^m g(t) on a small disk, g nonzero there.
Harmonic mean value for log|g| gives M(z,r)=m log r+log|g(z)|
on that disk. Consequently

    A(z;r,lambda)=m for every sufficiently small r>0.     (2)

Thus a **positive eventually constant integer act** is equivalent to
classical zero membership at z; the integer is precisely multiplicity.
The act is the operational datum; a classical point is its faithful
local representation. No universal lower radius or finite readout
precision is asserted. This is a relative log-mean version of SDRE-6's
winding criterion, with no base value X(z) required.

At a positive-height original zero the analytic map
s->(s-1/2)^2 has nonzero derivative, so classical multiplicity agrees.
Converse recovery is SDRE-5. In particular a displaced zero, if present,
has exactly the same positive local multiplicity act. Pointwise
exactness is not the diagonal-placement theorem.

## SRAE-2. The whole-radius act and its integer response

For real admitted anchor a define the normalized circular mean act

    J(a,R)=M(a,R)-log|X(a)|.
    R_mu(a)=|a+mu|=sqrt((a+c)^2+d^2).

Jensen's formula (applied on a disk, with continuity at a boundary
zero) gives

    J(a,R)=sum_mu nu [log(R/R_mu(a))]_+ .
    N(a,R)=partial_(log R)^+ J(a,R)
          =sum_mu nu 1_{R >= R_mu(a)} .                   (3)

Here the right derivative counts boundary marks. Both expressions are
locally finite for bounded R. Thus N is the right-derivative of a
source-act readout, not a separately assigned label. J is convex in log R,
and its second distributional derivative there is the positive integer
threshold measure. In general the source's full circle record is
required; a finite list of radii need not see every threshold.

## SRAE-3. Two-anchor change without reification

Every threshold obeys the exact derivatives

    R_mu'(a)=(a+c)/R_mu(a) in (0,1],
    R_mu''(a)=d^2/R_mu(a)^3 >=0.                          (4)

For h>0 this gives R_mu(a+h)-h <= R_mu(a), with equality iff d=0.
Define *only from the two recognition-act records*

    G_(a,h)(R)=N(a+h,R+h)-N(a,R), R>=0.

Then for every R>=0,

    G_(a,h)(R)=sum_mu nu
      1_{R_mu(a+h)-h <= R < R_mu(a)} >=0.                (5)

The lower endpoint exceeds a+c>0, so there is no missed interval
at R=0. Marks may collide but all contributions have the same sign,
and a nonreal mark contributes an interval of strictly positive
length. Hence for ANY ONE a,h>0 in the admitted range,

    G_(a,h) identically zero iff RH.                    (6)

Importantly, this is an equality of two complete act response
functions, not a finite list of count samples and not ordinary
reciprocal cycle closure. It gives classical critical-line placement
as an exact transport predicate without requiring atom labels.

By Tonelli, the total excess is

    I(a,h)=int_0^infinity G_(a,h)(R) dR
          =sum_mu nu [ h + R_mu(a)-R_mu(a+h)]
          =sum_(d!=0) nu int_a^(a+h)
            d^2/[R_mu(b)(R_mu(b)+b+c)] db.                (7)

For actual off-real marks R_mu(b)>=gamma^2, b+c>=gamma^2,
|d|<gamma. Thus each integrand is <1/(2 gamma^2), and

    0 <= I(a,h) <= h B_2 / 2.

This bound also holds if there are no off-real marks. Nonzero I would
be a positive defect of the recognition acts, not finite roundoff.
An upper bound, however small, does not prove I=0. The actual integral
in (7) is not numerically evaluated in this work.

## SRAE-4. Local first/second act jets without trajectory labels

Push the threshold measure of (3) to the squared-radius coordinate
y=R^2-a^2. Denote the resulting positive locally finite measure by K_a.
For proof, each threshold has coordinate

    y_mu(a)=2 a c+c^2+d^2,  v_mu=2c.

On every compact interval of anchors and bounded neighborhood of y,
only finitely many candidates occur: c>0, y>=c^2 and
c=gamma^2-delta^2, so gamma is bounded. All y>0.
The measure and its two anchor derivatives are therefore well-defined
as locally finite distributions. Define the primitive P in y with
support bounded below (convolution with the Heaviside distribution).
On these distributions partial_y P=id and no arbitrary integration
constant survives. Define from K alone

    M_1 = -P partial_a K_a,
    M_2 = P^2 partial_a^2 K_a.

Indeed on compactly supported smooth f, differentiation gives
partial_a <K_a,f>=sum nu v_mu f'(y_mu) and
partial_a^2 <K_a,f>=sum nu v_mu^2 f''(y_mu).
Thus

    M_j = sum_mu nu v_mu^j delta_(y_mu(a)), j=1,2.       (8)

No global moment of v is used; primitives are defined locally by
bounded-below support. At a collision the terms add automatically.

Let v_max(a,y)=2(sqrt(a^2+y)-a), a smooth function on y>=0.
The source-act first-jet defect is

    D_1 = v_max K_a - M_1
        =sum nu 2(R_mu(a)-a-c) delta_(y_mu) >=0.

It is zero iff every d=0. In particular the full transport
law at one admitted anchor, including its first anchor derivative,

    partial_a K_a + partial_y(v_max K_a)=0              (9)

is RH-equivalent: the left side is partial_y D_1, and a distribution
with derivative zero and support bounded below is identically zero.
The equality is not an assumed law of observer motion.

The exact second-jet continuous defect is

    D_2 = y K_a - a M_1 -(1/4) M_2
        = sum_mu nu d^2 delta_(y_mu) >=0.                (10)

This computes weighted transverse displacement without choosing
any label or separating coincident velocities. D_2 agrees with D_1
on the vanishing predicate. Unlike a signed pair sum, no opposite
directions cancel in either positive measure. The first jet suffices
for the zero predicate; the second is needed for the exact quadratic
defect calculated here, rather than for reconstruction of all marks.

## SRAE-5. Exact bridge to the earlier mixed variance

For u=a/(a+mu), let V_(a,1)=sum nu (Im u)^2/(a q(a)), exactly
as in SCSR. The new act-defined measure gives

    V_(a,1) = (a/q(a)) int_(y>=0) (a^2+y)^(-2) dD_2(y)
            = (a/q(a)) sum nu R_mu''(a)/R_mu(a).         (11)

This follows from Im u=-a d/R_mu(a)^2 and (4),(10).
The integrals converge: off-line d^2/R^4 < gamma^(-6).
In particular 0<=V<= a B_6/q(a). Equation (11) is an exact
identification of the prior obstruction with the curvature of
the changing recognition thresholds, not a redefinition of V.
It gives the classical radial/phase defect a genuinely dynamical
description without assigning a zero to the center in advance.

## SRAE-6. A source-functional identity requiring no label recovery

Set H(a)=sum nu/R_mu(a)^2. Integrating (3) in R, using nonnegative
terms and the elementary integral
int_r^infinity log(R/r) R^(-3) dR = 1/(4 r^2), gives

    H(a)=4 int_0^infinity J(a,R) R^(-3) dR.              (12)

This is convergent (R_mu>=gamma^2 and the inherited full divisor
has summable inverse radii). The actual logarithmic derivative
satisfies q'(a)=-sum nu/(a+mu)^2. On conjugate-pair summation,

    q'(a)+H(a)=2 sum nu d^2/R_mu(a)^4.

The absolutely convergent sum may be differentiated on compact
admitted anchor intervals. Combining with (11),(12),

    V_(a,1) = (a/(2 q(a))) [
          q'(a)+4 int_0^infinity J(a,R) R^(-3) dR ].     (13)

Equivalently the pure source inequality and its sharp RH predicate are

    -q'(a) <= 4 int J(a,R) R^(-3) dR <= -q'(a)+2 B_6,

with the lower equality equivalent to RH at any admitted anchor.
The left side q' is the actual prime–Gamma germ derivative and can
be certified on the real positive anchor; the circular mean comes
from the uniquely continued same source. This is **not** a termwise
Euler calculation on the circle, and no equality is imposed by
definition. Neither the circular mean integral nor G_(a,h) has been
evaluated for the full actual source.

## SRAE-7. Actual arithmetic, exact certificates and boundary

At the new anchor s=35 (a=4761/4), the unchanged native source adapter
is evaluated with degree 3, cutoffs 1024 and 2048, containing 172
and 309 actual primes respectively; all analytic tails retained.
The independent exact prime enumeration, outward interval overlap,
positive q and c_1, and q'=-q c_1/a are replayed. Frozen s29,31,33 q
intervals are read from SDRE; new s35 and existing anchors give exact
rational envelopes a B_6/q_lower. The s33->s35 step h=134 uses (7)
and the actual tail, including the factor 1/2. The certificate records
safe strict powers and rational bounds, not measurements of I or V.
This is an actual arithmetic factor calculation; its finite replay
is not a proof of the unlimited act equalities.

Synthetic integer-weighted controls test an identical instantaneous
threshold record for a real-only source and a nonreal conjugate pair,
different transported records, exact one-sided count excess, first-
and second-jet recovery at collisions, formal distribution primitives,
the signed/positive distinction, and the q'/H algebra. Synthetic
marks are not Riemann zero data. No physical limit, no assumption of
uniform phase positivity, no new zero verification or changed
definition of the classical RH.

**Conclusion.** The act (1) is a faithful pointwise representation:
classical membership and multiplicity follow from persistent local
recognition change. For diagonal exactness the dynamic source must
also satisfy (6), (9), (10) or the lower equality of (13).
These equivalent conditions are derived, not assumed. The complete
generative recognition rule need not end in a stationary object;
its actual zero divisor is recovered as a representation of the
acts. Nothing here proves that the actual positive transport excess
vanishes. No RH or GRH solution is claimed.
