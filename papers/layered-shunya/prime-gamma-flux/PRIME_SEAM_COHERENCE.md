# PSC — Prime-power sign coherence and intrinsic seam transport

28 December 2026 (IST). Stacked on [SHC](HEAT_COHERENCE.md),
Publications PR #363, head b2a88eff1f5b6be05ca9a3937e79242e32a6659f.
Uses SII intrinsic refinement, SCS complementary cuts and SHC
reference q-EMK curvature and actual prime–Gamma heat source.

**Status:** exact prime-power divisor transport, an unconditional
prime-only Gaussian packet estimate, and an exact arithmetic
seam-growth characterization of RH. No RH proof, no uniform
all-depth signed seam bound, no elimination of the fixed-ray
factor K_T. Finite replay is not an all-depth inference.

## PSC-T1. Actual prime packet, direct coherent-source estimate

Use SHC-T7's even test h_m(z)=z^(2m) exp(-m z²/lambda),
m>=1, lambda>=2, line scale L=lambda/e, and its Fourier transform

    g(y)=1/(2 pi) integral_R h_m(x) exp(-ixy) dx.
    P_m(lambda)=sum_(p,k>=1) log(p) p^(-k/2) g(k log p).

All prime-power coefficients are nonnegative but g is signed.
Shift the contour to z=x-ic, c=1/2+1/(2m). For y>=0,

    g(y)=exp(-cy)/(2 pi) integral_R h_m(x-ic) exp(-ixy) dx.

Entire Gaussian decay makes the rectangular side integrals vanish
for each fixed y. Since s=1/2+c=1+1/(2m),

    sum_(n>=2) Lambda(n)n^(-s)
      <= sum_(n>=2) log(n)n^(-s) <= 2+4m².

For the last bound use monotonicity on x>=3, bound the first
two summands by one each, and integrate log(x)x^(-s) on [1,infty).
Absolute convergence justifies summation and integration.
As c<=1,

    |h_m(x-ic)|=exp(2mc²/lambda)
                 [(x²+c²) exp(-(x²+c²)/lambda)]^m
      <= exp(2mc²/lambda) L^(m-1)(x²+1) exp(-x²/lambda).

Integrate using sqrt(pi lambda)(lambda/2+1). Since
2mc²=m/2+1+1/(2m), and lambda>=2, the prefactor after
extracting L^m exp(m/(2lambda)) is at most 20 sqrt(lambda).
Thus unconditionally

    |P_m(lambda)| <= 20 sqrt(lambda)(4m²+2)
                      (lambda/e)^m exp(m/(2lambda)).       (1)

For lambda>=m and lambda>=2, the last factor is <=exp(1/2);
the estimate is polynomial in m and sqrt(lambda) times the line
scale. For fixed lambda the extra exponential base is
exp(1/(2lambda)), NOT 1. Combine with SHC-T7's K_T bound
by taking the smaller exponential base (polynomial prefactors
do not affect fixed-ray root growth). This direct derivation
does not use a spectral sign assumption.

The prime mean itself can be extracted exactly. Write
Psi(y)=psi(exp(y)), E_y=Psi(y)-exp(y)+1, E_0=0, where
psi(x)=sum_(p^k<=x) log p. Then

    P_m = integral_0^infty exp(-y/2) g(y) dPsi(y)
        = M_m + integral_0^infty exp(-y/2)g(y) dE_y,
    M_m = integral_0^infty exp(y/2) g(y) dy
        = h_m(i/2)-integral_0^infty exp(-y/2)g(y) dy.
    h_m(i/2)=(-1/4)^m exp(m/(4lambda)).

