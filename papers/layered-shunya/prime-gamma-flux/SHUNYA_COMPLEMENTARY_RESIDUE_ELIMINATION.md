# SRE-T1–8 — Śūnya complementary residue: exact signed Euler-log factorization and attempted elimination

29 December 2026 IST. Continuation of SCI PR #383 exact head
1e660c318abdca6deb156518d1fdcd90f3f4b44d. We test a possible
way to prohibit the nonconstant inner factor: factor the actual
source into independent positive, zero-free logarithmic cuts.
The arithmetic settles this proposed mechanism negatively.
We instead prove an exact signed logarithmic two-channel
factorization, quantify its necessary divergent complementary
normalizations and the actual finite centered logarithmic
balance, and identify the precise continuation gate for the
inner residue. A fresh finite complementary-word test
certifies failure of positive logarithmic-generator
factorization directly from actual primes. No actual
nonconstant-inner prohibition or RH proof is claimed.

## 0. Actual source, scope, and the candidate mechanism

Use [SCI](SHUNYA_CONSTRUCTIVE_INVERSE.md),
[CIC](CRITICAL_LINE_INFORMATION_CONSERVATION.md),
[PGS](PRIME_GAMMA_DIRECTED_STRAIN.md),
[FSO](FIXED_ORIGIN_SHUNYA_METRIC.md),
[PML](PRIME_MASS_LOCAL_GENERATOR.md),
[PSC](PRIME_SEAM_COHERENCE.md) and [PSB](PRIME_SIGNED_BALANCE.md).
The actual source and original signed EMK pairings are retained.
At the (s=1) pole-removed anchor,

    G(s)=(s-1) zeta(s)/s²,  G(1)=1,
    L(w)=G(1+w),   Re w>=0.

The native source anchor remains b0=57/2 (a0=3249/4);
actual archive SHA-256
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.
CIC gives L(w) as a Laplace transform of the probability
density e^-y g(y) on y>=0, with
g(y)=1-{exp(y)}+integral_0^y {exp(t)}dt, nonnegative and
integral e^-y g(y)dy=1. SCI's recovered output on the
Cayley disk is exp(B) J_in, residual 1-exp(B) J_in,
B=B(1/2). Its squared norm is exp(2B)-1 and the known EMK
and thin-seam bounds control this quantity, not its
vanishing. We seek a zero-free continuation of G to
Re s>1/2 (equivalently Re w>-1/2), not merely its
current Euler half-plane.

A candidate positive convolution law is a normalized
exponential of independent nonnegative cut contributions:

    L_pos(w)=exp(-d w - integral_0^infty (1-exp(-w t)) nu(dt)),
    d>=0, nu>=0, integral min(1,t) nu(dt)<infty.   (1)

This is the standard nonnegative infinitely-divisible
Laplace form (Lévy–Khintchine/Bernstein exponent).
We use only its displayed form and its differentiated
positive Laplace measure, so no unproved probability
assumptions about the actual G are inserted. Such a
form is a possible zero-free factorization tool, not a
necessary condition for zero-freeness. In particular
failure of (1) is not evidence against RH.

## SRE-T1. Exact logarithmic generator of the actual Euler source

For Re w>0 the absolutely convergent Euler logarithm gives
a specific analytic logarithm, fixed from positive real w,

    Phi(w)=-log L(w)
           =2 log(1+w)-log w
                         -sum_(p,k>=1) p^(-k(1+w))/k,

    Phi'(w)= 2/(1+w)-1/w+sum_(n>=2) Lambda_vM(n) n^(-1-w).
                                                               (2)

The pole and Gamma bookkeeping is the same as PGS/CIC.
Gamma is zero-free and was separated there; the term
-1/w is mandatory from the pole removal at s=1.
It cannot be ignored just because the completed scalar
mass is one. Thus

    Phi'(w)= integral_[0,infty) exp(-w t) dK(t),
    dK(t)=(2 exp(-t)-1) dt
             +sum_(n>=2) [Lambda_vM(n)/n] pointmass_(log n).
                                                               (3)

This signed measure is locally finite and every positive
real exponential tilt has finite total variation.
The atomic part is exactly the actual Euler von Mangoldt
source; it is not a model of the primes. Its continuous
part is positive only on 0<t<log 2, negative on t>log 2,
with the positive prime atoms remaining distinct even
inside that latter interval. Hence the true normalization
requires both signs. Exact conservation of a scalar
readout or of an EMK complementary pair does not change
the signs of (3).

## SRE-T2. Signed two-channel factorization at every positive Euler tilt

For a>0 and Re v>=0 set L_a(v)=L(a+v)/L(a). Integrate (3)
on the line segment from a to a+v; absolute convergence
and the removable behavior at t=0 justify the exchange.
This gives the exact signed logarithmic exponent

    -log L_a(v) = integral (1-exp(-v t)) dnu_a(t),

    dnu_a(t)= [2 exp(-(1+a)t)-exp(-a t)] dt/t
             +sum_(p,k>=1) p^(-k(1+a))/k pointmass_(k log p).
                                                               (4)

