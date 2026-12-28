# RH closure audit — zero-thickness trace and the retained Λ shear rate

28 December 2026 (IST). Continuation of [SOC](ORTHOGONAL_CONVERGENCE.md),
[SJC](JOINT_CONVERGENCE.md), [SIC](INTRINSIC_CONVERGENCE.md),
[PSC](PRIME_SEAM_COHERENCE.md) and [DGT](DIAGONAL_GENERATOR_TRANSPORT.md).
Base: SOC PR #367 head 275981df46cf45fb654184395c7abc2baadcd812.

**Conclusion: RH is NOT closed.** This is a targeted proof attempt,
not a claimed new proof or an additional axiom. The zero-thickness
seam does have an exact distributional trace on the actual completed
generator. Its omitted positive Poisson deficit integrates to the
sum of actual Λ real shears (a Poisson–Jensen/Blaschke quantity).
The unnormalized deficit tends to zero *unconditionally* with
thickness. The normalized rate is bounded by an explicit, small
positive constant, not proved zero. This sharply distinguishes
the proposed ontological premise from the missing arithmetic
claim. No fixed-ray K_T removal or new height verification.

## 1. Thin seam trace from the actual source

Use w=x+it, Q(s)=xi'(s)/xi(s), and the actual prime–Gamma identity

    Q(s)=1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
                       -sum_(p,k) log(p)p^(-ks), Re s>1.

The established centered canonical product and evenness give the
real-part formula away from zeros

    u_x(t)=Re Q(1/2+x+it)
          =sum_rho nu K_(x-delta)(t-gamma),
    delta=Re rho-1/2, gamma=Im rho,
    K_c(y)=c/(c²+y²) for real nonzero c.

The sum here is over distinct full-height zeros with positive
multiplicities nu. The real-part series is locally absolutely
convergent by the standard zero count, from the paired canonical
product; bounded x,t give O(gamma^-2) for high modes.
On a vertical line with x=delta we use the distributional side
trace, not a quotient at the zero.

The zero-thickness seam is x=0. Off-line pairs +/-delta at fixed
gamma cancel at x=0. Line zeros have K_x(y) converging weakly to
pi times unit Dirac mass for x decreasing to zero through positive x.
Therefore the distributional trace is exactly

    u_(0+)=pi sum_(delta=0) nu Dirac_gamma.                 (1)

For a compactly supported continuous test, truncate to finitely
many heights, use ordinary convergence off the diagonal and the
Poisson approximate identity on the diagonal, then bound the
remaining terms uniformly by the absolutely convergent
gamma^-2 tail. This proves (1). Pointwise u_0(t)=0 away
from line zeros, but its side trace need not be zero as a
distribution. Off-line pairs are *invisible to this trace*.
A line's zero two-dimensional measure is consistent with a
nonzero concentrated measure on it. Zero thickness does not
entail absence of boundary data or of poles elsewhere.

## 2. Exact Poisson transfer and the omitted complementary part

For b>0, define probability kernel P_b(t)=K_b(t)/pi.
For c != 0 the Poisson convolution law

    P_b * K_c = sign(c) K_(b+|c|)

follows e.g. from the Fourier transform
int_R P_b(t)exp(-ity)dt=exp(-b|y|).
This is the standard Poisson semigroup, with signs retained.

For x>=0 outside the countable set of real displacements,
take the finite real-anchor complementary reading

    D_b(x)=Q(1/2+x+b) - integral_R P_b(t) u_x(t) dt.

Q on the real axis is real. At x=0 use the measure (1).
For a fixed b>0 and bounded x, termwise convolution is valid:
the integral of each absolute Lorentzian is
K_(b+|x-delta|)(gamma), summable over zeros by the zero count.
No assumption of RH or analytic continuation of the Euler sum
on Re s<=1 is needed. In the real part at the real anchor
the gamma^-2 tail likewise converges.

For each mode delta<=x there is exact agreement of the two
readings. For delta>x put d=delta-x>0; its defect is

    K_(b-d)(gamma)+K_(b+d)(gamma),

