# SNIE-1–5 — Śūnya arithmetic negative-island exclusion

31 December 2026 IST · Author: Monty.

Continuation of [SRSP, PR #472](https://github.com/Monty-Dabas/Publications/pull/472)
at head `540ebdff69c8f82b2026493f481a0bcd4695ebfa`.
The pinned SRSP theorem, verifier and certificate blobs are respectively
`fa580412ca1c835236bc62b456e232a33e700b8c`,
`52d0e6888397e03b56c8a5d2ceb6e4bf92e9d8c7`, and
`0d31ff3b3d1579393b9a0b84cfbe2ec116da3ae2`.
The actual completed prime–Gamma contour, prior certificates and frozen
dynamic complementary cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`)
are unchanged. No new assumptions or verified zero height.

**New results.** (i) For every FIXED b>0, any actual nonpositive
location interval at sufficiently large midpoint a has length bounded
asymptotically by (1+o(1)) a/sqrt(b log log a). In particular wider
negative islands are excluded uniformly at unbounded locations.
(ii) A common contour polynomial and uniform full-grid, truncation,
Taylor and arithmetic errors give direct strict positivity throughout
the ENTIRE continuous interval [212,214] at b=1, even between the
two small-margin endpoints certified in SRSP. This is independent of
finite verified zero height and does not use a spectral sum. Two
independent quadrature/EM parameter configurations certify the continuum.
(iii) A narrow-island negative control isolates why a width bound
alone cannot prove all-point positivity. **Global fixed-fine positivity
and RH remain OPEN.**

## 0. Pinned source

Use the exact actual recentred kernel in SRSP-0:

    K_b(y)=K(0,b;y),
    K(t,b;xi)=exp(-t xi+bt²) K_b(xi-2bt),
    G_D(x)=exp(-x²/(4D))/sqrt(4pi D).

For every b>0 the actual arithmetic has

    K_b(y)=(p_b/2) integral_(R+i sigma)
                       exp[-(y-z²)²/(4b)] J(1/2-iz) dz,
    p_b=1/(pi sqrt(4pi b)), sigma>1/2,
    J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s).

The same quantity obeys the SRSP-1 exact scale transfer and SRSP-2
absolute envelope (no sign assumption):

    K_(b+D)(m)=integral_R G_D(m-y)K_b(y)dy,
    |K_b(y)| <= C_b exp[(y+1/2)/(4b)] (1+|y+1/2|+sqrt(2b)),
    C_b=32/sqrt(4pi b).                                     (1)

The second bound follows from the inherited actual folded source
sum nu/(1+c)<32 and d²<=c+1/4. No bound on the unknown real parts
of zeta zeros beyond the strip is imposed here.

## SNIE-1. Matched arithmetic tail in the tilted location coordinate

Fix b,D>0, m>=0. Put

    u=m+D/(2b),
    E=(m+1/2)/(4b)+D/(16b²)>0.

Unlike the symmetric absolute tail estimate of SRSP-2, retain
THE EXACT tilt in (1). Completing the square gives

    -(y-m)²/(4D)+(y+1/2)/(4b)=E-(y-u)²/(4D).              (2)

For v=y-u the linear factor in (1) is at most A+|v|,
where A=1+|u+1/2|+sqrt(2b). Consequently for 0<theta<1,

    integral_(|y-u|>w) G_D(m-y)|K_b(y)|dy
      <= C_b exp[E-(1-theta)w²/(4D)]
            [A/sqrt(theta)+2sqrt(D)/(theta sqrt(pi))].      (3)

Indeed extract exp[-(1-theta)w²/(4D)], then integrate
exp(-theta v²/(4D))(A+|v|)/sqrt(4pi D) over the whole line.
The normalized mass and absolute first moment are respectively
1/sqrt(theta) and 2sqrt(D)/(theta sqrt(pi)). All steps bound
both signs of the original arithmetic, and preserve the exact
scale-transfer identity.

For any epsilon>0 let

    theta=epsilon/(1+epsilon),
    w=(1+epsilon)sqrt(4 D E).

Then the exponential in (3) is EXACTLY exp(-epsilon E).
This uses the full tilted Gaussian rather than discarding
fixed fractions of its exponent. In particular, the tail can
be made exponentially small while the window has asymptotic
radius sqrt(D m/b) up to an arbitrarily small relative excess.

## SNIE-2. Uniform exclusion of wide negative islands at fixed fine b

Fix arbitrary b>0, 0<alpha<4 and epsilon>0, and for large m take

    B=m/(alpha log log m), D=B-b>0.

SLUC-2 at this alpha proves the actual normalized joint arithmetic
A_SLUC=2pi sqrt(m)K_B(m)=(log m)/4+O_alpha((log m)^beta+1)
for a beta<1. Hence there is a sufficient m0(alpha) with

    K_B(m)>ell_alpha(m)=log m/(64 sqrt(m))>0                (4)

for all m>=m0(alpha): eventually A_SLUC>(log m)/8, and pi<4.
This is the earlier analytic unbounded-region proof, not a new
point sample, a zero-count hypothesis, or a finite-height replay.
No explicit numerical threshold is claimed here for every alpha.

Use SNIE-1 with the same D. At fixed b, A=O_b(m), D=O(m),
E>=m/(4b) and theta is a fixed positive number, so the
right side of (3) is O_(alpha,b,epsilon)(m exp(-epsilon m/(4b)))
and eventually smaller than ell_alpha(m)/2. Therefore

    integral_(u-w)^(u+w) G_D(m-y)K_b(y)dy > ell_alpha(m)/2.
                                                                  (5)

This is an actual joint arithmetic signed surplus. In particular
no interval containing [u-w,u+w] can have K_b<=0 everywhere.
Here

    u/m -> 1,
    w/m -> 0,
    w sqrt(b log log m)/m -> (1+epsilon)/sqrt(alpha).       (6)

For the last limit, 4DE=D[(m+1/2)/b+D/(4b²)],
D/m~1/(alpha log log m) and the term D/(4b m) tends to zero.
The map m -> u=m+D(m)/(2b) is continuous, strictly increasing
for all sufficiently large m and unbounded: the derivative
of m/(alpha log log m) is
(log log m-1/log m)/(alpha (log log m)²)>0 eventually.
Thus every sufficiently large midpoint a is u(m) for a
unique large m, not just a subsequence of midpoints.

Let I be ANY bounded interval of length L and midpoint a on
which K_b is everywhere nonpositive. If L>=2w for the m with
u(m)=a, (5) contradicts that assumed sign. For open intervals
continuity extends nonpositivity to their endpoints. It follows
uniformly over all such intervals, as a tends to infinity, that

    limsup [L sqrt(b log log a)/a]
         <= 2(1+epsilon)/sqrt(alpha).

The statement means for every proposed excess over this constant
there is a threshold above which NO such interval violates the
bound. If there are no such intervals the assertion is vacuous.
Since alpha may approach 4 from below and epsilon may approach
0 from above, independently but fixed during each proof,

    for every delta>0, for all sufficiently large midpoint a,
    K_b<=0 on I implies
    |I| < (1+delta) a/sqrt(b log log a).                     (7)

No right-unbounded nonpositive interval exists either, by (5)
and u-w->infinity. For maximal bounded negative components
whose left endpoint A0 tends to infinity, (7) gives a/A0->1
and also the same limit bound with A0 replacing a. Compare
SRSP's symmetric positive-window radius: at alpha=2 its
sufficient radius was asymptotic to 3m/sqrt(2b log log m),
resulting in a width coefficient 3sqrt(2), versus 1 in (7).
This is a sharper exclusion of a whole class of large-location
negative intervals, not a statement excluding every negative
point. It is valid for EACH fixed b>0, however fine. It is not
a uniform threshold as b tends to zero.

## SNIE-3. Exact normalized joint contour polynomial on an interval

The next result attacks the small-width problem locally by
retaining cancellation over an entire interval, instead of
bounding a derivative by the exponentially large absolute
folded-source envelope of SRSP-4.

Fix b>0, center m, radius r>0, arithmetic anchor a0, and let
s be real in [-1,1], y=m+r*s. Normalize by the positive factor

    F(s)=exp[(y-a0)²/(4b)] K_b(y).

Define z=x+i sigma, lambda(z)=r(z²-a0)/(2b), and

    C=m sigma²/b+2sigma⁴/b, m_sigma=m+3sigma²,
    C0=C+(m-a0)²/(4b),
    V(x)=exp[-(x²-m_sigma)²/(4b)]
         exp[i x sigma(m-x²+sigma²)/b] J(1/2+sigma-ix).

An exact algebraic identity, not a model for the prime phases, is

    -(y-z²)²/(4b)+(y-a0)²/(4b)
       =-(m-z²)²/(4b)+(m-a0)²/(4b)+s lambda(z).            (8)

There is NO quadratic term in s on the right. Conjugate reflection
of the full contour then gives, for ALL real s in [-1,1],

    F(s)=p_b exp(C0) Re integral_0^infinity V(x)exp(s lambda(z))dx.
                                                                  (9)

Use a finite, aligned contour grid L,L+h,...,U and truncate the
exponential only AFTER forming the complete signed node amplitude
V(x). For integer n>=0 define the real coefficients of the grid
polynomial by

    q_k=p_b exp(C0) h Re sum_(grid x) V(x) lambda(z)^k/k!,
    P_n(s)=sum_(k=0)^n q_k s^k.                              (10)

Each q_k is enclosed by outward exact interval operations. Prime,
Gamma and pole cancellations act on all coefficients. The anchor
is a round arithmetic reference, not an assumed zero coordinate.

**Uniform quadrature and omitted-grid errors.** Use SJPG-2 and
SRSP-5 for the original y-dependent contour times
exp((y-a0)²/(4b)-C0). Assume m-r>=a0, y>=0 and the analytic strip
sigma-d>1/2, sigma+d<=1. On the strip edges the original maxima
C_y(t)=y t²/b+2t⁴/b and shifted centers y+3t² are increasing in
y and t (t>0). Their maxima over the interval and strip are at
y=m+r,t=sigma+d. The extra normalization is bounded above by

    extra=(m+r-a0)²/(4b)-C0.

Thus for R²>=2 max(y+3t²) and R>=1, k=R³/(16b),
D=Dbound(sigma-d-1/2) from SJPG-2, the FULL strip boundary L1
bound for the scaled integrand is

    A_strip=2 exp(C_max+extra) [D R+R²+(D+2R)/k+2/k²].

The real half-grid error is at most
A_strip*q/(1-q), q=exp(-2pi d/h), by the already proved
whole-line trapezoid estimate and conjugate reflection.
Let M_lo=m-r+3sigma², M_hi=m+r+3sigma²,
C_hi=C_(m+r)(sigma). Require L²<M_lo<=M_hi<U².
The lower omitted half-grid is bounded by

    (L+h)(D+2L) exp[C_hi+extra-(M_lo-L²)²/(4b)].

The upper omitted half-grid is bounded by

    h exp[C_hi+extra-(U²-M_hi)²/(4b)] *
          [(D+2U)q2/(1-q2)+2h q2/(1-q2)²],
    q2=exp[-h U(U²-M_hi)/b].

These inequalities follow by enlarging the same SJPG geometric
tail pointwise for every y in [m-r,m+r]; no interpolation or
assumption of intermediate sign is involved.

**Uniform per-node Taylor error.** At a node put
ell=|Re lambda|+|Im lambda|, an exact rational. If ell<n+2,
then for every real |s|<=1,

    |exp(s lambda)-sum_(k=0)^n (s lambda)^k/k!|
       <= ell^(n+1)/[(n+1)! (1-ell/(n+2))].                (11)

This is the geometric tail bound from the ratio of successive
omitted terms. Multiply it by the upper bound
|Re V|+|Im V| and sum with weight h. The real quadrature error,
two omitted-grid errors, and this Taylor error, all at the scaled
integral level, are added and multiplied by the same positive
factor p_b exp(C0), giving an error e. Thus uniformly

    F(s) is in P_n(s)+[-e,e],  -1<=s<=1.                    (12)

The coefficients are rectangles projected to outward rational
real intervals, not floating fits. One particularly simple
SUFFICIENT strict sign certificate is

    lower(q_0)-sum_(k=1)^n max(|lower(q_k)|,|upper(q_k)|)-e>0.
                                                                  (13)

Alternatively a finite partition of [-1,1] and outward interval
Horner evaluation of (12) proves positivity over the union of
all closed cells when all lower endpoints are positive. Both
criteria certify the entire real continuum. They can reject a
true positive interval if the enclosure is too broad, but cannot
prove the wrong sign. The verifier uses BOTH, independently of
a derivative-envelope or a presumed sign of a spectral term.

## SNIE-4. New actual continuum certificate at fixed b=1

Use b=1, m=213, r=1, a0=200, sigma=9/16, d=1/32,
L=55/4, U=31/2, n=208, p=24 in both parameter configurations.
The signed joint bracket is enclosed with the exact SRSP-5
coefficient-weighted digamma and positive exponent scheme.
The two independent configurations are

| h | Euler–Maclaurin cutoff N | digamma shift M |
|---|---:|---:|
| 1/896 | 104 | 96 |
| 1/960 | 112 | 104 |

Every enclosure uses the FULL prime–Gamma contour, not real zero
coordinates or the inherited finite verification height. The
same grid per configuration determines all 209 coefficient
intervals. For the 64 adjacent closed cells of width 1/32 in s
we require every complete enclosure in (12) to be strictly
positive in BOTH configurations, and matching cell enclosures
to overlap. The global coefficient-dominance test (13) is also
required for each configuration. As a matched check the extreme
cells intersect the earlier independent SRSP normalized endpoint
receipts; no old certificate is replayed or needed for the sign.

The normal receipt gives the following outward decimal summaries of
whole-continuum enclosures of F (the exact rational intervals are
recorded in CERTIFICATE.json):

| h | F([-1,1]) enclosed in | Uniform error e upper | Coefficient-dominance lower |
|---|---|---:|---:|
| 1/896 | [0.06434481, 0.07936065] | 9.481e-9 | >0.06357142 |
| 1/960 | [0.06434537, 0.07936006] | 9.481e-9 | >0.06357200 |

Each configuration alone proves strict sign ON THE WHOLE interval,
including endpoints, without relying on the other configuration.
In particular K_1(y)>0.06434 exp(-49)>0 for every y in [212,214],
since exp[-(y-200)²/4]>=exp(-49). The enclosures have a shared
strict positive margin in the normalized variable; this normalization
is used only on this finite interval, not to claim a global margin.
The precise normalized values at the earlier point certificates
were near 0.079 and 0.064; the whole-cell checks preserve them.

Consequently the actual original kernel satisfies

    K(t,1;xi)>0 for EVERY t>0 and 212<=xi-2t<=214.          (14)

This closes the possibility of an arbitrarily narrow negative
island anywhere in this explicit interval. The SRSP derivative
radii around its endpoints were only of order 10^-46 and 10^-52,
respectively; those guarantees alone did not cover the gap.
The new certificate covers length 2 without a mesh of point
arithmetic evaluations. It resolves joint cancellation in a
continuous location family, not a new height verification.

## SNIE-5. Why the global pointwise gate remains

A width upper bound cannot alone eliminate exceptionally narrow
negative islands. In a synthetic folded deck, choose integer
d=n>=2 and c=n^4+T²+1 with T=3*10^12, a real mark c of multiplicity
three and conjugate marks c+/-i n each of multiplicity one.
It satisfies the inherited strip, summability and finite-height
position constraints but is NOT asserted to be actual prime
arithmetic. Its signed kernel is a positive Gaussian factor times

    3+2 exp(n²/(4b)) cos[n(y-c)/(2b)].

For B>=n² it is positive everywhere since 3>2 exp(1/4).
At b=1 it is negative at y=c+6/n: cos(3)<-3/4 and exp(n²/4)>=e>2.
The two locations y=c+2/n,c+10/n are positive because cos(1)>0,
cos(5)>0. Thus some negative component lies between them, of
length <=8/n tending to zero as c tends to infinity. The verifier
checks these inequalities by exact intervals and also a polynomial
countercontrol s²-1/4 with positive endpoints but negative center.
The synthetic controls illustrate the logical need to eliminate
narrow islands using the actual arithmetic, not merely improve
bounds for coarse positivity or certify interval endpoints.

The continuum certificate in SNIE-4 is a genuine local exclusion,
whereas SNIE-2 is a uniform exclusion of sufficiently WIDE
negative intervals at unbounded locations, independently of
prior finite verified height. Neither asserts positivity at all
unbounded locations or all shrinking resolutions. The remaining
gate is to prove a location-uniform arithmetic coefficient
surplus (or another direct lower bound) in the actual fixed-fine
regime, even in narrow gaps and with vanishing absolute margins.
No claim is made that the sufficient polynomial inequality (13)
necessarily holds everywhere or that changing the normalization
would establish it. The frozen cut and actual RH question are
unchanged. **RH OPEN.**