The positive part nu_a^+ is the sum of the positive
continuous piece on (0,log 2) and all prime atoms.
The negative part has exact density

    dnu_a^-(t)=1_(t>log 2) exp(-a t)(1-2 exp(-t)) dt/t.

Both satisfy integral min(1,t) dnu_a^±<infty for a>0.
Consequently two normalized zero-free factors on Re v>=0,

    L_(±,a)(v)=exp[-integral (1-exp(-v t)) dnu_a^±(t)],

obey the EXACT complementary reconstruction

    L_a(v)=L_(+,a)(v)/L_(-,a)(v).                 (5)

It is a quotient, not a product of positive exponents.
Both factors are actually admissible positive convolution
forms (1), but the actual source needs the inverse of the
negative channel. Every phase and sign of (4) is retained.
For v>=0, the continuous signed contribution in (4) equals

    2 log((1+a+v)/(1+a))-log((a+v)/a),

and the prime contribution is
log zeta(1+a)-log zeta(1+a+v).
These follow by the elementary Frullani identity
integral(e^-pt-e^-qt)dt/t=log(q/p), p,q>0, or by
differentiation under the integral. This gives an
independent exact actual arithmetic test of (5).

## SRE-T3. Both complementary normalization channels are essential

The total negative large-jump activity at tilt a is finite,

    N_-(a)=integral_(log 2)^infty
                         exp(-a t)(1-2 exp(-t)) dt/t.

As a decreases to zero,

    N_-(a)=log(1/a)+O(1).                         (6)

For instance for 0<a<1/log 2, split the integral at 1/a.
The unweighted integral on [log 2,1/a] is
log(1/a)-log(log 2); replacing 1 by exp(-a t) costs
at most integral_(log 2)^(1/a) a dt<=1.
The tail after 1/a is at most integral_1^infty exp(-u)du
after the substitution u=a t (using 1/u<=1).
The remaining correction 2 exp(-t) is absolutely integrable
from log 2 to infinity, independently of a. This proves (6).

The total prime activity is log zeta(1+a), which is
log(1/a)+O(a) by the actual simple pole with residue one.
The positive continuous channel has an allowed infinite
small-jump activity at 0; its (1-exp(-v t))-weighted
integral is uniformly bounded for fixed v>=0.
For fixed real v>0, the negative exponent in (5) grows
as log(1/a)+O_v(1), since its exp(-v t)-weighted
subtraction is uniformly finite. The positive prime
exponent also grows as log(1/a)+O_v(1) by (4). Thus

    L_(-,a)(v)->0 and L_(+,a)(v)->0 as a->0+ (v>0),
    L_(+,a)(v)/L_(-,a)(v) -> L(v)>0.              (7)

Individual normalized positive factors are not tight at
this limit (their transforms tend to zero away from
the origin). The original source ratio, however, retains
the exact finite normalized value and all cancellation.
This is a source-specific example of complementary
information that cannot be discarded even if normalization
appears to erase both factors. It is not a proof of
zero-free continuation to negative tilt.

## SRE-T4. Positive-only logarithmic completion is impossible, even with a positive reservoir

Suppose the actual normalized L has representation (1).
Its differentiated exponent has positive Laplace measure

    d delta_0 + t nu(dt).

Positive-real tilting gives finite measures. Uniqueness
of the Laplace transform of locally finite measures with
every positive exponential tilt implies that this measure
would have to equal dK in (3). For completeness, tilting
at any fixed w0>0 produces finite measures with identical
Laplace transforms for all v>=0; the pushforward x=e^-t
to [0,1] then has identical integer moments, hence
identical measures by polynomial density. Undo the tilt.
But dK has a strictly negative continuous density
on (log 2,infty), off its countable prime-atom set.
For example the interval (log 2,log 3) contains no
prime-power atom and has strictly negative mass.
Contradiction. L is not of form (1).

A stronger no-go: multiplying L by ANY normalized
positive independent-cut factor C of form (1) cannot
produce a source of form (1). If it did, uniqueness
would make dK+d_C delta_0+t nu_C(dt) positive.
On the nonatomic part of t>=log 4, the negative
density of dK is at most -1/2. Thus the positive reservoir
nu_C there must dominate dt/(2t) in measure:
from t nu_C>=dt/2 off the countable atomic set, integrate
the positive function 1/t on [R,U]. This forces
nu_C([R,infty))=infty for R>=log 4, contradicting the
required finite large-jump mass from (1). Atom locations
have zero Lebesgue measure and cannot repair the loss.

