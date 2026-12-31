# SRCA-1–8 — Śūnya rank-preserving correction and the actual arithmetic Lambda tower

31 December 2026 IST · Author: Monty.

Direct follow-up to [IRPS-1–8, PR #449](https://github.com/Monty-Dabas/Publications/pull/449)
at fdf0acee59a584ab66096c017f9a1406a4def176. The actual source
antecedents are [SCAR, PR #441](https://github.com/Monty-Dabas/Publications/blob/1dd90a6ce3a23d3dc0697b3017e7d16260abf0fe/papers/shunya-complementary-act-recognition/THEOREM.md),
[SCSRW, PR #442](https://github.com/Monty-Dabas/Publications/blob/d2be389244347548b7c29208e42cbec98d1150fd/papers/shunya-circular-strip/THEOREM.md)
and [SAWC, PR #443](https://github.com/Monty-Dabas/Publications/blob/b7835b0e8423246e84814e77f5d8cabee445cba3/papers/shunya-arithmetic-winding-certificate/THEOREM.md).
Those are specifically pinned dependency drafts, not asserted
merged results. No change to the frozen dynamic-cut definition or
classical RH. **RH OPEN.**

**Result.** After retaining original radial weight, every pair
of consecutive Lambda powers has a joint signed energy at least
half the original mixed variance, at all powers, unconditionally.
Its finite-window IRPS correction rank is exactly four times
relative RH winding and is preserved at every finite correction
depth. An explicit positive Abel average of these radial-weighted
arithmetic readings converges monotonically to the true weighted
nonreal multiplicity, including arbitrarily weak displaced pairs.
All these readings have an actual prime–Gamma contour realization,
with finite approximation enclosures. A fresh elementary rational
source interval at s=39 certifies the positive normalization and
new quantitative bounds, but neither the weighted count nor any
unknown high zero has been evaluated. Rank-preserving correction
cannot make an initial nonzero rank become zero; its exact memory
recovers the original residual. No all-radius RH closure follows.

## 0. Frozen source, not a new ontology

Use the actual folded entire function X((s-1/2)^2)=xi(s),
q=X'/X, and original anchor a>3249/4. The arithmetic germ is

    2(s-1/2) q((s-1/2)^2)
      =1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
        -sum_p log(p)/(p^s-1),       s>1.                (0)

Use SCAR's actual divisor proof and normal convergence, never an
Euler evaluation outside s>1. The folded marks are
mu=(gamma-i delta)^2=c+i d, c>0, gamma>0, |delta|<1/2;
conjugates occur with identical positive integer multiplicity nu.
d=0 is exactly original critical-line placement.
Write

    u=a/(a+mu)=r exp(i alpha),  0<r<1, cos(alpha)>0,
    z_mu=1/u,  P_a(z)=X(a(1-z))/X(a),
    A=a q(a)=sum_mu nu Re u>0.

The angle is that of u (the negative of the angle of z_mu);
sin² is unchanged under that choice. By SCSRW/SAWC the sum
of nu r is finite. We retain the inherited verified height
T=3*10^12, so marks with d!=0 have gamma>T and |alpha|<1/T.
Set c_T=1-1/(2T^2)>0; then sum nu r ≤ A/c_T. The height
verification itself is not rerun. All arguments on actual
unknown marks are divisor identities. No zero positions are
inputs to the fresh arithmetic calculation.

The old positive signed-defect variance of SCAR, in these
coordinates, is exactly

    V_(a,1)=(1/A) sum_mu nu (Im u)^2
           =(1/A) sum_mu nu r² sin²(alpha).              (1)

Indeed Im u=-a d/|a+mu|², so (1) is SCAR-5's
a/q weighted d²/|a+mu|^4. This is nonnegative and equals
zero iff RH. No redefinition of V or Śūnya is used.

Throughout, an original radius R>1 is admissible when no
|z_mu| equals R. For a local sum use precisely the original
marks with |z_mu|<R, including multiplicities. Its relative
winding H_a(R) is half the nonreal multiplicity by SCSRW
(and not the total winding W_a). At thresholds take one-sided
limits as in the frozen results. The full source is the
monotone union of these finite windows.

## SRCA-1. Original radial weight at every Lambda depth

At positive integer power m, the actual product is
P_(a,m)(z)=prod_mu (1-u^m z)^nu. Its powered mark is
u^m=r^m exp(i m alpha). Ordinary imaginary-power energy
contains r^(2m) and hence can lose even nonzero phase data as
m grows. Define the following **derived radial-weighted
reading**, using the declared original anchor scale:

    D_m(u)=r sin(m alpha)=r^(1-m) Im(u^m),
    E_m(R)=(1/A) sum_(|z_mu|<R) nu D_m(u)^2.            (2)

For the full source omit R. Since r²≤r, the series converges
and E_m≤1/c_T. The first level E_1 is the old V_(a,1),
or its window partial sum V(R). At a powered zero the original
weight r²=|z_mu^m|^(-2/m) is available from its modulus.
Consequently E_m is computable as a sum from the powered
divisor with multiplicities even at phase collisions; no
disambiguation of coincident labels is needed for this sum.
This is a different reading from raw powered amplitude.
No assumption that all individual labels are available from
a single powered layer is made.

For every alpha, |sin(m alpha)|≤m|sin alpha|, obtained by
taking imaginary parts of exp(i m alpha)-exp(-i m alpha)
and factoring the difference of powers. Thus

    0≤E_m(R)≤m² V(R),    0≤E_m≤m² V_(a,1).              (3)

This uses only the actual previous V and is no sign-cancellation
claim. The same result follows for finite windows without
any infinite interchange.

## SRCA-2. Uniform adjacent-layer retention, no small-angle gap assumed

For arbitrary alpha and positive integer m the exact identity is

    sin²(m alpha)+sin²((m+1)alpha)
         =1-cos(alpha) cos((2m+1)alpha)
         ≥1-cos(alpha),                                 (4)

because cos(alpha)>0 on this source. Also
sin²(alpha)=(1-cos(alpha))(1+cos(alpha))≤2(1-cos(alpha)).
Multiplying by the original positive weights and summing gives

    E_m(R)+E_(m+1)(R) ≥ J(R) ≥ V(R)/2,
    J(R)=(1/A) sum_(|z_mu|<R) nu r²(1-cos alpha).        (5)

The same inequalities hold on the full source by nonnegative
summation. In fact J≤V, by 1+cos(alpha)≥1. In SCAR's notation
1-cos(alpha) is the original relative width ell of a mark.
All of (5) holds for arbitrary m, not merely the narrow powers
m≤T avoiding aliases individually. Thus there is an unconditional
uniform **relative** retention bound throughout the adjacent,
radially compensated Lambda tower. If V>0, every adjacent pair
must carry at least V/2 of old variance, even if one layer
has zero sine for that mark. No cancellation between different
marks is used. No new absolute positive lower bound for V is
implied by this relative inequality.

For each mark, both sin(m alpha) and sin((m+1)alpha) vanish
iff alpha is an integer multiple of pi: subtract the two
integers in m alpha=k pi and (m+1)alpha=l pi. Since
cos(alpha)>0, this is exactly the original real seam.
Thus the two consecutive layers cannot jointly alias an
off-real mark into the seam, irrespective of collisions
within either power. This sharpens the old coprime layer
count by adding the quantitative lower bound (5).
The claim is about the declared original radial weighting;
an uncorrected r^(2m) layer does not obey (5).

## SRCA-3. IRPS gives exact rank conservation of relative RH winding

For proof in a finite original window label the multiset
(including repetitions) once as in the divisor identity.
Take the existing finite positive coordinate sector with
one real slot per occurrence and two complementary slots
per occurrence. Define E:V→W on its marked basis by

    E e_mu=(D_m(u) e_(mu,1)+D_(m+1)(u) e_(mu,2)),
    b_mu²=D_m(u)²+D_(m+1)(u)².

The positive pairing is simply that of the admitted IRPS
graph carrier on this finite list, not a Hilbert-space
foundational replacement. Because distinct occurrences
have disjoint coordinate supports, E*E has diagonal b_mu².
It is zero on a slot iff that original occurrence is real
by (4). Set S=[[0,-E*],[E,0]] as in IDS and IRPS. Then

    rank E=2 H_a(R),
    rank S=4 H_a(R),
    ||E||_HS²=A(E_m(R)+E_(m+1)(R)).                     (6)

The factors of two count conjugate occurrences and the
skew block respectively. Pairwise matching is used for
this proof representation. A single powered marginal
does not give these labelled maps, but the actual original
divisor determines both and (5) uses only marginal sums.

Apply the specified IRPS feedback n times at fixed m,R,
not a redefinition of Lambda depth. IRPS-2 preserves the signed complementary direction on each
nonzero slot, whose magnitude becomes f^n(b_mu), where
f(t)=t³/(1+2t²). In particular,

    rank E_n=rank E=2 H_a(R),
    rank S_n=4 H_a(R),            n finite,
    ||E_n||_HS²/A ≤ 4^(-n)(E_m(R)+E_(m+1)(R)).          (7)

The kernel and image are unchanged. The scalar update for
the two-vector column v is v→v b²/(1+2b²), so it is
rational on rational controls even without a square root.
The inherited source coordinates for actual marks need
not be rational. The limit of E_n is zero regardless of
whether the original H is zero; if H>0, every finite
rank is positive. Hence neither infinite feedback depth
nor local cubic shrinkage can prove H=0. Doing that would
discard precisely the integer the rank represents.

For the unbounded source the same *coordinatewise* construction
and squared sums extend by the summability established in
SRCA-1. Equation (7)'s energy bound follows by summing the
per-slot inequalities; the finite-window rank statement
requires no infinite rank calculus or unbounded inverse.
If one takes the unbounded positive source sum first the
residual still tends to zero by its explicit uniform factor.
The old V may remain nonzero. This is not source-faithful
vanishing of the original residue.

The IRPS correction ledger M_n with U_n=C(S_n) satisfies
M_n U_n=U_0=C(S) on every finite bank. Hence the complete
record has the exact original rank (6), by inverse Cayley
of M_n U_n, and retains it even when U_n→I, M_n→U_0.
The full finite residual is invertible as in IRPS-4;
no requirement to store arbitrary histories is imposed.
The actual off-line count is not computed by this identity:
it reconstructs whatever original comparison is supplied.
Source reconstruction, rank preservation, residual decay
and source rank zero are four different statements.

## SRCA-4. Monotone all-depth Abel detector with integer threshold

Let 0<t<1 order the depth weighting, not the feedback step.
Put

    L_t(R)= [4t(1-t)/(1+t)] sum_(m≥1) t^(m-1) E_m(R).

Using the geometric series on exp(2i alpha), or taking real
parts of exp(2i alpha)/(1-t exp(2i alpha)), gives the exact
positive kernel

    L_t(R)=(1/A) sum_(|z_mu|<R) nu r²
           [4t sin²(alpha)/((1-t)²+4t sin²(alpha))].     (8)

For example (1-t)sum t^(m-1) cos(2m alpha)
=(1-t)(cos(2alpha)-t)/(1-2t cos(2alpha)+t²).
Subtract this from one and use sin²=(1-cos(2alpha))/2,
then multiply by 2t/(1+t) to obtain (8). Interchange for
the full source is legitimate by nonnegative summation
or absolute convergence against sum nu r²/A≤1/c_T.

The kernel is zero on a real mark. On any nonreal mark it
increases monotonically from zero to one as t rises to one,
since (1-t)²/(4t) decreases to zero. Therefore monotone
convergence gives, unconditionally,

    lim_(t→1^-) L_t(R)=Z(R)
           =(1/A) sum_(|z_mu|<R,d!=0) nu r²,            (9)

and the same finite limit Z on the full source (even if
its unweighted off-real count were infinite). In a finite
window r>1/R implies

    Z(R) ≥ 2 H_a(R)/(A R²).                            (10)

In particular a certified upper bound Z(R)<2/(A R²)
forces H_a(R)=0 exactly. No assumption of simple zeros
or lower angular separation is required for the statements
(8)-(10). They convert depth averaging into a positive
nonreal-rank detector, rather than interpreting any one
small response as a count. The original V is also bounded
above by Z (because sin²≤1). The converse limit implication
Z=0 iff RH is immediate, but is not claimed as a proof of
Z=0.

There are explicit finite arithmetic error and resolution
bounds. From E_m≤1/c_T,

    0≤L_t-L_t^[M]≤[4t/(1+t)] t^M/c_T,                   (11)

where L_t^[M] retains m=1,..,M. From (8) or (3),

    0≤L_t≤min(1/c_T, 4t V_(a,1)/(1-t)²).               (12)

For the second bound use the denominator ≥(1-t)²,
or sum m² t^(m-1)=(1+t)/(1-t)^3. These inequalities hold
with the corresponding window V(R) as well. If
epsilon=(1-t)/(2 sqrt(t)), the kernel is sin²(alpha)/
(epsilon²+sin²(alpha)); on |sin alpha|≥epsilon it is
at least 1/2. So (at this resolution) L_t(R) bounds the
number of such marks via their retained weight. It has
no positive uniform lower bound on the smaller displacements.
As t approaches one, the small old-V bound in (12) becomes
ineffective. The step t→1 cannot be exchanged with just
choosing a finite tiny observed L_t. This is the exact
remaining analytical obstruction of this rank/memory route.

## SRCA-5. Actual arithmetic contour realization, no zero oracle

The observable E_m(R) has a direct contour expression in
the original actual holomorphic function. For radii rho≥1/2
avoiding zeros define

    N(rho)=(1/(2pi i)) int_(|z|=rho) omega_a,
    C_k(rho)=(1/(2pi i))
       [int_(|z|=rho) z^(-k) omega_a
        -int_(|z|=1/2) z^(-k) omega_a],
    omega_a=(P_a'/P_a) dz=-a q(a(1-z)) dz.

Since all |z_mu|>1 the inner contour contains no divisor.
The subtraction cancels the artificial pole at z=0 when
k>0. By the residue theorem the jumps of C_k are
sum nu u^k over the corresponding original radius, real
by conjugation. N's jumps are the full multiplicity.
The signed measure d C_k therefore has total variation
at most W_a(R) on a bounded window, since r<1.

As R avoids thresholds, the following Stieltjes integrals
over [1/2,R) are exact finite sums:

    E_m(R)=(1/(2A))[
        int rho^(-2) dN(rho)
       -int rho^(2m-2) d C_(2m)(rho)].                   (13)

Indeed at each mark rho=1/r, the second integrand has
value rho^(2m-2) r^(2m) cos(2m alpha)=r² cos(2m alpha);
the first r². Their difference divided by 2 is exactly
r² sin²(m alpha). There is no use of signed measures in
a positivity argument except for this exact equality;
nonnegativity follows from (2). This formula uses
the actual prime–Gamma germ through its entire normalized
P_a, not input hypothetical locations or an assumed
root matching across powers.

There is a completely finite approximation contract for
fixed R and finite m. Partition [1/2,R] at admissible
rational radii; by local discreteness such partitions of
arbitrarily small mesh exist. Approximate the two Stieltjes
integrals by weights at one endpoint times differences of
N and C_k. On that compact interval the weights are
uniformly continuous, and both measures have variation
at most W_a(R). Thus the error is bounded by W_a(R)
times the sum of the two maximum weight oscillations at
the mesh (and divide by 2A). Include the interval errors
of each acquired contour value multiplied by its
corresponding weight in the triangle inequality.
This handles multiple roots and radial collisions
without matching them.

To justify acquisition without a zero oracle, SAWC gives
polynomial B(z)=sum B_j z^j, analytic error e_0 on a larger
fixed disk and a finite mesh certificate for boundary
nonvanishing. The derivative can be enclosed too:
if |b_j-B_j|≤eps_j and e_j≤C^j/j! for the actual
coefficient magnitudes, then

    |P_a'-B'| ≤ sum_(j=1)^N j eps_j R^(j-1)
                       + C sum_(j≥N) (C R)^j/j!

on that disk. The latter geometric-ratio tail tends to zero,
and is bounded by C (C R)^N/[N!(1-C R/(N+1))]
when N+1>C R. If |B|≥b>e_0 on a particular contour,
letting e_1 be the derivative error and D bound |B'|,
one has pointwise

    |P_a'/P_a-B'/B|
        ≤ e_1/(b-e_0)+D e_0/[b(b-e_0)].                 (14)

This is the difference of the two ratios, bounded by
the triangle inequality. Exact SAWC winding gives N;
rational quadrature of z^(-k) B'/B on a rational circular
parametrization gives C_k with arbitrary precision using
the same positive denominator margin and bounded
derivatives on the pieces. Inequality (14), integrated
with the explicit length and rho^-k factor, supplies
the original-source error. No undefined interchange of
Euler prime sums on the contour is made. For each fixed
admissible R, finite partitions, and fixed degree and
depth, the pinned SAWC prime–Gamma derivatives at s>1
can be enclosed to arbitrarily high precision. This is
a finite acquisition theorem, not a claim to have evaluated
an unknown-radius arithmetic winding or all-order root data.

## SRCA-6. Fresh actual prime arithmetic at s=39

At the new anchor s=39, a=(39-1/2)^2=5929/4, we
independently enclose q(a) directly from (0). In contrast
to the earlier high-precision adapter, the small Python
certificate only needs zeroth order, at two finite prime
cutoffs M=128,256, and does not replay any old files.
All interval operations are outward rational. The following
elementary ingredients justify the certificate.

For y in [1,2], t=(y-1)/(y+1), the logarithm is enclosed
by the finite atanh series 2 sum_(j=0)^(n-1)
t^(2j+1)/(2j+1) and its positive tail bounded by
2 t^(2n+1)/[(2n+1)(1-t²)]. Rescale any positive rational
by powers of two. Enclose pi by Machin's identity
pi=16 atan(1/5)-4 atan(1/239) with alternating series
error (identity follows by tangent addition with the
angles in the principal branch). For x=s/2>0 and integer N,
the digamma recurrence and integral comparison give

    log(x+N)-sum_(j=0)^(N-1)1/(x+j)-1/(x+N)
      ≤ psi(x) ≤ log(x+N)-sum_(j=0)^(N-1)1/(x+j).

For proof use the standard defining limit
psi(x)=lim_(L→∞)(log L-sum_(j=0)^(L-1)1/(x+j)).
For a decreasing reciprocal function compare the tail sum
from j=N with its integral from N to L (their difference
lies between zero and 1/(x+N)). The stated bounds follow.
This coarse enclosure is sufficient for the normalization.

For the omitted prime powers after enumerating every p≤M,
the whole remaining prime sum satisfies

    0 ≤ sum_(p>M) log p/(p^s-1)
      ≤ 2 sum_(n>M) n^(1-s)
      ≤ 2 M^(2-s)/(s-2).

Here log p≤p, p^s≥2, and the last inequality is
monotone integral comparison. Each admitted prime factor
log(p)/(p^s-1) already includes all its powers. Thus the
certificate encloses the complete Euler and Gamma germ at
its legitimate anchor, and not simply a truncated prime sum.

At this anchor the certificate proves q(a)>0 and overlaps
the two independently truncated intervals. Let q_lo be
the positive lower rational endpoint. The inherited SCAR
bound B_6=6 T^(-5)[30/5+1/25] gives

    V_(a,1) ≤ a B_6/q_lo < 1.8 × 10^(-56) < 10^(-55).                     (15)

Indeed |d|=2 gamma |delta|<gamma, and |a+mu|≥a+c>gamma²
since a>delta²; hence (Im u)^2≤a² gamma^(-6) on the
actual unverified nonreal tail, and (1) and the inherited
B_6 prove (15). The positive real marks contribute exactly
zero. This is a fresh actual prime normalization and
unconditional upper envelope, not a determination of
actual unknown V or Z. It implies for all m, feedback
depth n, and original windows,

    0≤E_m(R)≤m² 10^(-55),
    0≤||E_n||_HS²/A≤4^(-n)(m²+(m+1)²) 10^(-55),
    0≤L_t(R)≤4t 10^(-55)/(1-t)².

Since the inherited height bound excludes any nonreal
mark within |z_mu|≤1+(T²-1/4)/a, the rank (6) and the
entire compensated energy and Abel detector are exactly
zero in that window at every layer and depth. This is the
same earlier height information in a fresh normalized
coordinate, not a new verified zero-height extension.

## SRCA-7. Negative controls and failed exact-zero step

A synthetic conjugate pair in the admitted geometric sector
can have arbitrarily small alpha without changing its
nonreal multiplicity. For example fix r=10^-26 and let
u=r[(1-h²)+2ih]/(1+h²), with h>0 rational arbitrarily
small, and include its conjugate of multiplicity one.
At the fresh anchor, mu=a/u-a has c>T² and d²<c for
all sufficiently small h (easy by continuity at h=0).
This implies gamma²>c>T² and |delta|<1/2 in the
ordinary folded chart. It is not an alternative actual
xi divisor. As h→0 its imaginary part and original
variance vanish in the limit; at each h>0 the window rank
of S in (6) remains four for every pair of adjacent powers
and every finite feedback stage. At the same radius a
real-only double mark has rank zero. Both have full winding
two. The normalization A of each synthetic bank is positive.
For any finite collection of m,t values bounded away from
t=1, all E_m and L_t tend to zero, but the Abel limit
Z=2r²/A of the nonreal pair at each h>0 stays nonzero
and tends to r, not zero as h→0. Thus finite-depth or
finite-resolution silence cannot be promoted into a
certificate that the limiting rank is zero.

Even at fixed actual a, the integer-count smallness issue
persists as the source radius tends to infinity: the
weight 1/R² in (10) shrinks. For a hypothetical nonzero
original mark at an arbitrarily high height its weight
and signed amplitude can be arbitrarily small in the
admitted geometry. No source-uniform positive threshold
follows from (15). In particular the exact unforced
feedback limit zero is valid on *every* bank, including
such a pair. The correction ledger then records a
nonzero original rank. This is why it cannot establish
the zero of the original signed arithmetic variance.
To close RH via this route one would need actual arithmetic,
not generic feedback, to control Z(R) by a strict bound
less than 2/(A R²) at every admissible R (or directly
show the off-seam count zero). The explicit majorant
(12) does not give that control uniformly as t→1.
No new positivity, gap, rank-collapse or source law is
inserted to supply it.

## SRCA-8. Evidence and exact remaining gate

Pinned source file Git blob SHA-1 values:
- IRPS at #449: c5b6e74b8f753d48167aae11771d483f89d6187f
- SCAR theorem: db9bfd102eacccf647d61cb41d39f4d39140dc53;
  SCAR actual certificate: 079ca82cb6a43bba3ee448541d7e17b7d92695b5
- SCSRW: 95e107c532a6ad892f30fbedeed125f1cb32c98d
- SAWC: d1b33bf7e8d7420d64a5b56cbae4ef71ec6c6ba0

The external RH draft sources were read at the pins,
not merged and not replayed. The local IRPS source byte
pin is checked. The [Python verifier](verify.py) performs
fresh actual prime arithmetic only at s=39, rigorous
rational interval bounds, exact rational synthetic
adjacent-layer/feedback/Abel controls and negative tests.
[Certificate](CERTIFICATE.json) distinguishes actual
arithmetic from geometric controls. The known height
and divisor growth are inherited, not independently
reproved by the executable. The general statements are
the written arguments, not finite tests. No unknown actual
rank, off-real count, high-order coefficient or new
verified zero height is reported. The exact remaining
source obstruction from SAWC is still open; the positive
Abel detector makes the missing uniform tail control
explicit in the rank-and-correction representation.

**RH OPEN.** No new foundational assumption or change in
classical RH; no physical law, Yang–Mills claim, or
independent external proof review.
