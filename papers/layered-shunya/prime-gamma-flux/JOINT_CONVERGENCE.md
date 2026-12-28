# SJC — Śūnya joint convergence: invariant residue and universal depth law

28 December 2026 (IST). Continuation of [SIC](INTRINSIC_CONVERGENCE.md),
[PSC](PRIME_SEAM_COHERENCE.md), [SCS](COMPLEMENTARY_SPLIT.md),
[SII](INTRINSIC_REFINEMENT.md) and [DGT](DIAGONAL_GENERATOR_TRANSPORT.md).
Pinned SIC PR #365 head 49c14d613c19ed2282d92ce01af10a52ce23268a.

**Status:** An exact finite-depth regeneration/transport law for
the actual prime–Gamma generator; unconditional joint depth/seam
convergence to a universal complementary error-function profile;
quantitative all-depth complementary spectral blindness; exact
prime-power extraction beyond the algebraic convergence expansion;
and the exact complex-seam geometry of the spectral shear.
No new positivity axiom, no RH proof, no removal of K_T at all
fixed rays, no new zero verification. The convergence profile is
unconditional and alone cannot distinguish a hypothetical real shear.

## SJC-T1. Finite depth and exact regeneration of the source

Use the established actual xi canonical grouping, with positive
integer multiplicities nu, positive heights gamma, delta=beta-1/2,

    a=b²>0, mu=(gamma-i delta)²,
    q(a)=sum nu/(a+mu)=Q(1/2+sqrt(a))/(2 sqrt(a)),
    Q(s)=xi'(s)/xi(s), F=a/(a+mu), G=mu/(a+mu).

The imported verified height T=3e12 and zero count imply Re mu>0,
|Im mu|<=Re mu, |F|,|G|<1 and
sum nu/|A+mu|<=2q(A) for A>0. These facts do not imply RH.
Definitions and grouping are the same as SIC. Introduce positive
seam separation 0<h<1 and the related anchor A=a/h; write r=1-h.

    U_j(a)=sum nu G^j/(a+mu),
    S_p(A)=sum nu G^p/(A+mu), p=0,1,2,...

SIC's mth EMK remainder uses S_(m+2)(A) in this notation.
At every individual mode,

    r G/(A+mu) = 1/(A+mu) - h/(a+mu).

Multiplying by G^p and summing gives

    r S_(p+1)(A)=S_p(A)-h U_p(a).

Iteration at finite depth yields the exact reconstruction

    q(A)=h sum_(j=0)^(p-1) r^j U_j(a) + r^p S_p(A).       (1)

There is no terminal layer in (1). The retained residue is
the last term, not an arbitrarily discarded part. All sums
over modes are absolutely convergent. In particular

    |r^p S_p(A)| <= 2 q(A) r^p.                            (2)

For every finite h, the depth series therefore stabilizes
geometrically. This is a genuine all-depth unconditional
convergence bound, not a finite enumeration. It is not
uniform in h near zero. The ordinary signed deposit U_j
need not be assumed nonnegative.

For m>=0, the actual EMK curvature
c=nu a mu/(a+mu)^3 leads via SIC to the exact finite Taylor
remainder (-1)^(m+1) h^m S_(m+2)(A). Equation (1) therefore
reconstructs the same generator from *every* higher-cut
remnant with the finite lower-layer readings. No independent
generator is produced by increasing m.

## SJC-T2. Joint depth–seam convergence law

For the actual source define the signed normalized remainder

    R_a(p,h) = (1-h)^p S_p(a/h)/q(a/h).

For any joint refinement p integer>=0, h decreasing to zero
with p h tending to tau in [0,infty),

    R_a(p,h) -> erfc(sqrt(tau)).                          (3)

The convergence is uniform for p h in any fixed compact
subset of [0,infty), at fixed a. In particular the profile
does not depend on a. This is an asymptotic theorem from the
actual source, not an exact finite-h equality to erfc.

**Proof.** Let A=a/h, y=gamma/sqrt(A). The classical
Riemann–von Mangoldt count for positive heights with
multiplicity is
N(Y)=Y/(2 pi) log(Y/(2 pi))-Y/(2 pi)+O(log Y).
See TIFR, *The Zeta Function of Riemann*, lecture 14,
https://www.math.tifr.res.in/Documents/Publications/Lectures/01.pdf
(section 9, theorem 1). Let L_A=sqrt(A)log(A)/(4 pi).
At fixed y>0, N(y sqrt(A))/L_A -> y. Consequently the
locally finite scaled counting measures converge weakly
on compact subintervals of (0,infty) to dy: this follows
by partitioning a compact interval into finitely many
intervals and approximating each continuous test function
uniformly by step functions.

