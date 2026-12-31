# RRG-1–7 — Recursive recognition of the actual Riemann obstruction

30 December 2026 IST. Additive proof candidate, not a proof of RH. No new
foundational assumptions, zero-height verification, signed-source positivity,
or cancellation estimate. All operations below are explicit on the already
admitted actual arithmetic comparison carrier.

## Audit and source pins

Main snapshots: [Publications 1dae0fa](https://github.com/Monty-Dabas/Publications/commit/1dae0fa77171bd2f4536cfd466cb54bf1abdd378)
and [RKF 4da2777](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/commit/4da2777df88f968e47051b80e93780ffa60f6002).
Relevant 28–30 December sources inspected (not a whole-repository proof audit):

| Development | Retained result and boundary |
|---|---|
| [Layered Śūnya / LTN](../lambda-tower-necessity/THEOREM.md), merged #371 | Algebraic necessity and dimension of the actual cyclic tower; positive realization remains separate. |
| [SSFT](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md), #376 | Actual original source losslessly recovered; polynomial decoder cost does not bound its input rows; spectral reserve <9e-56 is not zero. |
| [ATC](../layered-shunya/prime-gamma-flux/ARITHMETIC_TOPOLOGY_SIGNED_CORRELATION.md), #385; [SAC](../layered-shunya/prime-gamma-flux/PRIME_SCALE_ATOMIC_CURVATURE.md), #386 | Signed prime convolution and atomic-tail decay; the cumulative critical observer remains uncontrolled. |
| [TPR](../layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md), #388 | Two independent real arithmetic seed paths remove auxiliary cutoff zeros, retaining the common inner factor J. Exact gap d²=1-exp(-2B). |
| [TDC](../layered-shunya/prime-gamma-flux/TWO_PATH_DIRECTIONAL_CURVATURE.md), #390; [RHS](../retained-head-strain/THEOREM.md), #392 | Common fixed-state atom equals multiplicity-faithful directional strain zero gate; signed pairing conservation does not imply positive conservation. |
| [PSM](../layered-shunya/prime-gamma-flux/PRIME_SIEVE_MEMORY.md), #393 | Exact complete-period correlations and minimum signed shell repairs; no all-depth critical-norm decay. |
| [Prime innovations](../prime-innovation/README.md), #394; [moving prime arithmetic](../moving-prime-arithmetic/README.md), #395 | Prime truncation decays, but full negativity is not zero; block increments have both signs. |
| [Prime winding](../prime-winding-geometry/THEOREM.md), #396; [actual zero bridge](../zero-winding-bridge/THEOREM.md), #397 | Unique reflection axis in the normalized prime winding representation; retained original zero-mode budgets remain nonnegative with unproved zero. |
| [Moving recognition gap](../layered-shunya/prime-gamma-flux/SHUNYA_RECOGNITION_GAP.md), #398; [native winding charge](../native-euler-winding-charge/THEOREM.md), #399 | Quantized adapted contour charge, invariant under finite prime transfers. Quantization does not prove vanishing on every actual off-line contour. |
| [SCE](../layered-shunya/shunya-change-equivalence/THEOREM.md), #404; [RCG](../cut-recognition-generated-change/THEOREM.md), #405 | Marked signed cut/change equivalence and additive orthogonal innovations; neither silently identifies a new operation with an old admissible quotient. |
| [EMK-G3](../emk-recognition-geometry/ACTUAL_DECK.md), #401 | Correct deck compensation and retained sheet; endpoint agreement alone is insufficient. |
| [ARG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/4da2777df88f968e47051b80e93780ffa60f6002/calculus/04-emk-connection/AUTONOMOUS_RECOGNITION_GEOMETRY.md), [CRF](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/4da2777df88f968e47051b80e93780ffa60f6002/calculus/04-emk-connection/COMPLEMENTARY_RECOGNITION_RETURNS.md), [IMC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/4da2777df88f968e47051b80e93780ffa60f6002/calculus/04-emk-connection/INTRINSIC_MEMORY_CALCULUS.md) | Typed missing block, complementary first returns and memory; rank and positive-realization contracts must survive application. |
| [TCM #400](https://github.com/Monty-Dabas/Publications/blob/3140f127eeb3caa5a19e95a8e59b53cf3bc4fb41/papers/layered-shunya/prime-gamma-flux/TWO_SIDED_CHANGE_AND_PRIME_MEMORY.md) (open) | Signed return and radial neutrality distinct; prime memory identity lacks arithmetic-to-radial cancellation. |
| [IRH #406](https://github.com/Monty-Dabas/Publications/blob/c49cc18e168a3de17c3ca28e579a1fd946e0c630/papers/intrinsic-recognition-horizon/THEOREM.md), [ORDC #407](https://github.com/Monty-Dabas/Publications/blob/f0a5716d78d15ab781eacee055ed09e8fb12a2a7/papers/observer-response-distinction/THEOREM.md) (open) | Actual positive absolute bank adds one direction per depth; apparent repetition need not be actual recurrence. |
| [JCR #408](https://github.com/Monty-Dabas/Publications/blob/7b83f249e9c6717b93f24c0febd99f2e01f67141/papers/joint-cut-recognition/THEOREM.md), [NPR #409](https://github.com/Monty-Dabas/Publications/blob/85ee8e462d5b2ee7e74ba03d4f3b8501f778d3bc/papers/native-phase-recognition/THEOREM.md) (open) | Two marked absolute labels recover conjugate modes, nine-moment seam criterion Theta=0 iff RH, but W_a Theta<10^-152 is only an upper bound. Actual cleared K trace class, not necessarily zero. |
| [ARD #410](https://github.com/Monty-Dabas/Publications/blob/9fa2680addd3da3c0cc0202b99919f8830a9b9f0/papers/layered-shunya/absolute-recognition-depth/THEOREM.md) (open) | Absolute monic and return defects have log h_N/(N log N)→−4; infinite rank and finite total response coexist. Signed RH gate unchanged. |
| [URRC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/d43015fb1453c971e403079a7e3115f55f9a8114/calculus/00-recognition-residue/UNIVERSAL_REPRESENTATION_CLOSURE.md), draft #12 | Canonical behavioral quotient for fixed lawful contexts; closure of a representation does not annul a residual. |
| [RROC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a91a5099de37325f79e037a24c03cae15ff2167a/calculus/00-recognition-residue/rroc/THEOREM.md), draft #22 | Typed recursive evaluation and exact quotient descent; new contexts can change the required quotient. |
| [SMRC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c3e4459c886f3bd489bc3e8f1a28b0f7a7c45fcf/calculus/00-recognition-residue/smrc/THEOREM.md), draft #23; [ROML](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/37f0d7976e7014b208566edd5a5aa4d3f02f1d80/calculus/00-recognition-residue/roml/THEOREM.md), draft #24 | Target innovation and learned observation algebra; finite rank caps are independently required. |

Drafts are source references, not assertions of merge or formal verification.
The TPR actual-source Hardy factorization and discrete converse are inherited
(the latter is the classical Báez-Duarte criterion). The following proofs
add a recursive-operation descent test, not a new positivity theorem. The
Hilbert projection, Neumann series, and finite jet interpolation are standard
mathematics. No claim of literature-wide priority.

## RRG-1. A lawful new object and its exact recursive closure

Use TPR's C=L²([1,infinity),dx/x²), complexified, extending every function
by zero below 1. Let e(x)=1, b=b_2(x)=floor(x) mod 2, M=M_b (pointwise
multiplication by b) and Dg(x)=g(x/2). M is an orthogonal projection,
D=2^(-1/2) S_(log 2), ||D||=1/sqrt(2). Define A=(I-M)D.
All are bounded constructed operators; M is not assumed to preserve any
arithmetic submodule.

The elementary exact identity e=b+A e holds on all x>=1: below 2 the
digit is one and D e=0; above 2, D e=1. Hence from u_0=0, set

    u_(n+1)=b+A u_n,    u_n=sum_(j<n) A^j b,
    e-u_n=A^n e.

By induction on the integer digits of floor(x), with N=2^n,

    u_n(x)=1 - 1_(N divides floor(x))     (x>=1).

Indeed for an odd floor(x) the new value is one, and for an even
floor(x)=2m the new value is the old value on floor(x/2)=m.
This derives a recursively generated recognition object from the original
base-2 source, not an independent constant injected as a seed. N=1 gives
u_0=0. The disjoint increments A^j b indicate exact 2-adic valuation j.
Thus the full-norm error, including every integer cell and the infinite
tail, is exactly

    E_N=||e-u_n||²=sum_(k>=1) 1/[Nk(Nk+1)].
    1/[N(N+1)] <= E_N <= zeta(2)/N² < 2/N².           (1)

The upper bound uses sum k^-2<2 by integral comparison. For any K>=1,
the finite sum through K is a lower bound and adding 1/(N² K) is an
outward upper bound, by sum_(k>K) k^-2 <=1/K. This is an unconditional
geometric full-critical-norm recovery in the enlarged operation family.
It says nothing yet about membership in the old linear source module.

## RRG-2. The exact source-preserving descent gate

Let V be the closed span of all S_a b_q, q=2,3, a>=0, precisely TPR-T4.
Write P=P_V, Q=I-P=P_W where W=V_2^perp intersect V_3^perp,
p=P e, q=Q e and d=||q||. Thus T V=J H², where T is TPR's unitary
Hardy transform and J is the actual common Riemann inner factor; imported
TPR gives d²=1-exp(-2B) and d=0 iff RH. D V⊆V and b∈V. This P is not
one of the distinct signed-Weil moment operators.

On the original quotient C/V, a bounded linear operator M descends iff
M V⊆V (test two representatives differing by any v∈V). This is precisely
RROC's quotient condition applied to the present source and target.
Equivalently the cross block Q M P vanishes. Since M is self-adjoint,
descent is equivalent to [P,M]=0.

If descent holds, A V⊆V, all u_n belong to V by induction, and (1) and
closedness give e∈V, hence RH. Conversely RH gives J constant, V=C and
descent holds. Therefore

    RH iff Q M P=0 iff [P,M]=0.                       (2)

Equally, RH iff u_n∈V for all n. The implication in this last statement
uses only closedness, not numerical rank closure. RRG-1 alone does NOT
prove any of these memberships. Recognition of a new operation as an
object does not make it a morphism of the old quotient.

## RRG-3. One fixed-state complementary block is sufficient

The full operator test (2) is stronger than necessary to state the proof
obligation. Define the actual single leakage

    ell=Q M D p,       C_Q=Q A|_(ran Q).

Project e=b+A e onto ran Q. Since Q b=0 and Q D p=0,

    (I-C_Q) q=-ell.
    q=-sum_(j>=0) C_Q^j ell.                          (3)

Proof: ||C_Q||<=||A||<=r=1/sqrt(2)<1, so the Neumann inverse exists on
the entire complementary space. The sign follows from A=(I-M)D.
In particular,

    (1-r)d <= ||ell|| <= (1+r)d;
    ||q+sum_(j<J) C_Q^j ell|| <= r^J d <= r^J.       (4)

This is a geometric recovery bound for the *retained defect*, not its
vanishing. In contrast to the nonuniform two-path alternating projections
of TPR-T5, this different recursion is strictly contractive on the full
carrier. Its forcing is not zero by definition. If kappa=||Q M P||, then
||ell||<=r kappa sqrt(1-d²). Consequently

    d² <= kappa²/[(sqrt(2)-1)²+kappa²].                (5)

No operator positivity of the signed source was used. For this pair of
orthogonal cuts the commutator [P,M] has off-diagonal blocks PMQ and
-QMP, and its operator norm is kappa. Thus (5) quantifies a native
complementary cross-block obstruction on the admitted positive comparison,
not Riemannian curvature nor an assumed universal positive Weil form.
The new exact fixed-state gate is

    ell=0 iff q=0 iff B=0 iff RH.                    (6)

In TDC notation q=P_W 1 and d² is its fixed-state resolvent/cusp limiting
atom. RHS/SSFT nonzero off-line strain gates are equivalent, not identified
termwise with ell. The signed source conservation identity is not a proof
of (6)'s left-hand side. A new actual arithmetic estimate of ell is needed.

The 30 December JCR-2/NPR-1 criterion supplies another source-faithful
recognition of precisely the same zero obligation. On their distinct
positive weighted carrier, let m_ij be the actual paired-label mixed
moments and let K be NPR's cleared phase generator. With JCR's fixed
normalization,

    Theta=-m_22+18m_21+18m_12-81m_20-81m_02
          +92m_11+18m_10+18m_01-m_00 = ||K 1||².

By the inherited written JCR/NPR proofs, (6) is also equivalent to
Theta=0 and K=0. This gives an explicit arithmetic-operation interpretation
of that finite nine-moment gate. No equality of norms across the two
carriers, no new evaluation of the nine moments, and no inference from
the tiny weighted phase bound are claimed. ARD's absolute response
asymptotic, valid even without RH, does not eliminate this forcing.

## RRG-4. Discrete arithmetic version with an improved contraction

Let C_int be the closed subspace of integer-step functions and U the
closed span in C_int of all b_q, q>=2. TPR-T6 (Báez-Duarte converse)
gives e∈U iff RH; no identification U=V is needed.
D b_q=(b_(2q)-b_2)/2 by integer division, so D U⊆U. M acts on
C_int. On cell m, the squared norm weight of A g divided by the original
weight is

    [1/(2m(2m+1))]/[1/(m(m+1))]
      =(m+1)/(2(2m+1)) <=1/3, m>=1.

The maximal ratio is attained at m=1. More generally A^n selects only
cells N m, N=2^n, and the exact squared norm of A^n on C_int is
2/[N(N+1)], by the same ratio, maximal at m=1.
Repeating (3)-(4) with P_U, Q_U and r=1/sqrt(3) therefore gives a
strictly better discrete decoder and the exact single leakage gate
Q_U M D P_U e=0 iff RH. No uniform equality U=C_int under RH is necessary
to assert this fixed-state equivalence: e∈U directly gives p=e, q=0 and
(3) gives ell=0. For the two-path full-space (2) the converse V=C is
inherited separately.

## RRG-5. Recognition closure can remove every finite spectral obstruction
without proving it absent

For s with sigma=Re s>1/2 define T as in TPR and z=1-1/s. Direct
integration of the lost cells in (1) gives

    T u_n(z)=1-s sum_(k>=1) int_(Nk)^(Nk+1) x^(-s-1) dx,
    |T u_n(z)-1| <= |s| N^(-sigma-1) zeta(sigma+1).

For |s|<=R, sigma>1/2, zeta(sigma+1)<=1+1/sigma<=3, so the last
bound is <=3R/N^(3/2). Choose a power N=2^n with N^3>36 R².
Then |T u_n|>1/2 throughout this finite right-half-plane head.

Assume for this implication only that the actual J contains some zeros
rho in that head, counting multiplicities m_rho (not asserting existence).
All functions of T V vanish at those disk points to those orders. Adjoin
u_n as a new source object and close under the original continuous
dilations, hence under multiplication by z using TPR's integrable-shift
formula. Then on the finite vector of zero jets, the new module surjects
onto all sum m_rho complex coordinates. Proof: T u_n is nonzero at each
node, hence multiplication by its local Taylor germ is invertible on the
truncated jets. Polynomial Hermite interpolation realizes all prescribed
jets of the inverse products; polynomial multiples of T u_n lie in the
enlarged module. Exactly that many independent jet distinctions are
released, because the old module has zero response there.

This is a source-specific representation-horizon test: conditional on
any such zeros, the added operation bypasses their old annihilation
condition rather than proves them absent. No actual new contour count
or RH zero location is claimed. In particular adding all u_n produces
the full two-path Hardy module unconditionally (it contains 1 by (1), and
all polynomials under z). That enlarged closure is not the original V.

## RRG-6. Actual arithmetic negative control and finite exact controls

Use only the original base-2 seed, V_2=closed span of S_a b_2. At
s*=1+2 pi i/log 2, T b_2=(1-2^(1-s))zeta(s) vanishes and all its
shift-generated paths vanish; zeta has no pole at s*. This is an auxiliary
cutoff zero, not an alleged noncritical zeta zero. The evaluation bound
TPR-T3 applies. Since log 2>1/2, pi<22/7, |s*|<14. For N=8,
|T u_3-1|<28/64, so |T u_3|>9/16 and

    dist(u_3,V_2)>9/224,    dist(e,V_2)>1/14.

Thus exactly the same recursive arithmetic closure can eliminate a
genuine source-module obstruction when its new operation is not guarded.
This is an analytic negative control using the actual arithmetic seed.
It remains valid whether RH is true or false.

The independent Fraction replay checks actual integer-digit recurrences,
orthogonal increments, exact infinite-tail enclosures, the D identity,
and the discrete norm ratios. On a finite prefix with actual cell weights,
the D-invariant span of all individual bit paths has nonzero retained
q (the readings at 1,2,3 cannot all equal one); the recursive u_n reaches
e exactly nevertheless. Weighted Gram projection, the signed forcing
identity and finite Neumann reconstruction are independently checked,
including a wrong-sign mutation and a full-space zero-leak control.
Finite control counts are not actual-source projection estimates.

## RRG-7. Gate ledger and next step

Closed: explicit bounded binary recursion with exact critical tail;
source-preserving quotient descent criterion; fixed-state complementary
forcing and geometric decoder; discrete stronger contraction; finite
jet-release theorem; analytic and finite negative controls.

Open: actual ell=Q M D P e=0, equivalently the original TPR/TDC common
inner residue is zero. No reduction in the known numerical bound on
the original gap, no proof of all-depth signed prime cancellation,
and no RH proof. The convergent enlarged recursion is not an admissible
linear Nyman–Beurling approximant until its leakage is controlled.

Next: estimate the single actual mixed block through the retained
two-path arithmetic, or prove its vanishing by a source identity
that preserves every common zero jet. Any claim of zero must explicitly
defeat the one-seed negative control rather than invoke universal closure.
Finite observations or a rank plateau cannot certify P e exactly.

Reproduce: python3 -B verify.py --check and python3 -OB verify.py --check.
Frozen source proofs and certificates unmodified; only new candidate
files. Independent written proof review and independent replay remain open.
