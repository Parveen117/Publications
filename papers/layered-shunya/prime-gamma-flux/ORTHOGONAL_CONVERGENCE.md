# SOC — Śūnya orthogonal convergence and the prime-power half-rate

28 December 2026 (IST). Continuation of [SJC](JOINT_CONVERGENCE.md),
[SIC](INTRINSIC_CONVERGENCE.md), [PSC](PRIME_SEAM_COHERENCE.md)
and [SHC](HEAT_COHERENCE.md).
Pinned SJC PR #366 head 3ca32ad856d8909509e080fb8372d075bbd038b0.

**Status:** Exact half-rate threshold for the actual prime-power
orthogonal energy, exact arithmetic/prime–Gamma/EMK curvature
identity, arbitrary finite complex-phase window bounds, joint
higher-layer incomplete-Gamma convergence law, and a proof of
local-versus-orthogonal blindness (including finite-pole blindness).
No new RH hypothesis, no RH proof, no fixed-ray K_T removal,
no new zero verification. This is an orthogonal representation
of the actual non-algebraic prime residue, not an assertion that
a Dirichlet series pointwise converges to the left of Re s=1.

## SOC-T1. Finite orthogonal seam and the exact half-rate

Keep the actual arithmetic source
Pi(s)=sum_(n>=2) Lambda(n)n^(-s)=-zeta'(s)/zeta(s)
for Re s>1, as in SJC. Its finite cut N is the polynomial

    P_(m,N)(sigma,t)
      =sum_(2<=n<=N) Lambda(n)(log n)^m n^(-sigma)
                                             exp(-it log n),
    E_(m,N)(sigma)
      =sum_(2<=n<=N) Lambda(n)^2(log n)^(2m)n^(-2sigma),

m any nonnegative integer. The powers are actual derivatives
of the prime residue, not replacements of native F,G returns.
They are linked to the original generator below.
The distinct frequencies log n label prime powers by unique
factorization.

For any finite shift t0 and half-window L>0, and indeed for
arbitrary complex changes of phase of each coefficient,
write P=sum a_n exp(-it log n) and E=sum |a_n|². Exact
termwise integration gives

    (1/(2L)) integral_(t0-L)^(t0+L) |P(t)|² dt
      = E + sum_(n!=k) a_n conjugate(a_k)
          exp(-it0 log(n/k)) sin(L log(n/k))/(L log(n/k)).

The elementary log inequality |log(n/k)|>=|n-k|/N
and 2|a_n a_k|<=|a_n|²+|a_k|² imply

     | (1/(2L)) integral |P|² - E |
        <= [2N H_(N-1)/L] E.                            (1)

This is an explicit finite-observer estimate uniform over
all signed/complex phase reversals. No asymptotic averaging
is needed to use it at a specified seam.

There is also an exact orthogonal weighted reading. Define
K_omega(t)=(omega/(2pi)) sinc²(omega t/2), sinc(x)=sin(x)/x.
It is nonnegative with integral 1; the Fourier transform
in the convention integral K(t) exp(-it xi)dt is
(1-|xi|/omega)_+ (Fourier transform of a rectangular
frequency interval followed by autocorrelation).
For omega<=1/N the distinct frequency spacings exceed
omega, so at every shift

    integral_R K_omega(t-t0) |P(t)|² dt = E.             (2)

If a finite observation |t-t0|<=L is required, the omitted
absolute contribution is <=4/(pi omega L)(sum |a_n|)²,
from sinc²<=4/(omega²t²). Thus (2) can be approximated
with a specified finite error as well as exactly represented
by the weighted integral.

For the actual arithmetic coefficients
E_m(sigma)=sum Lambda(n)^2(log n)^(2m)n^(-2sigma)
is finite iff sigma>1/2. Sufficiency follows by comparison
to sum log^(2m+2)(n)n^(-2sigma). Necessity follows from
SOC-T2's double-pole energy, which diverges as sigma
decreases to 1/2 and monotonicity of nonnegative terms
(first take m=0, and for m>0 use (log n)^(2m)>=1 for n>=3).

Consequently the actual prime-power polynomials converge
in the mean-square completion of finite distinct-frequency
polynomials (the Besicovitch norm defined by the long-window
mean) iff sigma>1/2. They also have finite-seam uniform
relative orthogonality error tending to zero whenever
L/(N log N)->infty, by (1).
This unconditional half-rate is not the pointwise
convergence threshold of the prime Dirichlet series.

## SOC-T2. Actual orthogonal energy and EMK curvature