interpreting K_0(gamma)=0 for gamma!=0. Hence

    D_b(x)=sum_(delta>x) nu
                      [K_(b-d)(gamma)+K_(b+d)(gamma)].   (2)

Both positive and negative heights for right-hand zeros are
included, with multiplicities. The term simplifies to

    2b(b²+gamma²-d²)/
      [((b-d)²+gamma²)((b+d)²+gamma²)].

It is nonnegative (and strictly positive whenever such a zero
exists), since inherited finite-height verification places
every off-line gamma above T=3e12 in absolute value and
d<=delta<=1/2. In fact it is <=2b/gamma², since the
denominator minus gamma²(b²+gamma²-d²) equals
(b²-d²)²+gamma²(b²+3d²)>=0. These estimates hold for all
b>0, including b<d. Away from the real anchor the same
convolution law with gamma replaced by t0-gamma holds;
for b>1/2-x it is nonnegative at every t0.

At x=0 the line trace contains only line zeros, whereas
Q(1/2+b) retains the off-line information. For real b>1/2
the latter is the exact absolutely convergent prime–Gamma
source. Thus trying to identify thin trace transport
with the full source *without the D_b(0) term* is precisely
where a putative RH proof loses information.

## 3. Integrated deficit equals the total Λ real shear

Integrate (2) across 0<x<1/2 (any excluded line values have
measure zero), defining

    B(b)=integral_0^(1/2) D_b(x) dx.

Tonelli applies to the nonnegative absolutely bounded terms.
Each right-hand zero contributes

    integral_0^delta [K_(b-d)(gamma)+K_(b+d)(gamma)] dd
      = (1/2) log(((b+delta)²+gamma²)/
                         ((b-delta)²+gamma²))
      = artanh(2b delta/(b²+delta²+gamma²)).

Consequently

    B(b)=sum_(delta>0) nu log |(b+delta+i gamma)/
                                       (b-delta-i gamma)|. (3)

This is exactly the total of the absolute real Λ generator
shears over right-hand atoms, in the SDT anchor b (with both
height signs). The formula is independent of other choices
of presentation. In particular at b=1/2 it is the zero sum
of the classical Balazard–Saias–Yor Poisson–Jensen criterion,
Adv. Math. 143 (1999), 284–287. We do NOT claim novelty
for that integral criterion or the underlying Poisson
semigroup. The point here is its exact relation to the
zero-thickness complementary trace, the prior Λ shear,
and the rate-normalized audit below.

For every b>0 a single hypothetical off-line quartet makes
B(b)>0, by (3). Conversely B(b)=0 iff all nontrivial
zeros are on the line. This equivalence does not prove
that B(b)=0.

## 4. Zero thickness versus zero rate — the attempted closure

Let the anchor b decrease to zero. For each right-hand atom,
write its term h_b=(1/2)log(((b+delta)²+gamma²)/
((b-delta)²+gamma²)).
Since log(1+u)<=u for u>=0,

    0 <= h_b/b <= 2 delta/gamma² <= 1/gamma².

Also h_b=integral_(delta-b)^(delta+b) K_c(gamma) dc.
As |d K_c(gamma)/dc|<=1/gamma², the finite bound is

    |h_b/b-2delta/(delta²+gamma²)|<=b/gamma².

Under symmetry the full right-hand count at a given
positive height and its negative is equal to the pos-height
off-line count (right and left both counted), which is at
most the total pos-height count. All such heights exceed T.
Thus sum and limit may be exchanged, and

    B(b) -> 0   unconditionally,
    B(b)/b -> S = sum_(delta>0) 2 nu delta/(gamma²+delta²),
    |B(b)/b-S|<=b H_T,
    0<=B(b)/b<=H_T,
    H_T=sum_(gamma>T, positive heights) nu/gamma².        (4)