The last equality uses Gaussian Fourier inversion at i/2 and
evenness of g. The remaining integral is bounded by
2 sup|g|=O_lambda(L^m), by the same real-axis Gaussian
majorant. The pole subtraction and mean are therefore controlled
at the line scale. Integration by parts (Gaussian decay, E_0=0)
makes the remaining term

    -integral_0^infty E_y exp(-y/2)(g'(y)-g(y)/2) dy.

It is the signed centered arithmetic source, not positivity of
its original weights, which is at issue.

## PSC-T2. Exact prime-power generation on finite multiplicative seams

Use the centered actual prime source E(x)=psi(x)-x+1, x>=1.
Define B(x)=0 for x<=1, and for x>=1 set

    B(x)=integral_1^x E(v)v^(-3/2) dv,
    J(u,v)=B(v)-B(u) (0<u<=v).

Here dx/x is the multiplicative seam coordinate; E(x)/sqrt(x)
is its diagonal-normalized signed reading. The plus/minus residues
are E^+, E^-, with E=E^+-E^-; neither one is identified with the
signed difference. For every finite partition the increments
telescope exactly. In the native dyadic chart,

    J(2^j,2^j r)=integral_1^r 2^(-j/2)E(2^j t)t^(-3/2) dt,
    R_j=sup_(1<=r<=2) |J(2^j,2^j r)|.

This is one and the same rule on each finite chart, not a
postulated common bound on the chart values.

Unique factorization gives sum_(d|n) Lambda(d)=log n and hence,
for x>=1, N=floor x, H_N=sum_(k=1)^N 1/k,

    sum_(k<=x) psi(x/k) = log(N!),
    sum_(k<=x) E(x/k)=log(N!)-x H_N+N.

Define the explicit factorial seam primitive

    G(x)=integral_1^x [log(floor(v)!)-v H_floor(v)+floor(v)]
                     v^(-3/2) dv.

Integrate the divisor identity on [1,x] and substitute v=kt
in each term. The resulting exact identity and its finite-seam
form are

    sum_(k<=x) k^(-1/2) B(x/k)=G(x),
    sum_(k<=v) k^(-1/2) J(u/k,v/k)=G(v)-G(u), 1<=u<=v.    (2)

All sums here are finite; the convention B(x)=0 for x<=1
accounts for every newly entering term. Moreover Mobius inversion
gives the exact identity

    B(x)=sum_(k<=x) mu_Mob(k) k^(-1/2) G(x/k).              (3)

Indeed the double sum collapses to the k=1 term by
sum_(d|n) mu_Mob(d)=1_(n=1). Equations (2)–(3) express
actual prime-power generation and transport, not a model of the
primes. They expose the signed cancellation needed to bound an
individual seam: conservation of a sum of scaled cuts does not
bound all its individual signed summands.

## PSC-T3. Actual integrated prime–Gamma spectral identity

For 2<=u<=v the Chebyshev explicit formula gives

    J(u,v)= -sum_rho [v^(rho-1/2)-u^(rho-1/2)]
                         /[rho(rho-1/2)]
             +(1-log(2 pi)) integral_u^v x^(-3/2) dx
             -1/2 integral_u^v x^(-3/2)log(1-x^(-2)) dx.  (4)

Here rho traverses all nontrivial zeros with multiplicities.
Derivation: the standard explicit formula away from jumps is

    psi_0(x)=x-sum_rho x^rho/rho-log(2 pi)
                    -1/2 log(1-x^(-2)).

To justify integration without relying on conditional pointwise
series, use the integrated Chebyshev formula for
psi_1(x)=integral_1^x psi(t)dt, whose zero series is
-sum_rho x^(rho+1)/(rho(rho+1)). This series is locally
uniformly absolutely convergent by the standard zero count.
Integrating by parts against x^(-3/2) on [u,v] allows termwise
integration of that primitive. Each term gives exactly the
zero contribution in (4). Jump values have measure zero; the
constant of integration disappears. Both Gamma/trivial terms
are uniformly bounded on u>=2. Formula (4) is absolutely
convergent on finite compact seams since |rho(rho-1/2)|>=gamma².

References: standard Chebyshev explicit formula
(https://en.wikipedia.org/wiki/Explicit_formulae_for_L-functions);
integrated formula, e.g. A. W. Dudek, *On the Riemann hypothesis
and the difference between primes*, IJNT 2015,
https://arxiv.org/abs/1402.6417 (integrated Chebyshev formula).
The source uses the existing SHC imported rigorous height T=3e12
(Platt–Trudgian, doi:10.1112/blms.12460) and count N(Y)<=Y log Y
for Y>=T (Hasanalizade–Shen–Wong, doi:10.1016/j.jnt.2021.06.032).
No new zero verification is claimed.

In particular the sum over positive gamma>T of 1/gamma² is
<=12 log(T)/T, using dyadic intervals and
2 sum_(j>=0)(j+2)2^(-j)=12. Counting negative heights too,
the omitted part of (4) is bounded by

    48 sqrt(v) log(T)/T.                                   (5)

For the imported verified low modes delta=Re rho-1/2=0,
their total contribution is bounded independently of u,v
by their finite sum 2 sum 1/gamma². Formula (5) is a rigorous
tail enclosure, but it grows with the seam scale.

## PSC-T4. Exact intrinsic growth-rate theorem

Let Theta=sup_rho(Re rho-1/2). Symmetry implies 0<=Theta<=1/2.
The exact intrinsic arithmetic seam exponent is

    limsup_(j->infty) log(1+R_j)/(j log 2) = Theta.          (6)

It is also meaningful as a finite-seam statement: for every
r>Theta all sufficiently deep finite seams obey R_j<=2^(rj);
for every 0<=r<Theta and every finite C, arbitrarily deep
finite seams violate R_j<=C 2^(rj).

Upper bound: (4) yields |J(u,v)|<=C v^Theta for 2<=u<=v,
since all zero denominators are absolutely summable and the
Gamma/trivial terms are uniformly bounded. Thus R_j<=C 2^((j+1)Theta).
If RH holds, Theta=0 and all such seams are uniformly bounded
(including the compact portion below 2).

Converse: from actual prime powers, for Re s>1,

    D(s)=-zeta'(s)/zeta(s)-1/(s-1)
        =s integral_1^infty E(x)x^(-s-1) dx.               (7)

This follows by Stieltjes integration of psi(x); the x-1
subtraction removes exactly 1/(s-1). On each seam put
J_j(x)=J(2^j,x), then

    integral_(2^j)^(2^(j+1)) E(x)x^(-s-1) dx
      = [x^(-(s-1/2)) J_j(x)]_(2^j)^(2^(j+1))
           +(s-1/2) integral_(2^j)^(2^(j+1))
                        J_j(x)x^(-(s-1/2)-1) dx.

For sigma=Re s>1/2 the absolute value is at most
(1+|s-1/2|log 2) R_j 2^(-j(sigma-1/2)).
If the exponent on the left of (6) were smaller than Theta,
choose r strictly between them with r>=0. Then eventually
R_j<=2^(rj), and the seam series in (7) converges normally
on Re s>1/2+r, defining a holomorphic extension of D there.
But a zero rho with Re rho>1/2+r gives a pole of D with
nonzero residue (minus its multiplicity); the pole at s=1
has already been removed. Contradiction by uniqueness of
meromorphic continuation. This establishes (6).

Consequently the following are equivalent:

* RH.
* One finite C bounds every R_j.
* For every epsilon>0 a finite C_epsilon bounds
  R_j<=C_epsilon 2^(epsilon j) on every finite chart.
* Zero intrinsic growth exponent (6).
* By SHC-T7, the sharp line-scale prime-only heat-ray bound
  for every rational lambda>=T²/2.

No step identifies a finite replay with the bound over all
finite charts. The all-chart bound is an exact open gate.

## PSC-T5. Connection to the actual reference EMK curvature

The Mellin transform in (7) is not a substitute source. For Re s>1,
integration by parts yields

    D(s)=s(s-1/2) integral_1^infty B(x)x^(-s-1/2) dx,
    Q(s)=xi'(s)/xi(s)
        =1/s - log(pi)/2 + digamma(s/2)/2 - D(s).

The boundary term vanishes by E(x)=O(x log x), hence
B(x)=O(sqrt(x)log x); B(1)=0. Thus the signed seam primitive
generates the same actual prime–Gamma Q used in SHC.
In a= (s-1/2)^2, q(a)=Q(1/2+sqrt(a))/(2 sqrt(a)),
the complementary reference curvature is read through SHC's
a mu/(a+mu)^3, with F_eta+G_eta=1. The signed seam
transport is a source-level representation of that generator;
no identification of the complementary sum with positivity is
made. A pole off the diagonal forces positive arithmetic
growth by (6); a bound on the signed flux would force the shear
to vanish and remove K_T by SHC-T7. This proves the exact
connection, not the missing flux estimate.

## PSC-T6. Positive prime powers and refinement alone do not close the gate

A negative control, not a modification of the actual zeta source:
for b=20 replace each Lambda(p^k) by
Lambda(p^k)(2+2 cos(b k log p))>=0, retaining prime-power support
and additive partition/refinement. This is the Euler-log-derivative
source of zeta(s)^2 zeta(s+ib) zeta(s-ib), not xi.
The corresponding test in the *actual* Weil formula is

    H(z)=2 h_m(z)+h_m(z+b)+h_m(z-b)

because its Fourier transform is (2+2cos(by))g(y).
Choose lambda=b²-1/4=1599/4. In the half Weil formula the
pole term H(i/2) contains the conjugate pair

    h_m(b+i/2)+h_m(b-i/2)=2 R^m cos(m theta),
    R=(lambda/e) (1601/1599),
    theta=2 atan(1/(2b))-b/lambda, -1<theta<0.

The unshifted pole contribution is O_lambda(L^m).
On the real axis the Gamma integral is O_lambda,b(L^m):
bound |h_m(x)|<=L^(m-1)x² exp(-x²/lambda) and shift
variables, using at most logarithmic growth of the Gamma
factor (bounded near the origin).

All zeros up to T are on the line by the imported verification;
their shifted and unshifted real arguments give <=L^m each.
For larger heights any shifted argument z=gamma-i delta +/- b
(or unshifted) satisfies p=Re(z²)>16 lambda and
|z²|<=2p. Therefore
e |z²| exp(-p/lambda)/lambda <=2e q exp(-q)
<=36/q²<1, q=p/lambda>=16, using e<3 and exp(q)>=q³/6.
The sum of |z²| exp(-p/lambda) over these modes converges by
the zero count; factoring L^(m-1) bounds the entire high sum
by O_lambda,b(L^m), uniformly in m. Consequently the exact
modulated prime packet is 2 R^m cos(m theta)+O_lambda,b(L^m).
Since 2theta is not 0 modulo 2pi, the average of cos²(m theta)
tends to 1/2 by the finite geometric sum, hence |cos(m theta)|
>=1/2 for arbitrarily large finite m. Its root-growth excess
is R/L=1601/1599>1 despite nonnegative prime-power weights.

This control does NOT obey the unmodulated divisor identity (2),
nor the same completed xi functional equation. It disproves
an inference from positive weights/support and refinement
alone, not the desired assertion about actual Lambda(n).
In particular exact factorial transport plus additional
signed cancellation remains the relevant investigation.

## Replay and interpretation

Run from this directory:
    python -B verify_prime_seam_coherence.py

The certificate checks exact integer factorizations with
multiplicities, rigorous rational interval enclosure of log
and square roots, every constant-psi segment and all possible
interior stationary points of the flux on 16 dyadic seams,
factorial conservation and integrated dilation identities,
and 3 prime–Gamma Mellin readouts against independent source
enclosures. Overlap checks show interval consistency, not
identity by numerical equality; the identities are proved above.
Analytic constant controls are exact rational identities;
the two symbolic theorem flags refer to these written proofs.
No finite certificate claims any bound beyond its specified
range. The all-depth cancellation problem remains open.
