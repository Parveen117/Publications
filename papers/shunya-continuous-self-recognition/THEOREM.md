# Śūnya Continuous Self-Recognition (SCSR-1–8): phase flow and cut curvature

31 December 2026 IST. Additive continuation of
[PR #435](https://github.com/Monty-Dabas/Publications/pull/435),
pinned head `961a18ddb4570781ad47889315381f212a3d1e5e`.
RH remains OPEN; no new foundational assumption.

**Result.** The existing integer Lambda powers admit an explicit continuous
phase-only rotation with conserved norm, exact reflection defect and an
exact anchor-phase velocity. The actual prime–Gamma product gives a
continuous twisted two-power fold whose phase profile satisfies a
distributional harmonic equation with positive cut impulses. Reflection
cancels the smooth line response exactly; the remaining *nonnegative*
profile is localized in an explicitly bounded phase zone and integrates
to the actual mixed variance. Its curvature measures the displaced cuts,
and its support endpoint recovers the largest phase. We give an exact
equivalence to RH, not the conclusion RH. In particular, lossless
rotation, signed complementary cancellation, and arbitrarily close
recurrences do not require the displaced cut impulses to vanish.

## 0. Fixed actual source

Keep [SMMC](../shunya-mixed-moment-cancellation/THEOREM.md),
[SREX](../shunya-relational-exactness/THEOREM.md),
[SEG](../shunya-emergent-geometry/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md) and their prerequisites
frozen. For a>=3249/4 take the actual marked source

    mu=(gamma-i delta)^2,  u=a/(a+mu)=r exp(i theta),
    q(a)=Xcal'(a)/Xcal(a)>0,  Xcal((s-1/2)^2)=xi(s),
    S_k=sum nu u^k=a q(a)c_(k-1),   R_k=sum nu r^k,
    V_(a,n)=sum nu (Im u^n)^2/(a q(a)),
    R_(2n)-S_(2n)=2 a q(a)V_(a,n).

Here each distinct mu has multiplicity nu>=1, its conjugate has
the same nu, r<1 and Re u>0. The sums of nu r are finite, with
u accumulating only at zero. The phase theta is the principal
argument in (-pi/2,pi/2), so no unwrapping assumption is used.
For every hypothetical nonreal mu the inherited verified height
T=3*10^12 gives gamma>T and

    |theta|=|arg(a+mu)|<1/gamma<1/T,
    r<=a/gamma²,    |Im u|<=a/gamma³,
    sum_(gamma>T) nu gamma^(-p)<=B_p
       :=p T^(1-p)[30/(p-1)+1/(p-1)^2], p>1.

The angle bound follows from |Im mu|=2 gamma|delta|<gamma,
a+Re mu>=gamma² and arctan x<=x. These estimates also hold at
the frozen archived anchors (s=29,31). Real atoms have theta=0.
Use exactly the inherited actual zero count and verified height,
not a newly asserted RH height or a phase distribution model.

The integer marked products are

    P_(a,m)(z)=prod_mu (1-z u^m)^nu
    P_(a,1)(z)=Xcal(a(1-z))/Xcal(a),
    P_(a,m)(z^m)=prod_(omega^m=1)P_(a,1)(omega z).

For s>1 the source log derivative is exactly

    2(s-1/2)q((s-1/2)^2)
      =1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
         - sum_prime p sum_(j>=1) (log p) p^(-js).

Thus the holomorphic baseline S_k is an actual prime–Gamma
derivative, not a fitted spectral measure. The global folded
product is its unique analytic continuation, not an additional
hypothesis. All new phase variables are dimensionless mathematical
coordinates, not physical time, electromagnetic fields or Om
as an assumed physical law.

## SCSR-1. Explicit continuous phase recognition and preserved identity

Fix any integer n>=1 and anchor a. On the complex sequence space
indexed by distinct marked atoms with counting norm, define

    x_mu=sqrt(nu) r^n,   Theta=diag(theta_mu),
    U(t)=diag(exp(i t theta_mu)),   X(t)=U(t)x.

This construction is a phase-only continuation of the integer
Lambda powers: X(n)_mu=sqrt(nu) u^n. It is not the full nonunitary
power flow u^t, and is not claimed to be the unique continuous
interpolation from discrete layers. Its particular generator is
determined by the actual principal arguments. Since sum nu r^(2n)
is finite and Theta is bounded, all following differentiations in
the norm converge. For real t,s,

    U(t+s)=U(t)U(s), U(t)^*U(t)=I,
    X'(t)=i Theta X(t), X''(t)=-Theta² X(t),
    ||X(t)||²=R_(2n), ||X'(t)||²=sum nu r^(2n) theta².

Let J permute each mu with its conjugate (linear reflection).
Jx=x and J Theta J=-Theta; hence J U(t) J=U(-t),
J X(t)=X(-t). The balanced sum of signed imaginary components
vanishes absolutely at t=n by conjugation, but the squared
reflection displacement is exact:

    ||X(n)-J X(n)||²=4 sum nu (Im u^n)^2
                       =4 a q(a)V_(a,n).                 (1)

More generally set C(t)=sum nu r^(2n) cos(t theta).
This is a real even positive definite correlation:
sum_i,j conj(b_i)b_j C(t_j-t_i) is the squared norm of
sum_j b_j X(t_j). Norm conservation and positivity are derived
from the explicit phase lift, not imported for the complex
holomorphic weights w. Equation (1) equivalently gives
V_(a,n)=[C(0)-C(2n)]/(2a q(a)), with C(2n)=S_(2n).

All even derivatives of the rotation correlation at the
origin satisfy

    (-1)^j C^(2j)(0)=sum nu r^(2n) theta^(2j)>=0.

For j>=1 this is strictly positive if any off-real atom
exists. Thus this alternating derivative sign rule is UNCONDITIONAL,
including hypothetical nonreal sources. It must not be confused
with the all-order alternating anchor derivatives of G(a) in
SMMC-7, which give a different RH-equivalent criterion. The
rotation parameter and the arithmetic anchor parameter cannot
be identified merely because both have derivative signs.

For 0<|t|<=T, if X(t)=J X(t), then sin(t theta)=0 for every
atom; |t theta|<1 for all nonreal atoms, so none can exist.
Conversely under RH every theta=0, so X(t) is fixed for every t.
Likewise X(t)=x at any 0<|t|<=T forces RH. Thus exact short
cycle closure of these faithful phase records is equivalent to
RH; the group identity U(-t)U(t)=I is NOT that closure.
In particular conserved total identity does not require
individual phase velocities to vanish.

## SCSR-2. Approximate return and exact non-return are different

The phase lift is always recurrent in norm in the following
precise sense: for every tolerance eps>0 and M>0 some real
t>=M satisfies ||X(t)-x||<eps. This requires no RH.

Proof: choose a finite front whose remaining squared norm is
<eps²/16. Its return defect is bounded by 4 times this tail.
For integer L>=M, simultaneously approximate the finitely many
L theta_j/(2pi) modulo one. Divide the finite unit cube into
Q equal bins in each direction and apply the pigeonhole
principle to the first Q^d+1 multiples; two points in the
same bin give an integer h>=1 with all hL theta_j within
2pi/Q of multiples of 2pi. Set t=hL. The finite front defect
tends below eps²/4 for sufficiently large Q. Both parts
give the desired inequality. This works also when some
frequencies are rationally dependent or identically zero.

Consequently arbitrarily good return over arbitrarily large
recognition times is unconditional. A sequence of return
errors tending to zero does not determine V. A finite
synthetic example is the rotation of a nonreal conjugate pair
through its full period, even though its one-step V is positive.
No claim is made about a common exact return at a large time
for the actual source. Two nonzero exactly returning times
with irrational ratio would force every theta to vanish, since
t_1 theta and t_2 theta would both be integer multiples of 2pi.

## SCSR-3. Anchor dynamics: exact phase velocity and retained mark

Distinguish t (phase drive) from tau=log a (actual anchor motion).
Writing mu=c+id, the actual transport is dot u=u(1-u)
(dot is d/d tau). Divide by u and separate real and imaginary:

    dot r=r(1-r cos theta),    dot theta=-Im u=-r sin theta,
    a dot theta/r²=d=Im mu.                              (2)

The last equality follows directly from u=a/(a+c+id).
It is invariant under anchor motion, and reflection negates it.
For any finite anchor, zero of dot theta for every atom is
equivalent to every theta=0. In particular

    sum nu (dot theta)^2 = a q(a)V_(a,1).                 (3)

The actual dynamics tends to theta=0 for each fixed atom as
a->infinity, but the scaled velocity mark in (2) stays unchanged.
This is a dynamical zero-limit that need NOT kill the mark.

The total phase magnitude F(a)=sum nu theta(a)^2 is finite:
F<=B_2 by the verified-height bound. Differentiation locally
in a is justified by the summable bounds |theta|<=1/gamma
and |dot theta|<=a/gamma³ on the contributing tail.
Then

    -(1/2)partial_tau F = sum nu theta Im u
                         >= sum nu (Im u)^2 >=0.

Here theta and Im u have the same sign, and |Im u|<=|theta|
because r<1. Dominated convergence gives F(a)->0 as
a->infinity. Integration yields the unconditional action bound

    0<=int_a^infinity q(b)V_(b,1) db <= F(a)/2 <= B_2/2. (4)

The integrand is strictly positive at all finite admitted
anchors if any nonreal atom exists. Neither finite action nor
asymptotic phase stabilization implies zero action or (3)=0.

## SCSR-4. Actual continuously rotated fold: absolute recognition profile

For any integer k>=1 define from the ACTUAL entire product

    I_k(alpha) = (1/(2k)) int_0^infinity
         log|P_(a,2k)(exp(2i alpha) R^(2k))| R^(-k-1)dR,
    A_k(alpha)=(2k²/pi) I_k(alpha).

By the root-of-unity formula this integral uses only values
of Xcal at the rotated actual source arguments
a[1-omega exp(i alpha/k) R] with omega^(2k)=1.
There is no choice of arbitrary phase distribution. The
integral may cross singularities of the logarithm, which
are integrable, and includes R from zero to infinity.
Reapply the absolute-integration proof of SMMC-2 with
the phase 2k theta+2 alpha. The absolute per-atom
bound is unchanged (cosine bounded by one); summability
permits the termwise identity. The telescoping Fourier
series for |sin| in SMMC-4 now yields

    A_k(alpha)=sum nu r^k |sin(k theta+alpha)|.            (5)

The profile is pi-periodic, real, nonnegative and even
by reflection, globally Lipschitz with constant R_k.
The series converges uniformly (and has finite total mass).
No actual twisted integral has been numerically evaluated in
this work; (5) is an analytic identity. It is an exact
mathematical oscillation/cut response, not a physical
standing-wave equation derived from electromagnetism.

On the phase circle R/(pi Z), distributional differentiation
of |sin alpha| gives

    (d²/d alpha²+1)|sin alpha|=2 delta_0

because it solves f''+f=0 off 0 and the derivative jumps
from -1 to +1. Apply termwise in distributions to (5)
by uniform convergence and summability of masses:

    A_k''+A_k = 2 sum nu r^k delta_(-k theta mod pi).     (6)

The right side is a finite positive measure, including all
marked multiplicities (coincident positions ADD). It is the
exact cut curvature of this particular profile; not an
identified EMK tensor or stress-energy. The constituent
oscillator law is homogeneous between cuts, with a positive
impulse at each cut. Thus rotation and cut recognition
have a rigorous representation in the actual analytic source.

## SCSR-5. Isolating the displaced phase zone and its exact area

Use 1<=k<=T, so beta=k theta is in (-1,1) subset
(-pi/2,pi/2), with |beta|<b=k/T<=1 whenever nonreal.
Consider 0<=alpha<=pi/2. In a reflected pair, the
averaged response of |sin(alpha+beta)| and
|sin(alpha-beta)| is

    (|sin(alpha+beta)|+|sin(alpha-beta)|)/2
       =max(sin alpha cos beta, cos alpha |sin beta|).

This follows from (|A+B|+|A-B|)/2=max(|A|,|B|)
with both unsigned terms nonnegative. Since
S_k=sum nu r^k cos beta is real, subtract the actual
holomorphic self-recognition baseline:

    E_k(alpha)=A_k(alpha)-S_k sin alpha
      =sum_(|beta|>alpha) nu r^k sin(|beta|-alpha) >=0.   (7)

Every real atom has exactly ZERO contribution to E at
every alpha. Only off-real phases whose absolute value
exceeds the current phase tolerance contribute.
At alpha>=b the excess is identically zero, unconditionally.
This is a strict localization theorem, not a small signed
difference with cancellation between opposite residues.
For alpha>0 only finitely many marks can contribute
(|theta| tends to zero as gamma->infinity). E is continuous,
nonincreasing, strictly decreasing before the largest |beta|
if a nonreal mark exists. Indeed each term is nonincreasing
on its support, strictly decreasing there, and goes continuously
to zero; the maximal nonzero phase is attained because the
only possible accumulation of phases is zero.

Integrate (7) on 0<=alpha<=pi/2, by Tonelli:

    int_0^(pi/2) E_k(alpha) d alpha
       =sum nu r^k (1-cos beta)=R_k-S_k.                 (8)

For k=2n, 1<=n<=T/2, therefore

    V_(a,n) = (1/(2a q(a))) int_0^(k/T) E_k(alpha)d alpha. (9)

All the mixed variance is exactly the area of a narrow
nonnegative convergence zone; there is no line residue
left over. This is a new source-based representation,
distinct from simply comparing two holomorphic moments.
Equivalently use (5) in (7) for the actual twisted
fold plus the actual prime–Gamma baseline. At any fixed
narrow k, E_k(0)=0 iff no nonreal atom exists, and
E_k is identically zero iff RH. Any positive phase point
of E gives an off-line witness. No a priori lower bound on
a nonzero zone width or area is obtained.

## SCSR-6. Phase curvature, support and exact cancellation criterion

On the open half phase circle (0,pi/2), distributionally
differentiate (7). A single contribution sin(b0-alpha) for
alpha<b0, zero for alpha>=b0, has derivative jump +1 at b0,
and solves the homogeneous oscillator equation elsewhere.
Hence

    E_k''+E_k = sum_(beta!=0) nu r^k delta_|beta|.        (10)

This is locally finite and positive. At alpha=0, the
right/left derivative jump of the full profile A_k is
exactly 2 times the real-atom mass L_k=sum_(theta=0)nu r^k
in the narrow layer. For nonreal beta, the summand is
differentiable at zero; pass to one-sided derivatives by
dominated convergence with Lipschitz bound nu r^k, even
if nonreal beta accumulate at zero.
Also E_k'(0+)=-sum_nonreal nu r^k cos beta and
E_k(0)=sum_nonreal nu r^k |sin beta|.
One may recover R_k from the mean of A (integral over a
period is 2R_k), and reconstruct the nonreal phase
measure by (10), not just the aggregate variance.

If E_k is nonzero, its support radius is precisely
max_nonreal |k theta| in (0,k/T); it is zero under RH
(declare radius zero for the identically zero profile).
The homogeneous equation E''+E=0 throughout (0,pi/2)
would force E=0: distributional homogeneous ODE solutions
are smooth harmonic functions (or integrate the equation
twice and use ordinary ODE uniqueness), and E is exactly
zero on the nonempty terminal interval (k/T,pi/2).
But (10) shows that requiring this homogeneous equation
also rules out every nonzero cut impulse, which is just
the unresolved Riemann condition. It cannot be justified
by smooth unitary rotation or by the automatic symmetry
A_k(-alpha)=A_k(alpha).

A useful equivalent source test is

    (A_k''+A_k)=2R_k delta_0 on R/(pi Z)   iff RH,

for any one narrow k. The test asks for support solely at
the reflection seam, not merely a zero of the signed
first moment. Thus dynamic recognition and its curvature
do not erase a displaced cut by conservation alone.

## SCSR-7. Quantitative actual profile bounds and prime arithmetic

For k narrow, Eq. (7), sin x<=x and the inherited count give

    0<=E_k(alpha)<=E_k(0)<=k a^k B_(2k+1),
    0<=int E_k<= (k²/2) a^k B_(2k+2),
    0<=V_(a,n)<= k² a^(k-1) B_(2k+2)/(4q(a)), k=2n.    (11)

Indeed |beta|<= k/gamma, and 1-cos beta<=beta²/2.
The upper bound is only for a narrow layer; all real
contributions have vanished exactly in these estimates.
This yields a whole profile envelope from actual arithmetic,
not an evaluation of E_k from unknown zero ordinates.

The accompanying Python verifier fresh-executes the frozen
native prime–Gamma interval adapter at s=29,31, degree 7,
prime cutoff 1024, including its analytic omitted-prime
tail, retained pole and Gamma terms and outward rounding.
It checks independent prime enumeration, positive S_k
intervals at k=2,4,6,8 against the frozen 4096-cutoff
source intervals, and the rational constants in (4), (11).
It also verifies a relative upper envelope E_k(0)/S_k
using fresh S_k lower intervals. That is an actual source
evaluation of the smooth baseline, not an evaluation
of the unknown twisted integral or a numerical proof
of V=0. The profile identities and support arguments
are analytic and not certified by finitely many tests.

Synthetic exact rational negative controls use nonreal
conjugate pairs with rational unit phase rotations and
integer weights, so the phase/profile identities can be
checked without floating trigonometric estimates. They
display total norm preservation, exact full-cycle return,
opposite signed projections, an explicitly positive
off-line variance, localized nonzero excess and positive
cut impulses. Synthetic rational marked anchors also
check (2), including preservation of the scaled nonzero
velocity mark. These are not samples of actual zeros.

## SCSR-8. Closure attempt ledger

New exact results: continuous phase self-recognition and
recurrence, anchor phase energy, actual twisted fold
curvature, pointwise line-subtracted nonnegative profile,
its exact localized area and its cut-support law.
No new foundational assumption, no identification of
mathematical phase with physical time or electromagnetic
waves, no change to the frozen proofs.

The actual arithmetic determines S_k at the fresh anchors
and bounds the residual phase zone sharply. It has not
been shown that the twisted fold equals the pure line
profile at all alpha, or equivalently that there are
no positive displaced impulses in (10). Proving this
using actual prime–Gamma arithmetic (without assuming
the homogeneous equation or RH) is the exact remaining
obstruction. Preserving identity through change is an
exact principle in the constructed phase flow; it is
not the missing exclusion theorem. RH remains OPEN.
