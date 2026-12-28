# SSC-T1–6 — Śūnya-preserving complementary transport and signed scale correlation

29 December 2026 (IST). Continuation of [PCO](PRIME_CHANGE_OBJECT.md),
[PSB](PRIME_SIGNED_BALANCE.md) and [PSC](PRIME_SEAM_COHERENCE.md),
pinned at Publications PR #370 head e69ad435c2b6767d254ff7f654de925131160c95.
Uses PCO-T1/T2's T24 clock-free transition, T59 prime-letter
operators, F00H divisor factorization, SC-05 distributional seam
memory and MR-01 separate typed residues (pinned source links in PCO).
No independent time, fitted coupling or modified prime source is used
in T1–5. "Maxwell-type" below means an explicitly derived pair of
coupled balance equations and its quadratic flux, not Maxwell's
physical field equations, a new physical law, or an assumed damping
axiom. T6 is a deliberately nonphysical, non-actual-source negative
control. RH remains open.

Notation: E(t)=psi(t)-t+1 for t>=1 and zero below 1.
B and G_P are the half-rate primitives of E and F_P from PCO.
J(u,v)=B(v)-B(u). All finite cut arguments may extend below 1,
where their primitives are zero. For any finite square-free prime
block P put A_P(u,v)=G_P(v)-G_P(u) and H_P=A_P-J. In particular
when P includes primes <=sqrt(2x) and (u,v)=(x,rx), H_P is
the actual omitted-prime sum of PSB-T1, without composite terms.
The imported quantitative PNT in PSB is used only for convergence:
for every fixed N, J(x,rx)=O_N(sqrt(x)/(log x)^N), uniformly
1<=r<=2. No power estimate is imported.

## SSC-T1. Exact complementary coupling and zero cutoff holonomy

For a seam function f define the weighted scale pullback
T_q f(u,v)=q^(-1/2)f(u/q,v/q). PCO-T1 gives, for a prime q
not in P,

    A_(Pq) = A_P - T_q A_P,
    H_(Pq) = H_P - T_q A_P.                         (1)

Proof: apply G_(Pq)=(I-T_q)G_P to the two endpoints; then
subtract the unchanged physical primitive J. Equivalently, from
PCO-T2, a_P and b_P have separate transported decrements, which
give (1) upon half-rate integration. No sign is imposed on A_P.

In the oriented channel pair U=(A_P,-H_P), the increment is
(-T_q A_P,+T_q A_P), and its total J is unchanged. In the
unoriented pair (A_P,H_P) both changes are identical. With
C_P=(A_P+H_P)/2 and V_P=A_P-H_P=J,

    C_(Pq)-C_P = -T_q(C_P+V_P/2),
    V_(Pq)-V_P = 0.                                (2)

Thus preservation determines the common-mode transport, not a
negative drift for the difference mode. The coupling is dictated
by the existing generator, no adjustable coefficient.

For distinct omitted primes p,q, the mixed increment of each of
A and H is T_p T_q A_P=T_q T_p A_P, because dilation commutes.
The two insertion orders give exactly the same final pair. Also
the seam dilation S_a f(u,v)=f(au,av) commutes with every T_q.
Consequently the mixed increment in the insertion-scale
rectangle equals the insertion of the scale difference in either
order. This is a flat (zero-holonomy) cutoff transport, not a
claim that the actual scale difference V(au,av)-V(u,v) vanishes.

The local preserved quadratic form is
    A_P^2+H_P^2-2 A_P H_P = J^2.
It is positive semidefinite of rank one in the two channels.
In particular the equal-channel direction is invisible to it.
Zero cutoff holonomy alone cannot remove a nonzero physical V.

## SSC-T2. Exact actual prime scale innovation, with bulk cancellation

Let x>=2, 1<=r<=2 and fix the scale ratio a=2. Define

    K(x,r)=J(2x,2rx)-sqrt(2) J(x,rx).
    L(x,r)= integral_x^(rx) [psi(2t)-2psi(t)-1] t^(-3/2)dt.

