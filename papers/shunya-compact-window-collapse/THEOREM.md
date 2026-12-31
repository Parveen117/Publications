# SCWC-1–5 — Śūnya compact window collapse

1 January 2027 IST · Author: Monty.

Direct continuation of [SICR, PR #479](https://github.com/Monty-Dabas/Publications/pull/479)
at head `c95980421f6c6d9d44886baa5008c04cfda4929b`.
Pinned theorem, verifier and certificate blobs:
`769494ca9ed41c3c367a32c917545e63f71b0752`,
`39803b3b815aa46fc4481c59604b3431afeff59d`,
`95b4e24be988111ac125d3066367789aa8613ae3`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.
No new assumptions, zero-height imports or replacement divisor.

**Results.** First, the logarithmic support factor in SICR's
*uniform exponential frequency damping* is necessary for that
method; a Poisson–Jensen integral gives an exact lower bound.
Second, a displacement-adaptive version collapses the compact
window to O(R) folded distance (constant ordinate distance)
unless an actual local zero has displacement >1/(4 log R).
Third, a distinct method bypasses uniform frequency damping:
a positive three-point operator annihilates an arbitrary
selected conjugate pair EXACTLY in the original Gaussian
residue sum after multiplication by a positive real factor.
Combining these finite operators gives a relative positive
core bound and an exponential depth bound for nonpositive
islands, even if no safe positive core was retained. For
configurations satisfying the explicit split and radius
tests, the positivity witness can occur in a folded window
O_b(log²R/R), not O(R log R). These are exact exclusions
of specified configurations, not a proof that every
configuration satisfies the split test. Arbitrary narrow
or exponentially shallow minima and RH remain OPEN.

## 0. Actual source and precision

Retain the original completed prime–Gamma derivative,
Poisson and Gaussian identities of SICR:

    J(s)=xi'(s)/xi(s)
        =1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    P_sigma(t)=Re J(sigma+it)
        =sum_rho (sigma-beta)/[(sigma-beta)^2+(t-gamma)^2],
    sqrt(4pi b) K_b(y)=sum_mu nu exp[-(y-mu)^2/(4b)].

Folded marks mu=(gamma-i delta)^2=c+id, gamma>0,
delta=beta-1/2, d=-2gamma delta, c>=0, |delta|<1/2,
d²<=c+1/4, sum nu/(1+c)<32. All zeros and marks are
actual with their multiplicities. In all statements,
m=R² and X_b(y)=sqrt(4pi b) K_b(y). Multiplication by
a positive real factor preserves sign, but does not
preserve derivatives at a nonzero extremum.

## SCWC-1. Exact support obstruction for the prior damping method

Let eta be any even compactly supported probability measure
on [-S,S], and let F(z)=integral exp(-izs) eta(ds).
It is entire with |F(x+iy)|<=exp(S|y|), |F(x)|<=1,
and F(iy)=integral cosh(ys) eta(ds)>=1. On the upper
half-plane f(z)=exp(iSz)F(z) is analytic and bounded in
modulus by 1. It is nonzero at iy for y>0.

For clarity we derive the needed Poisson–Jensen inequality.
Map the disk onto the upper half-plane by
z=iy(1+w)/(1-w). Jensen's inequality for log modulus
on circles |w|=r<1 gives an average >=log|f(iy)|.
Equivalently the average of -log modulus (nonnegative)
is <=-log|f(iy)|<=Sy. Fatou's lemma as r->1 gives
the boundary inequality using the harmonic measure at iy.
Since |f(t)|=|F(t)| and |F(t)| is even,

    (2/pi) integral_0^infinity [-log |F(t)|]/(t²+y²) dt <= S.

Isolated boundary zeros cause no difficulty; the
nonnegative integrand is allowed to take +infinity at
them. Monotone convergence as y->0+ gives

    integral_0^infinity [-log |F(t)|]/t² dt <= pi S/2.    (1)

In particular if |F(t)|<=exp(-A t) on [u,v] with
0<u<v, then

    S >= (2A/pi) log(v/u).                              (2)

For the previous SICR strategy, demanding
exp(-bt²)|hat psi(t)|<=exp(-2A t) for all t>=2/A
implies |hat psi(t)|<=exp(-A t) throughout
[2/A,A/b] when A²>2b. Thus ANY even compact
probability test satisfying this particular uniform
damping requirement must have

    S >= (2A/pi) log(A²/(2b)).                           (3)

This accounts for the logarithmic support price at
fixed b and A proportional to R. It is not a prohibition
on arbitrary compact tests; the direct residue-annihilator
below does not require that Fourier majorant. In
particular (3) cannot be interpreted as a proof that
the actual kernel has a negative island.

## SCWC-2. Displacement-adaptive collapse of the compact test

We first remove the logarithmic location factor in a
precise alternative. Fix b>0, and for sufficiently
large R put

    M=2^14, D=R/log R, A=M D, W=128 M R,
    J0=least nonnegative integer with 2^(J0+2)>=2 A²/b,
    S=16 A(J0+1).

For each fixed b, eventually J0+1<=4 log R since
log 2>1/2 and in fact log 2>69/100, so S<=W/2.
Also log R>=18, b<=m/log m, W<=m/4, W>=32R.
Use exactly the SICR-1 dyadic convolution psi at scale A
and phi=U_W*psi, now with W>=2S rather than equality.
It remains positive, compactly supported in [-3W/2,3W/2]
and equals 1/(2W) on [-W/2,W/2].

Suppose, ONLY for the particular location, that

    all local marks |c-m|<=2W have |d|<=D.

Then these local shifts satisfy |d|<=A/M<=2A/M,
so SICR-2's Fourier difference argument gives exactly
|Re(G_b*phi)(a+id)-(G_b*phi)(a)|<5/(W M²).
All source-count and remote estimates in SICR-3
are unchanged (they use W>=32R, W<=m/4,
W/R>=2080, b<=m/log m, and the same error bound).
The signed compact test therefore satisfies

    (phi*K_b)(m)>log R/(532480 R)>0.                    (4)

Thus a positive point of the original fixed-b kernel
occurs within folded radius 3W/2=192 M R, or ordinate
radius <=192 M. For every fixed b and sufficiently
large R we have the unconditional contrapositive:

    K_b(y)<=0 for all |y-m|<=192 M R
       ==> exists actual mark |c-m|<=256 M R
                            with |d|>R/log R.          (5)

Such a mark has |gamma-R|<=3W/R=384 M and gamma<=2R,
so |beta-1/2|=|d|/(2gamma)>1/(4 log R).
The constants are large and conservative, and (5)
does not establish that every constant-radius window
has a positive point. It locates the actual arithmetic
obstruction to this collapse, at a much larger
displacement than b/m. The estimate is for an entire
nonpositive window, not a single minimum.

## SCWC-3. Exact positive annihilation of chosen interior residues

A different construction does not suppress an entire
Fourier band. At a fixed m use the identity, with
a=c-m and z_mu=(a+id)/(2b),

    exp(s²/(4b)) X_b(m+s)
      =sum_mu nu exp[-(a+id)^2/(4b)] exp(z_mu s).       (6)

This is the actual folded residue sum, obtained by
expanding the Gaussian square. The exponential on
the left is positive for real s. On compact s
intervals the sum converges normally.

Select ANY FINITE set of distinct nonreal conjugate
pairs. For one pair with d>0 put

    h=2pi b/d, C=cosh(h a/(2b)),
    eta_j=(delta_{-h}+delta_h)/(2(1+C))
                     + C delta_0/(1+C).

Here delta_s denotes unit point mass at s, not a
zero displacement. This is an even positive probability
measure. Its bilateral Laplace transform is

    L_j(z)=(cosh(h z)+C)/(1+C).

At z=(a+id)/(2b), h Im z=pi, and
cosh(h Re z+i pi)=-cosh(h Re z)=-C. Thus

    L_j((a+id)/(2b))=L_j((a-id)/(2b))=0.               (7)

This is EXACT for every positive d, however large.
No summation estimate or approximation to a negative
cosine has been used. The measure is positive;
the arithmetic signed residue cancels in the two
shifted evaluations against the central evaluation.
On the real axis L_j(z)>=1, and central mass
eta_j({0})=C/(1+C)>=1/2.

For n selected distinct pairs convolve the measures:

    eta=eta_1*...*eta_n, T=sum_j h_j,
    L(z)=prod_j L_j(z), eta({0})>=2^-n.

For n=0 use eta=delta_0, T=0. This has compact
support [-T,T], where

    T = 2pi b sum_(selected pairs) 1/|d|.              (8)

Applying this positive test to (6) is an EXACT
finite annihilation of the chosen arithmetic residue
pairs, including their multiplicities. There is no
assumed zero separation: if different pairs are
also annihilated accidentally, no harmful term is
introduced. For unselected pairs we retain the
integral, not a replacement residue phase.

**Sharp single-pair support barrier.** For ANY positive
probability measure supported on [-tau,tau], if
tau<pi b/|d| then Re exp[(a+id)s/(2b)]>0
throughout its support. Its Laplace transform at
(a+id)/(2b) cannot vanish. Thus exact positive annihilation
of this pair requires tau>=pi b/|d|. The single-pair
bound is sharp without the central-atom/evenness demand:
at endpoints +/-pi b/|d| the two phases are +/-i
(up to the sign of d); choose two positive weights in the
ratio exp[-a pi/|d|] (positive endpoint to negative
endpoint), so their complex contributions cancel.
The symmetric three-point measure above instead uses
twice the minimal radius and retains central mass.
This proves a second method barrier: arbitrarily
small windows cannot be reached merely by demanding
exact annihilation of every fixed nonreal pair. It
does not prove an actual negative minimum exists.

For any unselected mark satisfying

    |d| (|a|+T) <= 2b,                                 (9)

the real integrand of its contribution has phase
d(s-a)/(2b) of magnitude <=1 on the entire support.
Its cosine exceeds 1/2. The exponential real weight
is e^{(d²-a²)/(4b)} exp(a s/(2b)).
The measure eta is even, so
integral exp(a s/(2b)) eta(ds)>=1.
Hence its real averaged contribution is strictly
greater than (1/2)exp[(d²-a²)/(4b)] per mark.
Real marks always satisfy (9).

## SCWC-4. Actual local witness, exact radius and negative-depth gates

For an explicit witness with a more moderate height
constant, use SACE-1 with

    L0=2, a1=3/4, a2=1, sigma1=5/4, sigma2=3/2,
    lambda=127/128.

Its paired exterior derivative constant is
C_*=55296/390625. Since
2a2(1-lambda)<=(a2-a1)C_*/2, the paired
filter is negative outside radius L0. The lower
SDPI arithmetic constant for P_sigma1 is 24
and the upper constant for P_sigma2 is <12.
At log R>=2^15,

    P_sigma1(R)-lambda P_sigma2(R)
        >=(1-lambda)log R/4.

By the actual reflected-pair count argument, at least
log R/2048 actual zeros (counted with multiplicity)
have |gamma-R|<2. They all obey

    |c-m| <=4R+17/4 <= B=9R/2 (R>=128).                (10)

This actual core is present regardless of the reality
of its marks. Set W0=exp[-B²/(4b)]. For the rest of
this section take log R>=2^15 and 0<b<=m/(256 log m).
Call marks with |c-m|<=8R local; all the others remote.
Local |gamma-R|<=9, covered by at most 20 unit-radius
intervals. The SANM-1 actual count bound gives at most
2 log R zeros per interval at these heights, so local
multiplicity, and in particular the number of distinct
local nonreal pairs, is <=40 log R.

Select some local pairs to annihilate as in SCWC-3.
Suppose T<=R/4 and all the remaining local marks
obey (9). This is an explicit test on the coefficients
at a PARTICULAR location, not an added global hypothesis.
One can in particular fix 0<=tau<=R/4 and select
exactly the local nonreal pairs violating
|d|(|a|+tau)<=2b. Compute T by (8). If T<=tau,
the remaining local marks automatically satisfy (9).
This is an exact adaptive test, not a guessed phase
classification.

For any remote mark put x=|c-m|>8R. The magnitude of
L(z_mu) is <=exp(x T/(2b)) because eta is a positive
unit mass on [-T,T]. With d²<=c+1/4, T<=R/4,

    a²-d²-2xT-B²
        >= (15/16)x² - c -1/4 - B²
        >= m+c.                                       (11)

Indeed 2xT<=x²/16, c<=m+x, and
(15/16)x²-2x-(3+81/4)m-1/4>0 at x=8R
and increases for x>=8R, R>=128. This yields the
actual absolute tail bound relative to W0:

    E_rem = 32(1+4b) exp[-m/(4b)] <=32/m^63.           (12)

Here apply sum nu/(1+c)<32 and the weighted supremum
(1+c)exp[-c/(4b)]<=1+4b; the last inequality uses
the specified b sector. Interchange of compact
integration and the normally convergent series (6) is
legitimate; (11) also explicitly bounds the tail.

Let

    Y=integral exp(s²/(4b)) X_b(m+s) eta(ds).

Every selected local pair contributes exactly zero.
Every remaining local term has nonnegative real
contribution by (9); the remote contribution is
bounded below by -W0 E_rem. Two consequences follow.

**Positive-core gate.** If at least one actual mark
in the core |gamma-R|<2 remains unselected, its
positive contribution is >W0/2 by (10), while all
other nonannihilated local terms are nonnegative.
Consequently Y>W0/4. Positivity of eta implies

    exists |s|<=T with
      K_b(m+s)>W0 exp[-T²/(4b)]/(4 sqrt(4pi b)).        (13)

In particular a nonpositive island cannot cover
[-T,T] centered at m. If n=0 this is pointwise.

**Depth gate without a retained core.** Even if
every core mark was annihilated, Y>=-W0 E_rem.
Suppose K_b(m)<0 and K_b(m+s)<=0 for all |s|<=T.
The central atom of eta has mass >=2^-n, so
Y<=2^-n X_b(m); other evaluation terms have
nonpositive sign. Necessarily

    -X_b(m) <= 2^n W0 E_rem
             <=32 W0/m^43.                            (14)

Indeed n<=40 log R, 2^n<=R^40=m^20. This bound
holds at arbitrary negative points as well as
negative minima whose island contains this compact
window. It is valid even when all local residues
are off-line and selected. It does NOT exclude an
exponentially shallow negative minimum, or a
negative island shorter than the adaptive support.

Equivalently, a negative island of half-width tau<=R/4
whose center violates the depth bound must FAIL the
adaptive test T<=tau. A negative island with a
retained core must also fail that test. This gives
a direct reciprocal-displacement constraint on
possible actual arithmetic configurations instead
of a uniform Fourier envelope.

## SCWC-5. Narrow scales and honest limits

For example consider the actual local configuration
in which every selected unsafe pair has
|d|>=R/log R. Then n<=40 log R and (8), pi<4 imply

    T<=320 b log²R/R.                                  (15)

For fixed b this tends to zero in folded location
and is eventually <=R/4. It is of order
O_b(log²R/R²) in ordinate, since m+s>0 and
|sqrt(m+s)-R|<=|s|/R. Use the adaptive budget
tau=320 b log²R/R and select all pairs unsafe
for that tau. Whenever the actual configuration
has the indicated high-displacement gap, the
test succeeds. If an inner core mark is safe,
(13) guarantees an original positive fine point
in this narrow window. Even without a safe core,
(14) excludes a negative island throughout the
window unless its center is exponentially shallow.
These are exact eliminations of mixed safe/high
configurations; no zero has been presumed to
exist at a hypothetical off-line location.

The unconditional constant-window implication
(5), the logarithmic support barrier (3), and
the direct narrow annihilator test are distinct.
They do not together show that all intermediate
displacements can be handled: unsafe marks with
small |d| cost large support 2pi b/|d|, the actual
witness can be annihilated, and (14) permits
arbitrarily small depth. A signed minimum may
also be surrounded by positive values inside
the test support. Assuming away any of these
obstructions would not be a proof of RH.

**Exact Python controls.** The verifier pins the
three SICR blobs, checks rational support, remote
and count constants, the exact three-point algebra
for positive probabilities and complex cancellation
(using exp(i pi)=-1), the damping band and adaptive
support designs. It also evaluates the new actual
paired-Poisson filter at t=41,43,48,60 using two
separate Euler–Maclaurin and digamma truncations;
all four certified intersections are positive.
The finite arithmetic contracts certify witnesses
in radius 2 at these sample ordinates by the
paired exterior sign. They do not evaluate the
hypothetical negative-minimum configuration or
the high-height theorem numerically. All 344 checks pass in Python 3.12.16 under normal and
optimized execution with byte-identical JSON receipts; remote
CI is not claimed. The analytic proof, not a numerical
sample, gives (1)–(15).
Global fixed-fine sign, arbitrary negative-minimum
elimination, and RH remain open.
