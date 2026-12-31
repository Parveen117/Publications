# SASP-SIGN-1–5 — Śūnya Arithmetic Sign Preservation: direct arithmetic margins

31 December 2026 IST · Author: Monty.

Additive continuation of [SHSF, PR #468](https://github.com/Monty-Dabas/Publications/pull/468)
at head `2b34dd269aea6228bad8e84349907e119991d6d4`, theorem blob
`10263a093eb578add64024436e3326dcc404a5f4`, verifier blob
`22da4f274f18582eaef17ea48d2bab7d863bbde1`. The namespace SASP-SIGN
distinguishes this result from earlier sparse-positivity work.
The frozen dynamic-cut definition (blob
`3cedf966451918128152d254ccd5cbe645aa4b7f`) is unchanged:
Śūnya is a dynamic complementary cut, not an independently
reified numerical point. Classical RH is unchanged. We use the
actual SHSF prime–Gamma identity, not a substitute source, RH
assumption, new foundational premise, or zero-location calculation.

**Result:** strict positivity of the signed actual arithmetic
kernel on a continuum of coarse scales by an analytical estimate,
and new outward rational sign certificates at two additional
points and an entire interval where Gamma and prime terms oppose.
All three numerical contracts are below the sufficient domain
for direct absolute vertical Fourier inversion.
**RH OPEN:** the fine-resolution, all-location sign is not proved.

## 0. Frozen actual arithmetic

For t,B>0, real xi, retain SHSF's signed kernel K(t,B;xi),
test L(u), and pole term E=exp(t/4)G_B(xi+1/4)>0. Define

    p_B = 1/(pi sqrt(4pi B)),
    w(x) = exp[-t x²-(xi-x²)²/(4B)],
    c_g = psi(1/4)-log(pi),
    D(x) = sum_(j>=0) (x/2)²/[a_j(a_j²+(x/2)²)],
    a_j = j+1/4,
    Gamma = (p_B/2) integral_0^infinity w(x)[c_g+D(x)]dx,
    L(u) = p_B integral_0^infinity w(x)cos(ux)dx,
    Prime = sum_(n>=2) Lambda(n)n^(-1/2)L(log n).

The SHSF identity, by expansion of the Gamma difference,
is exactly

    K = E + Gamma - Prime.                                   (1)

Here D is the nonnegative digamma difference already derived
in SHSF-7. Its summation is justified by positive integration
against the real quartic weight. The prime series is absolutely
convergent at every positive B by SHSF-2. No positivity of K is
assumed. In particular this work does not replace cancellation
by a phase-blind probability or an equivalent RH criterion.

## SASP-SIGN-1. Exact shifted center and sharper prime tail

Let sigma>=1, r>=1, and set

    m=xi+3sigma²-2Bt,
    C=t sigma²+[m²-(xi+sigma²)²]/(4B).

On the horizontal contour x+i sigma the real exponent of w is
EXACTLY

    Re[-t(x+i sigma)²-(xi-(x+i sigma)²)²/(4B)]
       = C-(x²-m)²/(4B).                                    (2)

The contour may be shifted by SHSF's entire quartic argument.
For r²>=2 max(m,0), the inside absolute integral over [-r,r]
is at most 2r exp(C), and outside it satisfies
(x²-m)²>=x⁴/4>=r³|x|/4. Thus for all real u,

    |L(u)| <= p_B exp(C)(r+16B/r³) exp(-sigma|u|).            (3)

This is a bound on the original L, retaining the negative
constant discarded by the old generic completion-of-square
bound. In particular for integer N>=2,

    |sum_(n>N) Lambda(n)n^(-1/2)L(log n)|
    <= p_B exp(C)(r+16B/r³) N^(1/2-sigma)
            [log N/(sigma-1/2)+1/(sigma-1/2)²].              (4)

Proof uses Lambda(n)<=log n and monotone integral comparison
(the integrand x^(-sigma-1/2)log x is decreasing for x>=2
when sigma>=1). For xi in a compact interval, m is affine
and C is affine in xi, so their upper values are bounded
by the two endpoints, keeping (3)–(4) uniform on that interval.

## SASP-SIGN-2. Unconditional direct positive arithmetic scale cone

For every real R>=1024, put t=1/R² and B=R^4. Then for EVERY
0<=xi<=R² the genuine kernel obeys the strict lower bound

    K(t,B;xi) > E + p_B R/32 > 0.                            (5)

Proof. The classical digamma reflection and duplication
formulas give c_g=-EulerGamma-pi/2-3log 2-log pi>-6.
Indeed EulerGamma<=1, pi<22/7, log 2<7/10,
log pi<6/5, and the resulting sum is <6. The logarithmic
bounds follow from positive exponential Taylor lower bounds.

For q=x²/4, the summand q/[a(a²+q)] is decreasing on a>0.
Keeping a_0=1/4 and integrating the remainder from 5/4 gives

    D(x) >= 4x²/(x²+1/4) + (1/2)log(1+4x²/25).              (6)

Also D>=0. For x>=32 the first term is >39/10 and the
second is >=log(2x/5)>log(12)>3(2/3)+2/5=12/5.
Here log y>=2(y-1)/(y+1) for y>=1 follows by
differentiation, applied to y=2,3/2. Therefore c_g+D>0
for x>=32. For x>=R/2>=512, log(2x/5)>log 128>14/3,
so c_g+D>5/2.

Write xi=a R², a in [0,1], x=R v. For x in [R/2,R],
w=exp[-v²-(a-v²)²/4]>=exp(-5/4)>1/4, while always w<=1.
Bounding the potentially negative part only on [0,32]
and retaining the positive interval [R/2,R] yields

    integral_0^infinity w(x)[c_g+D(x)]dx
       > -192 + 5R/16 >= R/8.                               (7)

Thus Gamma>p_B R/16.

For the actual prime sum shift the contour by sigma=R/2.
In scaled variable v+i/2, the real exponent equals

    -v⁴/4 + [(a+3/4)/2-1]v² + 1/4-(a+1/4)²/4
       <= -v⁴/4+1/4.
 
Since integral_R exp(-v⁴/4)dv <= 10 (split at |v|=1
and use v⁴>=|v| outside), and exp(1/4)<2,

    |L(u)| < 10 p_B R exp(-R|u|/2).

With Lambda(n)<=log n<=n and (R-1)/2>=12,

    |Prime| <= 10p_B R sum_(n>=2) n^(-12)
             <= 10p_B R [2^(-12)+1/(11*2^11)]
              < 10p_B R/1024.

Combining (1), (7) and this prime bound proves (5).
This is a signed arithmetic result proved without zero
positions, high-height counts, or probabilistic extrapolation.
It is a coarse-scale region B>=1024^4 with t sqrt(B)=1,
not a fine-resolution theorem at fixed t.

## SASP-SIGN-3. Reproducible positive cancellation on an actual interval

The new exact verifier uses the pinned SHSF outward interval
routines, not its former sample receipt. In particular every
transcendental evaluation is outward rounded; prime-power
labels are enumerated from true primes. No value is fitted
from a zeta zero. Here are the displayed outward decimal
bounds (the certificate stores exact rational endpoints):

| t | B | xi | Certified K interval (rounded outward) |
|---|---:|---|---|
| 1/32768 | 4096 | 192 | [0.0041865, 0.0047211] |
| 1/8192 | 1024 | 192 | [0.0081389, 0.0087998] |
| 1/8192 | 1024 | [299.5,300.5] | [0.0006017, 0.0009988] |

For the third contract, the finer independent enclosure
gives Gamma in [0.0044240,0.0045259] and Prime in
[0.0034825,0.0038669] uniformly over the ENTIRE xi interval.
Thus here the actual two contributions oppose, not reinforce;
their cancellation leaves a strict positive arithmetic margin.
The full signed-bracket integration supplies the tighter K
interval. The original two SHSF samples (both B=16) remain
undetermined; the new samples are not claimed to refine them.

Proof of the certified enclosures. For the finite prime
cutoff N, put P_N(x)=sum_(n<=N) Lambda(n)n^(-1/2)cos(x log n)
and S_k=sum_(n<=N) Lambda(n)n^(-1/2)(log n)^k.
Integrate the single signed bracket
b(x)=(c_g+D(x))/2-P_N(x) using uniform midpoint panels
on [0,X], X=32. Separately integrate Gamma and P_N only
to verify their signs. For a>0, s=x/(2a), the derivatives
of D's summand a^(-1)s²/(1+s²) are

    s/[a²(1+s²)²], (1-3s²)/[2a³(1+s²)³].

Their absolute upper bounds are 1/(2a²),1/(2a³).
By integral comparison sum a_j^-2<=20 and sum a_j^-3<=72,
so |D'|<=10, |D''|<=36. The Gamma bracket alone has
bounds 5,18 on its first and second derivatives. For
b, use F1=5+S1, F2=18+S2, and on a panel of length h
centered at x0, F0=|b(x0)|+h F1/2.

Writing w=exp(-g), g=t x²+(xi-x²)²/(4B), bound |g'|,
|g''| by G1,G2 through elementary interval endpoints,
and w by W through the distance between the panel squared
and the xi interval. Then the absolute midpoint error on
that panel is at most

    (h³/24) W [(G1²+G2)F0 + 2G1 F1 + F2].

The bounds for separate Gamma and P_N follow by replacing
F0,F1,F2 with their individual bracket bounds.
At each midpoint w is enclosed uniformly for xi in the
specified interval, including its entire interior, by using
the minimum and maximum of (xi-x0²)², not by sampling xi.
The Gamma difference itself uses the exact nonnegative
series with tail <= (x²/4)[a_J^-3+(2a_J²)^-1]. The
digamma constant uses the pinned Bernoulli remainder.

For x>=X and X²>=2 max|xi|, w<=exp(-kx) with
k=X³/(16B). The Gamma upper estimate

    D(x) <= 4+(1/2)log(1+4x²) <= 4+2x

follows from the first summand and a decreasing-integral
upper bound for the rest. Hence the absolute real tails
are bounded by exp(-kX)[(|c_g|/2+2+S0)/k+X/k+1/k²].
Finally use the uniform shifted-contour tail (4) for the
uncomputed primes and outward evaluation of E. In each
contract both independent full enclosures already have
positive lower endpoints; the reported intersection is a
valid tighter enclosure. The first two use (N,panels,J)
=(32,256,48),(48,512,96); the third uses
(64,512,96),(96,1024,192). Sigma=4,3,3 respectively.
All satisfy B<1/(4t), so the proof uses the direct
arithmetical formula, not an invalid vertical integral.

## SASP-SIGN-4. Fine-resolution absolute cancellation is quantitatively unavoidable

The coarse-scale argument cannot survive the fine limit
by applying an analogous triangle bound. Fix t>0 and xi>0,
and put A=exp(-t xi)/(2pi sqrt(xi))>0. SHSF's change of
variable v=x² gives

    L(u)=integral_0^infinity G_B(xi-v) f(v) cos(u sqrt(v))dv,
    f(v)=exp(-t v)/(2pi sqrt(v)).

Uniformly for real u and small B>0,

    |L(u)-A cos(u sqrt(xi))|
       <= C_(t,xi) sqrt(B) + 2A |u| sqrt(B)/sqrt(xi).         (8)

Indeed on [xi/2,3xi/2], f is Lipschitz and
|sqrt(v)-sqrt(xi)|<=|v-xi|/sqrt(xi); integrate both
bounds using integral |v-xi| G_B(xi-v)dv=2sqrt(B/pi).
The omitted v-tails, including v<=0 for the constant
reference, contribute O_(t,xi)(sqrt(B)) uniformly in u:
f is integrable on (0,infinity), and the Gaussian density
outside that interval of proximity is exponentially small.
This proves (8).

Choose kappa=sqrt(xi)/16. For all sufficiently small B,
(8) is <=A/4 whenever 0<=u<=kappa/sqrt(B). Let h=1/(2sqrt(xi)).
Choose the largest U_plus<=kappa/sqrt(B) of the form
2pi j/sqrt(xi), and U_minus of the form (2j+1)pi/sqrt(xi).
For small B these are positive and >=kappa/sqrt(B)-2pi/sqrt(xi).
On the preceding window [U_±-h,U_±] the respective cosine
is >=7/8 or <=-7/8 (cos z>=1-z²/2), so L>=A/2 or L<=-A/2.

The classical unconditional PNT for psi_P(X)=sum_(n<=X)Lambda(n)
is already used in SHSF-6. For either such U->infinity,
the actual prime-power weight on its log window satisfies

    sum_(exp(U-h)<n<=exp(U)) Lambda(n)n^-1/2
       >= exp(-U/2)[psi_P(exp U)-psi_P(exp(U-h))]
       >= [(1-exp(-h))/2] exp(U/2)

for all sufficiently large U. Thus the positive and the
absolute negative parts of the ACTUAL prime series each
have the lower bound

    C_(t,xi) exp(sqrt(xi)/(32 sqrt(B)))                         (9)

with possibly smaller positive constant. In particular this
divergence of the two unsigned parts holds unconditionally,
not merely in a hypothetical off-real source. It also holds
if RH is true. By contrast Gamma remains bounded at fixed
xi>0 as B->0: the same approximation-of-identity argument
applies to f(v)[c_g+D(sqrt v)]/2, integrable at 0 and infinity.
The pole tends to zero. This sharpens SHSF's termwise-limit
obstruction to an explicit lower exponential scale for both
opposing prime signs. Absolute bounds at all resolutions
cannot settle the one-sided coherent cancellation. The
estimate is a lower bound, not a claimed sharp asymptotic.

## SASP-SIGN-5. Exact assessment and next target

The new direct positive margins are real arithmetic progress,
not a new sufficient formulation of RH. We have proved a
coarse-resolution sign cone and reproduced actual positive
signs on three additional contracts, including one with
opposing Gamma/prime contributions and genuinely uniform
xi sign. The exact signed bound (4) aids finite-resolution
certification. Section 4 explains WHY this strategy alone
cannot yield a uniform all-location fine-resolution sign,
even with increased finite cutoffs.

The required remaining result is to control the difference
of the two growing signed parts in section 4, with the
unchanged Gamma and pole terms, strongly enough to show
K>=0 at resolutions B approaching zero at fixed t for
all locations (or the local condition of SHSF-4). Neither
a positive finite margin, a positive macroscopic cone, nor
increasing the cutoffs proves this. No changes to earlier
frozen evidence, no new foundational assumptions, no new
verified height, no RH claim.

The verifier uses explicit checks (no Python assert) and
normal/optimized Python 3.12.16 receipts. It certifies finite
arithmetic and rational inequalities in the proofs, not the
PNT or a continuum by grid extrapolation. **RH OPEN.**
