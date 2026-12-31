# SHPC-1–8 — Śūnya scalar prime cancellation and exact vertical-growth detector

31 December 2026 IST · Author: Monty.

Continuation of [SHDC, PR #457](https://github.com/Monty-Dabas/Publications/pull/457)
at 6a2bda3f91851ff99c929c69ef398e38ce948d0a, theorem
blob 90d522c54ffdbc4d797e373a2374f8a7741869ee.
SAAI interval-code blob 7cdc037d67f0ba0847a42172b3a874b9352c3566.
Use the already frozen folded divisor and prime–Gamma
Gaussian trace of SHBU/SHRP. No new foundation, zero
definition, changed frozen proof, or new verified
height. The inherited finite height T=3*10^12 is not
reverified. **RH OPEN.**

**Central results.** At ANY fixed positive real heat
time, the one-sided vertical exponential growth rate
of the genuine complex heat trace is exactly the
supremum of the absolute imaginary parts of the
folded source (possibly infinity). This is proved by
an acute-sector maximum principle and contour
continuation of the actual arithmetic log derivative,
not by ignoring oscillations or assuming a dominant
finite deck. The continuous prime-density contribution
cancels the explicit pole term identically. The
remaining scalar oscillatory Gaussian prime discrepancy
then has exactly the same vertical growth rate, and
the same threshold for exponentially weighted L1/L2
integrability. Zero growth is equivalent to the
completed correction budget being zero. A further
exact result gives the positive *absolute* mass growth:
quadratic exponential rate 1/(4t) even if RH holds.
Thus absolute prime-term estimates or finite frequency
certificates cannot settle the required scalar
cancellation. No actual infinite-frequency growth
rate or unknown off-real count is evaluated.

## 0. Frozen source and arithmetic

Use the actual folded entire product X and
q(a)=X'(a)/X(a)=sum_mu nu/(a+mu), as in SRCA/SHBU.
The marks are mu=c+id=(gamma-i delta)^2,
gamma>0, |delta|<1/2, c>0, conjugacy, positive integer
multiplicity nu. In particular |d|<=sqrt(c+1/4)
<=sqrt(c)+1/2. The absolute source norm
S=sum nu/(1+c)<infinity. Fresh outward h1 arithmetic
at s=45 and s=47 proves S<32 using the pinned
source bound. The meromorphic q has a simple pole
at -mu with residue nu for every distinct mark,
and no other poles; normal convergence off poles
follows from S. The actual q values at positive
a follow from the prime–Gamma log derivative.
Do not use an Euler product outside its admitted
domain.

Let

    H(z)=sum_mu nu exp(-z mu), Re z>0.

The sum is holomorphic on the full indicated
half-plane: on any compact Re z>=epsilon, |Im z|
<=K, absolute terms are bounded by
exp(-epsilon c+K sqrt(c)+K/2), summable by S.
For Re a>0 its Laplace transform is

    q(a)=integral_0^infinity exp(-a r) H(r) dr.          (1)

This follows by termwise absolute integration
(sum nu/(Re a+c) finite). On a finite real interval
near zero, H(r) is absolutely integrable as well:
sum nu integral_0^t exp(-r c)dr finite by S.
These facts justify the subsequent contour argument
even with infinitely many off-real marks.

For fixed t>0 define

    g_H(t)=limsup_(y->+infty) log^+|H(t+iy)|/y,
    d_*=sup_mu |Im mu| in [0,infinity].

Here log^+ x=max(0,log x) with log^+0=0.
By conjugacy d_* is also the supremum of positive
imaginary parts or zero if all marks are real.
SHDC's J_* is the number of distinct nonreal
pairs, not d_*. They vanish simultaneously, but
a positive d_* need not determine the count.

## SHPC-1. Exact vertical exponential growth theorem

If d_* finite, direct summation gives

    |H(t+iy)|<=exp(d_* y) sum nu exp(-t c), y>=0,

and the sum is finite; thus g_H(t)<=d_*.
The inequality is also true if d_* is infinite.
The converse cannot be proved by assuming a single
term dominates all other complex exponentials;
imaginary parts may have no largest value and
oscillatory cancellations can be substantial.
We instead prove the following maximum-principle
propagation lemma and use the genuine poles.

### Sector lemma

Fix t>0. For x,y>=0 the strip geometry and S give

    |H(t+x+iy)| <= C_t exp(y/2+y²/[4(x+t/2)]),
    C_t=S(1+2/t).                                      (2)

Indeed multiply each summand by 1+c, bound
(1+c)exp(-t c/2)<=1+2/t, and maximize
-(x+t/2)c + y sqrt(c) over c>=0.

Suppose b>=0 and |H(t+iy)|<=M exp(b y) on the
positive vertical ray. Then for any eta>0 there
is C_(eta,b,t) such that

    |H(t+x+iy)|<=C_(eta,b,t) exp(eta x+b y),
                    x,y>=0.                           (3)

Proof: choose 0<theta<pi/2 sufficiently small that
k=tan theta obeys k/2+k²/4<eta (strict). In the
subsector y<=k x, (2) directly yields (3), even
without b y. In the remaining acute sector
theta<=arg w<=pi/2, w=x+iy, the analytic
f(w)=H(t+w)exp(-eta w+i b w) is bounded on both
bounding rays, by (2) on the lower ray and by the
assumed vertical bound on the upper ray. Everywhere
in the sector its growth is at most exp(O(1+|w|²))
by (2). For a detailed elementary Phragmen–Lindelof
argument, take rho strictly between 2 and
pi/(pi/2-theta); let theta_mid=(theta+pi/2)/2.
The real part of exp(-i rho theta_mid) w^rho is
at least kappa |w|^rho throughout the sector,
where kappa>0. Use the analytic branch of w^rho
on the open sector. Multiply f by
exp[-epsilon exp(-i rho theta_mid) w^rho].
Its modulus on the two rays is at most the same
boundary maximum, and on a sufficiently large
outer arc it tends to zero. Apply maximum modulus
on truncated sectors (the small inner circle
tends to the continuous value at the origin),
then epsilon decreases to zero. Thus f is bounded
in the sector. This proves (3), with no
growth assumption uniform in t required.

### Pole exclusion from any vertical growth cap

Assume g_H(t) is finite and take b>g_H(t). By
definition and continuity the vertical bound in
the lemma holds. Fix any eta>0. In (1) for
Re a>eta, Im a<-b, split the integral at t and
deform the ray from t to t+infinity to the ray
from t to t+i infinity:

    q(a)= integral_0^t exp(-a r) H(r) dr
         + i exp(-a t) integral_0^infinity
                          exp(-i a y) H(t+iy) dy.       (4)

To check the deformation, use the rectangle
with vertices t,t+R,t+R+iR,t+iR. By (3),
|exp(-a(t+x+iy)) H(t+x+iy)| is bounded by a
constant times exp[-(Re a-eta)x + (Im a+b)y].
The far vertical and horizontal edges tend to
zero as R increases, and both wanted ray integrals
converge. Cauchy's theorem yields (4).

The first term of (4) is entire in a by the
near-zero integrability above. The second is
holomorphic on the ENTIRE open half-plane
Im a<-b by the vertical bound (regardless of
Re a). The actual meromorphic q agrees with
the right side in the nonempty open region
Re a>eta, Im a<-b. Uniqueness of meromorphic
continuation then forces q to have no poles
anywhere in Im a<-b. But a mark with d>b would
give the genuine pole -mu there, residue nu>0.
Therefore no such marks exist and by conjugacy
d_*<=b. Take b decreasing to g_H(t).

If g_H(t) infinite, the earlier direct upper
bound prevents d_* from being finite. Consequently
for every real t>0, including the extended value:

    g_H(t)=d_* .                                        (5)

This is a scalar, time-independent recovery of
maximum folded displacement. It does not rely on
a uniform finite-rank comparison, unknown zero
positions, or any foundational change. In
particular RH iff g_H(t)=0 at any ONE t>0.
If RH holds, |H(t+iy)|<=H(t) simply by the
all-real source. Conversely even a subexponential
vertical trace forces RH. There is no claim
that the trace of the actual source is bounded
or subexponential unconditionally.

## SHPC-2. Exact cancellation of the continuous pole contribution

SHBU's prime–Gamma Gaussian heat identity extends
holomorphically to Re z>0, with principal sqrt:

    H(z)=exp(z/4)+[c_g+I(z)-2P(z)]/(4 sqrt(pi z)),
    c_g=psi(1/4)-log(pi),
    I(z)=integral_0^infinity g(v)(1-exp(-v²/(16z)))dv,
    g(v)=exp(-v/4)/(1-exp(-v)),
    P(z)=sum_(n>=2) Lambda(n)n^-1/2
                                exp(-log(n)^2/(4z)).

Indeed the Gaussian series converges normally on
compact subsets since Re(1/z)>0 there. The integral
converges locally normally by g(v)<=1/v+1 near zero
and exponential decay at infinity. Both sides are
holomorphic on that half-plane and agree on the
positive real ray by SHBU.

Replace the prime measure by the explicitly
declared continuous density only for a subtraction,
not as a substitute source:

    C(z)=integral_0^infinity exp(u/2-u²/(4z)) du,
    E(z)=P(z)-C(z),
    R(z)=integral_(-infinity)^0 exp(u/2-u²/(4z))du.

Completing the square on real positive z and
then holomorphic continuation gives the exact
identity C(z)+R(z)=2 sqrt(pi z) exp(z/4).
Consequently the explicit pole cancels **exactly**:

    4 sqrt(pi z) H(z) = c_g+I(z)+2R(z)-2E(z).            (6)

For every Re z>0, |R(z)|<=2.
Since |1-exp(-w)|<=|w| for Re w>=0,
|I(z)|<=(16|z|)^-1 integral_0^infinity v²g(v)dv.
The integral is finite; a simple bound is 257:
on (0,1] use g<=1/v+1, on [1,infinity) use
g<=2 exp(-v/4). Thus c_g+I(z)+2R(z) is uniformly
bounded on each vertical line t+iy (t>0).
The factors sqrt(pi z) and its reciprocal have
only polynomial growth or decay there.

By (5) and (6),

    limsup_(y->+infty) log^+|E(t+iy)|/y = d_*,
                     at EVERY fixed t>0.               (7)

To justify equality even for zero or infinite
growth rate, each absolute value is bounded
by a constant times 1 plus the other absolute
value times a polynomial in 1+y; after log^+
and division by y those polynomial factors
give zero. In particular the completed SHDC
correction budget J_* vanishes iff (7) is zero.
It is also equivalent to the scalar bound
E(t+iy)=O_t(sqrt(1+y)): RH implies this via
the all-real bound in SHPC-1 and (6); such a
bound implies (7) is zero. These are actual
prime-only oscillatory Gaussian expressions
for the remaining gate, not evaluation of it.

## SHPC-3. Equivalent averaged prime-cancellation gate

The same rate is recoverable through exponential
integrability, not just pointwise limsup. For a
continuous f(y) on y>=0 define

    B_1(f)=inf{b>0 : integral_0^infinity
                                 exp(-b y)|f(y)|dy<infinity},
    B_2(f)=inf{b>0 : integral_0^infinity
                            exp(-2b y)|f(y)|²dy<infinity},

using inf empty set=infinity. We prove

    B_1(H(t+i .)) = B_1(E(t+i .))
                 = B_2(E(t+i .)) = d_* .               (8)

Upper bound for H and E when d_* finite follows
from (5)/(7): every b>d_* has convergence. For
the lower bound for H, suppose the weighted L1
integral at b>0 is finite, even if its pointwise
growth need not a priori be controlled. Form the
analytic primitive on Re w>-t:

    G_b(w)=integral_0^w exp(i b u) H(t+u) du.

This half-plane is simply connected, so the
primitive is well defined. On the vertical ray
|G_b(iy)|<=integral_0^infinity exp(-b y)|H(t+iy)|dy,
hence it is bounded. On a lower small-angle ray
in the quadrant, (2) along the straight path
gives |G_b(w)|<=C |w| exp[(k/2+k²/4)x].
For every eta>0 take k sufficiently small so the
exponent is <eta/2, and absorb the factor |w|
along the ray into exp(eta x/2). Throughout
the quadrant the straight-path estimate gives
growth exp(O(1+|w|²)). The same acute sector
argument as in SHPC-1, now for G_b(w)exp(-eta w),
gives |G_b(x+iy)|<=C_eta exp(eta x) everywhere
in the quadrant. For each fixed x>0 Cauchy's
derivative estimate on a fixed small disk
around x+iy for large y shows |G_b'(x+iy)|
bounded uniformly in y. Since
G_b'(x+iy)=exp(i b(x+iy))H(t+x+iy),
we obtain |H(t+x+iy)|<=C_x exp(b y). Equation
(5) at t+x now implies d_*<=b. This reasoning
also covers the possibility d_*=infinity,
when no finite b can work.

For E use (6), the bounded remainder and
polynomial factors; E weighted L1 integrability
at b implies H weighted L1 integrability at b,
and H weighted L1 at b implies E integrable
at every b+epsilon. The two infima coincide.
If E weighted L2 is finite at b, Cauchy–Schwarz
gives weighted L1 at every b+epsilon; hence
B_2>=d_*. Conversely (7) gives L2 at any b>d_*.
This proves (8) even with an empty integrability
set, and no assertion about convergence at the
endpoint b=d_*.

Thus the original question is equivalent also
to finite exponentially weighted scalar
discrepancy energy at every b>0, at a single
positive t. This is stronger than testing finitely
many Gaussian samples or moments and does not
assert positivity of an arbitrary external
reference.

## SHPC-4. Exact actual arithmetic residual and the missing cancellation

Let psi_P(x)=sum_(n<=x) Lambda(n) (Chebyshev prime
function, distinct from Gamma digamma). With
w_z(x)=x^-1/2 exp[-(log x)^2/(4z)], the discrepancy
has the exact Stieltjes form

    E(z)=integral_(1,infinity) w_z(x) d(psi_P(x)-x+1).

The integrator has value zero at x=1. Integration
by parts is justified by absolute Gaussian decay
in log x and the elementary bound
psi_P(x)<=x log x; the boundary at infinity tends
to zero. With R_P(u)=exp(-u/2)[psi_P(exp u)-exp u+1],
the residual becomes

    E(z)=integral_0^infinity R_P(u)
           (1/2+u/(2z)) exp(-u²/(4z)) du.                (9)

This is actual prime counting discrepancy, with
the continuous main contribution removed. It
does not assume square-root prime error. For
fixed t>0, if a bound |R_P(u)|<=C(1+u)^k were
available, the absolute integral in (9) would
be bounded by a polynomial in 1+y via the
Gaussian integral and Re(1/z)=t/(t²+y²);
(7) would yield RH. Such a bound is NOT established
here. More generally, it suffices to prove
|R_P(u)|<=C_epsilon exp(epsilon u^(2/3))
for every epsilon>0. To see this, set
a=t/(4(t²+y²)) and use

    epsilon u^(2/3) <= (a/2) u²
                       + C epsilon^(3/2) a^(-1/2),

by maximizing the difference in u (an absolute
constant C suffices). The remaining Gaussian
has damping a/2; its polynomial factors in
(9) yield log^+|E|/y bounded above by
C'_(t) epsilon^(3/2)+o(1).
Let epsilon decrease to zero. This is a
sufficient error criterion, not a proved
prime estimate. The exponent estimate is
elementary: put v=u^(2/3) and maximize
epsilon v-(a/2)v³. Thus no cancellation has
been inferred from the constant continuous
density subtraction alone.

## SHPC-5. The absolute prime mass has exact quadratic exponential growth

For z=t+iy put a=t/[4(t²+y²)] and
define the positive absolute mass

    P_abs(z)=sum_(n>=2) Lambda(n)n^-1/2 exp(-a log(n)^2).

As y increases to infinity, a decreases to zero.
The actual prime measure has the elementary
lower bound psi_P(X)>=X/4 for all sufficiently
large real X. For proof take m=floor(X/2).
The integer binomial(2m,m) divides
prod_(p^k<=2m) p: each floor(2m/p^k)-
2floor(m/p^k) is 0 or 1. Therefore
psi_P(X)>=log binomial(2m,m)
>=2m log2-log(2m+1) >=X/4 eventually, by
the maximum central term in the binomial sum.
No prime number theorem or unproved zero
hypothesis is used.

Take X=exp(1/(4a)). For n<=X each of
n^-1/2 and exp(-a log(n)^2) is at least
its value at X, so

    P_abs(z)>= X^-1/2 exp(-a log(X)^2) psi_P(X)
             >= (1/4) exp(1/(16a)).

For the upper bound group n by integer
k<=log n<k+1. The count <=exp(k+1),
Lambda(n)<=log n<=k+1, and the weight <=
exp(-k/2-a k²). Hence

    P_abs(z)<= e sum_(k>=0) (k+1) exp(k/2-a k²)
       = e exp(1/(16a)) *
         sum_(k>=0) (k+1) exp[-a(k-1/(4a))²].

The last sum is O(a^-2) as a->0: group
integer k by j<=|k-1/(4a)|<j+1; each group
contains at most four integers, k+1<=
1/(4a)+j+2, and exp(-a j²)<=exp(-a j) for
integer j>=0. Sum the two geometric series,
using 1-exp(-a)>=a/2 for 0<a<=1.
Thus

    log P_abs(z)=1/(16a)+O(log(1/a)),
    lim_(y->infinity) (log P_abs(t+iy))/y²=1/(4t).       (10)

This exact absolute-mass growth holds on the
ACTUAL prime source even if RH is true.
Moreover C(z) itself equals the explicit
continuous main term minus R(z), and has at
most square-root growth on each vertical
line. The main positive mass is therefore
not small; its oscillatory cancellations
must be essential. A triangle-inequality
argument on the actual Gaussian prime
sum cannot prove the needed subexponential
discrepancy. Equation (10) is NOT a positive
lower bound on the complex |P(z)| or |E(z)|,
and does not imply existence of any off-real
mark.

## SHPC-6. Finite-frequency blindness control

For a finite artificial deck replace a real
doublet at c_0>T² by one pair c_0±i d,
0<d²<c_0, unit multiplicities, keeping any
other marks identical and real. The fold
geometry can be satisfied because
gamma²=(c_0+sqrt(c_0²+d²))/2>T²,
delta²=d²/(4gamma²)<1/4. The two heat traces
have difference

    2 exp(-t c_0) exp(-iy c_0)
                          [cosh(d(y-i t))-1].

For any finite window |y|<=Y the absolute
difference is at most
u² exp(u), u=d(Y+t), using the exponential
series and exp(-t c_0)<=1. Thus any desired
finite resolution can be attained by a
sufficiently small nonzero d even though
their vertical growth rates by (5) are 0
and d, and their correction budgets are
0 and 1. The verifier uses c_0=T²+1,
d=2^-64, t=1/512, Y=2^20, and checks the
explicit uniform difference upper <2^-85.
This is a synthetic nonreal control, not an
actual prime–Gamma source. It proves why
finite samples, even error-bounded over a
whole finite frequency range, cannot by
themselves prove the zero growth condition.

## SHPC-7. Fresh exact scalar arithmetic samples and bounds

The accompanying rational verifier independently
checks the actual complex discrepancy at
z=(1+i)/512 and z=(1+2i)/512 by two prime-power
cutoffs (32,64) and two continuum midpoint
partitions (256,512). Let
a=Re(1/(4z)), b=-Im(1/(4z)) at each sample.
Both a log2>16 so Lambda(n)<=n gives omitted
prime-power mass <= sum_(n>M) n^-15 <=
1/(14 M^14). Square roots, logs, exponential
and trigonometric values are outward dyadic
intervals: alternating exponent series after
halving, reciprocal for positive exponent,
Taylor cosine/sine after halving, double-angle
transport and Lipschitz enlargement for a
phase interval. All done by exact fractions or
integer grids; no unknown zero values.

For the continuum integral use
f(u)=exp(u/2-(a-i b)u²) on [0,1].
For v=a+|b|, |f|<=2exp(-a u²/2), hence

    |f''(u)|<=2(1/4+4v+8v²/a)  for 0<=u<=1,

using u² exp(-a u²/2)<=2/a and u<=1.
The complex midpoint error on that interval
with N equal panels is bounded by that
constant/(24 N²), by Taylor expansion about
each midpoint and integration. The omitted
u>=1 integral has absolute bound
exp[-(a-1/2)]/(a-1/2), enclosed using e>2.
The exact rational intervals from the two
independent cutoffs/partitions overlap and
certify the negative real and imaginary
parts of E at both sample points. These
signs are finite numerical facts, not a
global growth claim. Fresh actual source h1
enclosures at s=45,47 also recover S<32.
The elementary Chebyshev integer divisibility
and synthetic blindness bounds are checked
separately.

## SHPC-8. What remains

Equations (5), (7), and (8) extract the maximum
folded displacement without building any moment
rank and without presuming the actual off-real
count. The equality J_*=0 is equivalent to zero
of this scalar nonnegative threshold. The
continuous contribution cancellation in (6)
is exact and unconditional. But the genuine
prime discrepancy E still needs a subexponential
or polynomial bound on one fixed positive
vertical heat line (or equivalent averaged
cancellation). Neither the actual finite
sample intervals nor the absolute-mass estimate
(10) furnishes it. The previous finite-rank and
index-preservation theorems remain unchanged.
No assertion of actual correction budget zero,
RH proof, or new fundamental law is made.

Normal and optimized verifier receipts agree.
The infinite-variable proofs are analytical,
not numerical extrapolation. **RH OPEN.**
