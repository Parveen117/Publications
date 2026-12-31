# SHSF-1–8 — Śūnya signed spectral focusing and absolutely convergent prime kernel

31 December 2026 IST · Author: Monty.

Continuation of [SHAI, PR #465](https://github.com/Monty-Dabas/Publications/pull/465),
head dd64ed3b9cd7294833c58693283a0816c59d88fb,
theorem blob 673eb038a82833014a742898cb2df0eedb2b9fd0,
verifier blob fa631f1b0715fff573466024c85b9b3fa19d1872.
Frozen actual prime–Gamma source, folded marks, dynamic cut,
Lambda tower and previous proofs unchanged. No additional
foundational assumption or new verified zero height.
No identification of the signed kernel with a physical
measurement or native EMK master tensor is assumed.
**RH OPEN.**

## 0. Actual source and pointwise target

Fix t>0. Use SHPC's actual folded marks
mu=c+id=(gamma-i delta)^2, c>0, gamma>0, |delta|<1/2,
conjugacy, positive integer multiplicity nu, d²<=c+1/4,
and S=sum nu/(1+c)<32. In particular bounded c-prefixes
are finite.

On Re z>0 write H(z)=sum nu exp(-z mu). The genuine
prime–Gamma Gaussian identity is

    H(z)=exp(z/4)+[c_g+I(z)-2P(z)]/(4 sqrt(pi z)),
    c_g=psi(1/4)-log(pi),
    I(z)=integral_0^infinity g(v)[1-exp(-v²/(16z))]dv,
    g(v)=exp(-v/4)/(1-exp(-v)),
    P(z)=sum_(n>=2) Lambda(n)n^-1/2 exp(-log(n)^2/(4z)).

It is pinned in SHPC. The exact vertical growth theorem
identifies limsup log^+|H(t+iy)|/y with
d_*=sup |d|, possibly infinite. SHAI's distinguished
pointwise energy ratio is bounded iff d_*=0 (RH).
The present construction targets that bound via a
SIGNED localized inverse-frequency observation,
not ordinary averaging over auxiliary phases.

## SHSF-1. Exact signed inverse-frequency heat kernel

For real xi and B>0 define

    G_B(x)=exp(-x²/(4B))/sqrt(4pi B),
    K_(t,B)(xi)=sum_mu nu exp(-t mu) G_B(xi-mu).             (1)

The latter is real-valued by conjugacy. For complex
B in the open right half-plane and complex xi on
compact sets the series is locally normally convergent
and holomorphic with the principal square root:
Re((xi-mu)^2/B) has a positive leading c² term,
since |d|<=sqrt(c+1/4), while the error is O(c^(3/2)+1)
uniformly on compacts. The sum is controlled by S.
It can therefore be differentiated at any positive B.

If B>1/(4t), then

    K_(t,B)(xi)=(1/(2pi)) integral_R
                       exp(-B y²) H(t+iy) exp(i xi y) dy.  (2)

Indeed the absolute Gaussian integral for each mark
has size sqrt(pi/B) exp(-t c+d²/(4B));
the sum is finite by S and d²<=c+1/4.
Fubini and the ordinary entire Gaussian transform give
(2). For smaller B the spectral kernel (1) remains
well-defined, but convergence of the particular
vertical integral in (2) is not automatically assumed.

## SHSF-2. Direct absolutely convergent arithmetic formula at EVERY resolution

Define the transformed real-frequency test kernel

    L_(t,B,xi)(u)=(1/(2pi)) integral_R
                   exp(-t x²) G_B(xi-x²) exp(i u x) dx
     =(1/pi) integral_0^infinity
                   exp(-t x²) G_B(xi-x²) cos(u x) dx.       (3)

For B>0 and real xi, this is real and even in u.
Then the actual prime–Gamma kernel has the identity

    K_(t,B)(xi)=exp(t/4) G_B(xi+1/4)
           +(c_g/2) L(0)
           +(1/2) integral_0^infinity g(v)
                            [L(0)-L(v/2)] dv
           -sum_(n>=2) Lambda(n)n^-1/2 L(log n).           (4)

Importantly the series on the right is absolutely
convergent for EVERY B>0, not just those where (2)
is initially justified.

Proof of the formula first for B>1/(4t):
let F_z(u)=exp(-u²/(4z))/(2 sqrt(pi z)).
Its elementary Gaussian Fourier identity is
F_z(u)=(1/(2pi)) integral_R exp(-z x²+ iux) dx.
The frozen H identity is exactly

    H(z)=exp(z/4)+(c_g/2)F_z(0)
      +(1/2) integral g(v)[F_z(0)-F_z(v/2)]dv
      -sum_(n>=2) Lambda(n)n^-1/2 F_z(log n).

Insert into (2); Fubini for the prime series holds by
SHPC's absolute mass bound exp(y²/(4t)+O_t(log(2+|y|)))
and B>1/(4t). For the Gamma integrand use the bounded
v² moment of g and the cancellation of its difference
at zero. Applying the Gaussian Fourier transform in y
gives (3)–(4). For the Gamma term the real-cosine form
also gives L(0)-L(v/2)>=0 for real B>0.

For direct convergence in (4), shift the contour in
(3) from x to x+i sigma for u>=0, with any sigma>1/2.
The integrand is entire in x, and the vertical
connecting segments vanish by its negative quartic
leading exponent. For real B>0, xi real, put

    A_plus=max(0,(xi+3 sigma²)/(2B)-t).

On the shifted contour the real exponent in
exp(-t zeta²-(xi-zeta²)^2/(4B)) is bounded by

    -x^4/(8B)+t sigma²+2B A_plus²,

by completing the square in x², dropping the
nonpositive constant -(xi+sigma²)^2/(4B).
The exp(i u zeta) factor adds exp(-sigma u).
Thus, for arbitrary R0>=1,

    |L(u)| <= C_sigma exp(-sigma |u|),
    C_sigma = exp(t sigma²+2B A_plus²)
             * (2 R0+16B/R0³)/(2pi sqrt(4pi B)).            (5)

Indeed integral_R exp(-x^4/(8B))dx
<=2 R0+16B/R0³ by bounding x^4>=R0³ x for x>=R0.
For any N>=2 and sigma>=1, monotone integral comparison
gives the explicit arithmetic prime tail

    sum_(n>N) Lambda(n)n^-1/2 |L(log n)|
     <= C_sigma N^(1/2-sigma)
        [log N/(sigma-1/2)+1/(sigma-1/2)^2].                (6)

No conjectural zero distribution enters this tail.
The Gamma difference is O(v²) near zero by
1-cos(vx/2)<=v²x²/8, and bounded at infinity.
The same quartic contour proof gives locally uniform
exponential decay of L(u) on compact subsets of
Re B>0 (fixed real t,xi), since Re(1/B)>0.
The Gamma integral is locally normally convergent by
the same small-v factor. Both sides of (4) are
therefore holomorphic in Re B>0 and agree on the
real interval B>1/(4t); the identity theorem proves
(4) for all B>0. Equations (4)–(6) give a DIRECT
arithmetic representation for fine spectral resolution,
without estimating unknown zeros or evaluating an
inadequately convergent vertical integral.

The positivity attempt is now a precise statement about
the right side of (4): its pole and Gamma-difference
terms are nonnegative, but c_g L(0)/2 and the actual
oscillatory prime-power sum prevent inferring its sign
term by term. We do not establish its nonnegativity.

## SHSF-3. Exact localized spectral-displacement profile (two channels)

Set

    A(xi)=sup_mu [d²-(c-xi)²],
    J(xi)=max(0,A(xi)).
    V_B(xi)=sqrt(4pi B) (K_(t,B)(xi),
                                 2B partial_xi K_(t,B)(xi)).

The finite-prefix property and d²<=c+1/4 imply
A(xi) is attained with a finite maximizing set.
Indeed d²-(c-xi)²->-infinity as c increases,
uniformly on compact xi intervals.
For every real xi and fixed t>0,

    limsup_(B->0+) 4B log^+ ||V_B(xi)|| = J(xi).             (7)

Use Euclidean norm on the two complex channels
(which are real after conjugate summation).
To prove (7), put s=1/(4B) and expand

    V_B(xi)=sum_mu nu exp(-t mu) (1,mu-xi)
                       exp[-s(mu-xi)^2].

Write the exponent as s alpha-i s beta where
alpha=d²-(c-xi)^2 and beta=2(c-xi)d.
There is a positive gap between the maximal alpha
and every smaller alpha, with the remainder exponentially
small after factoring exp(s A). This follows by
absolute convergence at s=1 and the finite-prefix gap,
as in SHOC. If two distinct maximizing marks have
the same beta, they share the square (mu-xi)^2,
so there are at most two such marks with
mu_2-xi=-(mu_1-xi). If they are distinct their
nonzero coefficient vectors sum to
(w1+w2,(mu1-xi)(w1-w2)), where w_j=nu_j exp(-t mu_j)
are nonzero. The two coordinates cannot both vanish.
For a singleton the first coefficient is nonzero.
Thus after grouping equal beta the leading vector
trigonometric polynomial is not identically zero.
Its mean-square over a growing s interval tends to
the sum of squared norms of its nonzero grouped
vectors, since distinct phase frequencies have
vanishing cross means. In particular its limsup
norm is positive, and it is bounded above.
The remaining exponential gap yields (7),
including the zero clipped growth case. The
second channel prevents cancellations at a shared
complex square from destroying detection.

In particular J(xi)>0 iff some actual offreal mark
has |xi-c|<|d|. The graph is a nonnegative envelope of
parabolic caps; locally only finitely many marks can
contribute to the positive envelope. On a region
where one conjugate pair dominates strictly, its
folded coordinates are recovered from the absolute
growth function by

    c=xi+J'(xi)/2,
    |d|=sqrt(J(xi)+(J'(xi)/2)^2).

This follows by differentiating d²-(c-xi)².
The observable does not reconstruct marks whose
caps are strictly covered by others. In particular
J identically zero iff RH. This is a localized
two-channel detector of displacement, directly
accessible through (4), rather than an averaged
phase norm.

## SHSF-4. Exact localized signed cuts if an offreal mark exists

Suppose J>0 somewhere. There is an open interval of
positive J. On a compact subinterval, all active
marks belong to a finite prefix. Distinct cap
functions for pairs with different (c,d²) can
tie at only one xi (or never) because their difference
is affine. Choose a positive point xi0 avoiding these
finitely many ties. A unique genuine conjugate pair
mu=c+id,c-id with d>0 and equal multiplicity nu
then has A=J(xi0)>0 and strictly dominates all others.

For fixed real x in a bounded interval, set xi=xi0+2Bx.
Expand the Gaussian exponent:

    -(mu-xi)^2/(4B)
     = -(mu-xi0)^2/(4B) + x(mu-xi0)-B x².

As B->0+, uniformly for bounded x, the actual kernel
therefore satisfies

    sqrt(4pi B) exp(-A/(4B)) exp(B x²) K_(t,B)(xi0+2Bx)
      =2 nu exp(-t c) exp(x(c-xi0))
        cos(d x-t d-(c-xi0)d/(2B)) + O(exp(-epsilon/B)).     (8)

The remainder estimate uses a uniform positive gap at
xi0 and absolute convergence with the extra exp(x c)
factor on compact x, absorbed by the negative quadratic
in c at a fixed s. The leading cosine spans a full
period for x in [0,2pi/d]. For every sufficiently
small B choose points in that interval where it equals
+1 and -1. The leading amplitude has a strictly
positive lower bound independent of B and x, while
the remainder tends to zero. Thus there are positive
and negative values of K in the interval
[xi0,xi0+4pi B/d] for all sufficiently small B;
their magnitudes are at least C exp(A/(4B))/sqrt B
with C>0 depending on the dominant pair and t,xi0.
By continuity there is a sign-changing cut there
(in the sense of intervening zero separating opposite
sign values). This is the SIGNED localized consequence
of a hypothetical nonreal mark, not a new definition
of the classical zeta zero.

In particular RH iff for every bounded real interval
I, K_(t,B) is nonnegative on I for all sufficiently
small B (sufficiency uses the fixed interval above).
Even nonnegativity on every bounded interval along
a single common sequence B_j->0 is sufficient.
If RH holds all marks are real and (1) is a positive
sum at all B, so both necessary directions are immediate.
We have not proved which case occurs.

## SHSF-5. Positive heat propagation and direct pointwise transfer

The kernel obeys the exact heat-semigroup identity

    K_(t,B+D)=G_D * K_(t,B)      for B,D>0.                   (9)

Although small-B global integrability is not assumed,
the convolution is absolutely convergent at every xi.
Indeed absolute convolution against G_D can be summed
termwise: the integral of each normalized absolute
complex-centered Gaussian contributes
nu exp(-tc+d²/(4B)) G_(B+D)(xi-c), summable because of
the negative quadratic in c. The Gaussian convolution
identity with complex center follows by holomorphic
continuation from real center. This proves (9).

Suppose a particular K_(t,B) is nonnegative on R.
Select D>0 with B+D>1/(4t). For this large resolution
the spectral series is absolutely integrable in xi
by the same bound as in SHSF-1; its integral is H(t).
Integrate (9) and use Tonelli to obtain

    integral_R K_(t,B)(xi) dxi = H(t).

Hence this nonnegative kernel is integrable (and
H(t)>=0). Fourier transformation of (9), using
the explicit complex-center Gaussian transform for
the large resolution and cancelling the nonzero
Gaussian factor exp(-D y²), yields

    Fourier[K_(t,B)](y)=exp(-B y²) H(t+iy),
    |H(t+iy)| <= H(t) exp(B y²).                            (10)

Thus nonnegativity at arbitrarily fine B along some
sequence implies the direct pointwise bound
|H(t+iy)|<=H(t) for every real y by taking B->0
at each fixed y. The frozen prime–Gamma identity
then bounds P_1(t+iy)=O_t(1+|y|), establishing the
SHAI pointwise collision-ratio criterion and RH.
This is a rigorous transfer from SIGNED kernel positivity
(not normalized entropy or a positive harmonic average).
The transfer requires actual nonnegativity at
arbitrarily fine resolution, not proved here.
The nonnegative-resolution set, if any, is upward
closed by (9). If an offreal mark exists it has a
strictly positive lower bound or is empty by (8)/(10).

## SHSF-6. Exact fine-resolution obstruction in the prime representation

For fixed u real and xi>0, substitute v=x² in (3).

    L_(t,B,xi)(u)=(1/(2pi)) integral_0^infinity
                G_B(xi-v) exp(-t v) cos(u sqrt v)/sqrt v dv.

The Gaussian approximation of the identity gives

    lim_(B->0+) L_(t,B,xi)(u)
                    =exp(-t xi) cos(u sqrt xi)/(2pi sqrt xi).   (11)

For proof split into a compact neighborhood of v=xi
where the integrand without G_B is continuous, and
its complement where Gaussian tails vanish. Near
v=0 the singular v^(-1/2) is integrable and the
Gaussian is exponentially small; at infinity the
factor exp(-tv) gives integrability.

But taking (11) termwise inside the infinite prime
sum of (4) is invalid. For this obstruction one may
use the classical unconditional prime number theorem
psi_P(X)=sum_(n<=X) Lambda(n)=X+o(X) (not a new
assumption). Abel summation at fixed w=sqrt xi>0 gives

    sum_(n<=X) Lambda(n)n^(-1/2+i w)
         = X^(1/2+i w)/(1/2+i w) + o(sqrt X).              (12)

Indeed write psi_P(x)=x+o(x) in the Stieltjes
integral; the endpoint error is o(sqrt X) and the
integral error bounded by the integral of o(x)x^-3/2,
which is o(sqrt X) by splitting at a fixed large bound.
Real parts of (12) have arbitrarily large positive
and negative values along subsequences of X
(e.g. choose log X so the phase after dividing by
1/2+iw is a multiple of pi; replacing X by its
integer part is not needed for the Stieltjes identity).
Thus the naive limiting prime series from (11) is
not even ordinarily convergent. The exponential
contour-tail constant in (5) depends on B and is
not a uniform-in-B dominated-convergence bound.
The required sign information must come from
coherent infinite prime transport at fine resolution,
not a finite termwise limit or positivity of the
real continuous Gaussian bump.

## SHSF-7. Arithmetic certificates and synthetic sign controls

The Python verifier uses the pinned SHAI/SHDO/SHPC
outward rational interval routines. It integrates
actual prime powers in (4) at rational t,B,xi,
using two prime cutoffs, two midpoint partitions,
explicit analytic x tails and prime tails (6).
The Gamma difference is integrated through the
equivalent nonnegative digamma difference
sum_(j>=0) (x/2)^2/[(j+1/4)((j+1/4)^2+(x/2)^2)],
derived from g(v)(1-cos(vx/2)) by geometric
expansion and absolute nonnegative integration.
Its rational series remainder and quadrature
bounds are explicit in the verifier.
This checks reproducible finite arithmetic
enclosures, NOT kernel positivity at fine B.
One sample uses B below 1/(4t), exercising the
direct absolutely convergent prime formula rather
than assuming convergence of (2).
Certificates also check the rational localization
expansion and exact equal-square vector grouping.

Synthetic control: a genuine-strip-admissible artificial
conjugate pair c+/-id, e.g. c=T²+1, d=1/2, unit
multiplicities, gives focusing cap d²-(xi-c)².
At xi=c and t chosen with cos(td)=0 the first
channel can cancel identically; the derivative
channel is then nonzero. Independently the moving
xi=c+2Bx formula (8) exhibits alternating signs
on width O(B/d). This is a synthetic algebraic
control, not evidence for an offreal zeta zero.
Real-only artificial marks give no positive cap
and nonnegative Gaussian mixtures. No unknown zero
coordinate is fitted.

## SHSF-8. Assessment

The exact pointwise transfer under signed kernel
positivity is now established, together with a
direct absolutely convergent actual arithmetic
formula at arbitrary positive resolution and
a localized sign-change theorem for any hypothetical
offreal residue. The outstanding statement is
nonnegativity of the genuine kernel at arbitrarily
fine resolution, or equivalently excluding all
positive displacement caps for the genuine source.
Equation (12) identifies a genuine arithmetic
obstruction to naive fine-resolution termwise
limits. No proof of the required sign of (4) or
of the original distinguished ratio is achieved.
The new detector is a representation change with
exact arithmetic transport, not a claim of a
quantitative distance to an RH proof. RH OPEN.

Python 3.12.16 normal and optimized receipts agree byte for byte: 123
explicit checks (25 arithmetic/control and 98 pinned log-unit interval
domain checks). Both actual finite kernel enclosures include zero:
no sample sign is certified. The direct formula, localization, and
pointwise transfer are analytical proofs; remote CI was not run.
