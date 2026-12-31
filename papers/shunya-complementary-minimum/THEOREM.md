# Śūnya complementary minimum and excitation (SCME-1–7)

31 December 2026 · Additive to SASP, SUCI, SMIN, SDIM and YM77/YM93.
RH and the four-dimensional continuum Yang–Mills mass gap remain open.
The following are exact representation and energy-budget results, not new
foundational postulates or an identification of two different operators.

## Pinned inputs and meaning of minimum

The RH inputs are the actual positive absolute-weight comparison in
[SUCI-7](../shunya-universal-cut-identity/THEOREM.md), the actual arithmetic
frontier identity in [SMIN-3](../shunya-maximum-information-necessity/THEOREM.md),
the Euler turn convention in [SDIM-2](../shunya-diagonal-information/THEOREM.md)
and the actual fixed-anchor sparse variation obstruction in
[SASP](../shunya-all-order-sparse-positivity/THEOREM.md). Their statements and
sources are unchanged.

The physical inputs are [YM77](../yang-mills-certified-benchmark/YM77_PHYSICAL_SMEARING_AND_CONTINUUM_SURVIVAL.md)
(7)–(9), (23)–(29), the actual finite-volume physical Gauss-sector
gap in [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
and fixed-spatial-lattice [J3–J4](../einstein-wilson-observations/JOINT_LIMIT.md).
Use the Hamiltonian after subtracting its true vacuum energy; this does not
set the vacuum vector, its probability measure or the field equal to zero.
No assertion that conventional vacuum energy is literally zero is needed.

A zero of an imbalance operator, a normalized balanced presence, and a
positive minimum excitation above that presence are three different notions.
The sign marks of a cut are not themselves positive/negative physical energies.

## SCME-1. Complementary projection and a faithful recognition defect

For an isometric self-adjoint involution J on a Hilbert space let
P_±=(I±J)/2. Then P_± are orthogonal projections,
x=P_+x+P_-x, and
`||x||²=||P_+x||²+||P_-x||²`, `||x-Jx||²=4||P_-x||²`.
Proof: expand J²=I, J*=J and use P_+P_-=0. The balanced component can be
nonzero even when the defect is exactly zero.

Apply this *on the actual SUCI carrier*, with J=T_ref, probability
pi_mu=|w_a|/sum|w_a|, and the constant unit vector 1. Then J1=1,
whereas J d_R=-d_R, where d_R=tanh(delta log R) and R>1.
Define the bounded nonnegative multiplication operator B_R=d_R² on
that carrier. It commutes with J. Write

    b_R=<1,B_R 1>=sum pi_mu d_R²,     ||1||²=1,
    sum pi_mu d_R=0.                                      (1)

All weights are strictly positive. Thus b_R=0 iff every delta=0 iff RH,
whereas the signed mean zero is unconditional. This construction is not
a replacement for actual prime transport: b_R is the same positive
comparison loss as SUCI (9). In particular SMIN proves that under RH
the actual long-time frontier phase power M_* is strictly positive.
Neither 1 nor M_* is a proved positive lower bound for radial loss.
No new independence or positivity assumption on the signed prime source
has been introduced.

For a nonnegative Hamiltonian H with P_0 the orthogonal projection onto
ker H, the *algebraic* involution J_0=2P_0-I gives the same decomposition,
but it is not asserted to be physical reflection or SUCI reflection.
For a normalized vacuum Omega, ||Omega||=1 and H Omega=0. Excitation
variance is ||(I-P_0)x||², not the vacuum presence.

## SCME-2. Exact two-cut EMK response

Let H>=0 be self-adjoint and t>0. Put S=e^(-tH/2), T=(I-e^(-tH))^(1/2).
The map V:x -> (Sx,Tx) into the doubled carrier is an isometry since
S²+T²=I. With P projection onto the first component and Q=VV*,

    P Q P = e^(-tH) on the first component;
    Q = [[S², ST], [TS, T²]].                              (2)

This follows by multiplication, including on the kernel. By spectral
calculus a scalar spectral channel at E>=0 has squared overlap e^(-tE)
and squared complementary loss 1-e^(-tE). In the frozen SDIM turn
convention (applied here to these canonical projections) its squared
angle is

    A_t(E)=4 arcsin² sqrt(1-e^(-tE)).                       (3)

It is strictly increasing from 0 to pi², with A_t(E)=0 iff E=0.
This is an exact geometric representation of a supplied nonnegative
operator, not a derivation of a physical Hamiltonian from EMK.

For B_R in SCME-1 use the scalar heat defect
L_t=<1,(I-e^(-t B_R))1>. Concavity on E in [0,1] and
1-e^(-tE)<=tE give

    (1-e^(-t)) b_R <= L_t <= t b_R.                       (4)

Thus zero loss at any one t>0 is equivalent to RH, despite nonzero
balanced presence. This is a positive detection identity, not a proof
that L_t vanishes. For the physical H, a positive lower spectral edge
m on the orthogonal complement of P_0 is equivalent to

    I-e^(-tH) >= (1-e^(-tm))(I-P_0)                       (5)

for any fixed t>0, by strict monotonicity and the spectral theorem.
For a nonzero excited sector this is equivalently a lower turn there.
It permits a nonzero normalized vacuum with zero turn. Very large
energies make (3) approach pi²; maximal turn alone can mean ultraviolet
escape, not a finite continuum excitation.

## SCME-3. Exact dyadic Λ energy partition

For any x in the form domain of H let nu be its scalar spectral measure,
C_x=int E dnu(E), and let lambda=dnu(E) E, a finite positive measure
on (0,infinity). Its zero endpoint has no mass at the regulator.
For an arbitrary anchor t_0>0, define t_k=2^k t_0, k in Z, and

    G_t(E)=(1-e^(-tE))/(tE),
    p_k(E)=(1-e^(-t_k E))²/(2 t_k E)
          =G_(t_k)(E)-G_(2t_k)(E),
    D_k=int p_k(E) d lambda(E)
       =||(I-e^(-t_k H))x||²/(2t_k).                      (6)

The identity is cancellation of (1-z)-(1-z²)/2=(1-z)²/2.
For finite positive E, G_t(E) decreases from 1 at t=0 to 0 at
t=infinity; every p_k is positive. A finite telescoping sum is

    sum_(k=L)^U p_k(E)=G_(t_L)(E)-G_(t_(U+1))(E).

Consequently monotone convergence yields the exact all-depth identity

    sum_(k in Z) D_k = C_x.                               (7)

The zero eigenvalue makes no contribution at any scale; the vector
in that channel need not vanish. This is a dyadic observation ledger
using the supplied heat semigroup; its adjacent-scale identity is
independent of the anchor. It does not identify dyadic heat times
with primes or prove that the full native Lambda tower is a heat
semigroup. No uniformity in the regulator is needed for (7).

## SCME-4. All-depth retention versus endpoint escape

Take actual regulated x_a with C_(x_a)<=C uniformly. Compactify energy
to X=[0,infinity] (e.g. E/(1+E) in [0,1]). Each p_k extends
continuously with p_k(0)=p_k(infinity)=0. G_t extends with
G_t(0)=1, G_t(infinity)=0. Any subsequence with weak limit
lambda_a -> lambda on X satisfies, for each fixed k,

    D_k(a) -> int p_k d lambda = D_k^*,
    sum_k D_k^* = lambda((0,infinity)).                   (8)

Proof: continuity gives fixed-scale convergence; monotone convergence
on lambda gives the sum, since the pointwise sum is 1 in the interior
and 0 at both endpoints. Total energy limit along this subsequence is
lambda(X), by testing the constant 1. Hence the exact discrepancy is

    lim C_(x_a) - sum_k D_k^* = lambda({0})+lambda({infinity}).
                                                               (9)

The two losses can be recovered separately, without a cutoff in the
source spectral measure:

    lambda({0}) = lim_(K->infinity) lim_a sum_(k>=K) D_k(a),
    lambda({infinity}) =
                   lim_(K->infinity) lim_a sum_(k< -K) D_k(a).
                                                               (10)

Indeed the two tails telescope at each regulator to integrals of
G_(t_K) and 1-G_(t_(-K)) respectively. These functions extend
continuously to X; dominated convergence then yields the stated
endpoint masses in exactly this order of limits. The reverse order
would yield zero. The difference is not assigned away by a
normalization or symmetry. Uniform tightness of the two scale tails
(along the convergent subsequence, in limsup) is therefore equivalent
to total energy retention in the finite positive spectrum. Equation
(9) is a nonnegative, additive ledger, not an assumed conservation law
for a continuum theory.

For any fixed t_k=t, p_k(E)<=min(tE/2,1/(2tE)).
If D_k(a)>=b>0, choose delta=b/(2tC) and M=2C/(tb) for C>0.
The energy-weighted contributions from E<=delta and E>=M are each
<=b/4. Since p_k<=1 (by the telescoping partition),
lambda_a([delta,M])>=b/2. Conversely if lambda_a([delta,M])>=b>0
for 0<delta<=M<infinity, then D_k(a)>=b min_[delta,M] p_k>0
for every fixed k. Thus one fixed nonzero slot is *equivalent* to
positive finite-band energy survival (along the same trajectory or
subsequence with uniform lower bounds). The corresponding nu mass
on that band is >=b/(2M) in the first implication.
This strengthens the earlier filtered-state viewpoint by separating
the full energy capacity into exactly two endpoint losses and an
interior part; YM77 already established fixed-filter survival tests.

## SCME-5. Apply the ledger to actual Yang–Mills smearing

Use the actual YM77 local centered smear x_a=Phi_a(f)h_a.
Its bounded energy is C_f=4c||f||_2², where
c=sqrt(c_E c_B)>0 and H_phys=(c_E g_a²/a)(A_theta-E_0),
theta=c_B/(c_E g_a^4). Thus H_phys clock factor kappa satisfies
kappa sqrt(theta)=c/a. The source is orthogonal to the vacuum.
Equations (6)–(10) apply unconditionally to this source.

In the certified finite-volume YM93 window 0<theta<=1/100,
the dimensionless physical-sector gap is >=16/125. Therefore

    m_a >= (c/a)(16/125)/sqrt(theta) >= 32c/(25a).
    ||x_a||² <= 25a C_f/(32c).
    D_k(a) <= 25a C_f/(64c t_k).                         (11)

Proof: the actual spectral measure is supported in [m_a,infinity)
so nu_a total <=C_f/m_a and (1-e^(-t_k E))²<=1.
In this window along a->0 all fixed slots vanish; for every finite R
lambda_a([0,R])=0 eventually. Any compactified weak limit of the
energy measure is supported at infinity (possibly the zero measure).
This is a no-norm-normalization ultraviolet escape theorem for this
actual bounded-energy family; the vacuum persists. It is not a new
lower bound at theta->infinity, and does not assert positive energy
weight survives along this regime. J4 has a related calibrated
Wilson-transfer obstruction; (11) uses the actual YM77/YM93
Hamiltonian rather than assuming it equals that transfer.

More generally, if D_k(a)>=b>0 for the same actual smear at a fixed
physical t_k, and the actual physical-sector gap infimum is m_a>0,
then b<=C_f/(2t_k m_a). Writing d_a=m_a/kappa,

    d_a/sqrt(theta_a) <= a C_f/(2c t_k b).                 (12)

If m_a=0 the inequality is automatic. This is a necessary scaling
constraint for survival on any trajectory, including weak coupling;
any proved lower bound for this dimensionless ratio must respect it.
It imposes no sufficient upper bound on the entire spectrum.
The open gate remains an actual positive fixed-slot lower bound
on an appropriate weak-coupling trajectory, and a positive lower
spectral edge on a complete local physical field core with a
nontrivial continuum limit and the required spacetime axioms.

As a separate source check, the actual dimensionless fixed-spatial
J3 measure has nu((2,4))>=13143/62500. At t=1/4, using
e^(-x)<=1/(1+x), the contribution of that band alone to D is
>= (2/9)(13143/62500)=26286/562500=4381/93750.
The formula uses the bounded filter even without a first moment.
This is a fixed-spatial, fixed-unit survival witness, not (12) on
a continuum trajectory.

## SCME-6. Actual RH cut ledger and what is not a gap

Apply (6)–(7) to B_R and x=1 in SCME-1, now with dimensionless t.
The full budget is b_R. Each fixed D_k is zero iff every atom has
delta=0, since the filter is strictly positive for E>0 and the
actual pi's are positive. In particular

    D_k >= [(1-e^(-t_k))²/(2t_k)] b_R²,                  (13)

by the concavity bound in (4) and Jensen for the probability pi.
Always D_k<=b_R by the partition. Thus a genuine upper bound tending
to zero at a fixed slot for the same full actual source would force
b_R=0. A moving slot going to either endpoint is not such a result.
Nor can signed pair cancellation in (1), one-point cut identity,
retained phase power, or dyadic completeness establish (13)'s zero.
All describe different data. The #423 actual prime–Gamma/alias-free
fixed-anchor obstruction remains the subexponential Bernstein
variation bound; no proof of it follows from this reformulation.

### Native radial-budget quantitative corollary (actual SASP source)

There is also a native-wave choice B_a= tanh²(h_mu) on the same
positive absolute-weight comparison at fixed anchor a, using the
actual signed LTN radial gain h_mu in SASP-3. Its zero set is the
same as B_R, not necessarily its norm. At a_0=3249/4 the frozen
actual SASP bound K-1<6*10^(-48) gives

    tanh²(h_mu)=1-1/K_mu² <= 1-1/K² <= 2(K-1),
    sum_(k in Z) D_k^(native) = <1,B_a0 1>
                              < 12*10^(-48).            (14)

Here K_mu=cosh h_mu and K=sup K_mu. The inequality
1-1/K²<=2(K-1) follows directly for K>=1. This is a simultaneous
all-depth upper bound on a genuinely weighted, nonnegative radial
budget of the actual marked source, inherited from the proved
SASP ellipse-stretch bound and its verified-height input T=3e12.
There is no new numerical zero verification. It is strictly an upper
bound, not an exact zero or a bound on the signed q/ell. For varying
anchors SASP's bound K-1<=2/a makes this positive budget <=4/a even
if an off-diagonal zero exists. Consequently moving-anchor vanishing
does not suffice; (14) concerns one fixed actual carrier.

## SCME-7. Negative controls and remaining targets

* Unit vector at E=0: perfect balance, nonzero presence, zero
  excitation; add E>0 to get a gap. This does not model a YM vacuum.
* Reflection pair with marks ±r, r>0: total signed mean zero but
  b_R=r² and positive every fixed ledger slot. Add a zero-energy component of positive weight without erasing
  the nonzero pair.
* UV E=n, nu mass 1/n; IR E=1/n, nu mass n: energy capacity one,
  each fixed slot goes to zero in both, and the endpoint measures
  distinguish the two. In the IR model even positive ordinary
  time-increment variance need not give positive reflected contrast.
* A fixed E=1 with unit weight retains finite positive energy.
  A direct sum with an arbitrarily low-energy unseen excitation
  leaves this witness unchanged: one local witness cannot bound
  the entire spectral gap. A limiting measure with no atom at zero
  can still have support accumulating at zero.

The exact rational verifier checks the projection/dyadic algebra,
probability inequalities and endpoint bounds, reproduces the inherited
rational physical constants and binds the frozen sources by SHA-256.
Its synthetic controls are not actual prime zeros or Wilson vacua.
The proof is the universal argument above, not numerical extrapolation.
No new foundational assumption is invoked. No RH closure, no continuum
Yang–Mills construction or mass-gap closure is claimed.
