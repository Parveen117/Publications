# SJPG-1–6 — Śūnya joint signed prime–Gamma cancellation

31 December 2026 IST · Author: Monty.

Direct continuation of [SASP-SIGN, PR #469](https://github.com/Monty-Dabas/Publications/pull/469)
at head `c685d382368aeccba4a7425f7c3f9c316c1dc7d8`,
theorem blob `3ae59aa093bb7b9c2a7a91ad16f072166d5779a3`,
verifier blob `b97a4f8d14b587d140ec865cac36357b5b53984b`.
The actual prime–Gamma kernel and folded marks, the frozen
dynamic complementary cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`),
and all prior evidence remain unchanged. Nothing here changes
classical RH. No new foundational assumption.

**Result:** Perform coherent cancellation by a joint contour:
the pole, Gamma difference, and complete signed prime sum
combine exactly before arithmetic approximation. An explicit
exponentially convergent signed quadrature and certified
Euler–Maclaurin evaluation at Re s>1 prove positive actual
arithmetic margins at B=16,4,1. The new arithmetic witness
and the inherited finite height also prove strict sign for
EVERY 0<B<=16 and all locations in an explicit bounded
interval. The latter is an analytical local transfer, not
a new zero-height computation or direct numerical interval
at every B. Global fine-resolution positivity remains OPEN.
The infinite-domain coherent cancellation required for RH
is not proved.

## 0. Source

Keep SASP-SIGN notation: t,B>0, location xi real,

    p_B=1/(pi sqrt(4pi B)),
    w(z)=exp[-t z²-(xi-z²)²/(4B)],
    L(u)=(p_B/2) integral_R w(x) exp(iux) dx,
    E=exp(t/4) G_B(xi+1/4),
    K=E+Gamma-Prime,
    Prime=sum_(n>=2) Lambda(n)n^-1/2 L(log n),
    Gamma=(p_B/2) integral_0^infinity w(x)[c_g+D(x)] dx.

Here c_g+D(x)=Re psi(1/4-ix/2)-log pi, and the prime
series converges absolutely for each B>0 by SHSF-2.
The actual spectral equality, used only for the local
transfer in SJPG-5, is

    K=1/sqrt(4pi B) sum_mu nu exp(-t mu)
                             exp[-(xi-mu)²/(4B)],
    mu=c+id, c>0, d²<=c+1/4, sum nu/(1+c)<32.

As before, the inherited Platt–Trudgian height T=3*10^12
is used without reverification or extension: off-real
folded marks have c>=H=T²/2 by the pinned SHDC source.

## SJPG-1. Exact joint contour cancellation

Set s=1/2-iz and

    J(s)=1/s+1/(s-1)-log(pi)/2
                              +psi(s/2)/2+zeta'(s)/zeta(s).

For every sigma>1/2,

    K(t,B;xi)=(p_B/2) integral_(R+i sigma) w(z) J(s) dz.   (1)

This is a joint arithmetic equality for the ORIGINAL
signed kernel, not an assumption of its sign. In the
absolutely convergent half plane Re s>1, the actual
Euler product gives -zeta'/zeta(s)=sum Lambda(n)n^-s.
Shift each L integral to R+i sigma, justified by the
entire quartic and its horizontal decay. There the
series converges absolutely, and its sum may be
interchanged with the integral by the finite bound
sum Lambda(n)n^(-1/2-sigma) and integrability of w.
Thus Prime is the same full signed sum represented by
(p_B/2) integral w(z)[-zeta'/zeta(s)] dz.

Evenness of w on the original real contour permits
replacing Re psi(1/4-ix/2) by psi(1/4-ix/2) under
whole-line integration. Shift this Gamma integral to
the same contour; psi(s/2) is analytic for Re s>0
and grows at most logarithmically in the relevant strip
(the elementary linear bound below also suffices).
It contributes (p_B/2) integral w(z)[psi(s/2)/2-log pi/2]dz.

Finally 1/s+1/(s-1) is odd on the real x contour
(its values are purely imaginary and odd). Its integral
against w is zero there. Shift to R+i sigma; only the
pole z=i/2, where s=1, is crossed. Its residue as a
function of z is i w(i/2), since ds/dz=-i.
The lower contour minus the upper contour equals
2pi i times that residue, i.e. -2pi w(i/2). Hence
the upper integral equals +2pi w(i/2). Multiplication
by p_B/2 yields w(i/2)/sqrt(4pi B)=E exactly.

This proves (1), including the sign of the pole.
J is the ordinary completed Riemann logarithmic derivative
on Re s>1, evaluated solely by convergent arithmetic.
No location of a zero is used in (1) or SJPG-2–4.
Neither of SASP-SIGN's growing unsigned prime parts is
ever separately approximated in the new joint integral.

## SJPG-2. Rigorous exponentially convergent joint trapezoidal quadrature

For y>1/2 let

    m_y=xi+3y²-2Bt,
    C_y=t y²+[m_y²-(xi+y²)²]/(4B).

Then |w(x+iy)|=exp[C_y-(x²-m_y)²/(4B)] exactly,
with imaginary exponent -2txy+xy(xi-x²+y²)/B.
This retains the complete shifted center from SASP-SIGN.

Fix sigma,d such that sigma-d>1/2 and sigma+d<=1.
Put delta=sigma-d-1/2>0. In the entire strip,
s has real part a>=1+delta, a<=3/2. Absolute
Euler-product estimates give

    |zeta'/zeta(s)| <= sum_(n>=2) log(n)n^(-a)
                          <= 1/delta²+1/delta.

For the last inequality compare on [n-1,n] using
log n<=log x+log 2<=log x+1 and n^-a<=x^-a.
Also |1/s|<=1, |1/(s-1)|<=1/delta.
For a/2 in [1/2,3/4], -3<psi(a/2)<0 by monotonicity
and the classical real digamma values at 1/2 and 1.
The series for the digamma difference gives

    |psi(a/2-ix/2)-psi(a/2)|
        <= (|x|/2) sum_(j>=0) (j+a/2)^-2 <=3|x|.

The last sum is <=6 by integral comparison. Since
log pi<2, a valid strip bound is

    |J(s)|<= D+2|x|,  D=1/delta²+2/delta+4.                (2)

The joint integrand f(x)=w(x+i sigma)J(1/2+sigma-ix)
is analytic in |Im x|<=d, uniformly decaying at
both horizontal ends. For r>=1 with
r²>=2 max(m_(sigma-d),m_(sigma+d),0), set
Cmax=max(C_(sigma-d),C_(sigma+d)) and k=r³/(16B).
Since C_y is convex in y², Cmax bounds the whole strip.
The integral of |f| on either boundary is bounded by

    A=2 exp(Cmax)[D r+r²+(D+2r)/k+2/k²].                  (3)

Proof: inside [-r,r] drop the nonpositive squared term,
outside use (x²-m_y)²>=x⁴/4>=r³|x|/4 and integrate
the resulting linear envelope, dropping exp(-kr)<=1.

Write Fourier transform as Fhat(omega)=integral_R
f(x)exp(-i omega x)dx. Shifting downward for omega>0
and upward for omega<0 bounds |Fhat(omega)| by
A exp(-d|omega|). The (absolutely uniformly convergent)
h-periodization of f has Fourier coefficients
Fhat(2pi j/h)/h; these are absolutely summable, so
the Fourier series equals the periodization. Evaluating
at zero proves the usual trapezoidal sum identity and

    |h sum_(j in Z) f(jh)-integral_R f(x)dx|
                      <= 2A q/(1-q), q=exp(-2pi d/h).     (4)

The argument uses analyticity at Re s>1 only, never
a prediction of any zero distribution.

For finite computation exploit f(-x)=conjugate(f(x)).
Choose aligned grid endpoints 0<L<sqrt(m_sigma)<U,
and keep L,L+h,...,U. The half-line grid tail below
L is bounded by

    (L+h)(D+2L) exp[C_sigma-(m_sigma-L²)²/(4B)].

For x=U+jh, j>=1, square the lower estimate
x²-m_sigma >= U²-m_sigma+2U(x-U) to obtain a
geometric bound on the upper omitted half-grid:

    h exp[C_sigma-(U²-m_sigma)²/(4B)]
       [(D+2U) q2/(1-q2)+2h q2/(1-q2)²],
    q2=exp[-h U(U²-m_sigma)/B].

Combining these bounds and half of (4) with the
computed real half-grid, then multiplying by p_B,
gives a certified enclosure of K. Replacing the
bounds by intervals rounded outwards is valid.
In particular this method does not need a prime
cutoff that grows exponentially with the resolution;
the complete Euler product is resummed before
quadrature. The contour size and required precision
can still grow as B tends to zero.

## SJPG-3. Exact arithmetic evaluation of the entire joint bracket

The verifier pins the earlier arithmetic routines for
rational log, arctan, pi and Bernoulli numbers. It
implements independent 224-bit outward dyadic operations,
including square roots by integer square roots,
exponential by alternating Taylor with halving/squaring,
and sine/cosine by Taylor with halving/doubling.
The complex exponentials n^-s are obtained with these
intervals; a phase recurrence is reset every eight
grid nodes. The recurrence is itself interval arithmetic,
not a floating phase fit.

For Re s=a>1 and integer N>=2 use

    Z_N(s)=sum_(n=1)^(N-1) n^-s
        +N^(1-s)/(s-1)+N^-s/2
        +sum_(k=1)^p B_(2k)(s)_(2k-1)
                    N^(-s-2k+1)/(2k)!.

Euler–Maclaurin with periodic Bernoulli remainder
bounds zeta-Z_N. Here (s)_j is the rising product.
The classical Bernoulli Fourier expansion gives
sup |periodic B_(2p)|/(2p)! <=4/6^(2p), using
zeta(2p)<2 and 2pi>6. Writing q=2p, the remainder
and its s derivative (differentiate the absolutely
convergent remainder integral) have the bounds

    |R| <= C P/d0,
    |R'| <= C[P1/d0+P(log N/d0+1/d0²)],
    C=4/(6^q N^q), d0=a+q-1,
    P=product_(j=0)^(q-1)(a+j+|Im s|),
    P1=P sum_(j=0)^(q-1) 1/(a+j).

Indeed the integral involves x^(-s-q); integration
of x^(-a-q) and its log-weighted variant gives the
displayed factors, using N^(1-a-q)<=N^-q.
The finite derivative Z_N' is calculated by the
exact differentiated rising-product recurrence.
The verifier checks that every complex zeta
rectangle excludes zero via a positive squared
modulus lower bound before any division.
The elementary Euler-product theory ensures
nonvanishing on the entire contour; the interval
check additionally ensures safe numerical division.

For psi at z=s/2, shift by M>0 to Y=z+M:
 
    psi(z)= log Y -1/(2Y)
       -sum_(k=1)^p B_(2k)/(2k Y^(2k))
       -sum_(j=0)^(M-1) 1/(z+j) + R_psi.

The same Euler–Maclaurin remainder applied to
the reciprocal series for digamma bounds
|R_psi|<=4(2p-1)!/[6^(2p)(Re Y)^(2p)]:
integrate |Y+x|^(-2p-1) over x>=0 and bound by
(Re Y+x)^(-2p-1). The complex log of Y has
real part (1/2)log(|Y|²) and argument
arctan(Im Y/Re Y), with |Im Y/Re Y|<1 checked at
every node. The exact alternating arctan
remainder is used. These formulas directly
enclose J(s), using no fitted zero positions,
no numerical zeta oracle, and no past receipt replay.

As an independent matched control the verifier
also compares -zeta'/zeta at a=5/2, Im s=0,-3
with a genuine finite Euler product over the prime
powers through 128 and the absolute analytic
log(n) n^-5/2 tail. Both complex enclosures must
overlap. The real-axis case also checks the
actual positive prime-sum sign. The pole
residue sign is checked separately.

## SJPG-4. Direct positive arithmetic at finer resolutions

At fixed t=1/8192 and round location xi=200, without
evaluating any zero coordinates, two independent
Euler–Maclaurin cutoffs and quadrature grids
certify positive lower endpoints at each resolution.
The exact rational endpoints are in CERTIFICATE.json;
outward decimal summaries of the first enclosures
(and hence also of their intersections) are:

| B | Certified K enclosure (outward rounded) |
|---:|---|
| 16 | [0.0687761, 0.0687786] |
| 4 | [0.13727183, 0.13727185] |
| 1 | [0.27229264, 0.27229265] |

Both independent full enclosures must have strictly
positive lower endpoints and overlap. Each is below
the sufficient vertical-H Fourier absolute domain
B>1/(4t). They use only the joint arithmetic contour
(1), Euler–Maclaurin, and explicit trapezoid/tail bounds,
not a spectral sum or a verified zero height.

The choices sigma=9/16, d=1/32 give positive
separation from Re s=1. The smaller B contracts
use smaller grid step and higher Euler–Maclaurin
order, as listed in the certificate. Relative to
SASP-SIGN's B=1024 actual interval tests, this
reaches B=1 (1024-fold smaller B), not the limit B=0.
The contour bound remains nonuniform as B decreases.

## SJPG-5. Arithmetic-to-local fine-resolution sign transfer

This section deliberately distinguishes a proven local
transfer from a purely direct finite arithmetic check.
It uses the inherited actual folded divisor equality,
source S<32 and previously verified height T, not a
new assumption or a new verification at a greater height.

First there exists a real actual folded mark c0<=1024.
Proof by contradiction: if all marks had c>1024,
at the B=16, xi=200 witness of SJPG-4,
(c-200)²>=c²/4 and d²<=c+1/4<=c²/8.
Each absolute normalized Gaussian factor is
<=exp[-c²/(32B)]<=exp(-2c) (independently of t>0).
Using S<32 and sqrt(4pi B)>1 gives

    |K| <= 32 sup_(c>=1024) (1+c) exp(-2c)
         <=32*1025*2^(-2048)<1/100.

This contradicts the actual arithmetic lower endpoint
>1/100. Since every off-real mark has c>=H=T²/2>1024,
a mark in (0,1024] has to be real. We have proved
only existence, without locating it or assigning an
unknown multiplicity (which is at least one).

Now for EVERY t>0, every 0<B<=16, and every
0<=xi<=H/4, strict actual arithmetic positivity holds:

    K(t,B;xi)>
          exp[-1024 t-H²/(64B)]/[2 sqrt(4pi B)] > 0.         (5)

Proof. The real witness contributes at least
exp[-1024t-H²/(64B)] to the normalized kernel
sqrt(4pi B) K, because both c0 and xi lie in [0,H/4].
Every real mark contributes nonnegatively. For any
off-real mark c>=H, xi<=c/4 and d²<=c+1/4<=c²/16
(as H>=17). Thus d²-(c-xi)²<=-c²/2.
The sum of the absolute off-real contributions
divided by the witness lower bound is at most

    32 sup_(c>=H) (1+c) exp[-t(c-1024)-c²/(8B)+H²/(64B)]
      <=32 sup_(c>=H) (1+c) exp[-7c²/(64B)]
      <=32(1+H) exp(-H)
      <=192(1+H)/H³ <1/2.

The third inequality uses B<=16 and H>=147; the
fourth uses exp(H)>=H³/6. These constants are checked
exactly. Subtracting the bound from the real witness
gives (5). This is for arbitrarily fine B in a fixed
bounded region, not simply a finite sequence of B tests.

In particular both original SHSF B=16 samples
(t=1/128, xi=0 and t=1/2, xi=1) are now analytically
strictly positive by (5). Their earlier numerical
intervals are not altered, and still contain zero.
The analytic conclusion depends on the inherited
finite verification and the new actual-arithmetic witness,
not a new precise direct finite interval at either point.
The bound is intentionally extremely conservative.

## SJPG-6. What remains

The arithmetic computation jointly sums the prime,
Gamma and pole contributions without controlling their
separately exploding unsigned parts. The new sign
certificates and actual local fine-resolution transfer
are positive results, rather than another equivalent
formulation of RH. Nevertheless (5) covers only
locations up to H/4, inside a range controlled by the
already verified height; it says nothing about all
unbounded locations, including hypothetical off-real
caps at c>=H. We did not extend the verified height.

In (1), the strip for elementary unconditional arithmetic
is Re s>1; absolute strip bounds contain exp(C_y)
with C_y on the order of xi*y²/B at fixed positive xi.
Neither decreasing the trapezoid step nor increasing
the precision proves the sign at every location.
The inherited local oscillation theorem of SHSF implies
a hypothetical off-real active pair forces negative values
on a small interval at all sufficiently fine B. Hence
a global argument must control the genuine joint
integral in precisely the unbounded-location/fine-resolution
sector where (5) cannot apply. No claim that the remaining
sector is quantitatively close to closure is justified.

A scope countercontrol (synthetic, not the actual prime source)
makes this distinction explicit. Take one real mark c0=200
and a conjugate pair c+/-id with c=T²+1, d=1/2, unit
multiplicities. This deck satisfies the same finite-height
position restriction, d²<=c+1/4, and S<32. It also obeys
the local comparison argument in (5). But at location
xi=c and t=2pi, the pair's normalized contribution is
-2 exp(-tc) exp(1/(16B)), since cos(td)=-1. The sole real
contribution tends to zero as B->0, so the signed kernel
is negative there at all sufficiently fine B. This is
an exact synthetic negative control for extrapolating the
local comparison. It does not satisfy the actual prime–
Gamma identity and does not assert an actual off-real zero.

**RH OPEN.** Frozen definitions and previous proof
and certificate files unchanged. No new foundation,
no new verified height, no unknown off-real count,
and no zero locations evaluated. The new exact verifier
uses explicit checks, not Python assert.