For y in any compact [epsilon,M] subset of (0,infty),
delta is bounded by 1/2, so uniformly
mu/A = y²+O_M(A^-1/2). With p h->tau,
G^p=(1+a/mu)^(-p) -> exp(-tau/y²) uniformly there, by
log(1+a/mu)=a/mu+O(h²), p h²->0. Thus

    (A/L_A) S_p(A) -> integral_0^infty
                          exp(-tau/y²)/(1+y²) dy.        (4)

For rigor in passing beyond the compact interval, the
absolute contribution from gamma<=epsilon sqrt(A) is
<=N(epsilon sqrt(A))/L_A, with limsup <=epsilon, by
|G|<=1 and |1+mu/A|>=1. For M>=1, the contribution from
gamma>=M sqrt(A) is bounded at large A by

    (2A/L_A) sum_(gamma>=M sqrt(A)) nu/gamma².

For X>=T, the inherited count N(Y)<=Y log Y gives by
dyadic partition sum_(gamma>=X) nu/gamma²<=12 log X/X.
(The bound includes any atom exactly at X.) Hence the
limsup of the last display is <=48 pi/M. These bounds
are independent of p. Take epsilon to zero and M large
after the compact convergence; this proves (4) including
tau=0. For p=0 integral is pi/2, so q(A) has the expected
prime–Gamma normalization log(A)/(8 sqrt(A)).
Since (1-h)^p->exp(-tau), dividing (4) by the p=0 case gives

    lim R_a(p,h)=(2/pi) exp(-tau)
                    integral_0^infty exp(-tau/y²)/(1+y²) dy.

Substitute x=1/y. To evaluate the integral rigorously,
1/(1+x²)=integral_0^infty exp(-(1+x²)v) dv. Tonelli and
the real Gaussian integral give

    integral_0^infty exp(-tau x²)/(1+x²) dx
       = (sqrt(pi)/2) integral_0^infty exp(-v)/sqrt(tau+v) dv
       = (pi/2) exp(tau) erfc(sqrt(tau)).

This proves (3). Uniformity on compact tau-intervals
follows from the sequential result and continuity of erfc:
any failure of uniformity supplies a sequence with a
subsequence p h convergent in the compact interval,
contradicting (3).

The small-tau expansion is
erfc(sqrt(tau))=1-2 sqrt(tau)/sqrt(pi)+O(tau^(3/2)),
so the half-power index appears also in this simultaneous
depth-and-seam convergence. It is a cumulative convergence
law, not total exhaustion after a particular finite cut.
The limiting profile depends on the actual zero density,
not on the displacement of individual zeros; bounded
off-line delta disappears in mu/A on compact scaled charts.

## SJC-T3. Explicit all-depth complementary blindness

Define a comparison source by replacing each actual mu
with gamma², retaining positive heights and multiplicities.
It is only an auxiliary comparison (not a verified
diagonal source and not an alternative xi). Denote it by
S_p^diag(A). For all A=a/h with 0<h<1 and all p>=0,

    |r^p S_p(A)-r^p S_p^diag(A)|
       <= 1500 log(T)/(A T).                           (5)

This is an absolute bound; it is not a claim of equality.

Proof: write w=x+i gamma, |x|<=1/2, and use
g(w)=-w²/(a-w²), R(w)=1/(A-w²). For gamma>=T>=1,

    |a-w²|>=3(a+gamma²)/4,
    |w|>=gamma, |w|²<=5 gamma²/4,
    1-|g|>=a/[4(a+gamma²)].

The last inequality follows from
1-|g|=(a²+2a(gamma²-x²))/
       (|a-w²|(|a-w²|+|w|²)),
bounding the numerator below by a(a+gamma²)
and the denominator above by 25(a+gamma²)²/8.
The logarithmic derivative L=g'/g=2a/[w(a-w²)] obeys

    |L|<=3a/[gamma(a+gamma²)],
    |L'|<=10a/[gamma²(a+gamma²)].

For y=p a/(a+gamma²), |g|^p<=exp(-y/4).
Using y exp(-y/4)<=4 and y² exp(-y/4)<=64, obtain

    |(g^p)'|<=12/gamma, |(g^p)''|<=616/gamma².

Also directly
|R|<=4/[3(A+gamma²)],
|R'|<=4/[gamma(A+gamma²)],
|R''|<=28/[gamma²(A+gamma²)].
Apply the second product derivative and r^p<=1:

    |(r^p g^p R)''| <= 1000/[gamma²(A+gamma²)].

For conjugate partners x=+/-delta, the first derivative
at x=0 has purely imaginary value because the function
is even and conjugacy-preserving. Taylor's theorem along
the real x segment bounds the real difference from the
diagonal value by 500 delta²/[gamma²(A+gamma²)].
Low heights gamma<=T already have delta=0; higher ones
have delta²<=1/4. Hence summing gives (5), using
sum_(gamma>T) nu/gamma²<=12 log(T)/T and A+gamma²>=A.
This is independent of p and of any assumed RH.
Dividing by q(A) exhibits the vanishing normalized shear
sensitivity in the joint scaling. The exact fractional
convergence law cannot by itself exclude off-line zeros.

