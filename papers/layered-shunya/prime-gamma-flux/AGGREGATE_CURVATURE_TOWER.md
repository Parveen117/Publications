# ACT-T1–8 — Actual Λ-tower curvature transport, phase confinement and diagonal damping

29 December 2026 (IST). Continuation of SVC-T1–7 at Publications PR #373
head 1ff9b13f6a123ecfc762e8be54b8ae448c6b79b7.
We investigate the all-depth polynomial bound for SVC's *fixed original*
aggregate curvature, using EMK and the Λ-tower. We derive exact transport,
a spectral-rate bridge, an all-depth phase-sector bound, a sharper
actual fixed-anchor finite-horizon bound, and a genuine all-depth
uniform bound on a specified curvature-power diagonal. The last is
NOT a bound for the original fixed curvature order. The remaining
fixed-order assertion is equivalent to RH and is NOT proved.
No new zero verification or altered actual source.

## Source pins and types

Reuse actual CEM/SPT/CSS, LSG, ILC-T2, Layered Shunya T1–5 and SVC.
Read the separate LTN-1–7 at exact draft PR #371
[976a53a5d23860e5cf68c344a6bf6556dc493ebe](https://github.com/Parveen117/Publications/blob/976a53a5d23860e5cf68c344a6bf6556dc493ebe/papers/lambda-tower-necessity/THEOREM.md);
we use LTN-1/2 canonical algebra, LTN-5 faithful-norm minimax growth,
and LTN-6 source differential/refinement. It is a pinned mathematical
dependency, not assumed merged. Use RKF
[T42](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/42_cut_graded_lambda_jacobian_tower_theorem.md)
and [T48](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/48_emk_algebra_cut_graded_curvature_theorem.md)
for the typed tower and cut-graded commutator. Use Layered Shunya's
least-cost midpoint and admitted positive-contraction completion
at the certified finite source depths. These are not all-depth positivity
statements. No physical curvature or universal minimum-action law is
identified with an arithmetic parameter.

At finite a>=a0=3249/4, use q=X'/X, X(w^2)=xi(1/2+w),
and the actual nonzero weights and points
    mu=(gamma-i delta)^2, delta=Re rho-1/2,
    y=a/(a+mu), w_mu=nu_mu/[q(a)(a+mu)],
    L_a[p]=sum_mu w_mu p(y).
Distinct mu with multiplicities, conjugation partners included.
Retained facts: q(a)>0, c_j=L_a[y^j], c_0=1,
|y|,|1-y|<1, y not 0 or 1, sum|w|<=2,
Re w>0, y accumulation only at 0. Put v=y(1-y), K=4v.
This v is the CEM transverse second response factor. In CSS the actual
algebraic cut commutator Omega=[P,Z] has Omega^2=-4v I=-K I,
matching the LTN odd generator squared; this is a declared frozen
EMK-type algebraic curvature, not an untyped connection curvature.
The variables a (anchor), n (source word depth), m (curvature-power
insertion count), tau=log a (anchor derivative) and seam-subdivision
depth in Layered Shunya are distinct. In particular m is NOT declared
to be the number of covariant derivatives in T42.

## ACT-T1. Exact cut-graded Λ-tower adapter and anchor transport

On the canonical cyclic carrier the commuting retained operators are
multiplication by y and 1-y. Apply the two operators to the seed in
all words of length n, grouping identical counts k. For m>=0 define
    B_(n,k)^[m](a)=binom(n,k) L_a[v K^m y^k(1-y)^(n-k)],
    W_n^[m](a)=sum_(k=0)^n |B_(n,k)^[m](a)|.
The factor K^m is inserted by m copies of -Omega^2 on the actual
two-cut carrier. This supplies a typed polynomial-response adapter
of T42/T48 and LTN-1; its two commuting multiplication directions
are explicitly declared here. It is not the thermodynamic tensor
tower without a source map. W_n^[0]=SVC W_n exactly.
All values are real by conjugation; no source positivity assumed.

For each fixed m the Bernstein refinement identity is
    B_(n,k)^[m] =
        [(n+1-k)/(n+1)] B_(n+1,k)^[m]
          +[(k+1)/(n+1)] B_(n+1,k+1)^[m].             (1)
This is multiplication by y+(1-y)=1. Therefore W_n^[m] is
nondecreasing in n for fixed m, not necessarily along changing m.
The signed row sum always equals L_a[v K^m].

Use exactly LTN-6 / CSS-T1:
    D y=v, D w=(c_1-y)w, D=a d/da,
    D L_a[p]=L_a[v p' +(c_1-y)p].
Termwise differentiation follows from the uniform compact-anchor
tail bounds of LTN-6. The weighted polynomial of B is
4^m y^(k+m+1)(1-y)^(n-k+m+1). Direct differentiation gives the
actual tower evolution
    D B_(n,k)^[m]=(c_1+k+m+1)B_(n,k)^[m]
        -(n+2m+3)(k+1)/(n+1) B_(n+1,k+1)^[m].       (2)
Here D c_j=(c_1+j)c_j-(j+1)c_(j+1) as LTN-6.
Repeated differentiation therefore generates finite higher anchor
jets using exactly this rule and one higher source-depth reading
per derivative. Differentiating (1) and using (2) yields the same
result as first applying the source derivative and then splitting
the polynomial, because both are LTN-6 applied to (1).
This is exact all-order derivative/refinement compatibility.
It does not prescribe a negative sign to the net curvature growth.

At an already admitted positive ILC compression Y_N the minimum
cut completion of Layered Shunya exists and 0<=4Y_N(I-Y_N)<=I.
For all degrees n+2m+2<=2N-1 the word moments in that compression
are actual moments by LDC-T3. All B are then nonnegative and
W_n^[m]=<e,Y_N(I-Y_N)[4Y_N(I-Y_N)]^m e><=1/4.
It would be circular to use this conclusion for all N before
the two ILC complementary forms are proved positive at all N.

## ACT-T2. Exact prime--Gamma generating germ, no fitted source

The phase transform of the curvature tower is
    C_(n,m)(z)=sum_k B_(n,k)^[m] z^k
              =L_a[v K^m (1+(z-1)y)^n].              (3)
For z complex, put b_mu(z)=1+(z-1)y_mu=(mu+a z)/(a+mu).
The exponential response to the two commuting multiplication
directions is L_a[v K^m exp(s y+t(1-y))], with the same coefficients
after factorial scaling. Bound |y|,|1-y|<1 and sum|w|<=2 imply
normal convergence for finite complex s,t. This entire function
does not bound the unscaled ordinary depth coefficients.

For m=0 let F_a(lambda)=q(a(1+lambda))/q(a) be the actual ILC germ.
For r near zero and z fixed, put lambda=-r(z-1)/(1-r). Then exactly
    sum_(n>=0) C_(n,0)(z) r^n
       = 1/(1-r) L_a[v/(1+lambda y)]
       = [(1+lambda)(1-F_a(lambda))-lambda c_1]
                                  /[(1-r)lambda^2]. (4)
Indeed L_a[y/(1+lambda y)]=(1-F_a(lambda))/lambda;
divide y^2 in the same way and subtract. The lambda=0
singularity is removable, with inner value c_1-c_2.
The actual source q in (4) has the prime--Gamma expression of
RH_ARITHMETIC_GATE in Re(s)>1, so (4) is sourced also from the
original arithmetic germ, not hypothetical zero weights.
For fixed m, polynomial division of vK^m by 1+lambda y gives
the same germ plus finitely many actual c_j. We use the
source representation for exact non-erasure below.

## ACT-T3. LTN minimum faithful-growth exponent and exact curvature rate

LTN-5 proved the minimum readout-faithful positive-norm return
growth R_a=sup_mu max(|omega_mu|,|omega_mu|^-1), with
    omega_mu=(sqrt(a)+delta+i gamma)/(sqrt(a)-delta-i gamma).
The minimal comparison norm there preserves the scalar source
readout; it need not be an invariant positive source metric.
For a single mode write h=log|omega_mu|, A=a+gamma^2+delta^2.
Then
    |omega_mu|^2=(A+2 sqrt(a) delta)/(A-2 sqrt(a) delta),
    cosh h=A/sqrt(A^2-4a delta^2)=|y|+|1-y|.
By monotonicity of cosh on [0,infinity), SVC-T1's rate satisfies
    M(a)=sup_mu (|y|+|1-y|)
        =cosh(log R_a)=(R_a+R_a^-1)/2.                (5)
Thus curvature aggregation is a quadratic-in-small-log-growth
probe of the **same** faithful tower instability, not an
independent positive stability theorem.

For every *fixed* m>=0,
    limsup (1+W_n^[m])^(1/n)=M(a).                    (6)
Upper bound by binomial expansion and sum |w v K^m| finite.
If M>1, choose any y with |y|+|1-y|>1 and align 1-y and z y
with a unit z!=1. The generating series of (3) is
sum_mu w_mu v_mu K_mu^m/(1-r b_mu(z)). Distinct y give distinct
b for z!=1; weights w v K^m are nonzero, absolutely summable.
The only accumulation of b is 1. Consequently every pole
r=1/b in |r|<1 is nonremovable (all other terms converge
normally locally off their isolated poles). Cauchy--Hadamard
and |C_(n,m)(z)|<=W_n^[m] give growth at least |b|; take the
supremum. For M=1 the constant 1 already supplies the lower
bound. This proves (6). Hence every fixed-order polynomial
bound is equivalent to RH: if M=1, ILC gives positive weights
and W_n^[m] is constant <=1/4; if M>1 polynomial growth fails.

**Mode-by-mode phase rate.** For each fixed |z|=1 with z!=1,
    limsup |C_(n,m)(z)|^(1/n)=max(1,sup_mu |b_mu(z)|)
for m fixed. Use the same normal-convergence and
pole argument on C minus {1} and the discrete set of poles.
When sup|b|<=1, the poles r=1/b accumulate at 1, since
y ->0, b ->1 and nonzero residues remain. If the Taylor radius
were >1, it would include some such isolated pole different
from 1; continue from zero avoiding the isolated poles and
1 within the disk, a contradiction. This establishes lower
rate 1 even when no pole is inside the unit disk. For z=1 the
readout is the constant L_a[vK^m]. Its positivity at m=0
follows at a0 from the archived intervals. For other m or a
one must check that this particular constant is nonzero;
if zero its rate is zero. We require no such unproved sign:
the phase-rate assertion for z=1 is conditional on that
constant being nonzero. Upper bounds at z=1 hold regardless.
The global aggregate assertion (6) did not require this.

The LTN single-return excess is the exact positive spectral sum
    Delta_* = 8a sum_mu |w| delta^2/|a+mu|^2
             = 2 sum_mu |w|( (|y|+|1-y|)^2-1).       (7)
Its being tiny is not its vanishing. If a source-faithful
positive **isometric** norm were furnished at all depths,
LTN would force R_a=1, hence W_n^[0]<=1/4. The minimum-cost
midpoint theorem only supplies such a unitary within admitted
positive finite banks. It does not prove that the actual
infinite pairing is positive, or that the readout remains
continuous in a norm chosen to make the generator isometric.

## ACT-T4. Actual all-depth angular confinement

For the rest fix actual a=a0. Reuse SVC's imported Platt--Trudgian
verification: all positive-height zeros with gamma<=T=3*10^12
are on Re(s)=1/2 (BLMS 53 (2021), Theorem 1,
https://doi.org/10.1112/blms.12460). For higher zeros use the
unconditional |delta|<1/2. Write mu=U+iV. With |z|=1,
z=(1+i t)/(1-i t), t real, direct expansion gives
    |b_mu(z)|^2-1 =
           4a t(V-U t)/[(1+t^2)|a+mu|^2].           (8)
For low verified zeros V=0, U>=0; they never amplify.
For gamma>T, U=gamma^2-delta^2>0 and
    |V|/U <= gamma/(gamma^2-1/4)
             < t_T=T/(T^2-1/4).
Thus for |t|>=t_T every mode has |b|<=1. The excluded z=-1
is also nonamplifying, by the t->infinity limit; z=1 always
has b=1. On the unit circle the only possible amplification
is within the nonzero portion of |arg z|<2 arctan t_T,
whose total length is less than 4t_T<1.34e-12 radians.
Consequently uniformly over all n>=0 outside this sector,
    |C_(n,0)(z)| <= sum |w v| <= 1/4 + A_T,          (9)
where the explicit rational A_T is proved in T5. The same
holds at z=1. This is a genuine fixed-anchor, all-depth
constant bound for phase-resolved curvature, NOT a bound of
the full coefficient absolute sum W_n. Coefficient recovery
by Parseval or a Cauchy contour still requires information
on the narrow sector. Small angular measure alone does not
supply an n-uniform estimate inside it. This explicitly
localizes every possible off-line growth contribution.

## ACT-T5. Sharper actual arithmetic curvature horizon and LTN energy bound

Use the same inherited zero count N(x)<=x log x for x>=T as
SVC-T5, with the pinned ILC exact interval q(a)>1/100.
Every high zero satisfies |a+mu|>=gamma^2 and
    |v|=a|mu|/|a+mu|^2 <= a/|mu| <= a/gamma^2.
The first inequality uses Re mu>0. Thus the *whole* high
curvature weight, not just a selected mode, obeys
    sum_(gamma>T)|w v| <= (a/q(a)) sum_(gamma>T) gamma^-4
         <= (4a/q(a)) integral_T^infty N(x)x^-5 dx
         < A_T=400 a(10+1/9)/T^3.                   (10)
In the last integral use log T<30, as proven by (8/3)^30>T
and e>8/3, and partial summation with the nonnegative lower
endpoint dropped. All sums count multiplicities. The
verified-height weights w v are positive and their sum is
<=1/4 since Re w>0 and sum Re w=1. Thus (9) holds.
The same improvement of the LTN first-return upper bound is
    Delta_* <= (2a/q(a)) sum_(gamma>T) gamma^-6
       < D_T=1200 a(6+1/25)/T^5 < 2.5e-56.          (11)
This sharpens the previous dyadic shell estimate, not the
logical zero conclusion; no new zero verification.

Put alpha=a/(a+T^2)^2, R_T=(1-alpha)^(-1/2).
The high modes satisfy |y|+|1-y|<=R_T. Their curvature
weights have argument arg mu - 3 arg(a+mu); for gamma>T,
|arg mu|=2 arctan(|delta|/gamma)<1/T and arg(a+mu) lies
between zero and arg mu. Hence the argument magnitude is
<2/T, giving |wv|-Re(wv)<=2|wv|/T^2 by 1-cos x<=x^2/2.
The fixed baseline C_0=L_a[v]=c_1-c_2>0 (from actual
archived intervals at a0). Triangle inequality for each
complete row and subtracting the real signed row sum gives
    0<= W_n^[0]-C_0
          <= A_T [R_T^n-1+2/T^2].                   (12)
This is sharper than applying the TV bound to curvature:
the exact curvature factor suppresses the unknown high
source mass by gamma^-2. It is not a cancellation assumption
about individual high modes.

For n>=0, log R_T<=alpha/[2(1-alpha)]. Use e<11/4, which
follows from the convergent factorial series (as PCO-T2).
The exact rational witness gives
    n<=10^48 : n log R_T < 6,
                  W_n^[0]-C_0 < 6*10^-29;
    n<=10^49 : n log R_T < 51,
                  W_n^[0]-C_0 < 3.2*10^-9.          (13)
For the baseline, the actual archived interval replay
gives 0.115<C_0<0.116. These are genuine analytic bounds
uniform over the specified **finite** fixed-anchor horizons,
not computation or verification of that many layers.
In particular SVC (8) now gives a polynomial TV bound on
this finite range (up to the harmless two-depth offset).
No finite horizon, however large, proves the all-depth
polynomial estimate. The factor R_T^n remains in (12).

An additional bridge to the LTN minimum-growth energy: for
n>=2 and every M_mu=|y|+|1-y| in [1,R_T] of the unknown
off-line subset,
    M_mu^n-1 <= (n/2) R_T^(n-2)(M_mu^2-1).
Also |arg(wv)|<=4|delta|/gamma there. Thus
    |wv|(1-cos arg(wv))
      <= 2(1+1/(4T^2)) |w|(M_mu^2-1).
Here |v|=a|mu|/|a+mu|^2 and M_mu^2-1=
4a delta^2/|a+mu|^2. The verified/actual on-line modes
have no excess at all. Applying (7) gives
    0<= W_n^[0]-C_0 <= (Delta_*/2) [
       (n a/(2T^2)) R_T^(n-2) + 2(1+1/(4T^2))].    (14)
This relates the actual single-return minimum-faithful-norm
defect directly to aggregate curvature growth, rather than
substituting positive unsigned weights for the signed source.
Though extremely small, the bound on Delta_* in (11) does
not imply Delta_*=0.

## ACT-T6. Actual all-depth uniform bound on a higher-curvature diagonal

Keep a=a0 fixed. The EMK squared commutator insertion gives
K=4v. On verified low modes |K|<=1; on high modes
    |K|<=d_T=4a/T^2.
From (3) and binomial expansion,
    W_n^[m] <= 1/4 + A_T d_T^m R_T^n.               (15)
This concerns the same actual arithmetic source, with a
different retained observable vK^m. Define the explicitly
declared integer block L=95*10^47 and m(n)=ceil(n/L).
Using exact rational checks,
    L alpha/[2(1-alpha)] < 48,
    d_T (11/4)^48 < 1/2.
Then n<=L m(n) and
    d_T^m R_T^n <= [d_T (11/4)^48]^m <= 2^(-m).
Thus genuinely, for **every** n>=0,
    W_n^[m(n)] <= 1/4 + A_T 2^(-m(n)) < 1/4+2e-31. (16)
This is an all-depth constant bound on a curvature-power
diagonal of the actual tower, with one additional squared
curvature insertion per 9.5*10^48 source word depths.
It does not assume RH. The insertion order m is chosen for
this estimate; it has not been derived as the physical
minimum-curvature path or identified with T42 derivative
depth. A fixed-order bound would solve RH by T3. Positive
damping at a drifting insertion order is not the required
fixed-order result.

## ACT-T7. Why recovery/minimum curvature does not close the fixed-order gate

For each fixed m, formula (6) proves that inserting a
nonzero fixed power of curvature cannot erase an off-axis
mode from the generating germ. For growing m the pointwise
exact inverse of the insertion on an individual nonzero
fiber is K_mu^(-m). On actual support K_mu->0 as gamma->infinity.
Thus even for m=1 the fiberwise inverse has no uniform
operator bound in a pointwise weighted absolute comparison
norm containing those modes. For any hypothetical off-line
mode with |K_mu|<1, the cost along m(n) grows exponentially.
This shows the missing recovery estimate; it is not a proof
that every possible source-specific recovery is impossible.

An exact synthetic conjugate pair y=(1+i)/16, conjugate,
weights 1/2 has |y|,|1-y|<1, Re w>0, and preserves the LTN
pairing algebra and derivative/refinement identities (with
anchor motion by the same Möbius rule; unnormalized synthetic
weights can be extended from anchor a by w(a)(a+mu)/(a'+mu),
then renormalized near a, with conjugate residues deliberately
not the Riemann multiplicities). It has |K|<1/2 and
|y|+|1-y|>1. At rational unit z=(15-8i)/17 the first b
has |b|>1, the conjugate partner has |b|<1. Thus its original
unfiltered aggregate has positive exponential limsup by the
non-erasure proof, but W_n^[n] remains uniformly bounded
by triangle inequality, since |K| M<1. It is a matched
finite negative control, not an off-line zero of xi.
It shows that neither exact reciprocal cut preservation nor
small local curvature plus high-layer damping gives the
needed fixed-order recovery implication. The accepted
positive-bank minimum curvature cannot be exported to an
indefinite source by renaming this damped observable.

## ACT-T8. Remaining actual estimate and certificate scope

The exact remaining target is fixed a=a0 and m=0:
    W_n^[0] <= C(1+n)^p  for every n, for some finite C,p.
By T3 it is equivalent to R_a=1 and RH. Alternatively by
T4 it is enough to control C_(n,0)(z) at most polynomially
in n uniformly in the remaining tiny angular sector:
Parseval and Cauchy--Schwarz give
W_n^[0] <= sqrt(n+1) sup_|z|=1 |C_(n,0)(z)|.
The converse follows from |C|<=W. All-depth polynomial
sector bounds outside the aperture are already proven in T4.
The all-depth bound (16) at moving insertion order, the
finite horizon (13), or a physical minimum-action principle
without a source-faithful recovery estimate do not prove
that remaining sector bound.

The exact Python replay uses archived actual 16 moments and
q0, already enclosed with their full arithmetic tails in ILC;
it independently confirms the source polynomial/refinement
and anchor-derivative identities, finite curvature weights and
positive finite contractions under their already certified
hypotheses, exact rational phase/amplification/energy/horizon
constants, and the matched rational complex negative control.
Analytic infinite-depth identities and envelopes are supplied
by the written proof, not finite tests. Literature inputs and
standard generating-function, spectral, tensor and convex
methods retain their existing attributions. No new zero
verification, independent priority review, fixed-order
all-depth polynomial bound or RH proof is claimed.