Substituting v=2t in J(2x,2rx) gives
    K(x,r)=L(x,r)/sqrt(2).                           (3)

Indeed E(2t)-2E(t)=psi(2t)-2psi(t)-1: the linear bulk t cancels
EXACTLY, while the boundary normalization 1 is retained.
This is a genuine signed generation source, not the insertion
difference (2) and not an unsigned estimate.

Define the continuous truncated primitive kernel, on q>=0,

    k_(x,v)(q)=2 max(0, max(x,q)^(-1/2)-v^(-1/2)).

It is precisely the integral of 1_(q<=t)t^(-3/2)
on [x,v]. With v=rx, finite prime-power expansion yields

    sqrt(2) K(x,r)
       = sum_(n<=2v) Lambda(n) k_(x,v)(n/2)
           -2 sum_(n<=v) Lambda(n) k_(x,v)(n)
           -k_(x,v)(0).                             (4)

This identity independently reconstructs scale innovation from
actual prime powers before any cancellation estimate is used.
At a prime-power boundary k(v)=0, so endpoints are exact.
It proves neither individual prescribed signs nor monotonicity
of the resulting net innovation.

## SSC-T3. Moving-block normalized quadratic signed correlation law

Use x_j=2^j, j>=1, and P_j=product_(p<=sqrt(2x_j)) p, as PSB.
Set J_j(r)=J(x_j,rx_j), K_j(r)=K(x_j,r), and

    a_j=2^(-j/2) A_(P_j)(x_j,rx_j),
    h_j=2^(-j/2) H_(P_j)(x_j,rx_j),
    z_j=a_j-h_j=2^(-j/2) J_j,
    w_j=2^(-(j+1)/2) K_j.

Both a_j and h_j are actual arithmetic fields. The identity
in T2 and normalization give exactly

    z_(j+1)=z_j+w_j,
    w_j=(a_(j+1)-a_j)-(h_(j+1)-h_j).                 (5)

No assumption about the growing cutoff is needed because (1)
is common-mode exchange. For da=a_(j+1)-a_j and
dh=h_(j+1)-h_j, the innovation energy is

    w_j^2 = da^2+dh^2-2 da dh.                       (6)

Thus the actual scale-to-scale cross-correlation da dh,
including its sign, is the necessary term of the energy.
For the net preserved-mode energy one has the exact balance

    z_(j+1)^2-z_j^2 = 2 z_j w_j+w_j^2,
    C_j = -2 z_j w_j-w_j^2.                          (7)

For every finite m>j, sum (7) to obtain
    z_j^2-z_m^2 = sum_(k=j)^(m-1) C_k.
The linear balance (5) also telescopes. These are derived
quadratic flux laws, not dissipation inequalities: C_j can
have either sign. There is no Maxwell-type positivity assumed.
They are pointwise in r, including r=1 where all vanish.

By the imported PNT, sup_r |z_j|=O_N(j^(-N)) for every fixed N,
so w_j also has every fixed inverse-polynomial j bound. Both
series below converge absolutely and uniformly in r, and their
terminal z and z^2 tend to zero. In particular,

    z_j = -sum_(k>=j) w_k,
    z_j^2 = sum_(k>=j) C_k.                          (8)

This has a preservation-at-infinite-depth boundary condition
proved from PNT, not an arbitrary terminal value or imposed
zero at each finite seam. The corresponding unnormalized formula

    J_j = -sum_(m>=0) 2^(-(m+1)/2) K_(j+m)           (9)

is an exact scale-resolved reconstruction of the original
primitive by the *bulk-free* prime contrast (4).

## SSC-T4. Exact power-scale transfer and correlation criterion