Use real z>1 (z=2sigma for m=0) and define

    M(z)=sum_(n>=2) Lambda(n)^2 n^(-z)
        =sum_p (log p)^2/(p^z-1),
    W(z)=sum_p (log p)^2/(p^z-1)^2.

The W-series is locally normally convergent for Re z>1/2:
on any compact subset with Re z>=c>1/2, finitely many
small p terms are analytic, and the remaining summands
are dominated by 4(log p)^2 p^(-2c).
Unique prime-power multiplicity gives the exact identity

    M(z)+W(z)=-Pi'(z)=Q'(z)-L'(z),                       (3)

where Q=xi'/xi and L is the explicit pole/Gamma term of
SJC/SHC. Indeed Pi'(z)=-sum_(p,k) k(log p)^2 p^(-kz)
whereas the k-th contribution in M+W has factor 1+(k-1).
No sign estimate or missing prime succession is assumed.

For any fixed nonnegative integer m,

    E_m(sigma)=M^(2m)(2sigma)
      =Q^(2m+1)(2sigma)-L^(2m+1)(2sigma)-W^(2m)(2sigma).

The pole of zeta at 1 is simple, hence Pi(z) has a simple
pole with residue 1 there. W is analytic there.
Thus M(z)=(z-1)^(-2)+analytic in a disk about 1, so

    E_m(sigma)=(2m+1)!/(2sigma-1)^(2m+2)+O_m(1)
         as sigma decreases to 1/2.                     (4)

This threshold and residue are arithmetic facts
unconditional on RH. It is an exact sense in which
orthogonal prime generation selects a half-rate.

To connect to the established native EMK curvature, for
s>1, b=s-1/2, a=b², q(a)=Q(s)/(2b), let

    C_a=sum nu a mu/(a+mu)^3
       =-a q'(a)-(a²/2)q''(a).

Here q derivatives are in a, Q derivatives in s.
Differentiating Q(s)=2b q(a) twice gives exactly

    16 C_a=2q(a)-Q'(s)-b Q''(s).

