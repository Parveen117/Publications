# SHAR-1–8 — Śūnya intrinsic angular curvature and actual-prime rotation energy

31 December 2026 IST · Author: Monty.

Continuation of [SHOC, PR #460](https://github.com/Monty-Dabas/Publications/pull/460),
head 5d1637a7b6e15a2b51ecb2f706abcf3ad063434c,
theorem blob 9d69ba2afc66dd55eab445920d14260b616c959a,
verifier blob a122ee10969848008c7b989a2210a72de60bdfaf.
All frozen source, Lambda tower and dynamic cut definitions remain unchanged.
We define a scalar curvature of the already derived angular indicator, not
a replacement EMK metric or an asserted identity with its master tensor.
No physical rotational symmetry, observer invariance, or new foundation
is assumed. **RH OPEN.**

## 0. Actual source and prior results

Use the frozen folded marks mu=c+id=(gamma-i delta)^2, c>0,
gamma>0, |delta|<1/2, conjugacy, multiplicity nu positive integer,
sum nu/(1+c)<32. Then |d|<gamma and |d|<=sqrt(c+1/4).
The height T=3*10^12 for possible nonreal marks is inherited, not reverified.
For Re z>0 the actual prime coefficient and discrepancy are

    w_p(z)=log(p)/sqrt(p) exp[-log(p)^2/(4z)],
    P_1(z)=sum_p w_p(z),
    F(z)=P_1(z)-C(z)+sqrt(pi z)/2,

where C is SHOC's continuous density. Its square-prime estimate,
from elementary actual prime arithmetic, used

    A(u)=sum_(p<=exp u) log(p)/p,   |A(u)-u|<=5 (u>=0).

The Gaussian series converge normally on the right half-plane.
For each fixed slope k>=0 SHOC proved

    G(k)=limsup_(r->infinity) log^+|F(r(1+i k))|/r
        =max(0,sup_mu(k d-c)),
    k_*=inf_(d>0)c/d,       inf(empty)=infinity.             (1)

A finite k_* is attained and exceeds T-1/(4T) under the
inherited height. RH iff G is identically zero, or k_*=infinity.
On any fixed vertical line Re z=t>0, SHPC/SHOC proved

    limsup_(y->infinity) log^+|F(t+iy)|/y=sup |d|=d_* .      (2)

No new assertion about actual unknown zero coordinates is made.

## SHAR-1. Exact reconstruction from intrinsic angular curvature

Include a baseline line (c,d)=(0,0) in the envelope (1).
It is a reference, not a source mark. On every compact k
interval the envelope is a maximum of finitely many affine
lines: k d-c tends uniformly to -infinity as c increases.
Thus G is continuous, convex and piecewise affine locally.
Its distributional second derivative K=G'' on (0,infinity)
is a nonnegative locally finite atomic measure. At a knot a,
its mass J_a=G'_+(a)-G'_-(a)>0. For an active tie, the left
and right derivatives are the minimum and maximum slopes
d of the active lines, respectively, by comparing the finite
lines at a plus or minus a small increment.

G and its right derivative vanish near zero. Integrating the
finite piecewise affine envelope on [0,k] yields

    G(k)=sum_(a<=k) J_a (k-a),
    D(k)=G'_+(k)=sum_(a<=k) J_a,
    B(k)=k D(k)-G(k)=sum_(a<=k) a J_a.                        (3)

The last equality is the first moment of angular curvature.
On every positive segment (G>0), or at its right endpoint
with the right derivative, the chosen supporting line is
a genuine mark mu=B+iD. Distinct marks cannot share that
affine line. Hence the folded zero represented by this
exposed line is recovered exactly from the accumulated
curvature alone:

    gamma²=(B+sqrt(B²+D²))/2,
    delta=-D/(2 gamma).                                     (4)

Conjugacy recovers the reflected mark. The baseline
portion gives no zero. At a knot, intermediate tied lines
may be active only at that point; lines strictly below the
envelope are not recovered by (3).

The exact recursive update when a knot is crossed is

    D_new=D_old+J_a,   B_new=B_old+a J_a.                      (5)

This is a scalar angular curvature representation of
recognition changes (not a claimed EMK tensor identity).
If there is any nonreal mark, the first knot is precisely
k_* and its jump J_*=max{d:k_*d=c}. Its selected folded
mark is c=k_*J_*, d=J_*. In particular a finite k_* would
force, using the inherited verified height,

    k_* J_* > T²-1/4.                                       (6)

This prohibits an arbitrarily weak first curvature atom
at a FIXED bounded critical slope: for any k_*<=K0 its
jump exceeds (T²-1/4)/K0. It does not bound k_* above.

There is also an explicit unconditional finite-angle bound.
For an active nonbaseline mark at k>0,
c<=k d<k gamma and c=gamma²-delta²>gamma²-1/4. Hence
gamma<(k+sqrt(k²+1))/2 = L(k), d<L(k). Thus

    0<=K((0,k])=D(k)<=L(k),
    0<=integral_(0,k] a dK(a)=B(k)<=k L(k).                  (7)

If the baseline is chosen D=B=0. Every contributing mark
for 0<=k<=K0 has c<=K0 L(K0); the finite source-prefix
bound from sum nu/(1+c)<32 gives fewer than
32(1+K0 L(K0)) such marks counting multiplicity.
The number of positive jumps on that interval cannot exceed
the number of these marks. Equations (3)–(7) are exact
geometric consequences, not evidence that the curvature
measure is zero.

## SHAR-2. Actual prime discrepancy: an exact angular transition profile

Define the directly arithmetic quantity Q(z)=-F(z)/(2 sqrt(pi z))
with principal square root. From SHPC's exact prime–Gamma
heat identity and SHOC's renormalization, for every fixed k
and every bounded real shift u, uniformly as v->infinity,

    Q(v(1+i k)+i u)=H(v(1+i k)+i u)+O_(k,u_bound)(v^(-1/2)),

where H(z)=sum nu exp(-z mu). Indeed |F-E|<=5|z|/Re z+20,
the Gamma/pole remainder in SHPC is bounded, and |z|>=v.
This connects only the genuine arithmetic F to the frozen source.

At any fixed k, define the positive real quantity

    M_R(k,u)=(1/R) integral_R^(2R)
       exp(-2G(k)v) [1+|Q(v(1+i k)+i u)|²] dv.

The constant 1 is an explicitly chosen positive reference.
The unknown G is the exact indicator (1), not an empirical fit.
Then

    M_k(u)=lim_(R->infinity) M_R(k,u)
      = 1_(G(k)=0) + sum_(k d-c=G(k)) nu² exp(2u d).        (8)

Proof: writing beta=d+k c, the active terms of
exp(-G(k)v) H are nu exp(-i beta v) exp(u d-i u c).
All inactive terms have a strictly positive gap from G;
bounded c-prefixes are finite, and the tail is uniformly
exponentially small for u in compact intervals by absolute
convergence at v=1 with the extra exp(|u||d|) weight.
For the finite active terms, distinct beta follow from
invertibility of (c,d)->(c-kd,d+kc), and
|(1/R) integral_R^(2R) exp(i(delta beta)v)dv|
<=2/(R |delta beta|) for distinct terms. Thus the
cross terms vanish and the diagonal squares give (8).
If no genuine mark is active, the normalized heat tends
to zero. The normalized arithmetic error is O(v^-1/2)
uniformly on compact u, and the normalized H is bounded
there, so the average squared arithmetic error difference
tends to zero (indeed O(R^-1/2)). The constant reference
averages to 1 if G=0 and to 0 otherwise.

For k<k_*, (8) is exactly 1. For k=k_* finite G=0 and
at least one active positive d exists, so M is a finite
positive exponential sum with a reference at d=0.
For k>k_* only the active mark terms remain. For k=k_*
neither normalization by an unknown positive G nor
knowledge of individual zeros is needed.

At a given k, distinct genuine active marks have different
d, because c=k d-G. Hence the exact profile identifies
all tied marks and multiplicities (including those not
exposed on adjacent segments). For example successively
take the largest exponent as lim_(u->infinity) log M/(2u),
its coefficient as the limit after dividing out the
exponential, then subtract it and repeat. All coefficients
are positive integer squares except the declared baseline.
This proof of finite identification uses the exact function,
not samples at finite u or a numerical extrapolation.

## SHAR-3. Positive finite-shift curvature and obstruction

For h>0 define the exact completed rotation defect

    J(k,h)=M_k(h) M_k(-h)-M_k(0)².

Writing M_k(u)=sum_j b_j exp(2u d_j), where b_j>0
(the reference has d=0,b=1), gives the identity

    J(k,h)=sum_(i<j) b_i b_j
       [exp(2h(d_i-d_j))+exp(-2h(d_i-d_j))-2]
       >=4 h² sum_(i<j) b_i b_j(d_i-d_j)².                  (9)

This uses the even exponential series with positive
coefficients; equality to zero holds iff the profile has
a single slope. In particular at the finite first
threshold the baseline and the maximal active slope give

    J(k_*,h)>=4 h² J_*²
             >4 h² (T²-1/4)^2/k_*²                         (10)

with the inherited height; the first inequality is
height-independent. Below it J=0. Therefore RH iff
J(k,h)=0 for EVERY finite k>=0 at any fixed h>0.
Unlike testing a solo dominant mark above the threshold,
the baseline at the first threshold ensures it is visible.

We have derived positivity and a quantitative lower bound
of the defect if a finite threshold exists, NOT its absence.
A geometric move preserving the frozen mark set would
preserve its positive curvature atom rather than remove it.
Thus the attempt to infer zero displacement solely from
recursive rotation/recognition invariance fails at the
nonzero curvature possibility. No smoothness in k of the
completed limit can be inferred from smooth finite-R data.

## SHAR-4. Actual prime rotation cocycle is not an isometry

For real h with Re z>0 define

    K(z,h)=1/(4z)-1/[4(z+i h)].
    w_p(z+i h)=w_p(z) exp[K(z,h) log(p)^2],
    K(z,h+j)=K(z,h)+K(z+i h,j).                              (11)

This follows algebraically, and shows exact prime-label
preservation under successive shifts, including the inverse
shift. However at real t>0 and real h nonzero,

    K(t,h)+K(t,-h)=h²/[2t(t²+h²)]>0.

Thus |w_p(t+i h)|²/|w_p(t)|²
=exp[h² log(p)^2/(2t(t²+h²))]>1 for EVERY prime p.
Inverse composition of shifts is not the same as combining
two simultaneous opposite observations. No unit-modulus
transport of each prime coefficient should be postulated.
The non-isometric factor arises from the given Gaussian
dynamics, not from a new assumption.

## SHAR-5. Exact actual-prime squared-energy estimate

On z=t+iy with t>0 set a=t/(2|z|²).
All identities here use actual primes. Their squared diagonal
mass is

    D_t(y)=sum_p |w_p(z)|²
          =integral_0^infinity u exp(-a u²) dA(u).

Write A(u)=u+B(u), |B|<=5 by SHOC. Stieltjes integration
by parts with f(u)=u exp(-a u²), f(0)=0, f(infinity)=0,
gives

    D_t(y)=1/(2a)-integral_0^infinity B(u) f'(u)du,
    |D_t(y)-1/(2a)|<=10/sqrt(2ae)
                      <=10 |z|/sqrt(t).                     (12)

The integrand increases to its unique maximum
1/sqrt(2ae) then decreases, so its total variation is
twice that maximum. Thus, in particular,

    D_t(y)=(t²+y²)/t+O(sqrt(t²+y²)/sqrt t).

This explicit diagonal polynomial energy is compatible
with SHPC's exponential absolute mass and possible
coherent cross terms. For each integer M>=0 the sum
over prime pairs |p-q|<=M of |w_p conjugate(w_q)|
is at most (2M+1)D_t(y). Extend w_n=0 to nonprimes
and use Cauchy–Schwarz on each integer shift. Thus even
any additive-band width M(y) with log(1+M(y))=o(y)
contributes only subexponential energy on the vertical
line, without the prime pair conjecture.

For the actual F, put V=C-sqrt(pi z)/2 and
X=2 Re sum_(p<q) w_p conjugate(w_q)
  -2 Re(P_1 conjugate(V))+|V|². Then |F|²=D_t+X exactly,
by absolute convergence at each z. Removing any such
short-range pair terms does not change the remaining
positive-part exponential growth rate, which is 2d_* by
(2), (12), and the polynomial/subexponential perturbation
bound in both directions. For clarity use log^+(X_+)
with X_+=max(X,0). If a rate is zero this statement
does not assert that the actual signed X is nonnegative
or tends to zero. It pinpoints the still unresolved
long-range correlations and continuous-density cross term.

## SHAR-6. Almost-every actual-prime phase rotation has polynomial growth

This is a separate auxiliary observation parameter theta,
not a change of the original RH source:

    P_theta(t+iy)=sum_p w_p(t+iy) exp(i p theta),
                    0<=theta<2pi.

It uses the same actual prime labels and coefficients.
Normalized angular integration (dtheta/2pi) and Fourier
orthogonality give the EXACT identity

    integral |P_theta(z)|² dtheta/(2pi)=D_t(y).               (13)

Absolute uniform convergence on compact y sets justifies
termwise products and integration. This phase rotation
is an isometry only after integration in theta.
The original P_1(z) is P_theta at theta=0.

We now prove a deterministic almost-everywhere theorem
with theta fixed for the whole vertical trajectory.
Differentiate in y, justified by locally uniform Gaussian
decay even with additional log(p)^2 factors.
The squared angular L2 mass of the derivative is

    integral |partial_y P_theta|² dtheta/(2pi)
      =1/(16|z|^4) integral_0^infinity u^5 exp(-a u²)dA(u)
      <=[a^(-3)+160 a^(-5/2)]/(16|z|^4).                    (14)

Indeed the continuous integral is a^(-3), by the substitution
v=a u², and the total variation of u^5 exp(-a u²) is
2(5/(2ae))^(5/2)<=32 a^(-5/2); multiply by |B|<=5.
Both (12) and (14) are O_t(1+y²) for fixed t.

For any continuously differentiable f on an interval
[n,n+1], choose a point with |f|² at most its integral
mean and apply the fundamental theorem of calculus and
Cauchy–Schwarz. It follows that
sup |f|² <=2 integral_n^(n+1)(|f|²+|f'|²)dy.
Apply to P_theta and integrate theta using (12)–(14):

    integral sup_(n<=y<=n+1)|P_theta|² dtheta/(2pi)
           <= C_t (1+n²).

For any epsilon>0 and n>=1 the normalized measure of
angles with that supremum > n^(3/2+epsilon) is
<= C'_t n^(-1-2epsilon). These measures are summable;
by the union bound on tails their limsup has measure zero.
Intersect the full-measure sets for epsilon=1/m, m>=1.
Consequently for each fixed t>0 and almost every single
theta, for every epsilon>0,

    |P_theta(t+iy)|=O_(theta,t,epsilon)((1+y)^(3/2+epsilon))
                   as y->+infinity.                        (15)

SHPC gives C(t+iy)=2 sqrt(pi z)exp(z/4)-R(z),
|R|<=2; hence subtracting C and adding sqrt(pi z)/2
does not change this polynomial upper bound.
No unproved zero estimate, probability model for primes,
or independence assumption was used. The proof is genuinely
over the entire continuous y trajectory, not just samples.

This is not RH: theta=0 is a prescribed angle which can
belong to a measure-zero exceptional set. The averaging
parameter introduces a different phase-weighted prime
sum for theta!=0, not a representation proven equivalent
to the original. Finite-y continuity in theta does not give
uniform-in-y continuity. Claiming (15) at theta=0 would be
an unjustified exchange of observer averaging and a
source-specific infinite limit.

## SHAR-7. Negative controls and exact Python checks

Angular control: take a real mark and artificial conjugate
marks c=T²+1,d=1/2 and c'=c+1,d'=1/2. The first threshold
is 2c and the dominated pair does not affect curvature.
Two active slopes can be checked by adding a pair
(c'',d'')=(2c,1) with the same threshold. At that tie the
right slope is 1, the first curvature moment is 2c,
and the middle slope 1/2 is visible in (8) although absent
from the open-interval envelopes. This deck obeys the
strip/height bounds but is not the actual prime source.
With x=exp(h)>1, the reference and these two unit mark
terms give M(h)=1+x+x², M(-h)=1+x^-1+x^-2.
The determinant is strictly positive (exact rational
certificate at x=2). The same construction shows why
local zero curvature below the threshold cannot propagate
to all angles purely from the frozen geometric constraints.

Rotation control: for integers m>=1 let N=4^m,
f_m(theta)=2^(-m) sum_(j=1)^N exp(i j theta).
Fourier orthogonality gives integrated squared mass 1,
while f_m(0)=2^m. For theta not zero modulo 2pi the
geometric sum gives |f_m(theta)|<=2^(1-m)/|1-exp(i theta)|,
which tends to zero. Thus even uniform bounded L2 and
pointwise decay almost everywhere do not imply a
subexponential bound at a specified angle. This finite
Fourier family is a logical control, not actual zeta data.

The Python verifier uses pinned SHOC/SHPC outward integer
and rational interval routines to compute actual diagonal
energy and derivative energy at rational t,y with independent
prime cutoffs; actual complex prime coefficients and their
successive rotation cocycle with exact rational parameters;
a finite artificial deck's exact curvature moment and
transition determinant; and the exact Fourier concentration
control. The analytic full-sum tail and estimation arguments
are given above. Finite computations do not determine actual
G, k_*, or the exceptional set. RH OPEN.

## SHAR-8. Exact remaining gate

There are now two complementary reductions:
(1) any finite first angular threshold forces a positive
curvature atom whose mass reconstructs a genuine folded
mark and whose arithmetic transition defect is positive;
(2) actual prime diagonal energy and subexponential
additive-band energy cannot produce the remaining growth,
and polynomial cancellation holds for almost every
auxiliary phase rotation. The missing theorem must either
exclude the finite first curvature atom for the ACTUAL
prime discrepancy, or prove the rotation cancellation at
the distinguished angle theta=0 (or bound the equivalent
long-range and density-transport residual). Neither follows
from rotational closure alone or from (15). We do not claim
the almost-everywhere result establishes RH; no new axiom
is used and no frozen proof or dynamic-cut definition altered.

Python 3.12.16 normal and optimized replay receipts agree byte for byte:
171 explicit checks (76 arithmetic/control checks and 95 pinned log-unit
interval-domain checks). Remote CI was not run.