This is an unconditional obstruction to a positive-only
elimination mechanism on the actual source, not to
zero-freeness itself. A correlated or signed source
factorization can be zero-free without being of form (1).
Native EMK curvature and full memory did not imply (1):
the prior source-faithful distinction correctly permits
both signs. Inverse-filter convergence from SCI also
does not change (3).

## SRE-T5. Fresh finite complementary-word sign witness from actual primes

The signed-density argument is analytical; an independent
finite arithmetic countertest can detect it without an
unbounded signed-measure inference. In x=exp(-t), use
the same complementary multiplication algebra as the
EMK cut factors x and 1-x (the arithmetic frequency
coordinate x is NOT the spectral y=a/(a+mu); no
identification of native operators is made).
Take the positive complementary word

    W(x) = x^28 [x(1-x)]^200 (1-x)^100
          =x^228 (1-x)^300.

If Phi' had a nonnegative Laplace measure, its
forward difference of order 300 would obey

    F_test=(-1)^300 Delta^300 Phi'(228)
            =integral exp(-228 t)(1-exp(-t))^300 dK(t) >=0.

Expand (1-exp(-t))^300; all individual sample arguments
are real Euler anchors w=228,...,528. The integral form
avoids catastrophic alternating-sum cancellation.
The actual continuous piece is exactly the beta integral

    integral_0^1 x^227(1-x)^300(2x-1)dx = -C,
    C=(73/529) Beta(228,301)>0.

The atomic piece is

    A=sum_(n>=2) Lambda_vM(n)/n^229 (1-1/n)^300.

All terms are nonnegative. Through cutoff 16 include
every prime power with its actual log p, enclosed by
positive rational artanh series. For the remainder use
Lambda_vM(n)<=log n<=n and (1-1/n)^300<=1, giving
sum_(n>16) n^-228 <=16^-227/227. The exact rational
certificate proves

    146/1000 < A/C < 147/1000,
    -854/1000 C < F_test < -853/1000 C.             (8)

Thus a finite, exact, actual Euler complementary-word
test violates positive-generator closure; it proves an
actual negative moment, not a hypothetical quartet
control. The scale of C is about 2.71e-159, so a direct
floating difference of 301 almost cancelling real
samples is unsuitable. The rational beta enclosure
and positive omitted tail make (8) scale aware.
This failure is consistent with the original signed
EMK readout, and again is NOT a detected Riemann zero.

## SRE-T6. Exact centered logarithmic balance at zero tilt

Define the actual signed cumulative logarithmic mass

    M(t)=sum_(n<=exp(t)) Lambda_vM(n)/n - t, t>=0.

Let psi(x)=sum_(n<=x) Lambda_vM(n) and E(x)=psi(x)-x.
Partial summation at x=exp(t) (right-continuous at jumps)
gives exactly

    M(t)=1+exp(-t) E(exp(t))
                        +integral_1^exp(t) E(x)dx/x².

The classical PNT all-fixed-log bound already used in
PSC/PSB gives E(x)=O_A(x/(log x)^A) for all A>0.
Consequently M(t) has a finite constant limit C_0 and

    M(t)-C_0=O_A((1+t)^-A)   for every fixed A>0.

Indeed the omitted integral tail is O_B(t^(1-B))
when B>1; choose B>A+1. From (2), integration by parts
against exp(-w t) gives for Re w>0

    -zeta'(1+w)/zeta(1+w)-1/w
      = w integral_0^infty exp(-wt) M(t)dt
      = C_0+w integral_0^infty exp(-wt)(M(t)-C_0)dt.

Using the actual Laurent expansion at s=1 as real w
decreases to zero identifies C_0=-EulerGamma (the
Euler–Mascheroni constant, not the Gamma factor).
Thus the exact normalized exponent has the signed
primitive formula

    Phi(w)=2 log(1+w)+C_0 w
       + integral_0^infty (M(t)-C_0)
                               [integral_0^w v exp(-v t)dv]dt. (9)

The inner integral is along the straight complex segment.
For Re w>=0 its modulus is <=|w|²/2. On compact sets
all its derivatives are bounded by a polynomial in t,
so the all-log estimate proves absolute uniform
convergence and continuous boundary derivatives of
every fixed order. Equation (9) defines the exact
signed logarithmic balance on Re w>=0, with Phi(0)=0,
Phi'(0)=2-EulerGamma. It agrees with (2) on Re w>0
and exp(-Phi)=G(1+w) on the boundary by continuity.
This supplies exact zero-tilt renormalization of the
two divergent channels and rederives zero-freeness
on Re s=1 from the inherited PNT. It is not zero-free
continuation through the critical strip.
The certificate checks finite actual M(t) at dyadic
integer cutoffs, exact signed insertion, and independent
Euler interval cross-controls of (4). The all-log
analytic estimates are in the proof, not inferred
from the finite table.

### Exact relative-Śūnya transport of the prime atoms

