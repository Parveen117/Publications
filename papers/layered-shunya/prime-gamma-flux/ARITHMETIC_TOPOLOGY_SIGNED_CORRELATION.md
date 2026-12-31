# ATC-T1–6 — Arithmetic topology × signed prime transport

29 December 2026 IST. Source-pinned continuation, not an RH proof.

- RH13: [arithmetic index-to-trace theorem](https://github.com/Parveen117/RH-project/blob/7177d9c78b1cad7ff9284b9618d14391cb5d645e/docs/ARITHMETIC_INDEX_TRACE.md).
- SRE: [signed Euler complement](https://github.com/Parveen117/Publications/blob/752dd5883d50a50bb1fd8399b8cd7c0e20078a81/papers/layered-shunya/prime-gamma-flux/SHUNYA_COMPLEMENTARY_RESIDUE_ELIMINATION.md), PR #384.
- SCI: [constructive inverse / inner factor](SHUNYA_CONSTRUCTIVE_INVERSE.md).

The objective is an actual signed arithmetic cancellation, not a positive
independent-cut model (ruled out by SRE). The proof below establishes an exact
two-channel correlation, a zero global centered moment, and an exact
reconstruction formula reducing the unresolved strip to one signed
topology tail. It does not claim the limiting inner residue is zero.

## ATC-T1. Multiplicative two-cut correlation on the actual source

Use I(1)=-1 and RH13's relative Hodge index I(n)=-mu(n) for n>1.
Write j(n)=1, delta(n)=1 at n=1 and zero otherwise, L(n)=log n,
and '*' for Dirichlet convolution. Let Lambda be the actual von Mangoldt
function, not a model prime distribution. RH13 gives

    I*j = -delta,     Lambda = (I L)*j,

where juxtaposition I L is pointwise multiplication. Hence associativity
and commutativity, involving only finite divisor sums, give

    (I*Lambda)(m) = -(I L)(m).                         (1)

This is the signed convolution of the arithmetic topology index with
actual prime-power transport. It includes every prime power, even though
I vanishes on nonsquarefree numbers. It is an exact arithmetic identity:
not a decorrelation assumption, and not an estimate for additive prime
pairs.

In logarithmic coordinates, let U=sum I(n)/n delta_(log n),
V=sum 1/n delta_(log n), and P=sum Lambda(n)/n delta_(log n).
These locally finite signed or positive measures on [0,infty) obey

    U*V=-delta_0,     P=(t U)*V,     U*P=-t U,         (2)

now with ordinary causal additive convolution of measures. Multiplication
by t in (2) is a logarithmic weight, not a differential operator.
Every compact interval involves a finite sum and no limit exchange.

## ATC-T2. Exact all-cut centered prime/topology conservation law

Write gamma for the Euler–Mascheroni constant; use the SRE primitive
M(t)=sum_(n<=exp(t)) Lambda(n)/n-t, and define

    C(t)=M(t)+gamma,
    F(t)=sum_(d<=exp(t)) I(d)/d,
    R(t)=integral_0^t C(v) F(t-v) dv.

Then for EVERY real t>=0,

    R(t)=integral_0^t (gamma-u) F(u)du.                (3)

Proof with no analytic continuation. Put a_d=log d. Expand the left
side directly as two finite sums:

    R(t) =
      sum_(dn<=exp(t)) I(d)Lambda(n)/(dn) (t-a_d-a_n)
      + sum_(d<=exp(t)) I(d)/d
           [gamma(t-a_d) - (t-a_d)^2/2].

By (1), the double sum equals
-sum_(m<=exp(t)) I(m)/m a_m(t-a_m).
Combining the two terms gives

    R(t) = sum_(d<=exp(t)) I(d)/d
               [gamma(t-a_d) - (t^2-a_d^2)/2],

which is exactly the right side of (3) by expanding F. The endpoints
where exp(t) is an integer are included (the newly included terms
have zero integration length). The proof works with any real gamma at
this finite stage. R is continuous and locally absolutely continuous;
R'(t)=(gamma-t)F(t) almost everywhere. This does not say C(t)=0:
the actual prime steps remain, and R(t)=t^2/2-gamma*t for 0<t<log 2.

## ATC-T3. Unconditional exact zero of the integrated centered correlation

The following analytic input is classical, not supplied by RH13:
for the Mertens sum, sum_(n<=x) mu(n)=O_A(x/(log x)^A) for every A,
and under RH this sum is O_epsilon(x^(1/2+epsilon)) for every epsilon>0.
See [Kühn, Robles and Roy, pp. 1–2, citing Ivić §12 and Titchmarsh §14.26](https://webpages.charlotte.edu/aroy15/image/krr-class.pdf#page=2).
The unconditional bound is much weaker than the RH estimate.

Set J(x)=sum_(n<=x) I(n). Partial summation yields, for x>=1,

    F(log x)=J(x)/x+integral_1^x J(y)/y^2 dy.

The all-log bound ensures a limit. For w>0, absolute convergence
and the reciprocal Euler series give

    Fhat(w)=integral_0^infty e^(-wt) F(t)dt
           = -1/[w zeta(1+w)].

The Abel limit w Fhat(w)->0 as w->0+ identifies the limit of F as
zero (split the Laplace average at any fixed t). Therefore

    F(log x)=J(x)/x-integral_x^infty J(y)/y^2 dy,
    F(t)=O_A((1+t)^(-A)) for every A>0.               (4)

This makes all polynomially weighted integrals of F finite, and allows
differentiating Fhat at w=0 from the right. With H(w)=w zeta(1+w),
H(0)=1, H'(0)=gamma, Fhat=-1/H,

    integral_0^infty F(u)du = -1,
    integral_0^infty u F(u)du = -gamma.

Subtracting gives an exact signed zero:

    integral_0^infty (u-gamma) F(u)du = 0.            (5)

In fact (3) becomes

    R(t)=integral_t^infty (u-gamma) F(u)du.           (6)

Consequently R(t)->0 with every fixed power rate in t. This is a
global cancellation of the actual topology/prime correlation, with
the anchor and every prime power retained. The centered moment is
not the nonnegative SCI inner-factor defect: signed cancellation at
this one anchor cannot establish zero at every spectral point.

## ATC-T4. Exact correlation reconstruction and obstruction multiplicity

For Re w>0, put Rhat(w)=Laplace(R)(w). Equation (3) is equivalently

    w Rhat(w)=Fhat'(w)+gamma Fhat(w).
    Rhat(w)=Chat(w) Fhat(w).

Here Chat is the Laplace transform of SRE's C. The first identity
follows by Laplace transform of R', since R(0)=0. The second is
the convolution theorem (absolute integrability under positive tilt).
Solving the first-order linear equation using Fhat(0)=-1 gives

    Fhat(w)=e^(-gamma w)
       [-1+integral_0^w v e^(gamma v) Rhat(v)dv].     (7)

The integral is initially along the straight segment, including the
continuous limit at 0. This reconstructs the full reciprocal source
from the single centered actual correlation, without a choice of
nonconstant multiplier or an assumption of positivity.

Analytically, H(w) is holomorphic in Re w>-1/2 and Fhat=-1/H in the
right half-plane; the latter is meromorphic in the larger half-plane.
At a hypothetical zero rho of zeta with Re rho>1/2 and multiplicity k,
w0=rho-1 is nonzero. Fhat has a pole of order k there; differentiation
creates a nonzero leading pole of order k+1. The term gamma Fhat
cannot cancel it; division by w0 does not change its order. Hence
the meromorphic continuation of Rhat has a pole of order k+1 at w0.
There is no hidden cancellation of an off-line zero in the coupled
channel. This is an obstruction diagnostic, not a discovery of a zero.

## ATC-T5. Critical-strip criterion and equivalence, not an assumed estimate

The following bound on the ACTUAL arithmetic correlation is sufficient:

    for every 0<eta<1/2,
    |R(t)| <= K_eta exp[-(1/2-eta)t]   (t>=0).       (8)

If (8) holds, the Laplace integral for Rhat is normally convergent on
Re w>-1/2 (choose eta for each compact subset). The right side of
(7) then defines holomorphic E(w) throughout this simply connected
half-plane; integrals are path independent. E=Fhat for Re w>0.
By the identity theorem H E=-1 throughout. Thus H never vanishes
there, so zeta has no nontrivial zero with Re s>1/2. The classical
functional equation reflects any nontrivial left-half zero to the
right. Therefore RH follows and, by SRE/SCI's identification of B
with interior Blaschke mass and no singular inner factor, the actual
complementary defect B and e^(2B)-1 are exactly zero.

Conversely, assuming RH, the classical conditional Mertens bound
in T3 and partial summation in (4) imply

    F(t)=O_epsilon(exp[-(1/2-epsilon)t])

for 0<epsilon<1/2. In (6), choose epsilon<eta; the extra linear
weight and integration tail are absorbed by exp[(eta-epsilon)t].
This gives (8). Thus (8) is RH-equivalent, not a weaker solved gate.
An equivalent block target is

    sup_(0<=h<=1) |integral_t^(t+h) (u-gamma)F(u)du|
                 = O_eta(exp[-(1/2-eta)t])          (9)

for every eta. Necessity follows by subtracting R(t)-R(t+h).
Sufficiency follows by summing consecutive unit blocks in (6) and
the geometric series. No inter-block signs are assumed. This
specifies the exact arithmetic estimate required on *all* cuts,
including interior positions, not just a finite sampled prefix.

## ATC-T6. Failure of the moment-only mechanism and certificate scope

Even rapid polynomial decay plus the two exact anchor moments cannot
give (8) abstractly. Consider the non-arithmetic signed perturbation

    g(t)=exp(-a t)[1-2a t+(a^2 t^2)/2], a=1/4.

The elementary factorial integrals give integral g=integral t g=0.
All polynomial moments exist. The perturbation changes the weighted
tail (6) by exp(-a t) times a polynomial of degree three with nonzero
leading coefficient a/2. This follows from integrating the cubic
(t-gamma)[1-2a t+a^2 t^2/2] against exp(-a t) by parts; no lower
coefficient, including gamma, changes the leading term. Consequently
it fails (8), e.g. eta=1/8. This synthetic control does NOT satisfy
the actual Euler topology identity and is not an RH counterexample;
it rules out deriving (8) from only the anchor moments and all-log
decay. Any successful proof must use stronger global arithmetic
information than those facts.

The Python replay independently generates the topology index by
divisor-incidence recurrence (no precomputed Möbius sequence), generates
prime powers by trial primality/factorization, and tests (1), the
independent trace reconstruction, finite-cut polynomial (3), and
mutation/anchor controls. It uses rational coefficients in formal
variables log(p), gamma and t; substituting real logarithms preserves
each exact equality. No floating cancellation, zero-height scan,
or finite-to-infinite extrapolation. The analytic proofs in T3–T5,
including use of classical estimates, are not asserted by the replay.

Replay: `python -B verify_arithmetic_topology_correlation.py --check`.

**Ledger:** T1–T4 exact unconditional identities (analytic input T3
classical); T5 equivalence conditional, estimate (8)/(9) unresolved;
T6 negative mechanism control. No actual complementary-inner
elimination, RH proof, independent new zero verification, or
unconditional square-root cancellation claimed.
