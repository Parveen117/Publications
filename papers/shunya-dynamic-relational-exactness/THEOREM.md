# Śūnya Dynamic Relational Exactness (SDRE-1–8): faithful moving-cut reconstruction

31 December 2026 IST. Additive continuation of
[PR #436](https://github.com/Monty-Dabas/Publications/pull/436),
pinned head `73a314b5b8ab426d0327faec007afe1dd3e7e27c`.
No new foundational assumptions. RH remains OPEN.

**Result.** The actual prime–Gamma twisted-fold curvature, as a function
of anchor change, is a faithful, unlabelled representation of the
classical marked nontrivial zero divisor. Its finite reciprocal-slope
coordinates move affinely; higher-order anchor derivatives recover
each velocity, mark and multiplicity even at simultaneous phase
collisions. The stationary seam trace recovers all real folded
marks by its meromorphic poles. This is not a postulated phase
distribution or an assigned zero oracle: the entire input is the
actual source profile of SCSR-4. Faithfulness preserves reflection
fixedness and local cut multiplicity, but reciprocal cycle
closure does not imply fixedness. Exact recovery from a full
analytic record is distinct from finite numerical recovery.

## 0. Frozen actual source and typed exactness

Keep [SCSR](../shunya-continuous-self-recognition/THEOREM.md),
[SMMC](../shunya-mixed-moment-cancellation/THEOREM.md),
[SREX](../shunya-relational-exactness/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md)
and all inherited proofs unchanged.

For a>=3249/4 use the actual folded spectral marks
mu=(gamma-i delta)^2=c+id with gamma>0, |delta|<1/2,
each distinct mu retained with positive integer multiplicity nu.
Conjugation pairs mu with conj(mu), equal nu. Let

    u=a/(a+mu)=r exp(-i alpha),  alpha=arg(a+mu),
    q(a)=Xcal'(a)/Xcal(a)>0,
    Xcal((s-1/2)^2)=xi(s),
    S_1=a q(a)=sum nu u,   0<r<1.

Every actual angle is in (-pi/2,pi/2), and hypothetical
off-line atoms have gamma>T=3*10^12; on that tail
|alpha|<1/gamma, |d|<gamma, a+c>=gamma², r<=a/gamma².
Also sum nu r<infinity with only accumulation u=0.
Use the existing B_p bound of SCSR/SMMC:

    sum_(gamma>T) nu gamma^(-p)
       <=B_p=p T^(1-p)[30/(p-1)+1/(p-1)^2], p>1.

Here c is Re mu, not a Lambda coefficient; d is Im mu, not
recognition dimension. The actual source germ for s>1 is

    2(s-1/2) q((s-1/2)^2)
     =1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
         -sum_prime p sum_(j>=1) (log p) p^(-js).

The unique continuation fixes Xcal up to a scalar, which
cancels in all products below. Use the actual entire product
P_(a,1)(z)=Xcal(a(1-z))/Xcal(a) and
P_(a,2)(z²)=P_(a,1)(z)P_(a,1)(-z).
No new Euler product, thermodynamic law, generalized RH,
or assertion of existence of off-line atoms is made.

## SDRE-1. The actual continuous recognition record

For every admitted anchor a, the SCSR-4 profile at k=1 is

    A(a,b) = (1/pi) int_0^infinity
                 log|P_(a,2)(exp(2i b) R²)| dR/R²
           = sum nu r |sin(b-alpha)|.

This includes R<1 and the logarithmic zero singularities
in the integrable sense established in SMMC/SCSR. Define the
finite positive curvature measure on the phase circle
C=R/(pi Z) by

    K_a = (1/2)(partial_b²+1)A(a,b)
        = sum nu r delta_alpha.                         (1)

The equation is distributional; no assumption that the
profile is globally differentiable is introduced. Notice the
sign convention alpha=-arg u, so the impulse is at alpha.
Distinct atoms with the same phase genuinely add their masses.
The record is given by the entire actual arithmetic function
and positive anchor change, not by individual zero readings.
No new numerical evaluation of the continuum integral is claimed.

For an open interval I of admitted anchors call the family
a -> K_a the unlabelled dynamic recognition record. The
classical zero divisor determines it by (1). The principal
result below constructs the inverse from this record. Merely
the single-angle response, its signed mean, a finite set
of interval bounds, or a quotient by reflection is not this
full record.

## SDRE-2. Reciprocal-slope chart and exact affine transport

On the complement of the phase seam b=0 mod pi use the
bijective projective coordinate

    x=cot b in R.

Both limiting signs b->0+ and b->0- correspond to the
same projective seam (the point at infinity in RP^1);
their approach directions are opposite. This is a precise
chart statement, not identification of distinct finite marks.
From (1), split the actual curvature into the seam mass

    L(a)=K_a({0})=sum_(d=0) nu a/(a+c),

and the pushforward of the remaining measure to the real x-axis

    eta_a = sum_(d!=0) w_mu(a) delta_(x_mu(a)),
    w_mu(a)=nu r(a)=nu a/|a+mu|,
    x_mu(a)=(a+c)/d,   v_mu=dx_mu/da=1/d.                (2)

Thus the dynamic reciprocal-slope coordinate is affine in the
actual arithmetic anchor, not an assumed motion equation.
The phase curve is recovered from x by the circle chart.
The velocity v is nonzero. On a finite chart the mark is
uniquely recovered from position and velocity at ONE anchor:

    d=1/v,   c=x/v-a,
    mu=c+id,  nu=w |a+mu|/a.                             (3)

In particular the position alone does not encode this mark.
For an off-line atom |x|>gamma>T; the pushforward eta_a is
locally finite as an atomic list: on a bounded x region
there are only finitely many possible atoms, uniformly in
a on any compact admitted anchor interval, by |x|>gamma and
the actual bounded-height discreteness. It is also a finite
measure by sum nu r<infinity. Its mass need not be bounded
away from zero. There is no bound on the GLOBAL velocities
1/d, and no global inverse-velocity moment is assumed finite.

Reflection acts by (x,v,w)->(-x,-v,w), corresponding to
(c,d,nu)->(c,-d,nu). Its reciprocal cycle is an involution,
not necessarily an individual fixed point. The seam atoms
are not ordinary finite x=0 particles; they are L(a) and
will be recovered in a separate chart.

## SDRE-3. Unlabelled phase collision resolves through local jets

Fix an anchor a0 inside I and a finite atom position x0 of
eta_(a0). Only finitely many distinct mu collide there;
denote their number by N and their positive weights at a0
by w_i, inverse-slope velocities by v_i.
By (3) the v_i are all distinct (same x,v gives same mu;
multiplicities already aggregated). There is a compact
neighborhood of x0 containing no other atom at a0.
The uniform local finiteness of (2) and continuity of the
finite candidate trajectories allow a smaller anchor
neighborhood where these and only these trajectories meet
the support of a chosen test function chi, which is
identically one near x0. In particular no tail can enter
the bounded support without being in the finite candidate set.
All w_i(a) are smooth positive real analytic in a.

For each j>=0 take the compactly supported smooth test

    f_j(x)=chi(x)(x-x0)^j/j!,
    m_j=(d^j/da^j)[int f_j(x) d eta_a(x)] at a0.

For all sufficiently small h, the integral is exactly
sum_i w_i(a0+h)(h v_i)^j/j!; differentiating j times gives

    m_j=sum_(i=1)^N w_i v_i^j.                            (4)

There is no derivative-of-weights contamination: the other
Leibniz terms vanish because h^j has a zero of order j.
The derivatives are local scalar recognition changes of the
ACTUAL measure; we do not need labelled trajectories or a
differentiated global inverse-velocity moment. Equivalently
the coefficient of the highest delta derivative in the j-th
local distributional anchor derivative of eta is (-1)^j m_j.

The complete moment sequence (4) determines the colliding
finite bank by positive Hankel recovery. For H_l=(m_(i+j))
with 0<=i,j<l,

    z^T H_l z=sum w_i (sum_(j<l) z_j v_i^j)^2.

Distinct velocities and positive weights imply H_l is
positive definite for l<=N: a polynomial degree <l<=N
cannot vanish at all N distinct real points unless zero.
For l=N+1 it is singular (the product of X-v_i).
Thus N is exactly the first l with singular H_l minus one.
Given N, solve the positive definite system

    H_N p=-(m_N,...,m_(2N-1))^T
    g(X)=X^N+sum_(j=0)^(N-1) p_j X^j.

The equations sum w_i v_i^j g(v_i)=0 for j<N imply by the
invertible Vandermonde matrix that g(v_i)=0 for all i.
Since g is monic degree N, its distinct real roots are
exactly the velocities. Solve the Vandermonde moment
system for the w_i. Now apply (3) separately to each.
The exact derivative orders through 2N suffice when the
collision order is discovered by the Hankel rank test;
if N is already known, orders through 2N-1 suffice.
For N=1, just m_0 and m_1 recover (w,v).
There is no asserted uniform bound on N or on finite
precision conditioning when velocities nearly collide.

This gives exact individual arithmetic marks and integer
multiplicities from unlabelled continuous anchor change,
at any admitted interior anchor, including all finite
phase collisions. A one-anchor instantaneous curvature
measure can lose classification of marks at collisions:
the exact higher-order motion is essential.

## SDRE-4. Recovering the stationary seam without a mark oracle

For d=0 the phase is identically zero, so the finite
reciprocal-slope chart cannot differentiate individual seam
marks. However, their aggregate mass as a function of a
is part of the same actual recognition record:

    Q_line(a)=L(a)/a=sum_(d=0) nu/(a+c).                  (5)

The atom at b=0 is its exact measure atom, even if nonreal
phases accumulate at zero; shrinking neighborhoods converge
to this mass by finite measure continuity from above.
Equation (5) defines a meromorphic continuation in complex a
with simple poles at -c for distinct real folded marks,
each residue exactly nu. Indeed on compact sets away from
these discrete poles the tail is normally convergent by
sum nu/(a0+c)<infinity, comparing sufficiently large c;
finite front has isolated simple poles, with no cancellation.
All c=gamma²>0 for real marks.

Therefore Q_line on ANY open admitted anchor interval
determines this meromorphic function uniquely (identity
theorem) and hence recovers each positive c and its integer
multiplicity via residues. The germ is also determined by
all local derivatives of Q_line at one admitted interior
anchor. This step requires the exact continuum or infinite
germ, not a uniform finite jet order for infinitely many
line atoms. No assumption of a zero-free seam neighborhood
in phase is used.

Equivalently q(a)-Q_line(a) is the off-real component:
the equality of real conjugate sums in S_1 gives

    a[q(a)-Q_line(a)]=int_R |x|/sqrt(1+x²) d eta_a(x).    (6)

Since cos alpha=|x|/sqrt(1+x²) in the actual sector, this
is a positive complement law; the RHS vanishes iff eta_a=0.
A faithful full curvature record contains both the moving
and stationary contributions. Dropping L or normalizing
all phases without mass would not give the full divisor.

## SDRE-5. Faithful representation theorem and reflection predicate

Combine SDRE-3 and SDRE-4. From the full unlabelled
dynamic record on any open admitted anchor interval,
recover every distinct mu and its multiplicity nu, with
no arbitrary phase-pairing choice. Conversely the marked
divisor gives the same record by (1). The maps are inverses
on the actual representation and its reflected records.
The inverse to the original positive-height classical
zero is explicit:

    gamma=sqrt((|mu|+c)/2)>0,
    delta=-d/(2 gamma),
    rho=1/2+delta+i gamma.                                (7)

This follows from mu=(gamma-i delta)^2; the unique positive
gamma removes the square-root ambiguity. Its conjugate
negative-height zeros are recovered by the classical
conjugation symmetry. Multiplicity is retained: the
coordinate s->(s-1/2)^2 has nonzero derivative at every
positive-height zero, and the affine chart to P_(a,1)
has nonzero derivative as well.

This proves a faithful dynamic / classical pointwise
representation of the actual divisor. It requires exactly
the full analytic dynamic record, which is determined by
the actual prime–Gamma source, not just finite numerical
arithmetic and not an inversion of bare cycle closure.

At the original source reflection rho->1-conj(rho),
mu->conj(mu). The reconstructed records commute with
this reflection; in the seam chart every d=0 mark is
fixed, in the finite chart each (x,v) goes to (-x,-v).
Consequently, for any one admitted anchor,

    every classical zero is individually reflection-fixed
      iff eta_a=0
      iff K_a=L(a) delta_0
      iff q(a)=Q_line(a)
      iff RH.                                            (8)

These are equivalent exact predicates, not proofs that any
of them holds. Since the phase modulo pi is injective in
the actual angle sector, the finite-coordinate support
cannot alias a displaced mark into the seam.
In particular the invariant set of reflection orbits may
have all elements fixed as UNORDERED ORBITS while an
individual labelled member is not fixed. Neither J²=I
nor the evenness of the actual curvature gives (8).

## SDRE-6. Exact local cut recognition by a closed path

There is also a local classical pointwise test that is
intrinsically relational. By the actual logarithmic source
and its meromorphic continuation, each marked mu contributes
a simple pole of q(t)=Xcal'(t)/Xcal(t) at t=-mu with residue
nu. Let Gamma be any positively oriented piecewise smooth
simple closed curve in the t-plane avoiding all such poles.
The exact change integral

    W(Gamma)=(1/(2pi i)) int_Gamma q(t) dt
            =sum_( -mu inside Gamma) nu.                 (9)

The residue theorem proves this without assuming RH; the
bounded interior contains finitely many zeros. Equivalently
W is the integer winding of the nonzero Xcal along the
boundary (the argument principle). The actual germ of q is
given by prime–Gamma arithmetic; extension across its
domain is unique. The curve need not be in the Euler
convergence half-plane, and no termwise Euler expansion
on such a curve is asserted.

For any candidate t0, W on sufficiently small centered
circles avoiding poles is eventually the multiplicity if
t0 is an actual pole location, otherwise zero. This follows
from discreteness; for a candidate true point isolate its
pole, for a non-pole isolate a pole-free neighborhood.
Thus local cycle change with all sufficiently local
neighborhoods is equivalent to classical zero membership,
and provides exact local order, without assuming a stationary
physical observer. Under a faithful orientation-preserving
coordinate rechart (and pullback of the actual logarithmic
one-form) the integral is invariant; for analytic charts
the multiplicity is unchanged, while orientation reversal
changes the directed winding sign.

The ordinary return of a parametrized path to its starting
point is not a certificate that the center is a zero:
a loop may enclose none, one or several zeros; even a
nonzero winding is only enclosed multiplicity until localized.
Likewise (9) holds for displaced poles if any exist.
This is the precise distinction between dynamic return,
local pointwise cut recognition, and diagonal exactness.
No universal winding identity excludes nonreal mu.

## SDRE-7. Unconditional arithmetic bounds and certificate scope

The phase record is positive and the actual phase velocity
in the ordinary angle coordinate satisfies, for d!=0,

    partial_a alpha=-d/|a+mu|²,  |partial_a alpha|<gamma^-3.

In contrast to the reciprocal velocity v=1/d, this ordinary
angular velocity is uniformly bounded on the off-real tail.
From (1),(2),(6) and the actual count derive

    0<=eta_a(R)<=a B_2,
    0<=q(a)-Q_line(a)<=B_2,
    a q(a)<=K_a(C)=R_1<=a q(a)+(a/2)B_4,
    sum_nonreal nu r |alpha|^j <= a B_(2+j), j>=1,
    sum_nonreal nu r |partial_a alpha|^j <=a B_(2+3j), j>=1.

The R_1-S_1 bound uses 1-cos alpha<=alpha²/2; the other
bounds use gamma powers and the inherited T. In particular
the actual stationary seam trace has rigorous interval
[a(q_low-B_2),a q_high] and strictly positive lower
endpoint at the certified anchors. This is a quantitative
arithmetic consequence, not equality of total and seam mass.
No lower bound for any nonzero individual displaced mass or
for its d is obtained.

The Python verifier replays the full frozen SCSR certificate
including fresh prime–Gamma source evaluations at s=29,31.
It additionally evaluates the SAME native outward interval
adapter at a NEW anchor s=33, degree 7, cutoff 1024 with its
actual Euler/Gamma/pole terms and controlled omitted-prime
tail, and cross-checks by cutoff 2048 at s=33. Exact prime
enumeration, overlap, seam interval and angular-moment
bounds are verified. Neither the continuum K record nor the
unknown atom velocities are numerically evaluated. The
reconstruction theorem is analytic, with exact local
Gaussian-rational synthetic collision and winding residue
controls (not actual zero data). Finite source intervals
cannot prove (8).

## SDRE-8. Result and closure ledger

What is proved: the dynamic phase curvature record specified
from the actual prime–Gamma product is faithful to the
classical marked divisor. Reciprocal slope coordinates have
an exact transport and higher-order local recovery law,
including true collisions; stationary seam masses recover
all real folded marks; local winding gives exact pointwise
membership/multiplicity criteria. Reflection, dual signs and
multiplicity are retained, not identified by quotient.

What remains: derive from actual prime arithmetic that
the finite-coordinate measure eta is identically zero.
The reconstructed marks could be off-line; faithfulness
does not force the representation to have only fixed
points. No new foundational assumption, no assertion that
the classical conjecture is meaningless, no claim of GRH
for Dirichlet L-functions, no RH solution or impossibility
claim. The exact arithmetic obstruction is (8), not the
existence of the dynamic-to-classical representation.
