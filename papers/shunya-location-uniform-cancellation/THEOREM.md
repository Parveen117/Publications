# SLUC-1–6 — Śūnya location-uniform joint cancellation

31 December 2026 IST · Author: Monty.

Direct continuation of [SJPG, PR #470](https://github.com/Monty-Dabas/Publications/pull/470)
at head `e5bfcacd25f1464156a2dfb095d9df0675759633`,
theorem blob `08c56edd632acfebf77dd4f358ba771727c8d3f4`,
verifier blob `63aaa71b1bc06bbfa617d332ac7707348c69ac23`.
All prior frozen mathematics and the dynamic complementary
cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`) remain
unchanged. No new foundational assumption or zero-height claim.

**Result.** The exact SJPG joint contour admits a uniform,
phase-preserving Gaussian prime approximation at unbounded
locations, with a proved explicit error. This yields direct
unconditional positivity at every sufficiently large location
on a new scale B comparable to m/log log m, including
B/m tending to zero, for m=xi-2Bt. Every fixed parameter
alpha<4 is admitted in the sufficient scale B>=m/(alpha log log m).
The argument is not uniform at fixed positive B as m tends
to infinity, and it does not establish RH. An explicit
arithmetic count and gap argument shows why a positive
location-independent absolute margin at fixed B would be
impossible even if RH were true. New actual joint arithmetic
sign tests and a matched signed Gaussian prime approximation
are certified by outward rational interval computation.
**RH OPEN.**

## 0. Source and exact joint recentering

Retain the SJPG notation, p_B=1/(pi sqrt(4pi B)),
w(z)=exp[-t z²-(xi-z²)²/(4B)], and the actual signed
kernel K(t,B;xi)=E+Gamma-Prime. In particular

    J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    K=(p_B/2) integral_(R+i sigma) w(z) J(1/2-iz) dz

for sigma>1/2. The notation psi in J is the digamma
function, not the Chebyshev prime-power counting function.

Put m=xi-2Bt. Completion of the square is exact for all
complex z:

    -t z²-(xi-z²)²/(4B)
        =-t xi+Bt²-(m-z²)²/(4B).                           (1)

Thus K(t,B;xi)=exp(-t xi+Bt²) K(0,B;m), where the
t=0 kernel is defined by the same joint contour. It
is also the t->0+ limit by dominated convergence of
the quartic weight on the shifted line, using the
SJPG bound |J|<=D+2|x| there. This is a parameter
translation, not a change to the actual source.
The same formula follows for the spectral kernel by
absolutely convergent Gaussian summation.

For m>0 define R=sqrt(m)>0, lambda=B/m>0, and

    W(z)=exp[-(m-z²)²/(4B)],
    A(t,B;xi)=K(t,B;xi)/(p_B sqrt(pi lambda) exp(-t xi+Bt²))
             =2pi sqrt(m) exp(t xi-Bt²)K(t,B;xi).

The second equality is algebraic. The full signed
arithmetic at t=0 has exactly the same normalized K
as the t>0 kernel above; all positivity conclusions
below concern the original kernel.

## SLUC-1. Uniform phase-preserving Gaussian arithmetic approximation

Suppose R>=4, 0<lambda<=1, sigma in (1/2,1].
Let delta=sigma-1/2, D_delta=delta^-2+delta^-1,
and g(x)=c_g+D(x), using SASP-SIGN's digamma difference.
Define the convergent ACTUAL signed prime harmonic

    Z_lambda(R)=sum_(n>=2) Lambda(n)n^-1/2
               exp[-lambda(log n)²/4] cos(R log n).

Then the normalized joint arithmetic satisfies

    |A - g(R)/2 + Z_lambda(R)| <= E(R,lambda,sigma),        (2)

with explicit location-uniform error

    E=(128+20log R)/R+8/R²
       +4096 D_delta exp(sigma²/lambda+5/B)/(R lambda).     (3)

All prime phases in this approximation are retained.
No unknown zero location enters the proof.

**Signed prime comparison.** Define the entire two-peak
Gaussian model

    W_G(z)=exp[-(z-R)²/lambda]+exp[-(z+R)²/lambda].

Its half-normalized Fourier transform is exactly

    L_G(u)=p_B sqrt(pi lambda) exp(-lambda u²/4) cos(Ru).

The genuine L is p_B/2 times the Fourier transform of W.
Shift both contours to Im z=sigma, permissible by
their entire decay on the connecting ends.

On the half-line z=x+i sigma, x>=0, put y=x-R and
q=y+i sigma. The exact exponents satisfy

    W(z)=exp[-q²/lambda - q³/(R lambda)
                            - q⁴/(4R² lambda)].

Let F=q³/(R lambda)+q⁴/(4R² lambda). Integrating the
derivative in the exponent along theta in [0,1] gives

    |W-exp(-q²/lambda)| <= |F| max(|W|,|exp(-q²/lambda)|).

The exact shifted center from SJPG is m+3sigma²
and its height is sigma²/lambda+2sigma⁴/B.
For x>=0, |x²-m|>=R|y| and
(a-b)²>=a²/2-b². Consequently both exponential
moduli in this maximum are bounded by

    exp(sigma²/lambda+5/B) exp[-y²/(8lambda)].

Indeed the second exponent lost in this estimate
is at most 9sigma⁴/(4B); 2+9/4<5 and sigma<=1.
Since |q|<=|y|+1 and lambda<=1,

    integral_R (|y|+1)^4 exp[-y²/(8lambda)]dy
                 <=2400 sqrt(lambda).

To see this, scale y=sqrt(lambda)v and apply
(1+|v|)^4<=8(1+v^4); the Gaussian integral is
sqrt(8pi)<6 and the fourth normalized moment is 48.
Their resulting bound is 8(1+48)6=2352<2400.
The integral of |F| with the envelope is therefore
at most 3000 sqrt(lambda)/(R lambda) times
exp(sigma²/lambda+5/B). On x>=0 the other peak
of W_G contributes at most

    exp(sigma²/lambda) integral_R^infinity exp(-u²/lambda)du
        <= exp(sigma²/lambda) lambda/(2R).

The negative half-line has the same absolute bound
by conjugacy/reflection. Combining, keeping the
p_B/2 prefactor and exp(-sigma|u|) from the shift,

    |L(u)-L_G(u)| <=4096 p_B sqrt(lambda)
          exp(sigma²/lambda+5/B) exp(-sigma|u|)/(R lambda).

As in SJPG, actual Euler arithmetic and monotone
integral comparison give

    sum_(n>=2) Lambda(n)n^(-1/2-sigma)<=D_delta.

The error for the entire signed Prime divided by
p_B sqrt(pi lambda) is bounded by the last term
of (3), since sqrt(pi)>1. The approximation is of
the original prime sum, not of phase-blind weights,
and there is no growing finite prime cutoff in (2).

**Gamma comparison.** The actual g satisfies
|g(R)|<=6+log R for R>=1. In fact c_g lies in (-6,0)
and decreasing integral comparison for D gives

    (1/2)log(1+4x²) <= D(x) <=4+(1/2)log(1+4x²).

Thus g(R)=log R+O(1), with the constants explicit.
The termwise derivative of the digamma difference
is nonnegative and equal, for a_j=j+1/4, to

    D'(x)=sum_(j>=0) (x/2)a_j/(a_j²+x²/4)².

For x>=2, split at a_j=x/2. The part a_j<=x/2
is <= (8/x³)(x/2)(x/2+1)<=4/x; the other is
<= (x/2)[8/x³+2/x²]<=3/x by decreasing integral
comparison for a_j^-3. Therefore |D'(x)|<=8/x.
For R>=4, x>=R/2, this bounds |g(x)-g(R)|
by 16|x-R|/R. When x<R/2 the same inequality
with 16+2log R in place of 16 follows from
monotonicity and D(R)<=5+log R. Hence globally
on x>=0,

    |g(x)-g(R)| <= (16+2log R)|x-R|/R.

For real x=R+y>=0 we have
W(x)<=exp[-y²/(4lambda)]. It follows that

    integral_0^infinity W |g(x)-g(R)| dx
       <= 4lambda(16+2log R)/R.

Write I(m,B)=integral_0^infinity W(x)dx.
With sigma=0, the exact exponent difference above
can use the sharper real envelope exp[-y²/(4lambda)].
The integral of |y|³ times this envelope is
16lambda²; the fourth moment integral is
24lambda² sqrt(pi lambda). The missing Gaussian
left tail y<-R is <=lambda/(2R). Consequently

    |I(m,B)-sqrt(pi lambda)|
       <= (33/2)lambda/R+6lambda sqrt(pi lambda)/R²
       <=32 sqrt(lambda)/R.                               (4)

The Gamma term differs from g(R)/2 after normalization
by at most (128+20log R)/R, by combining these bounds
and lambda<=1. Finally the normalized pole is

    sqrt(pi)/sqrt(lambda) exp[-(m+1/4)²/(4B)]
       <=2/sqrt(lambda) exp[-R²/(4lambda)] <=8/R²,

using exp(u)>=u for u>0. This proves (2)–(3).
It is an explicit comparison of the actual joint
arithmetic to a signed oscillatory prime expression.

## SLUC-2. Unbounded-location positivity on a new scale

For every fixed 0<alpha<4 there exists m0(alpha)
such that for EVERY t>0 and m=xi-2Bt>=m0(alpha),

    m/(alpha log log m) <= B <= m
           ==> K(t,B;xi)>0.                               (5)

In particular B/m is allowed to approach zero. This
is an unconditional unbounded-location sign result,
not restricted by the inherited verified height.

Proof: choose a constant sigma in (1/2,1] such that
beta=alpha sigma²<1 (possible precisely for alpha<4
within this contour argument). Completing a square gives

    exp[-lambda u²/4] <= exp(sigma²/lambda-sigma u)
       ==> |Z_lambda(R)| <= D_delta exp(sigma²/lambda)
                           <= D_delta (log m)^beta.

In the region (5), 1/lambda<=alpha log log m and B>=1
for m sufficiently large. The error (3) tends to zero
uniformly there because R=sqrt m and the last term
is bounded by a constant times
(log m)^beta log log m/sqrt m. Also
g(R)/2=(log m)/4+O(1).
It follows from (2) that

    A(t,B;xi)=(log m)/4+O_alpha((log m)^beta+1)

uniformly for all the stated t,m,B. The leading
coefficient is strictly positive. This is a
location-uniform actual arithmetic cancellation
estimate relative to a growing Gamma term. The
underlying prime phase is the same true R log n.

For an explicit nonasymptotic (conservative) region,
take alpha=2, sigma=5/8, beta=25/32. Then

    log m >= 2^56,   m/(2 log log m)<=B<=m
          ==> K/(p_B I(m,B) exp(-t xi+Bt²))
                                >= (log m)/8-4 >0.         (6)

To prove (6) without hidden asymptotic constants:
for m>=2^20 and B<=m, (4) gives I>=sqrt(lambda)/3.
On x>=sqrt(m/2), g(x)>= (log m)/2-7. Else g>=-6.
The omitted low mass I_low <=sqrt(m)exp(-m²/(16B)).
Put y=m/(4sqrt B)>=sqrt(m)/4. Then

    I_low/I <=12 y exp(-y²) <=24/y³ <=1536/m^(3/2).

Here exp(y²)>=y^4/2. The corresponding loss
in the mean g is at most
(1/2 log m)(1536/m^(3/2)) <=768/sqrt m<1.
So Gamma/(p_B I)>= (log m)/4-4.

On the shifted contour, the prime arithmetic is
bounded by p_B D_delta exp(sigma²/lambda+2sigma⁴/B)
I(m+3sigma²,B). Estimate (4) at these two centers
bounds their I ratio by (33/32)/(31/32)<2, since
m>=2^20 and B<=m. For B>=4,
exp(2sigma⁴/B)<2. Thus the normalized prime
absolute value is <=4D_delta exp(sigma²/lambda).
For sigma=5/8, D_delta=72 and beta=25/32.
If X=log m>=2^56, X^(1-beta)>=2^12>8*4D_delta,
so this prime bound is <= X/8. The condition
B>=4 follows immediately from the explicit
lower scale and m>=exp(2^56). Adding the positive pole
proves (6). The large explicit threshold is sufficient,
not an estimate of where actual positivity begins.

**Scope:** B grows at least as m/(alpha log log m);
B/m->0 is NOT the required fine-resolution
B->0 at fixed t. The prime envelope from this
contour alone grows like exp(sigma² m/B) at
fixed B, so the proof is not uniform there.
Alpha=4 is a limit of this particular majorant,
not a proven optimal mathematical sign threshold.

## SLUC-3. Actual arithmetic contracts, phase-preserving matched model

At t=1/8192 with xi=m+2Bt the fresh joint contour
computations use increasing round m=R², rather than
zero fitting or a guessed zero position. The verifier
uses SJPG's exact 224-bit interval arithmetic, Euler–
Maclaurin derivative/digamma tails, and exponential
quadrature. The strip tail radius is now 2R; the
finite grid follows the location of the peak.
Both independent grids and cutoffs must give
positive lower endpoints and overlap.

| R | lambda | m | B | Normalized A (outward first-enclosure bounds) |
|---:|---:|---:|---:|---|
| 64 | 1 | 4096 | 4096 | [0.5032940,0.5032957] |
| 128 | 1/16 | 16384 | 1024 | [0.1712290,0.1712291] |

These are direct joint arithmetic contracts, not
asymptotic substitutions and not new zero heights.
They demonstrate that the contour implementation
continues with moving location. For R=64, lambda=1
a matched independent computation also evaluates
g(R)/2-Z_lambda(R) with genuine prime powers
through 1024 and 2048. Its explicit tail (from
completing the Gaussian square and using
Lambda(n)<=log n) is evaluated with shift=4.
The two prime enclosures overlap and the signed
model is strictly positive. The verifier checks
that the actual-minus-model interval is contained
in (-1/10,1/10); exact rational values are recorded
in CERTIFICATE.json. This is a finite model match
in addition to the analytic bound (2), not the
source of that bound. The joint evaluation is not
a replay of earlier samples or a zero-location oracle.

## SLUC-4. Recentered local sign, including the whole left half-line

This result uses only the earlier actual arithmetic
witness c0<=1024 (real) of SJPG-5 and the inherited
height T=3*10^12, not a new height verification.
Put C=T²-1. On the folded source, any off-real
mark has c=gamma²-delta_real²>T²-1/4>C (where
|delta_real|<1/2). This is the original folded
coordinate inequality, not a new assertion
about the zero distribution.

For EVERY 0<B<=16 and m<=C/2-1,

    K(t,B;xi)>0 whenever m=xi-2Bt.                          (7)

Indeed divide the normalized spectral expansion
of K(0,B;m) by the real witness contribution
exp[-(m-c0)²/(4B)]. For every off-real c>=C,
m<=C/2-1 and c0<=1024, we have

    (c-m)²-(c0-m)²-d²
       =(c-c0)(c+c0-2m)-d²
       >=2(c-1024)-(c+1/4)>=c/2.

Here c>=C>4097. The sum of absolute off-real relative
contributions is at most

    32 sup_(c>=C)(1+c)exp[-c/(8B)]
       <=32(1+C)exp(-C/128)
       <=192(1+C)128³/C³ <1/2

using S<32, monotonicity and exp(u)>=u³/6.
Every real mark contributes nonnegatively, so the
witness minus this upper bound is strictly positive.
Return to t>0 by (1). This also covers every
negative recentered location, and extends SJPG's
positive-location comparison range using the exact
folded inequality and recentering. It does not
establish fixed-t positivity as xi tends to plus
infinity. Choosing t as a function of xi/B can
keep m in the proved region, but that adaptive
choice is not the RH criterion.

## SLUC-5. Actual source counting and the fixed-resolution gap obstruction

An independent reason why a positive
location-independent absolute lower margin cannot
solve the fine-resolution limit is the sparsity
of the actual folded divisor. The following
elementary count bound uses the actual heat
prime–Gamma identity, not a new zero-count input.

Let N(X)=sum_(c<=X)nu, counting multiplicities.
For every X>=64,

    N(X)<=8 sqrt(X) log X.                                 (8)

Proof. Take h=1/X in the genuine heat trace of SHSF:
H(h)=sum nu exp(-h mu), real by conjugacy. On c<=X,
|hd|<=sqrt(X+1/4)/X<=1 and exp(-hc)>=exp(-1)>1/3;
the real contribution is at least N(X)/6 since
cos(hd)>=1/2. Terms with negative real part can
occur only for c>X²-1/4>=X²/2. Their total absolute
contribution is <=32(1+X²/2)exp(-X/2)<1 for X>=64,
by S<32 and monotonicity (at 64 use exp(-32)<2^-32).
Thus H(h)>=N(X)/6-1.

For real h>0 the prime Gaussian P(h) is positive;
c_g<0. From SHSF's actual identity,
H(h)<=exp(h/4)+I(h)/(4sqrt(pi h)), with

    I(h)=integral_0^infinity e^(-v/4)/(1-e^-v)
                                 [1-exp(-v²/(16h))]dv.

On 0<v<=1, the first factor is <=1+1/v, since
exp(v)>=1+v. On v>=1 it is <=2exp(-v/4).
Split at sqrt(h),1; use 1-exp(-u)<=min(1,u).
The three integrals are bounded by 1,
1+log(X)/2, and 8, so I(h)<=10+log(X)/2.
Also exp(h/4)<2 and pi>1. Therefore

    N(X)<=6(H(h)+1)
         <=18+15sqrt(X)+(3/4)sqrt(X)log X
         <=8sqrt(X)log X,

since sqrt(X)>=8 and log X>=4 for X>=64.
All inputs are inherited actual arithmetic facts.
This is a count upper bound, not verification
of any new zero height or enumeration of zeros.

For any X>=64 the number of distinct c in [X,2X]
is at most N(2X)<=24 sqrt(X)log X. The longest
of the intervals between these points and the two
endpoints has length at least
X/(25sqrt(X)log X). Its midpoint m_X in [X,2X]
is thus separated from every folded real coordinate
c by at least r_X=sqrt(X)/(50 log X). This is
valid even if some such coordinates are nonreal marks.

Now **conditionally if RH holds**, all folded marks
are real and for any fixed B>0 the normalized
spectral quantity at xi=m_X+2Bt satisfies

    0<=sqrt(4pi B)exp(t xi-Bt²)K(t,B;xi)
      =sum nu exp[-(c-m_X)²/(4B)]
      <=32(1+2X+2sqrt B) exp[-X/(20000 B log² X)].          (9)

Indeed extract exp[-r_X²/(8B)] from each Gaussian
and bound the remaining weighted sum by S times
sup_(c>=0)(1+c)exp[-(c-m_X)²/(8B)]
<=1+2X+2sqrt B, using the maximum of
z exp(-z²/(8B)) at z=2sqrt B.
The right-hand side tends to zero as X tends to infinity.
Multiplication by sqrt(pi m_X/B) to obtain the
normalization A in SLUC-1 does not alter that limit.

This is a conditional obstruction to a positive
location-independent lower margin at fixed B, even
under the desired hypothesis. Along the genuine
sparse folded coordinate gaps, an absolute arithmetic
error bound must resolve extremely small signs;
the uniform large-smoothing comparison (2) cannot be
applied with lambda=B/m tending to zero at rate 1/m.
The estimate is an upper bound under RH, not an
unconditional sign statement and not evidence of
any off-real zero.

## SLUC-6. Assessment

The joint contour representation and frozen cut
are unchanged. SLUC-1 resolves an actual
location-uniform signed approximation problem and
SLUC-2 proves unbounded-location positivity in a
new scale region, using only ordinary prime arithmetic
and elementary Gaussian estimates. SLUC-4 improves
the inherited finite-height comparison and covers
the entire negative recentered axis. SLUC-5
pinpoints a real arithmetic difficulty for fixed B:
even if RH is true there is no uniformly positive
normalized margin over all locations.

The remaining condition is still positivity for
all locations at arbitrarily small B with a fixed
positive t, including the region m>=C/2-1,
lambda=B/m far smaller than 1/log log m. The
positive large-location cone and the local sign
region do not cover that sector. Neither adopting
a coarser resolving scale nor choosing t adaptively
is a proof of RH. A further derivation must control
the coherent signed cancellation to resolution
compatible with the actual folded gaps; merely
improving an absolute majorant or adding more
finite arithmetic samples cannot be identified
with global closure.

All exact finite checks use outward rational
interval arithmetic and explicit checks, not
Python assert. The analytic inequalities are
proved above; the certificates check finite
arithmetic and proof constants, not grid
extrapolation to a continuum. No new zero
definition, zero location, verified height,
foundational premise or RH proof.
**RH OPEN.**