Combine with (3) and its derivative:

    16 C_a=2q(a)-[M(s)+W(s)+L'(s)]
                -b[M'(s)+W'(s)+L''(s)].                (5)

This is a direct reconstruction of the existing EMK
curvature from orthogonal arithmetic energy and its
derivative plus the known archimedean and prime-power
multiplicity corrections; it is not an identification
of signed EMK curvature with a positive Hilbert norm.
The sign of C_a is not a consequence of M>=0 alone.

## SOC-T3. Joint convergence within higher orthogonal powers

For d=2m+2, set Y=log N, epsilon=2sigma-1>0. At fixed m,
the finite actual energy at the half-rate satisfies

    E_(m,N)(1/2) ~ Y^d/d.                               (6)

Proof: prime powers k>=2 contribute a bounded total
as N grows, since
sum_(p,k>=2) k^(2m)(log p)^(2m+2) p^(-k)<infty.
For k=1 use the prime number theorem in its Chebyshev
form theta(x)=sum_(p<=x)log p ~ x, e.g. O. Forster,
*Analytic Number Theory*, chapter 11,
https://www.math.lmu.de/~forster/v/ann/annth_11.pdf.
Partial summation of integral_2^N (log x)^(2m+1)/x dtheta(x)
yields the main integral
integral_2^N (log x)^(2m+1) dx/x = Y^d/d+O_m(1).
For rigor, beyond any sufficiently large fixed U,
|theta(x)-x|<=eta x for arbitrary eta>0. Integration by
parts bounds the error from U to N by eta times an
endpoint term O_m(Y^(d-1)) and an integral O_m(Y^d);
the initial part is fixed. Let eta tend to zero.
This proves (6).

If epsilon decreases to zero and epsilon log N -> tau
in [0,infty), then at each fixed m,

    [epsilon^d/(d-1)!] E_(m,N)(sigma)
        -> (1/(d-1)!) integral_0^tau u^(d-1)e^(-u) du
         = 1-exp(-tau) sum_(j=0)^(d-1) tau^j/j!.         (7)

Proof: the nondecreasing finite-energy counting function
A_m(y)=E_(m,floor(exp(y)))(1/2) has asymptotic y^d/d.
Its scaled measures epsilon^d dA_m(u/epsilon)/(d-1)!
converge on compact intervals to u^(d-1)du/(d-1)! by
(6). Use bounded continuous approximants to the endpoint
indicator (the limiting measure has no atom), and
e^(-u) as the continuous weight. For tau=0 the mass
is bounded by the measure of every fixed small interval
and hence vanishes. This proves (7); uniformity for
tau in compact intervals follows by the sequential
argument and continuity. The total energy normalization
also follows independently from (4). The limiting
retained fraction is exp(-tau) sum_(j=0)^(d-1) tau^j/j!.
This is an actual arithmetic incomplete-Gamma profile,
not a numerical fit or a statement uniform in unbounded m.

SJC's spectral retained fraction was
erfc(sqrt(tau))=Gamma(1/2,tau)/Gamma(1/2), with the
distinct scale parameter tau=p h of that result.
Here the normalization of the *orthogonal prime-energy*
measure gives Gamma(d,tau)/Gamma(d), d=2m+2, with
tau=(2sigma-1)log N.
Both are incomplete-Gamma profiles, reflecting different
source densities and different intrinsic depth coordinates.
Do not equate the scale parameters or the two shapes.

## SOC-T4. Why exact orthogonality is blind to local shear

The distinction can be demonstrated using the *same actual
prime-power source*, with no synthetic modification.
For fixed s=sigma+it with 1/2<sigma<1, ordinary PNT
psi(x)=x+o(x) and partial summation give

    Pi_N(s)=sum_(n<=N) Lambda(n)n^(-s)
           = N^(1-s)/(1-s) + o_s(N^(1-sigma)).           (8)

Indeed integrate psi(x) by parts, subtract x, and bound
the error integral with |psi(x)-x|<=eta x on a sufficiently
large tail; the fixed initial segment is negligible.
The leading term has modulus N^(1-sigma)/|1-s|.
Thus every fixed t reading diverges in magnitude even
though the long-window orthogonal polynomials converge
in the Besicovitch norm. This is an exact failure to
interchange the two convergence operations on the
unmodified arithmetic source.

Remove the continuous prime mean via
D_N(s)=Pi_N(s)-int_1^N x^(-s) dx,
the same PSC pole subtraction on each finite seam.
For m=0 and fixed 1/2<=sigma<1, put
B_N(t)=int_0^(log N) exp((1-sigma)y)exp(-ity) dy.
Plancherel gives

    (1/(2pi)) integral_R |B_N(t)|²dt
       =(N^(2(1-sigma))-1)/(2(1-sigma)).

For arbitrary finite shifted windows with L/(N log N)
large, the averaged mean energy is bounded by pi/L
times the displayed right-hand side. For sigma>1/2 it
vanishes as N grows, while the prime orthogonal energy
has the finite limit M(2sigma); at sigma=1/2 its ratio
to the prime energy also vanishes by (6). By
Cauchy-Schwarz in the finite window the change of squared
energy is bounded by twice the geometric mean of the
two averaged energies plus the mean's own energy.
Hence for sigma>1/2 both the centered and uncentered
finite-cut signals have *identical limiting global
orthogonal energy* under L/(N log N)->infty.
This does not prove local analytic convergence of D_N.

Even an individual meromorphic pole is invisible to the
long-window mean away from its real coordinate. For any
fixed real sigma!=beta and residue nu,

    (1/(2L)) integral_(gamma-L)^(gamma+L)
          |nu/(sigma-beta+i(t-gamma))|² dt
       = nu²/(L |sigma-beta|)
                    atan(L/|sigma-beta|) -> 0.

Yet the unnormalized local integral diverges as sigma
approaches beta at any fixed L>0. This is an exact
spectral-blindness example (not a change to zeta and no
assertion that such off-line poles exist). A long-window
orthogonal norm cannot establish the absence of an
individual transverse pole. In particular (3)–(7)
cannot justify replacing actual prime-only SHC packets
by a diagonal positive spectral measure. The local
centered arithmetic source of PSC, not merely its
global orthogonal energy, must carry that information.

## Replay and proof limits

Run python -B verify_orthogonal_convergence.py. Actual prime
powers through N=16384, independent rigorous rational
enclosures of M and W with integer-sum integral tails,
prime--Gamma jets of Q and L at s=2,3,5, and independent
canonical q-resolvent to native EMK curvature readout
check (3) and (5) at 21 derivative orders/anchors and
three curvature comparisons. Finite critical energy
prefix controls and elementary log-frequency spacings
exercise (1), (6). The asymptotic statements are proved
above with the unconditional PNT and pole expansion,
not inferred from finite prefixes.

No assertion that the pointwise Dirichlet series converges
in the half-strip; no RH, no uniform signed PSC seam
bound, no sharp fixed-ray SHC K_T removal.