Put R_j=sup_(1<=r<=2)|J_j(r)| and V_j=sup_r |K_j(r)|.
For each 0<=theta<1/2, the following two bounds are equivalent
(with possibly different constants):

    R_j <= M 2^(theta j) for every j>=1,
    V_j <= N 2^(theta j) for every j>=1.              (10)

Forward: V_j<=R_(j+1)+sqrt(2)R_j, so N=(2^theta+sqrt(2))M.
Reverse: (9) bounds its uniform absolute tail by a geometric
series, giving
    M=N/[sqrt(2)(1-2^(theta-1/2))].
The telescope already used the proven PNT vanishing at depth;
the reverse would be false without that boundary condition.

Moreover the exact intrinsic innovation exponent is

    limsup_(j->infty) log(1+V_j)/(j log 2)
       = sup_rho (Re rho-1/2) = Theta.               (11)

Proof: PSC-T4 established the right side equals the corresponding
exponent for R_j, in [0,1/2]. The triangle inequality proves
the V exponent is no larger. If it were strictly smaller,
choose theta strictly between them, theta<1/2, and absorb
finitely many initial windows into a constant. The reverse
of (10) contradicts the R exponent. The case Theta=0 already
follows from nonnegativity. This is exact even when the
supremum is 1/2, since the contradiction uses theta<1/2.

Here are two precise equivalent arithmetic targets, in terms
of the new signed innovation or correlation alone. For every
0<epsilon<1/2 require

    S_epsilon = sum_(j>=1) 2^((1-2epsilon)j)
                            sup_r w_j(r)^2 < infinity;       (12)
    T_epsilon = sum_(j>=1) 2^((1-2epsilon)j)
                            sup_r |C_j(r)| < infinity.      (13)

Each condition (for every such epsilon) is individually
equivalent to RH.

If RH holds, PSC-T4 bounds R_j uniformly. Then z_j and w_j
are O(2^(-j/2)) uniformly, and C_j=O(2^(-j)). Both weighted
series converge by geometric comparison. Conversely set
b=1-2epsilon>0. From (12) and (8), Cauchy–Schwarz gives

    |z_j| <= sqrt(S_epsilon) *
         [sum_(k>=j) 2^(-bk)]^(1/2)
       = sqrt(S_epsilon/(1-2^(-b))) 2^(-bj/2).

From (13) and (8) instead, |z_j|^2<=2^(-bj) T_epsilon.
Thus either gives the required uniform R_j=O_epsilon(2^(epsilon j)).
Apply PSC-T4. No assumption about signs of C_j is needed.
For (12), its summand is exactly the quadratic signed
cross-field expression (6), not an arbitrary sign envelope.
For (13), the absolute tail is required, not merely the
signed telescoping identity. Both are arithmetic-proof targets
with *exponential depth weights*, unlike all fixed-log powers.
Neither (12) nor (13) has been established for the actual source.

## SSC-T5. Mellin spectral rigidity of the scale coupling

In the half-plane Re s>1, the original Mellin binding is
    D(s)/s = integral_0^infty E(t)t^(-s-1)dt,
    D(s)=-zeta'(s)/zeta(s)-1/(s-1).
For any real a>1 put I_a(t)=E(at)-a E(t) on t>0. Direct
substitution in the absolutely convergent integrals gives

    integral_0^infty I_a(t)t^(-s-1)dt
        = (a^s-a) D(s)/s.                           (14)

The part on (0,1) is confined to [1/a,1] and gives an entire
function of s (finite interval away from zero), so restriction
to t>=1 cannot change its poles. Equation (14) has a unique
meromorphic continuation wherever its right side is defined.
The multiplier a^s-a vanishes only on Re s=1. At every
nontrivial zero rho with 1/2<Re rho<1, D has nonzero residue
minus its multiplicity, a^rho-a is nonzero, and rho is not 0.
So scale differencing cannot erase ANY such pole. This is
a rigorous spectral non-erasure theorem, not a proof that
such zeros exist. In particular the exact bulk cancellation
of (3) cannot automatically enforce the required power law.
Formula (11) independently establishes the same rigidity
as an intrinsic seam-growth statement, without a fitted filter.