This is a rate-sensitive, non-cancelling reading of all
hypothetical shears. It demonstrates the logical issue:
ordinary convergence of the unnormalized defect to zero is
too weak, because it holds even if some off-line mode exists.
The normalized derivative is zero iff RH. Assuming that
seam thickness zero forces its derivative to be zero would
assume the needed claim. Neither source symmetry nor the
existing finite transport identities establish that.

Explicit counter-control: the even real polynomial
[((w-d)^2+g²)((w+d)^2+g²)] with d=1/4, g=17 is positive on
the real axis, has reciprocal reflection and conjugacy, has
zero boundary trace (there are no zeros on x=0), and
the same convolution and exact finite transport identities.
Its B(b)->0, but S=4d/(d²+g²)>0. This is not the actual
xi or a counterexample to RH; it breaks the proposed
inference from zero thickness and reflection alone.

## 5. Actual prime–Gamma upper bound and numerical closure test

Use the published verified height T=3e12
(Platt–Trudgian DOI:10.1112/blms.12460) and the published
Hasanalizade–Shen–Wong explicit count,
DOI:10.1016/j.jnt.2021.06.032. The established count implies
for Y>=T the conservative estimate
|N(Y)-Y/(2pi)log(Y/(2pi e))|<=log Y+10.
Partial summation of the tail (including N(T) on the
subtracted side) gives

    H_T=-N(T)/T² + 2 integral_T^infty N(Y)Y^(-3)dY
       <= [log(T/(2pi))+1]/(2pi T)
                      +(2log T+41/2)/T²
       < 1.5e-12.                                       (5)

The last inequality is rigorously certified using rational
interval log/pi enclosures.

There is an independent source-faithful bound via q(T²).
For a positive-height high mode gamma>T, real part of
(T²+mu) lies between gamma² and 2gamma², imaginary
part magnitude <=gamma. Hence

    Re 1/(T²+mu) >=1/(2 gamma²+1)
                  >=1/[(2+1/T²) gamma²].

The low terms are positive. Thus the actual prime–Gamma
generator gives another bound
H_T <= (2+1/T²) q(T²).
At s=T+1/2, use an actual rational interval digamma
evaluation and the absolute prime-sum tail
sum_n log(n)n^(-s) <=2*2^(-1024) (s>1026)
to evaluate q(T²)=Q(T+1/2)/(2T).
This is a cross-control, not a new height verification.

At real b=57/2 and 121/2, explicitly evaluate Q at
s=29 and 61 with complete prime-power/Gamma enclosures
and omitted tails. From (2) and (5), the trace integral
obeys

    Q(1/2+b)-2b H_T <= integral P_b(t) u_(0+)(dt)
                                      <=Q(1/2+b).

This gives certified actual trace enclosures without a
zero list. The lower and upper readings do not coincide.

Combining (4)-(5) proves the unconditional small rate
certificate 0<=S<=H_T<1.5e-12. It does not resolve
whether S=0. There is no positive universal lower gap
available for nonzero delta or for the contribution of
an arbitrarily high zero. Sending b to zero removes
the prefactor, not this positive uncertainty.

The closest valid closure statement in this calculation
is that RH would follow from an arithmetic proof of
B(b)=o(b) at the thin seam (or B(b0)=0 at one finite b0).
The actual source bound obtained here is O(b), not
o(b). It cannot be promoted by changing a chart or assuming
the line does not exist as a thick object. This is the
precisely failed inference in the attempted proof.

## Replay and disposition

Run python -B verify_thin_seam.py. The exact rational
counter-controls check Poisson transfer, Λ logarithmic
shear and finite thin-rate inequalities at synthetic
quartets, including arbitrary observational shifts. The
actual source computations bound the tail with published
height/count inputs, independently evaluate q(T²) and
Q at two real anchors, and produce trace enclosures.
No synthetic zeros were substituted for actual source
data. The replay certifies the stated positive upper
bound and does not claim equality to zero.

**RH remains open; fixed-ray K_T removal remains open.**
The prior mathematical results are not invalidated, but
neither their collection nor this rate bound constitutes
an RH proof.