At p=0 an exact strict comparison is also available:
for A<=3T²,

    q_diag(A)-q(A)=sum nu delta²(3gamma²+delta²-A)/
       [(A+gamma²)((A+gamma²-delta²)²+4gamma²delta²)].

Each term is nonnegative and strictly positive for a
hypothetical off-line zero. This follows by elementary
rationalization of Re(1/(A+mu)); low modes give zero.
The comparison source is unknown without the actual
heights. Numerical closeness or the bound (5) does not
force equality.

## SJC-T4. Regeneration of the genuinely arithmetic source

Write s=1/2+sqrt(A) for real A>1/4. From the actual
prime–Gamma identity on Re s>1, define

    L(s)=1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2,
    Pi(s)=sum_(n>=2) Lambda(n)n^(-s).

Then exactly, at every finite p,

    Pi(s)=L(s)-2 sqrt(A) [h sum_(j<p) r^j U_j(a)
                                    +r^p S_p(A)].       (6)

Thus after removal of the known archimedean source,
the entire actual prime-power signal is reconstructed
from any higher-cut remainder. It is a common
non-algebraic invariant of all these higher powers.

For complex s with sigma=Re s>=2, the unused prime powers
n>=3 have absolute sum <=sum_(n>=3)log(n)n^(-sigma).
Since log(x)x^(-sigma) decreases for x>=3, integral
comparison bounds the latter by
3^(-sigma)[log 3+3 log 3/(sigma-1)+3/(sigma-1)²]
<=11*3^(-sigma). As log 2>1/2, the exact envelope is

    |Pi(s)/(log(2) 2^(-s))-1| <=22(2/3)^sigma.           (7)

On the positive seam h, s=1/2+b/sqrt(h); the prime-only
source has leading term (log 2)/sqrt(2) times
exp(-b log(2)/sqrt(h)), with relative error bounded by (7).
It is smaller than every algebraic power of h.
This explains why knowing the full *algebraic* convergence
expansion (even with all higher m) is insufficient if the
prime-power remainder is thrown away. The exact finite
reconstruction (6) does not throw it away.

## SJC-T5. Complex convergence seam and shear geometry

Continue along the slit h-plane using w=sqrt(a/h) with
Re w>0, s=1/2+w. For h=rho exp(i theta), |theta|<pi,
complex prime generation is absolutely convergent wherever

    Re w=b cos(theta/2)/sqrt(rho)>1/2.

Equivalently cos(theta/2)>sqrt(rho)/(2b). Along any fixed
sector away from the negative ray, (7) makes the exact
prime source exponentially small near h=0; this is not
uniform across the thin tangential region where Re w
stays bounded. For small rho, the boundary of the guaranteed
prime-convergence region is within an angular distance
2 arcsin(sqrt(rho)/(2b)) of the negative ray. Its normal
offset is of order rho^(3/2), not rho. This uses the same
square-root anchor as the fractional convergence law.

A spectral singularity at a nontrivial zero with
w=delta+i gamma corresponds to

    h_rho=a/(delta+i gamma)²=-a/mu.

Set r0=|h_rho|. Direct algebra gives

    r0=a/(gamma²+delta²),
    Re h_rho=a(delta²-gamma²)/(gamma²+delta²)²,
    Im h_rho=-2a delta gamma/(gamma²+delta²)²,
    delta²=a(r0+Re h_rho)/(2r0²),
    |Im h_rho|/r0^(3/2)
          =2|delta| gamma/[sqrt(a) sqrt(gamma²+delta²)].  (8)

So the normal displacement scale 3/2 in the complex
convergence chart is exact. The normalized transverse
coordinate recovers delta by the displayed algebra, with
no asymptotic limit. Under RH all poles sit on the negative
ray. Under not-RH off-line poles sit inside the cusp;
imported height verification confines any such pole to
r0<a/T². Formula (8) is a geometric reading of the existing
SIC slit/wave equivalence, not an independent proof of RH.
It explains why the real-axis 1/2 exponent does not force
the tangential shear to vanish: the off-axis information
is in a thinner, higher-order transverse coordinate and
in the exact non-algebraic arithmetic residue.

## Replay and limits of the result

Run python -B verify_joint_convergence.py.
The finite replay clears denominators exactly in (1), uses
actual prime–Gamma Q jets at base s=29 and three new anchors,
compares two rational readouts of the regenerated prime source
(6) against its independent prime-power enclosure, tests the
prime-2 bound (7), geometric remainder bound (2), and exact
rational scalar constants for the blindness and cusp laws.
The erfc profile is proved using the zero-count theorem;
finite-mode arithmetic controls are not a numerical proof
of the asymptotic and no real zero list is used.
