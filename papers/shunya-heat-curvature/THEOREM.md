# SHLC-1–8 — Śūnya logarithmic curvature cone and uniform heat rank 2048

31 December 2026 IST · Author: Monty.

Continuation of merged [SHRP, PR #455](https://github.com/Monty-Dabas/Publications/pull/455),
merge commit 05c83eb2f76f55a693aa869a72b8db2586659cc9,
theorem blob 9c01f263a3a4e15087df04ca0cd0fa6132e2ed32.
SAAI interval-code blob 7cdc037d67f0ba0847a42172b3a874b9352c3566.
All folded-source, cut and derivative forms are unchanged.
Use the inherited published finite height T=3*10^12 of
Platt–Trudgian ([DOI](https://doi.org/10.1112/blms.12460));
it is not reverified. No new foundational assumption.
**RH OPEN.**

**Central results.** A quantitative *rank–time cone* on
the actual prime–Gamma heat trace proves strict logarithmic
Hankel curvature at arbitrary rank n whenever
(n+1)t <= 2^-52. A direct Hermite transport estimate
controls the full Gaussian prime quadratic form, avoiding
separate high derivative error bounds. A weighted polynomial
evaluation argument uses this cone to prove existence of
2048 pairwise unit-separated real folded marks in a bounded
prefix, without locating them. Combining those actual
witnesses with SHRP's relative interpolation tail estimate
gives strict total heat-kernel positivity to order 2048
at ALL positive times and arbitrary node shapes, and thus
strict logarithmic curvature through order 2047 at every
positive time. No 2048-dimensional numerical matrix or
unknown-zero computation is used. The cone is not all-degree
positivity at a fixed positive time. In fact a fixed-time
uniform lower comparison with the continuous Gamma reference
is impossible EVEN IF RH IS TRUE, giving an exact obstruction
to one proposed induction strategy.

## 0. Actual source and notation

Inherit SHRP's actual folded marks mu=c+id=(gamma-i delta)^2,
gamma>0, |delta|<1/2, c>0, |mu|<c+1/2, conjugacy, positive
integer multiplicities nu, S=sum nu/(1+c)<infinity.
The inherited height implies d!=0 only for gamma>T,
hence c>=C=T²/2 for every nonreal mark. Fresh actual
prime–Gamma h_1 intervals at s=52 and s=54, using the
pinned SAAI routine and two cutoffs, again prove S<32 by
SHUP's source-norm formula. No hidden positivity input.

For t>0 let H(t)=sum nu exp(-t mu), F_k(t)=(-1)^k H^(k)(t),
K_D(t)=[F_(i+j)]_(i,j=0)^(D-1), D_n(t)=det K_n(t), D_0=1.
Every fixed derivative is absolutely convergent on compact
positive time intervals as in SHBU. On real polynomials p
in the scaled coordinate x=t mu define the real form

    B_t(p)=4 sqrt(pi t) sum nu exp(-t mu) p(t mu)^2.       (1)

The scale and congruence do not change inertia. The
analytic squares are NOT absolute squares. As an auxiliary
comparison only, define dW(x)=x^(-1/2)exp(-x)dx/sqrt(pi),
x>0, and ||p||_W²=integral p² dW. This is the same
Gamma reference as SHRP, not an assumption about zero
positions. In later complex polynomial estimates the
notation ||.|| uses absolute squares.

## SHLC-1. Exact logarithmic Gamma comparison

SHRP's real Gamma density is

    A(y)=psi(1/4)-log(pi)+
         integral_(v>0) g(v)(1-cos(vy/2))dv,
    g(v)=exp(-v/4)/(1-exp(-v)).

The fresh certificate gives -7<psi(1/4)-log(pi)<0 and
2/3<log 2<7/10. For y>=2 integrate from 2/y to 1,
using g(v)>=1/v-1/4 and cost <=1/2 for the subtracted
term. After w=vy/2, integration by parts gives
|integral_1^R cos(w)/w dw|<=2 for R>=1:
the boundary terms cost <=1+1/R, integral <=1-1/R.
Thus A(y)>log(y/2)-19/2. For y<2 we have A(y)>-7,
which exceeds that same logarithmic lower bound.
Since log 2<1, for all y>0

    log y - 21/2 < A(y) <= log(1+y)+21.                  (2)

For the upper bound use g(v)<=1/v+1 on (0,1] and
g(v)<=2exp(-v/4) on [1,infinity). The latter costs
<16 in the integral, and the extra 1 on (0,1] costs
<=2. With R=y/2, the remaining integral is
integral_0^R (1-cos w)/w dw. For R<=1 it is <=1/4;
for R>1 it is <=1/4+log R+2 by the same integration
by parts. These bounds and the negative constant
give the upper inequality in (2).

Use SHRP's monic Laguerre family

    L_j(x)=sum_(k=0)^j (-1)^(j-k) binom(j,k) a_j/a_k x^k,
    a_j=(1/2)_rising(j), ||L_j||_W²=j! a_j.

As established by Rodrigues and integration by parts,
these are mutually orthogonal. Since a_k>=2^-k and
exp(1/2)<2, |L_j(x)|<=2a_j for j<D and
|x|<=1/(4D) (the same estimate holds for negative x).
The elementary induction
(a_j/j!)²<=1/(j+1) follows from
((2j-1)/(2j))²<=j/(j+1) for j>=1. Cauchy in the
orthogonal basis therefore proves

    |p(x)|² <= 4 sum_(j<D) a_j/j! ||p||_W²
             <=8 sqrt(D) ||p||_W², |x|<=1/(4D),          (3)

for deg p<D. The last sum is at most 2sqrt(D) by
integration of x^(-1/2).

Normalize p to W norm one. The probability measure p²dW
has mass <=16 sqrt(D r) on [0,r] for r<=1/(4D).
Integrate the negative logarithm using
E[(-log X)_+]=integral_0^infinity Pr(X<exp(-u))du
(split at u=log(256D)). The tail contributes <=2,
so E log X>=-log(256D)-2. By (2),

    integral p(x)^2 A(sqrt(x/t))dW(x)
         > [ (1/2)log(1/(Dt))-16 ] ||p||_W².             (4)

For the upper bound the Laguerre recurrence for
multiplication by x has orthonormal diagonal 2j+1/2
and off-diagonal sqrt((j+1)(j+1/2)). It follows directly
from the displayed coefficients of L_j (or the monic
three-term recurrence and orthogonality). On degree <D
its compressed row sums are <=4D, hence E X<=4D.
For t<=1, Jensen's inequality (or Cauchy for sqrt and
then Jensen for log) yields

    E log(1+sqrt(X/t))
       <= (1/2)log(1/t)+log(1+2sqrt(D))
       <= (1/2)log(D/t)+log 3.

Consequently the Gamma form is at most
[(1/2)log(D/t)+23] ||p||_W². The Gamma term of (1)
is precisely the integral in (4) by SHRP's cosine
identity (4). All logarithmic integrals converge by
the displayed low-mass and first-moment bounds.

## SHLC-2. Gaussian prime transport, uniform in the whole polynomial space

For a real polynomial p(x), put q(y)=p(y²), deg q<=m
with m=2(D-1). Use the Gaussian norm
||q||_G²=integral_R |q(y)|² exp(-y²)dy/sqrt(pi).
Then ||q||_G=||p||_W. For the monic Gaussian Hermite
polynomials h_j,

    h_0=1, h_1=y, h_(j+1)=y h_j-(j/2)h_(j-1),
    h_j'=j h_(j-1), ||h_j||_G²=j!/2^j.

These follow by Rodrigues integration by parts or
from exp(y z-z²/4)=sum h_j(y)z^j/j!.
In the orthonormal basis differentiation has
coefficients sqrt(2j), and multiplication by y has
coefficients sqrt((j+1)/2), sqrt(j/2). In particular
on complex polynomials of degree <=m,

    ||q'||_G<=sqrt(2m)||q||_G,
    ||y q||_G<=sqrt(2(m+1))||q||_G,
    ||q(.+i h)||_G<=exp(|h|sqrt(2m))||q||_G.             (5)

The last follows from the finite Taylor translation
and the derivative norm bound by iteration. Gaussian
contour translation by i b/2 in the Fourier integral
(completing the square, polynomial times Gaussian
decays on the connecting sides of the rectangle)
then gives the exact estimate

    |integral q(y)^2 exp(-y²+i b y)dy/sqrt(pi)|
       <= exp(-b²/4+b sqrt(2m)) ||p||_W², b>=0.          (6)

The factor exp(-b²/4) is essential; the second factor
accounts for the cost of rotating/translating a
polynomial of increasing rank. This is not a bound
on separately evolved individual derivatives.

From the actual SHUP/SHRP Gaussian prime formula,
the prime contribution to (1) is exactly

    -2 sum_(n>=2) Lambda(n)n^(-1/2)
       integral_R q(y)^2 exp(-y²) cos(b_n y)dy/sqrt(pi),
    b_n=log(n)/sqrt(t).                                  (7)

To verify the identity, apply the Gaussian cosine
integral to each n separately, differentiate in the
heat variable for each monomial in p² with t frozen
as the coefficient scale, and set y=sqrt(t) times
the original Gaussian coordinate. Differentiation
of the prime Gaussian series is legitimate for fixed
finite polynomial degree on compact positive intervals;
the Gaussian in log n dominates each derivative's
polynomial log factor. This does NOT interchange the
sum with an absolutely convergent unsmoothed prime
cosine density (which is not asserted to exist).
The bound (6) controls the sum of the separate
integrals.

For the rank–time cone

    D t <= 2^-52,                                       (8)

we have b_n²>= (log2)²/t >=128m, since
256 Dt<4/9. Hence b_n sqrt(2m)<=b_n²/8.
Then (6) is bounded by exp(-b_n²/8)||p||_W².
Using Lambda(n)<=n and log(n)/(8t)>=128, the absolute
prime contribution in (7) is <=

    2 sum_(n>=2) n^-127 ||p||_W²
       <=2[2^-127+2^-126/126] ||p||_W²
       < (1/4) ||p||_W².                               (9)

The pole exp(t/4) has nonnegative contribution
4 sqrt(pi t)exp(t/4)p(-t/4)^2, bounded above by
128 sqrt(Dt)||p||_W²< (1/4)||p||_W² via (3), since
t<=1 and Dt<=1.

Combine (4), (9), and the upper Gamma bound to obtain
the actual two-sided form comparison, valid for every
real polynomial of degree <D throughout (8):

    alpha(t,D) ||p||_W² <= B_t(p) <= beta(t,D) ||p||_W²,
    alpha(t,D)=(1/2)log(1/(Dt))-65/4,
    beta(t,D) =(1/2)log(D/t)+24.                         (10)

Here alpha>13/12>1 from log 2>2/3. No lower bound
on nonreal displacement or count occurs in this proof.
All estimates follow from the actual prime–Gamma
formula, not replacement of the divisor by a real
reference measure. The comparison is explicitly
restricted to the cone; see SHLC-7 for its limitation.

## SHLC-3. Arbitrary-rank positive logarithmic curvature cone

Let n>=1, and (n+1)t<=2^-52. Use (10) with D=n+1,
so all required banks are positive definite. A monic
polynomial of degree j in the unscaled mu coordinate
is t^-j times a monic polynomial of degree j in x=t mu.
Its minimal W squared norm before the t^-j factor is
j! a_j (monic Laguerre extremal property). Thus the
actual monic Schur pivot s_j=D_(j+1)/D_j satisfies

    alpha j! a_j/(4 sqrt(pi) t^(2j+1/2))
        <= s_j(t)
        <= beta j! a_j/(4 sqrt(pi) t^(2j+1/2))

for j=n-1,n (minimization justified by positive
definiteness on the required finite banks).
By SHRP's exact differential Jacobi identity,
(log D_n)''=s_n/s_(n-1). Therefore

    alpha/beta * n(n-1/2)
       <= t² (log D_n(t))''
       <= beta/alpha * n(n-1/2),                       (11)

using alpha(t,n+1) and beta(t,n+1).
This proves a strict curvature sign in an explicit
arbitrary-rank cone. For every fixed n, as t->0 both
comparison constants are (1/2)log(1/t)+O_n(1), so

    lim_(t->0) t² (log D_n(t))'' = n(n-1/2).             (12)

The ratio in (11) tends uniformly to one for families
where log(n+1)/log(1/t)->0. More generally, if n+1
grows no faster than t^-a for a fixed 0<=a<1,
the lower and upper ratios in (11) have limiting
bounds (1-a)/(1+a) and its reciprocal.
No claim is made beyond the cone by this argument.
If RH is false, SHRP's completed negative-index
theorem gives a finite negative witness at every t;
(10) implies the smallest negative bank dimension
must exceed floor(2^-52/t) when this is >=1.
Thus detection rank necessarily diverges at least
linearly in 1/t as the small-time boundary is approached.

## SHLC-4. Weighted evaluation and 2048 distinct real witnesses

We exploit the rank–time cone to force a large actual
real-prefix witness rank. First a derivative bound
following from the same Hermite transport.

For any Gaussian polynomial r of degree <=m and
f(y)=r(y)exp(-y²/2), Cauchy and the fundamental theorem
give sup |f|²<=2||f||_2||f'||_2 on the real line.
Moreover ||f||_2=pi^(1/4)||r||_G<2||r||_G and
||f'||_2=pi^(1/4)||r'-y r||_G
<=4sqrt(2(m+1))||r||_G by (5). Hence the loose bound

    sup_y |r(y)|exp(-y²/2)
        <=8(m+1)^(1/4)||r||_G                          (13)

is valid. For q(y)=p(y²), ||q||_G=1, deg q<=m,
we have ||q'||_G<=sqrt(2m), ||q''||_G<=2m.
For x>=1, p'(x)=q'(sqrt(x))/(2sqrt(x)).
For 0<x<=1, q'(0)=0 and integrate q'' from 0 to
sqrt(x), using exp(y²/2)<=exp(x/2) there. At x=0
take the continuous limit. Applying (13) in both
ranges proves the uniform weighted derivative estimate

    |p'(x)|exp(-x/2)<=8(m+1)^(5/4), x>=0.                (14)

Now set D=2048, t*=2^-63, B=10^24, m=2(D-1).
Then Dt*=2^-52, and B<T²-1/4, so every actual mark
with c<=B is real. Suppose there are not D such marks
pairwise separated by at least one in c. Greedily
choose a maximal unit-separated representative set
of J<=D-1 (the prefix is finite). Let p_0(x) be
monic degree D-1 with roots the J representatives
scaled by t*, and additional zeros at x=0 as needed.
If the prefix is empty, take p_0=x^(D-1).
Normalize p=p_0/||p_0||_W. Its original norm is at
least sqrt((D-1)! a_(D-1))>=1, since it is monic.
Every real low mark is within scaled distance t*
of a root (or is the root). Integrating (14) along
this short segment, and using exp(t*/2)<2,

    |p(t*c)|exp(-t*c/2) <=16 t* (m+1)^(5/4), c<=B.

The total multiplicity in that prefix is <=S(1+B).
Its contribution to the normalized form (1) is at most

    4 sqrt(pi t*) * S(1+B) *256 t*² (m+1)^3
          <= 2^-24                                      (15)

by S<32, 1+B<2^81, m+1<2^12, and sqrt(t*)<2^-31.
The loose integer power 3 replaces 5/2. If no prefix
exists the contribution is zero.

On all omitted marks c>B, the normalized polynomial
has |p(t*mu)|<= (3t*c)^(D-1): each root in [0,t*B],
|mu|<c+1/2, and monic norm >=1. Thus the absolute
tail in (1) is <=

    4 sqrt(pi t*) S sup_(c>=B)
          (1+c)(3t*c)^(2D-2) exp(-t*c).

The sup is at B since t*B>2D-1. Since 3t*B<2^19,
1+B<2^81, and 4 sqrt(pi t*) S<2^8, the log of the
positive factors at B is <89+19(2D-2), whereas
t*B exceeds this by >30000. The tail is bounded by
exp(-30000)<1/30001. Equations (15) and the tail
bound give B_(t*)(p)<1/2, CONTRADICTING (10) which
gives B_(t*)(p)>1 for ||p||_W=1.

Therefore **at least 2048 distinct real marks in
(0,B] exist, mutual c-separation at least one.**
This follows analytically from the actual Gaussian
prime–Gamma form, not the assumption of low-zero
simplicity, no enumeration of zero locations, and
no high-degree moment inversion. It is a bounded
source rank witness, not a new verified zero height
or claim about the remaining unknown marks.
The auxiliary monic polynomial is used solely for
the contradiction; its roots use hypothetical
cover representatives, not measured zeros.

## SHLC-5. Uniform global rank 2048 and curvature through rank 2047

For t>=t*, apply SHRP's relative interpolation tail
inequality to the D actual witnesses of SHLC-4,
B=10^24 and separation one. Explicitly for any
real polynomial f of degree <D in the unscaled
coordinate, the real part form Q_real is strictly
positive (D distinct real witnesses), and

    |Q_nonreal|/Q_real <=
       D S 2^(2(D-1)) sup_(c>=C)
                     (1+c)^(2D-1) exp(-t* c/2).         (16)

This follows from Lagrange interpolation at the
witnesses, Cauchy, |mu-c_j|<=2(1+c) above C>2B,
and dividing by their positive weight >=exp(-t B).
The supremum is at C by t*(1+C)>2(2D-1).
Use 1+C<2^82, log2<7/10. The log of the power factors
is bounded by (7/10)[2(D-1)+82(2D-1)].
The fresh exact rational certificate verifies the
exponent gap

    t* C/2 - (7/10)[2(D-1)+82(2D-1)] >6000.

Consequently the negative fraction in (16) is at
most D*32 exp(-6000) <= D*32*2/6000² =512/140625<1/2.
Thus Q_t> (1/2)Q_real for all t>=t*. For 0<t<=t*,
(10) already proves the actual positive Hankel form
through dimension D. Combining both regimes,

    K_D(t) is strictly positive definite, D<=2048,
                   for EVERY real t>0.                  (17)

By SHUP's two-step Wronskian-to-collocation argument,
this gives strict total positivity
det[H(x_i+y_j)]>0 for all strictly increasing
positive x_i and y_j, any common size <=2048.
In particular every symmetric heat Gram on distinct
positive time nodes through dimension 2048 is positive
definite; repeated nodes give PSD by grouping.
SHRP's exact Toda identity yields

    (log D_n(t))''>0  for 1<=n<=2047, ALL t>0.             (18)

No extrapolation from a finite list of times, no
2048-sized numerical determinant, and no infinite-
rank statement at any fixed time is used. This
extends the previous dimension-16 result by factor
128. The older SHUP alternating scalar derivative
cutoff remains a separate result, not used to
replace arbitrary-rank curvature.

## SHLC-6. Exact finite-rank control, even at rank 2048

The high-rank result does not imply the full gate.
Construct an artificial deck of D=2048 real marks
1,...,D and one pair C_s±i d_s, C_s=T²+1,
d_s=2^(-400000000), unit weights. It satisfies
strip admissibility, inherited real-height geometry
and S<32 (harmonic sum <=1+log(D+1), high pair
contribution <1). For all t>=t*, (16) holds with
its own witnesses and the weaker same constants.
For 0<=t<=t*, set the imaginary displacement to
zero initially, treating the two high real labels
in the finite Cauchy–Binet sum. Each D_j, j<=D, is
at least exp(-D² t*)>1/4 from a real witness subset.
During the displacement, each Vandermonde factor
has magnitude <=R=2C_s+2<2^86 and derivative <=2.
The exponential factor derivative <=2t<=2, and
there are <=2^(D+2) labeled subsets. Thus all
leading determinant derivatives in displacement
are bounded by

    2^(D+2)(2D(D-1)+2) R^(D(D-1))
       < 2^[D+2+24+86 D(D-1)].

The exponent is strictly smaller than 400000000-2,
as the certificate checks with ordinary integer
arithmetic (no giant dyadic denominator constructed).
Consequently each D_j stays strictly positive on
the full small-time range. This artificial deck has
uniform heat positivity through rank D at all scales
by the same Wronskian proof and a nonreal pair,
hence one negative direction at full interpolation
rank and at every positive time by SHRP-1.
The exact small rational proxy used in the verifier
is separately labeled; it is not a numerical evaluation
of the tiny displacement. The synthetic deck does NOT
obey the genuine prime–Gamma identity.

## SHLC-7. Exact obstruction to uniform fixed-time Gamma domination

Even assuming RH holds, one cannot extend (10) at
fixed positive t to a uniform positive lower
comparison coefficient over all polynomial degrees.
Under RH define the positive discrete measure

    d sigma_t = 4 sqrt(pi t) sum nu exp(-t c) delta_(t c).

It is locally finite and has an exponential moment
of every exponent less than one, by S. Its polynomial
square form is exactly B_t; W is continuous. For
the joint finite positive measure sigma_t+W, real
polynomials are dense in the following required
sense. Fix 0<h<1/2. Taylor polynomials of exp(-h x)
times any polynomial converge in joint squared
norm by the exponential moment. Multiplication by
exp(-h x) is a contraction, so maps the closure
of polynomials into itself. Iteration puts every
polynomial in exp(-h x) in that closure. For a
continuous compactly supported bump on (0,infinity),
write it as a continuous function of exp(-h x)
on [0,1], extended by zero at the endpoints.
Uniform ordinary polynomial approximation there
(e.g. the elementary Bernstein polynomial theorem)
gives approximation in the joint norm; hence the
bump belongs to the original polynomial closure.

Because the mark set is locally finite, choose a
nonzero continuous bump supported in an open interval
in (0,infinity) containing no marks. There are real
polynomials converging to that bump jointly.
Their B_t tends to zero while W squared norm tends
to a strictly positive value. Thus

    inf_(nonzero real p) B_t(p)/||p||_W² = 0

under RH, at each fixed positive t. Conversely a
sequence of narrow continuous bumps equal to one at
an isolated mark has sigma_t squared norm bounded
below by its positive atom and W norm tending to
zero; approximate each jointly sufficiently well
to see that the supremum of that ratio is infinite.
This proves failure of BOTH uniform nondegenerate
two-sided comparisons at fixed time, EVEN for the
hypothetical all-real genuine source. It is not
failure of positivity, not evidence against RH,
and not a claim that other proofs of curvature
propagation are impossible. It rules out simply
making the continuous Gamma reference in (10)
uniform as rank tends to infinity at fixed t.

## SHLC-8. Remaining gate, evidence, and scope

The actual curvature sign is proved at every rank
inside the explicit cone (n+1)t<=2^-52 and at every
positive heat time through rank 2047. Equation (11)
also gives quantitative arbitrary-rank curvature
control and the normalized limit (12). The lift
comparison cannot become a rank-independent
positive lower Gamma bound at fixed time. The
remaining RH-equivalent requirement from SHRP is
all-degree PSD at one fixed positive time, or
positive Toda curvature propagation at every rank
there. Neither (11), (17) nor (18) proves it.
No actual off-real index or signed residue is set
to zero by finite certificates, and no new
foundational or thermodynamic law is assumed.

The executable checks fresh actual prime–Gamma
h_1 and source bounds at s=52,54; rational log and
Gamma intervals; Hermite/Laguerre identities in a
finite sanity range (their all-degree proofs are
analytical); the cone, covering, and determinant-free
relative-tail rational constants; and explicitly
synthetic negative controls. No old certificate
replay, arithmetic of unknown zero locations,
2048-degree eigenvalue computations, or new height
certification. Normal and optimized Python give
identical receipts. **RH OPEN.**