There is also a source-preserving actual mass transport, not
just the signed running-sum representation. Put

    A(t)=sum_(n<=exp(t)) Lambda_vM(n)/n,
    T(u)=inf{t>=0: A(t)>u}, u>=0,
    S(u)=u-C_0.

The cumulative prime mass is unbounded by PNT and C_0=-EulerGamma
is negative. Almost every mass u assigned to an atom at
t=log n lies in the cell [A(t-),A(t)); the length of the
cell is exactly Lambda_vM(n)/n. Therefore T pushes ordinary
Lebesgue mass on [0,infty) to the full actual weighted
prime measure, with every weight and atom preserved.

At such a cell t, endpoints satisfy A(t)-t=M(t), and its
jump is <=log(n)/n=t exp(-t). Hence

    |T(u)-S(u)| <= |M(t)-C_0| + t exp(-t)
                 = O_A((1+u)^-A) for every fixed A>0

as u->infinity, since t=u-C_0+o(1). In particular every
fixed polynomial moment of the absolute displacement is
finite. The shifted continuum S itself has the finite
offset -C_0 needed to match the actual cumulative
normalization. The arithmetic directed logarithmic
generator becomes exactly, for Re w>0,

    Phi'(w)=2/(1+w)+(exp(w C_0)-1)/w
                 +integral_0^infty [exp(-w T(u))-exp(-w S(u))]du.

The integral is absolutely convergent on Re w>=0 because
the integrand is bounded by |w||T-S| there; the elementary
ratio at w=0 is removable. Its derivatives of every fixed
order are similarly bounded on compact sets by a polynomial
in u times |T-S|, by differentiating the exponentials and
using the mean-value integral along the real segment between
T and S. This gives a genuinely source-faithful shifted-mass
reconstruction of the actual pole/prime cancellation,
not a zero of every directed displacement. The displacement
has both signs already in the first prime atom cell:
for n=2, length q=log 2/2, take u=q/4 and u=3q/4.
Then T-S is respectively (7/8) log 2-EulerGamma>0 and
(5/8) log 2-EulerGamma<0, certified by the rational
Euler–Mascheroni enclosure. The two complementary
directions are retained, not canceled by assertion.

## SRE-T7. Connection to the actual inner residue and the remaining continuation gate

By (9), to extend its integral *normally* into the whole
Re w>-1/2, a sufficient actual arithmetic estimate is

    M(t)-C_0=O_eta(exp[-(1/2-eta)t])
                    for every 0<eta<1/2.          (10)

For any compact subset of Re w>-1/2 choose eta small
enough; the segment integral in (9) is then dominated by
a fixed integrable exponential majorant. The factor
2 log(1+w) is holomorphic there, giving a single-valued
holomorphic Phi. The identity theorem then yields
G(1+w)=exp(-Phi(w)) throughout, forbidding a nonconstant
inner Blaschke factor in PGS/SCI. This would give
B=0, every admitted I_m=P_m, native absolute H=0 and the
one-channel constructive inverse limit equal to 1.

But the inherited PNT and actual signed cancellation
prove every algebraic log rate, not (10).
If there is an off-line interior zero rho, then
Phi'=-G'/G has a pole at w=rho-1 of residue minus its
multiplicity. The elementary term 2/(1+w) and C_0
cannot contribute an opposing pole there. It would be
encoded in the continued logarithmic prime fluctuation.
The original positive tilted factors reach Re s=1,
and do not provide legitimate exponential integrability
on the negative-tilt side. An analytic continuation
might instead exist without absolute integrability,
but it cannot be asserted to be a holomorphic logarithm
at a possible pole. Equivalently a sufficient source-faithful transport target is
the weighted displacement bound
integral exp(sigma u)|T(u)-S(u)| du < infinity
for every 0<sigma<1/2: then the last transport integral is
holomorphic on Re w>-1/2 by the same mean-value identity,
since T and S differ from u by bounded offsets. The
unconditional polynomial cost above does not imply this
exponential cost. This explicitly localizes the unresolved
arithmetic, not a new proof of (10).

## SRE-T8. Scope of attempted complementary residue elimination

New results: the exact signed actual logarithmic measure
and tilted quotient reconstruction, matched divergent
normalizations with exact zero-tilt signed primitive and shifted prime-mass transport,
a rigorous no-go even for adjoining any normalized
positive independent reservoir, and a finite actual
Euler complementary-word countertest (8).
They rule out an attractive positivity-only path to
the proposed nonconstant-inner prohibition. They do
not rule out the actual RH assertion, prove a positive
logarithmic generator or assert any new zeros.
The next required advance must exploit true signed
arithmetic correlation strong enough for (10), or a
different argument that establishes the holomorphic
logarithm across the whole half-plane.

Replay: python -B verify_shunya_residue_elimination.py --check.