## SSC-T6. Strict negative control: positive typed channels + all-log
## balance + zero holonomy still do NOT force power cancellation

This section changes the continuous bulk and is NOT the actual
PCO source. It shows why the abstract preservation inference
would be invalid even while preserving the original prime atoms.
Fix beta=3/4, c>0 and set for t>=1

    E_c(t)=E(t)-c(t^beta-1),

zero below 1. Its atoms are still exactly Lambda(n), with
positive bulk density 1+c beta t^(beta-1). Define F_(P,c)
by the same finite rough sum of E_c as in PCO-T2. Then its
atom coefficients are exactly a_P(n), and its bulk is

    b_(P,c)(t)=b_P(t)+c beta t^(beta-1)
                 sum_(k<=t,gcd(k,P)=1) k^(-beta).

This follows by differentiation (t^beta-1 vanishes at t=1,
so no artificial jumps). Both typed channels remain positive
and decrease with prime insertion, from their rough-sum
representations. At every finite completed cut F_(P,c)=E_c;
the commuting insertion rule (1) and moving prime-block
identity remain exact. The weighted typed completion also
survives: for real s>1 its additional bulk norm error is
c beta/(s-beta) times (R_P(s)-1), by substituting t=kv and
Tonelli. It tends to zero just as in PCO-T5.

E_c still obeys every fixed-log PNT-type bound, since beta<1.
Thus the PSB fixed-log cancellation argument (without the
actual source coefficient values) and T3's boundary condition
still hold. But its Mellin transform is

    D(s)/s - c[1/(s-beta)-1/s].                       (15)

The first term is holomorphic at real beta: eta(beta)>0 by
the alternating series with decreasing positive terms, and
zeta(beta)=eta(beta)/(1-2^(1-beta)) is finite and nonzero.
Hence (15) has residue -c at beta. If all seams of E_c
obeyed a subpower bound, the PSC summation-by-parts argument
would extend (15) holomorphically to Re s>1/2, a contradiction.
In fact no uniform R_j=O(2^(theta j)) for theta<beta-1/2
can hold. Formula (14) for E_c retains this real pole too.

An explicit pairwise obstruction, independent of the actual
unknown J, is visible directly: for c=1 and c=2 the primitives
differ by minus the integral of t^beta-1. On [x,2x] this is

    -4(2^(1/4)-1)x^(1/4)
          +2(1-2^(-1/2))x^(-1/2).

Its leading term is manifestly power-scale, and the pole
argument proves each positive c fails the subpower criterion.
The changed bulk is precisely excluded by the actual PCO
b_complete=1, so this is NOT a counterexample to RH or to the
actual arithmetic identity. It is a negative control against
deducing contraction from typed positivity, preservation,
weighted completion and fixed-log cancellation alone.
The actual fixed bulk plus prime correlation must enter any
successful proof.

## Replay, scope, and remaining gate

Run python -B verify_shunya_scale_correlation.py --check.
The certificate uses independent finite actual prime-power
sums versus typed-primitive cut transport, exact symbolic
radical/prime-log identities and products, mixed rectangles,
normalized correlation/telescope checks, rational geometric
transfer and Cauchy–Schwarz controls, and the explicit modified
bulk negative controls (clearly separated). These do not
prove (12) or (13) at infinite depth. The written proof
establishes T1–6 and their conditional equivalences, not RH.

The open gate is now the actual signed scale innovation
(4): prove (12) or (13), or equivalently the subpower bound
of (10), with the actual, unmodified prime source. A proof
cannot simply identify zero common-mode holonomy or the
vanishing normalized boundary with exponential convergence.
No new PNT error bound, zero verification, unproven
contraction assertion or claim of priority for standard
dilation, Mellin, geometric-series and energy identities.
