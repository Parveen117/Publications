# SMIN-1–8 — Śūnya maximum information necessity: actual prime energy and the Möbius transport obstruction

31 December 2026 IST. Additive stacked continuation of [SDIM-1–7,
PR #420, frozen head 4b68dad30b75d3accf21682296ca693232020c13](https://github.com/Monty-Dabas/Publications/blob/4b68dad30b75d3accf21682296ca693232020c13/papers/shunya-diagonal-information/THEOREM.md).
RH remains open. The requested assertion that every actual zero is a
maximizer is the still-open endpoint, not an assumed theorem.

**Results.** An actual once-integrated prime-power source yields a sharp
square-integrable growth threshold, with an exact positive frontier
energy and recovery of its marked frequency coefficients. The maximum
radial information loss and the largest local EMK turn of the actual
zeros are determined by this arithmetic energy threshold (no zero
oracle in the arithmetic definition). The same source has an exact
factorial/Möbius transport law whose finite transfer operator has a
sharp, unconditionally divergent norm on the critical carrier, despite
each individual shift being isometric. Its mean-square multiplier is
also exactly computable. This rules out a source-independent norm
contraction proof of the remaining gate. The source-specific estimate
needed for zero selection has not been established.

## 0. Source pins and distinction of carriers

Use the frozen [SDIM](../shunya-diagonal-information/THEOREM.md) for
signed diagonal loss tanh(delta log R), normalized information
I=sech(delta log R), the original C norm, and the optimal arithmetic
tail orbit. Use [PSC](../layered-shunya/prime-gamma-flux/PRIME_SEAM_COHERENCE.md)
for the actual centered prime powers, integrated Chebyshev explicit
formula, all-log PNT inputs, and its prior pointwise seam growth
theorem. The present Riesz-integrated source and its L² growth test
are different from that prior pointwise primitive. Use the actual
local EMK turn from [prime winding](../prime-winding-geometry/THEOREM.md)
and [zero-mode bridge](../zero-winding-bridge/THEOREM.md).
[RRG](../rh-recursive-recognition-gate/THEOREM.md) and
[PRC](../rh-primitive-recognition-cancellation/THEOREM.md) retain
the same q, ell and primitive prefix source.
No new foundational premise, positivity of signed Weil moments, RH,
square-root cancellation, or independent zero calculation is used.
The methods (Mellin/Plancherel, divisor inversion, elementary torus
averaging and Cauchy–Schwarz) are standard; no claim of literature-wide
priority. The "information" functional is the specified SDIM balance,
not an arbitrary thermodynamic or Shannon information measure.

## SMIN-1. Actual prime-power Riesz seam and its exact analytic identity

For x>=1 put

    psi(x)=sum_(p^k<=x) log p,
    E(x)=psi(x)-x+1,
    A(x)=int_1^x E(u) du
        =sum_(p^k<=x) (x-p^k) log p - (x-1)^2/2,
    F(t)=exp(-3t/2) A(exp(t)), t>=0.                    (1)

Extend F by zero to t<0. The formula has only actual prime powers
and the exactly removed continuous bulk. It is finite at any x,
continuous including at each prime-power seam. In the actual safe
half-plane Re s>1, write z=s-1/2. From PSC's logarithmic derivative
D(s)=-zeta'(s)/zeta(s)-1/(s-1), we have

    L F(z)=int_0^infinity F(t)exp(-zt)dt
          =int_1^infinity A(x)x^(-s-2)dx
          =D(s)/(s(s+1)).                              (2)

Integrate by parts using A(1)=0 and A(x)=O(x² log x)
(the elementary bound on psi suffices). The integral of E is
D(s)/s by the actual Euler product. Thus (2) retains every
nontrivial zero pole, with residue -nu/(rho(rho+1)) at
z=rho-1/2 for a distinct zero rho of multiplicity nu. No
spurious prime label or artificial cutoff zero appears. The apparent
pole at s=1 is removed in D. The poles at s=0,-1 and trivial
zeros are outside the open right z half-plane.

PSC uses the standard integrated explicit formula for psi;
for x>=2 its form is
psi_1(x)=x²/2-sum_rho nu x^(rho+1)/(rho(rho+1))
-x log(2 pi)+C+O(1) (the integrated trivial-zero terms are bounded
there, and C is a fixed constant). Subtract (x-1)²/2.
Consequently, for t>=log 2,

    F(t)=sum_rho c_rho exp(lambda_rho t)+R(t),
    c_rho=-nu/[rho(rho+1)], lambda_rho=rho-1/2,
    |R(t)|<=C' exp(-t/2).                              (3)

Here the sum is over distinct actual nontrivial zeros, with
multiplicity in c. The sum of |c_rho| is finite by the inherited
zero count O(T log T) and the denominators (the finitely many low
zeros are nonzero and not -1). Hence (3) is absolutely locally
uniformly convergent in t. Conjugation and reflection are retained;
F is real, but c and the phase must not be replaced by absolute
weights before the energy is formed. All high-mode bounds below
use the absolutely convergent representation, not a pointwise
conditionally convergent prime formula.

## SMIN-2. Sharp actual square-energy threshold (without a zero oracle)

Define Theta=sup_rho Re lambda_rho, so 0<=Theta<=1/2 by functional
symmetry. From (3), |F(t)|<=C exp(Theta t) for all t>=0.
For real alpha>0 consider the genuinely arithmetic nonnegative
energy (possibly infinite)

    H(alpha)=int_0^infinity exp(-2 alpha t)|F(t)|² dt
            =int_1^infinity A(x)² x^(-4-2 alpha)dx.     (4)

It is finite for alpha>Theta. If H(alpha)<infinity, then for Re z>alpha
Cauchy–Schwarz gives

    |L F(z)|<=sqrt(H(alpha))/sqrt(2(Re z-alpha)).

The same estimate with t^k factors on compact subsets yields
holomorphy in that half-plane. Since (2) holds on the overlapping
safe half-plane, uniqueness of meromorphic continuation rules out
any actual zero with Re lambda>alpha. Thus H(alpha)=infinity
when 0<alpha<Theta. This also proves

    Theta=inf {alpha>0:H(alpha)<infinity}.             (5)

No statement about integrability exactly at Theta is needed here.
For alpha>Theta, Fourier Plancherel and (2) also give the exact
vertical energy of the original prime-Gamma transform,

    H(alpha)=1/(2 pi) int_R |
       D(1/2+alpha+i y)/[(1/2+alpha+i y)(3/2+alpha+i y)]
                        |² dy.                        (6)

Here equality of the Fourier-Laplace transform with the
meromorphic expression follows by continuation in Re z>Theta.
The transform is on the admitted positive L² norm of the actual
arithmetic reading, not a positive assumption on a signed source.

For j>=0 define actual finite, nonnegative dyadic energies

    C_j=int_(2^j)^(2^(j+1)) A(x)² dx/x^4.

Then H(alpha) is between sum_j C_j 2^(-2alpha(j+1))
and sum_j C_j 2^(-2alpha j). The root test with (3) and (5)
gives the exact limsup

    limsup_(j->infinity) log(1+C_j)/(2 j log 2)=Theta.  (7)

Proof when Theta>0: a smaller limsup would make H(alpha)
finite at some 0<alpha<Theta. The upper bound follows from (3);
when Theta=0 nonnegativity and the same upper bound suffice.

In particular RH iff H(alpha)<infinity for every alpha>0,
equivalently C_j bounded for all j, equivalently C_j has
subpolynomial growth in 2^j. This is an L² target, not the prior
PSC sup-over-subseams target. Actual finite C_j are exactly
computable via prime-power coefficients and log interval arithmetic
as demonstrated by the verifier. The unconditional all-log PNT
gives E(x)=O_B(x/(1+log x)^B) and
A(x)=O_B(x²/(1+log x)^B) (split integral at sqrt(x)).
Hence only

    C_j=O_B(2^j/(1+j)^B)                              (8)

for every fixed B, after changing B in the estimate. In particular
H(1/2)<infinity already unconditionally, by summing the weighted
dyadic bounds with B>1. This does NOT give the required zero growth
exponent or finiteness for every alpha>0.

## SMIN-3. Exact frontier power, even when the supremum is not attained

Let Z_* denote distinct zeros with Re lambda=Theta, possibly empty.
Set

    f_*(t)=sum_(rho in Z_*) c_rho exp(i Im(rho)t).

Equation (3) and absolute summability imply
exp(-Theta t)F(t)-f_*(t)->0 as t->infinity: each nonfrontier
mode tends to zero and the common summable majorant handles the tail.
The normalized signal is bounded. Frequencies of distinct frontier
zeros are distinct; multiplicities have already been combined.
Integrating the finite trigonometric sums and extending via uniform
tail bounds gives

    lim_(L->infinity) (1/L) int_0^L exp(-2Theta t)|F(t)|²dt
          = M_* = sum_(rho in Z_*) |c_rho|².           (9)

Precisely the same mean after multiplication by exp(-i gamma t),
without taking the absolute square, equals c_rho for a frontier
frequency gamma=Im rho, and zero at frequencies not on the frontier.
The elementary integral of exp(i omega t) has mean tending to zero
for omega!=0. Multiplicity is recovered from a nonzero marked
coefficient by -c_rho rho(rho+1)=nu. This is an exact conditional
location/recovery law for the actual source, not an evaluation of
Theta or any zero. It also proves the Abel limit
lim_(epsilon down to 0) 2epsilon H(Theta+epsilon)=M_* by
integration by parts of the primitive of a bounded function with
Cesaro mean (split at fixed t, then use average convergence).
If the frontier is attained, M_*>0 and H(Theta)=infinity
(interpret H(0) in (4) if Theta=0). If no zero attains the
supremum, M_*=0 even if Theta>0; the boundary integrability can
then not be inferred from (9). In particular a zero frontier
MEAN does not establish RH.

Under RH the mean is strictly POSITIVE, since the nontrivial
zeros exist and every coefficient is nonzero. Demanding that the
unweighted squared arithmetic energy vanish is therefore the
wrong information principle: diagonal phase oscillations are
genuine retained source. The target is the exponent (7), not
zero phase or zero power of the entire prime source.

## SMIN-4. Information and EMK radial loss computed from actual seam growth

Let L_* denote the limsup in (7), defined solely by actual primes.
For every scale R>1, monotonicity and continuity of SDIM's loss
as a function of |delta|, and reflection symmetry, give exact
source-to-geometry identities

    inf_rho I(Re rho,R)=sech(L_* log R),
    sup_rho D(Re rho,R)=tanh²(L_* log R).              (10)

The extrema need not be attained; this is why inf and sup are
used. At each prime p the frozen SDIM identity gives the worst
local winding loss and turn

    D_p^wind,* = 4p sinh²(L_* log p)/(p-1)²,
    K_p,*² = 4 arcsin² sqrt(D_p^wind,*).              (11)

For Theta=1/2 the supremum is 1 in the first expression; the
endpoint arcsin is well-defined by continuity. All zero
displacements satisfy |delta|<1/2 individually. Equations
(10)-(11), using (7), are unconditional equalities between the
arithmetic growth threshold and the worst mode's comparison
geometry, without assuming any actual zero lies on the diagonal.
RH iff the infimum in (10) is 1 for any single R>1,
equivalently the turn supremum in (11) is zero for any prime.
No claim that a single finite arithmetic C_j certifies the limsup.

If M_*>0, for any a>0 the two shifted arithmetic measurements
have exact limiting powers

    M_+ = lim_L (1/L) int_a^L exp(-2Theta t)|F(t+a)|²dt
        = exp(2Theta a) M_*,
    M_- = lim_L (1/L) int_a^L exp(-2Theta t)|F(t-a)|²dt
        = exp(-2Theta a) M_*.

This follows by translation of (9); bounded integrands make
endpoint effects vanish. Set U=sqrt(M_+), V=sqrt(M_-).
Their product is M_*, and the measured balance is

    2sqrt(UV)/(U+V)=sech(Theta a).

This is the exact diagonal comparison of the marked complementary
scale changes derived from actual arithmetic power. It is
undefined when M_*=0, not silently assigned 1. Neither exact
norm preservation of individual shifts nor reflected phase
coherence forces these two measurements equal.

## SMIN-5. Attempt via actual factorial transport: retain the centered bulk

Integrate the finite divisor identity of PSC:
sum_(k<=u) E(u/k)=log(floor(u)!)-u H_floor(u)+floor(u).
Here H_n is the harmonic sum. With

    G(x)=int_1^x [log(floor(u)!)-u H_floor(u)+floor(u)]du,
    g(t)=exp(-3t/2)G(exp(t)),

substitution gives the exact original-source law

    G(x)=sum_(k<=x) k A(x/k),
    A(x)=sum_(k<=x) mu(k) k G(x/k),
    F(t)=sum_(k<=exp(t)) mu(k)/sqrt(k) g(t-log k).      (12)

The inverse follows by divisor convolution; original finite
integer cuts and prime powers are preserved. By the elementary
log-factorial and harmonic-sum estimates,
log(n!)=n log n-n+O(log(n+1)), H_n=log n+gamma_E+O(1/n),
one obtains on [n,n+1) that the integrand of G is
-gamma_E u+O(1+log u). Thus

    G(x)=-gamma_E (x²-1)/2+O(x log(2x)),
    g(t)=-gamma_E exp(t/2)/2+h(t),
    h(t)=O((1+t)exp(-t/2)).

In particular h is in ordinary L²(dt), and the exact finite
source decomposition is

    F(t)= -gamma_E exp(t/2)/2 sum_(k<=exp(t)) mu(k)/k
            +sum_(k<=exp(t)) mu(k)/sqrt(k) h(t-log k).  (13)

The decaying residual h is not by itself a bound on its inverse
filter. The safe-side identity sum_(k>=1)mu(k)/k=0, inherited
from PRC, cannot discard the moving finite mass multiplied
by exp(t/2). The two terms must be kept together. In fact independently controlling the first term in every damped
L² metric is already sufficient for RH. Let S(x)=sum_(k<=x)mu(k)/k.
The bulk term, without its fixed coefficient, is exp(t/2)S(exp(t)).
If int_1^infinity |S(x)|² x^(-2alpha)dx<infinity for every alpha>0,
then Cauchy–Schwarz shows int_1^infinity S(x)x^(-s)dx holomorphic
for Re s>1/2+alpha. Indeed the remaining power is x^(alpha-Re s)
in L²(dx); local derivatives introduce only powers of log x.
But on Re s>1, partial summation of the actual reciprocal gives

    1/zeta(s)=(s-1) int_1^infinity S(x)x^(-s)dx.

Continuing for all alpha>0 rules out every right zero. Thus
separate bulk control is already an RH-strength task, not an easy
normalization. We do not assert it or require it to establish
the joint energy in (13).

## SMIN-6. Sharp actual finite Möbius transport norm — unconditional obstruction

On L²([0,infinity),dt), let S_b act by translation f(t-b)
with zero extension. This is unitarily the isometric dilation
on the frozen C space by f(t)=exp(-t/2)f_C(exp(t)).
For integer X>=1 and real alpha>=0 define the actual finite filter

    U_(X,alpha)=sum_(k<=X) mu(k) k^(-1/2-alpha) S_(log k).

The weights at alpha correspond to damping the actual source
(12) by exp(-alpha t), not an added positivity axiom.
We prove its exact operator norm:

    ||U_(X,alpha)||=sum_(k<=X) mu(k)² k^(-1/2-alpha).  (14)

Upper bound by the triangle inequality. For any y real use
unit test vector L^(-1/2) exp(i y t) on [0,L]. Away from the
end windows of total length O(log X), its translated combination
is the same vector times sum mu(k) k^(-1/2-alpha-iy).
Taking L->infinity yields the lower bound by the modulus of
that multiplier for every y. For the finite list of primes p<=X,
the vector (exp(-iy log p)) is dense in the torus:
every nonzero integer frequency has nonzero sum n_p log p
by unique factorization, so the time means of its exponential
character vanish. Approximation of continuous functions on the
finite torus by trigonometric polynomials then gives the Haar
mean for each continuous function, proving density (a nonnegative
bump in any open neighborhood has positive Haar mean).
In particular take a sequence tending to the vector all -1.
For every squarefree k the phase k^(-iy) tends to mu(k).
All nonzero summands therefore align positively, giving (14).
No assumption of independence of random primes is made.

The number Q_sf(X)=sum_(k<=X)mu(k)² is at least X/4 for integer X:
the non-squarefree count is at most X sum_(d>=2)1/d²<=3X/4
(by integral comparison after d=2). Consequently at alpha=0,

    sqrt(X)/4 <= ||U_(X,0)|| <= 2 sqrt(X).

For 0<=alpha<1/2 the norm has order X^(1/2-alpha) (constants may
depend on alpha); at alpha=1/2 it has order log(2X), by partial
summation using Q_sf(X)>=X/4, and for alpha>1/2 it is bounded.
These are exact source-independent amplification laws for
the actual arithmetic finite operator, even though every shift
is isometric. The finite prime degree/scale cannot furnish
uniform operator contraction in the critical metric. This
would fail whether or not RH is true. The maximizing input
may vary with X; the result does NOT imply growth of the
particular h or the actual F. It explains rigorously why this
attempt at maximum-information necessity cannot close the
gate using only preservation of the full shift.

## SMIN-7. Actual mean-square multiplier and residual source-specific gate

The uniform-in-y norm is stronger than an averaged test. Exact
orthogonality in the long-height mean gives for each finite X

    lim_(Y->infinity) (1/Y) int_0^Y |
        sum_(k<=X) mu(k) k^(-1/2-alpha-iy)|² dy
        = sum_(k<=X) mu(k)² k^(-1-2alpha).             (15)

For k!=l the integral of exp[-iy log(k/l)] has mean zero;
retain the exact multiplicity at k=l. This is order log(2X)
at alpha=0, and uniformly bounded for alpha>0. It is not a
finite-window or weighted Fourier estimate. Plancherel for
one-sided h shows for each finite filter

    ||U_(X,alpha) h_alpha||² = (1/2pi) int_R |
       sum_(k<=X) mu(k) k^(-1/2-alpha-iy)|²
                                  |hat h_alpha(y)|² dy,

where h_alpha(t)=exp(-alpha t)h(t) and the Fourier convention
is int h(t)exp(-iyt)dt. The finite filter need not be uniformly
bounded on this particular vector just because (15) is small:
unweighted long-height averaging and the fixed source's
spectral density are different operations. Nor does this
handle the first, finite bulk term of (13).

The exact necessary-and-sufficient remaining energy target is
for each alpha>0 the finiteness of (4), equivalently boundedness
of all truncated versions of the full arithmetic expression
(13) in that weighted metric. The two terms must be estimated
jointly. Our unconditional (8), or the sharp norm (14) and
unweighted mean (15), does not establish this target.
No improvement of the numerical bound on q=Qe, Qw_N, or ell is
claimed. A successful actual-source estimate would, via
(5),(10),(11) and the frozen criteria, force RH and ell=0.

## SMIN-8. Negative controls and evidence boundary

* Exact factorial/Möbius source identities and squarefree phase
  alignment can coexist with the divergent uniform norm (14).
  Replacing signed coefficients by their averaged signs, removing
  prime powers, or assuming the unweighted mean controls the
  fixed spectral weight would change the problem.
* A single real oscillatory line signal cos(gamma t), gamma!=0,
  has a strictly positive long-time power 1/2 despite zero
  radial exponent and zero diagonal loss. Power zero is not
  a correct zero-selection criterion.
* A possible frontier without a maximal mode is illustrated by
  the positive sum sum_(n>=1) 2^(-n)(2-1/(n+1))^t. Its growth
  exponent is log 2 (upper by 2^t, lower by each fixed summand);
  normalized by 2^t it tends to zero by dominated convergence.
  This artificial infinite-mode example is not an actual prime or
  zeta source. A zero normalized frontier mean is not a proof
  of zero exponent.
* The SDIM reflected-polynomial and actual one-seed cutoff
  controls remain intact; no auxiliary cutoff zero is asserted
  to be a zeta zero. Full source preservation and diagonal
  maximization alone do not prove maximum-information necessity.

The new written results are SMIN-1–7 (SMIN-8 is evidence/control
ledger). The verifier uses actual prime-power factorization,
rational outward logarithm enclosures for C_j, exact symbolic
factorial/Möbius transport, rational phase/orthogonality and
finite negative controls. Infinite identities and sharp norms
follow from the written proofs; no numerical estimation of
Theta, extrapolation of finite energies, or actual zero evaluation
is made. All frozen #420 and predecessor proof/certificate
files remain byte-for-byte intact.

Replay: python3 -B verify.py --check; python3 -OB verify.py --check.
Independent proof review and independent replay are pending.
