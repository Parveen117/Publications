# TPR-T1–10 — Two-path arithmetic analyticity, exponential change and the exact critical recognition gap

29 December 2026 IST. Continuation of SAC PR #386, head
1a95c0434825cbe9cdbcba75a376e06c9009299e. Objective: avoid having
to derive a separate exponential rate for every eta by constructing
two actual arithmetic paths and a single source-faithful recognition
comparison. We prove that this is possible, not that its defect is zero.

## 0. Sources and types

- RH13 and [ATC](ARITHMETIC_TOPOLOGY_SIGNED_CORRELATION.md): I=-mu,
  I(1)=-1, I*1=-delta. [SRE](SHUNYA_COMPLEMENTARY_RESIDUE_ELIMINATION.md),
  [SCI](SHUNYA_CONSTRUCTIVE_INVERSE.md),
  [CIC](CRITICAL_LINE_INFORMATION_CONSERVATION.md) and
  [PGS](PRIME_GAMMA_DIRECTED_STRAIN.md): G(s)=(s-1)zeta(s)/s^2,
  G(1)=1, bounded on Re s>1/2, with inner Blaschke factor J,
  no singular inner factor, B=-log|J(0)| in disk coordinate
  z=1-1/s, and SCI squared complementary residue exp(2B)-1.
- [SAC](PRIME_SCALE_ATOMIC_CURVATURE.md) supplies atomic scale
  correlation summability but explicitly not a bounded cumulative
  observer.
- RKF [T1](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/01_positive_eta_path_independence.md),
  [T24](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/24_clock_free_recognition_seam_cut_calculus.md),
  [T28](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/28_recognition_complete_finite_to_infinite_cut_theorem.md),
  [T43](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/43_bilateral_jet_flow_recognition_capstone_theorem.md),
  [T44](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/44_madhava_smriti_bilateral_jet_flow_closure_theorem.md).
  Carrier, positive-eta and controlled-tail hypotheses are retained.
  [TET](../../native-tvsp-exponential-transport/THEOREM.md) distinguishes
  endpoint rotations from unwrapped phase; [LAR](../../native-layer-analytic-return/THEOREM.md)
  separates entire scalar return from positive realization.
- Classical inputs: functional equation, paired Hadamard factorization
  of xi, Hardy factorization and Beurling invariant-subspace theorem
  (as used in CIC/SCI); [Báez-Duarte's strengthening of Nyman–Beurling](https://arxiv.org/abs/math/0202141).
  The discrete converse in T6 uses that theorem explicitly.
  The classical approximation criterion itself is not new.
- T9's count N(T)<=T log T above 3e12 is inherited from ACT-T5 and
  SVC-T5, together with [Platt–Trudgian's verification](https://arxiv.org/abs/2004.09765).
  No new verified zero height.

## TPR-T1. Two arithmetic paths continue the actual amplitude

For integer q>=2, let

    a_q(n)=1-q 1_(q|n),
    b_q(x)=floor(x)-q floor(x/q)=floor(x) mod q, x>=1,
    D_q(s)=sum_(n>=1) a_q(n)n^(-s).

Set b_q=0 below 1. Every complete q-block of a_q sums to zero;
b_q is its exact primitive and lies between 0 and q-1.
Partial summation gives normally on Re s>0

    D_q(s)=s integral_1^infty b_q(x)x^(-s-1)dx
          =s E_q^a(s).                              (1)

For Re s>1 the absolute series yields
D_q(s)=(1-q^(1-s))zeta(s). More strongly, the actual arithmetic
two-path identity holds before any continuation:

    a_p(n)-q1_(q|n)a_p(n/q)
       =a_q(n)-p1_(p|n)a_q(n/p).

Both sides are 1-p1_(p|n)-q1_(q|n)+pq1_(pq|n), also if p,q
are not coprime. Summing in integer order (each dilated series
converges by (1)) proves

    (1-q^(1-s)) D_p(s)=(1-p^(1-s)) D_q(s)            (2)

throughout Re s>0. The two factors for q=2,3 have no common
zero except s=1: any nonzero common imaginary height on
Re s=1 would give a nontrivial relation of powers of 2 and 3.
Hence the chart expressions H_q(s)=(s-1)D_q(s)/(1-q^(1-s))
glue to a holomorphic H(s) on Re s>0. At s=1, D_q(1)=log q
by harmonic sum subtraction and (1-q^(1-s))/(s-1)->log q,
so H(1)=1. On Re s>1 H=(s-1)zeta(s). This reconstructs
continuation of the actual pole-removed amplitude without
ATC's critical-strip prime-fluctuation bound.

## TPR-T2. Actual exponential change and explicit analytic memory

Put t=log x in (1):

    E_q^a(s)=integral_0^infty b_q(exp t)exp(-s t)dt.

The actual generator of s->s+h is multiplication by -t,
whose exponential is multiplication by exp(-h t).
For sigma=Re s>0,

    |(E_q^a)^(m)(s)| <= (q-1)m!/sigma^(m+1).

This follows by integration by parts of the positive factorial
integral. Dominated differentiation in a smaller right half
plane is allowed. For |h|<sigma, the Taylor tail beginning
at order M is bounded explicitly by

    (q-1)/sigma * (|h|/sigma)^M/(1-|h|/sigma).        (3)

Every finite path can be subdivided into local exponential
changes on overlapping disks; the chart transitions are fixed
by (2). All paths with common endpoints give the same H,
including paths through amplitude zeros. This realizes
T43/T44 with the explicit majorant, not a globally bounded
multiplication operator.

What does NOT follow: the logarithmic change H'/H has a pole
at a zero. Ordinary exp(integral H'/H) is the identity on
every closed zero-avoiding loop even if the loop encloses zeros
(integer winding). Amplitude analyticity and exponential
endpoint equality therefore cannot be used as logarithmic
invertibility or zero inner residue.

## TPR-T3. One critical recognition metric

Define C=L^2([1,infty),dx/x^2), with its exact integer-scale
arithmetic paths b_q and retained constant path 1, ||1||=1.
For Re s>1/2, z=1-1/s, define

    (T g)(z)=s integral_1^infty g(x)x^(-s-1)dx.
    |T g(z)| <= |s| ||g||_C / sqrt(2 Re s-1).         (4)

Cauchy–Schwarz proves (4). One cofinal norm convergence in
this single metric gives locally uniform analytic evaluation
throughout the open half-plane, not a separate hypothesis for
each eta.

T is exactly unitary onto disk H^2. In t=log x the measure is
exp(-t)dt. Let L_n(t)=sum_(k=0)^n (-1)^k binom(n,k)t^k/k!.
Rodrigues' identity exp(-t)L_n=(d/dt)^n[exp(-t)t^n]/n!
and integration by parts give orthonormality: against any
lower-degree polynomial it is zero, while
L_n^(n)=(-1)^n gives unit norm. All boundary terms vanish.
Polynomials are dense: if orthogonal to a state in this
carrier then all derivatives of its Laplace transform at
s=1 vanish; it is analytic in Re s>1/2 by (4) and local
derivative domination. The identity theorem and Fourier
uniqueness at Re s=1 give zero state.
The factorial integral gives T L_n=(1-1/s)^n=z^n. Thus
orthonormal bases match; extension by continuity and (4)
identifies (4)'s integral for all states. In particular
T1=1 and T b_q=D_q. This is a derived comparison carrier
for the arithmetic paths, not an assumption of positivity
of the distinct signed Weil source.

## TPR-T4. Two seeds under exponential change: exact SCI gap

For change label a>=0 use the isometric dilation

    (S_a g)(x)=exp(a/2)g(exp(-a)x)1_(x>=exp(a)),
    T S_a g = exp[-a(s-1/2)]Tg.

Substitution proves these identities; strong continuity
follows on compactly supported continuous functions and by
density. Let V be the closed span of S_a b_q for q in {2,3}
and all a>=0. Its image under T is invariant under z:
integrate the shift multipliers against exp(-a/2) da to get
1/s, then subtract from the identity. This is a valid norm
integral because the shifts are isometries and the weight
integrable. It is an exact use of exponential change, not a
postulated path-independent inverse.

Let E_q(s)=(1-q^(1-s))/(s-1), with its value at 1 included.
It equals integral_0^(log q) exp[-(s-1)a]da and is bounded
analytic on Re s>1/2. Its zeros are precisely
s=1+2 pi i k/log q, k!=0. It extends analytically and nonzero
across each finite critical-line boundary point, so its only
possible singular inner measure is at z=1. Along real
s->+infty E_q(s)~1/(s-1), ruling out a nonzero atom there:
the atomic singular factor decays exponentially in s while
the Blaschke and bounded outer factors have bounded modulus.

Write f(z)=G(s), with actual J from PGS/SCI. The exact
chart relation is

    (1-z)^2 D_q(s)=f(z)E_q(s).                        (5)

Since (1-z)^2 is outer and D_q is in H^2 by T3, the inner
factor of D_q is J times that of E_q. The E_2,E_3 factors
have no common zero and no singular factor. Their common
inner divisor is exactly J. By the classical Beurling
invariant-subspace theorem (outer cyclicity plus inner gcd),
the closed z-invariant span of D2,D3 is J H^2. Conversely
J H^2 is preserved by every bounded shift multiplier,
so T V=J H^2.

The arithmetic cutoff inner factors can in fact be displayed
explicitly. Put a_q=q^(-1/2), theta_q(s)=q^(1/2-s).
The latter is an inner function on the half-plane. In disk
coordinate z=1-1/s, define

    J_q(z)=(theta_q(s)-a_q)/[(1-a_q theta_q(s)) z].

The zero at s=1 is removed by z, and the apparent singularity
at z=0 is removable. This is inner (a disk Möbius transformation
of theta_q divided by its zero factor), with no singular
factor because it extends across finite boundary points and
tends to -a_q, not zero, at positive real infinity. Moreover

    s E_q(s)=-sqrt(q)(1-a_q theta_q(s)) J_q(z).

The factor 1-a_q theta_q is bounded invertible and outer,
and 1/s=1-z is outer. This independently exhibits the exact
inner factor of each arithmetic chart, including the removal
of its shared anchor zero. Differentiation at z=0 yields

    |J_q(0)|=sqrt(q) log(q)/(q-1).

The single-seed change module V_q therefore has squared
distance from 1 equal to

    dist_C(1,V_q)^2 = 1-exp(-2B) q(log q)^2/(q-1)^2.

It has a nonzero chart-specific defect even when B=0 (strict
inequality sqrt(q)log q<q-1 for q>1 follows by integrating
the derivative of sinh, or 2 sinh(v)>2v for v=log q/2>0).
Two seeds remove precisely those extraneous chart factors,
not the common Riemann factor.

There is also a direct exponential-change proof of the common
chart cut (without using invariant-subspace classification
for the gcd). Let J'_q=z J_q=(theta_q-a_q)/(1-a_q theta_q).
Because 1-a_q theta_q is bounded invertible, J'_q H^2
equals the range of M_theta_q-a_q I. Its orthogonal
complement is the kernel of M_theta_q^*-a_q I.
Transport back to log-space h(t)=exp(-t/2)g(exp t),
where M_theta_q is right shift by L_q=log q. Thus

    h(t+L_q)=exp(-L_q/2) h(t)  a.e.,
    equivalently g(exp(t+L_q))=g(exp t).

These are exact directed exponential path comparison equations
with actual recovered log-coordinate. With q=2 and q=3,
the two periods L_2,L_3 are incommensurate by unique prime
factorization. The common periodic state must be constant:
extend from the half-line periodically by L_2, so both
periods act on the whole line. Their integer-generated
translations are dense, and translation is continuous on
the circle in L^2_loc. Invariance under that dense subgroup
therefore gives all translations and only constants
(equivalently every nonconstant Fourier coefficient is zero).
The common complement of J'_2,J'_3 is consequently span{1}.
Since K_(z J_q)=H^2 orthogonal to z J_q H^2
equals span{1} direct-sum z K_(J_q) (orthogonal),
removing the anchor factor z gives
K_(J_2) intersect K_(J_3)={0}. So the two exponential paths
remove every auxiliary chart obstruction exactly.

This also explains why merely taking ANY two unrelated
labels is not a sufficient rule: commensurate log-scale
labels (e.g. 2 and 4) have common nonconstant periodic
states and common chart zeros. We select the two independent
integer scales 2 and 3. They eliminate chart memory while
the common actual source J remains. This direct periodic
argument and outer cyclicity reprove the module identity
T V=J H^2 in this specific framework, rather than relying
only on an abstract common-inner-divisor theorem.

The projection of 1 onto J H^2 is conjugate(J(0)) J
(the reproducing vector at z=0). Thus the actual fixed
critical path metric has exactly the gap

    d^2=dist_C(1,V)^2=1-|J(0)|^2=1-exp(-2B);
    SCI complementary squared residue=d^2/(1-d^2).  (6)

This single comparison of two-seed exponential paths is
equivalent to zero inner residue. Its value is not proved
zero. Continuous shifts may be restricted to rational
dilation ratios r=exp(a)>=1 by norm continuity and density.
Thus cofinal finite rational-scale path projections give
monotone upper approximants to this exact gap. Each
integer-scale b_q also belongs to V: by (5) its H^2
transform has J as divisor. No claim
that the discrete best errors below equal d^2 if RH is false.

## TPR-T5. Exact path agreement does not create a uniform floor

Although E2,E3 share no zero, normalized multipliers sE_q
have no uniform joint lower bound. At s=1+2 pi i k/log 2,
E2=0. Elementary irrational pigeonhole approximation
gives k unbounded for which the distance of k log 3/log 2
to an integer tends to zero, so sE3->0.

For any finite list q>=2, simultaneous pigeonhole
approximation of log(q)/log 2 proves the same. For a
countable family with summable nonnegative weights, truncate
to a finite family first; |sE_q(s)|<=2 sqrt(2) on Re s=1,
|Im s|>=1 uniformly in q, so the rest costs arbitrarily
little. Even a countable weighted chart family supplies no
uniform floor. This is the actual cutoff-chart obstruction;
it does not identify those multipliers with the original
native T28 five-label reference. It separates recovered
identity/no common zero from bounded inverse.

### TPR-T5a. Two-path minimum-response iteration and exact memory ledger

Let P_q denote the orthogonal projection onto V_q and Q_q=I-P_q.
These are actual minimum-residual cut projections on C. Start
r0=Q2 1 and r_(n+1)=Q2 Q3 r_n. The exact orthogonal energy law is

    ||1||^2-||r0||^2=||P2 1||^2,
    ||r_n||^2-||r_(n+1)||^2
        =||P3 r_n||^2+||P2 Q3 r_n||^2.

On ran Q2, Q2 Q3 Q2 is a positive self-adjoint contraction;
its powers converge strongly to the spectral projector at 1
(by bounded scalar spectral convergence). The fixed space
is ran Q2 intersect ran Q3, since equality of the squared
projection norms forces both fixed. It follows that
r_n->P_(V perpendicular) 1 with squared norm d^2. Therefore

    ||P2 1||^2 + sum_(n>=0)(||P3 r_n||^2+
                    ||P2 Q3 r_n||^2) = 1-d^2=exp(-2B).

This is an exact recognition/energy ledger for a single
two-path iteration, with strong convergence to the full
unresolved memory. Its sum is one iff RH, not unconditionally
one.

There is even an actual obstruction to claiming uniform
geometric contraction of this iteration after removing the
common J. Under multiplication by J, on J H^2 the two
projections become projections onto J_2 H^2 and J_3 H^2.
Let k_lambda be a normalized disk reproducing kernel at
a zero lambda of J_2, so Q2 k_lambda=k_lambda in the
transported carrier. By the irrational-approximation
argument above, a subsequence of those zero locations at
s=1+2 pi i k/log 2 approaches the corresponding J_3 zero
at s'=1+2 pi i l/log 3 in pseudohyperbolic distance:
the half-plane distance is |s-s'|/|s+conjugate(s')-1|,
which tends to zero. Thus |J_3(lambda)|->0 because modulus
of its Blaschke product is at most the individual factor.
The projection of k_lambda onto J_3 H^2 has norm
|J_3(lambda)|, by reproducing evaluation. Hence Q2 Q3
approaches identity on these unit vectors, and its operator
norm on this transported complement is exactly one.
This is not a statement that the given constant state
has no rate, but it rules out a uniform strict contraction
argument from two-path equality alone even when J=1.

### TPR-T5b. Test of the bilateral exponential-change proposal

Extend C to the full carrier C_bi=L^2((0,infty),dx/x^2)
and extend b2,b3 by zero for x<1. The same S_a formula
now gives an invertible unitary group for ALL real a
(no projection). In t=log x this is the ordinary
translation group on h(t)=exp(-t/2)g(exp t) in L^2(R).
For the b2 seed the Fourier transform of h is
D_2(1/2+i v)/(1/2+i v), since the initial half-line
primitive is bounded. It is nonzero almost everywhere:
the explicit cutoff factor is nonzero on Re s=1/2
and zeta's boundary zeros are discrete. Therefore the
full bilateral translate span of b2 is dense in C_bi
unconditionally. To see it, orthogonality to every
translate says that the inverse Fourier transform of
the L^1 product of the two L^2 Fourier transforms is
identically zero; Fourier uniqueness and nonvanishing
almost everywhere imply a zero orthogonal state.

This is a genuine bilateral exponential recognition
completion without RH. WHY does it not imply (6)=0?
Negative shifts do not preserve the actual arithmetic
boundary x=1. For example

    S_(-log 2)b_2(x)=b_2(2x)/sqrt(2).

On [1/2,1) it equals 1/sqrt(2): squared boundary
memory is exactly 1/2. Let P_+ cut away x<1. Direct
Mellin substitution for the retained projection yields

    T P_+ S_(-log 2)b_2
      =2^(s-1/2) D_2(s) - (2^s-1)/sqrt(2).           (6a)

At any hypothetical right zero rho, its first term
vanishes but the discarded boundary contribution is
nonzero because |2^rho|>1. Thus projecting away the
boundary can make a path appear to bypass the original
zero. Such a projected completion changes the source
obligation; the omitted term has to stay in the ledger.

Can a bilateral path preserve the boundary EXACTLY?
Yes, e.g. S_(-log 2)(b_2-b_3) has no x<1 contribution:
b2=b3=1 on [1,2). But this cannot erase the original
inner factor. For any finite combination of S_a b_q,
a real (possibly negative), q=2,3, which is exactly
zero below x=1, its C transform is

    sum c_(a,q) exp[-a(s-1/2)] D_q(s).

Each term retains every right zero with at least its
true multiplicity. As the sum is the transform of a
state in C, it is H^2; it therefore has J as an inner
divisor (PGS excludes singular inner factors in J).
By (6), it lies in V. Since positive shifts already
generate V, the closure of all exactly boundary-
preserving finite bilateral paths is **exactly V**.
This excludes recovering additional source-faithful
directions merely by using backward changes.

Finally small boundary norm alone is insufficient for
the analytic observer. For 1/2<Re rho=beta, let
g_eps=eps^rho 1_[eps,2eps] in the omitted negative
region. Then ||g_eps||_Cbi^2=eps^(2 beta-1)/2 ->0, but

    rho integral_0^1 g_eps(x)x^(-rho-1)dx
          =1-2^(-rho) !=0

for eps<1/2. The negative-side exponential probe
is unbounded precisely in the required strip. An
exact rational control uses rho=3/4, eps=16^(-k),
interval [eps,16eps], k>=2: squared norm
(15/16)4^(-k), while the Mellin reading stays 7/8.
T28 norm completion in the larger carrier is real,
but does not supply vanishing source-faithful boundary
memory unless this observer is controlled. This is
the precise distinction between bilateral change and
the actual positive-support inverse.

## TPR-T6. Actual topology forces the prefix; only tail remains

For N>=2 put F_N=sum_(d<=N) I(d)/d and choose

    K_N(x)=sum_(2<=d<=N) I(d)/d b_d(x)
                -F_N b_(N+1)(x).                   (7)

Since I(1)=-1, the sum of its coefficients is one.
On 1<=x<N+1 the extra b_(N+1)=floor x, hence

    K_N(x)=-sum_(d<=N) I(d)floor(x/d)=1              (8)

by I*1=-delta. Thus the paths agree on the ENTIRE finite prefix,
not a sampled set. For ANY finite K=sum_(q>=2)c_q b_q, K(m)=1
for m=1,...,N, the first cell forces sum c_q=1. Write
K(m)=sum_(d<=m) A_d floor(m/d), A_1=1, A_d=-d c_d.
Triangular divisor inversion forces A_d=mu(d) for d<=N.
Hence c_d=I(d)/d there and sum_(q>N)c_q=-F_N.
This characterizes all admissible finite tail corrections,
retaining the actual topology prefix rather than fitting it.

Let M_N=1-K_N for any such path. On the common scalar core
use fixed lifts s->s(K_N,0), s->s(0,M_N) into C direct-sum C,
with bounded linear addition recovering the constant. The
recognized squared floor is >=N/(N+1), and the tail vanishes
pointwise. T28 norm completion with zero memory still requires
||M_N||_C->0, not proved.

For any finite path, T K(z)=zeta(s) sum c_q(1-q^(1-s)) on
Re s>1/2 (removable s=1). At a hypothetical zero rho with
beta=Re rho>1/2,

    1=|T(1-K)(rho)|<=|rho| ||1-K||_C/sqrt(2 beta-1),
    ||1-K||_C^2 >= (2 beta-1)/|rho|^2 >0.            (9)

The source-visible probe x^(1-conjugate(rho)) has finite C
norm precisely at beta>1/2, explaining the one critical
metric obstruction. Thus ONE cofinal sequence of finite
exact-prefix paths with norm error zero in the limit
would imply RH, without any separate eta estimate.

Conversely, RH implies existence of such a sequence by the
classical discrete Báez-Duarte theorem. In u=1/x,
b_q=q{1/(q u)}-{1/u}, extended by zero for u>1.
That theorem gives finite combinations of {1/(q u)}
approximating chi_(0,1) in L^2(0,infty). The combination
on u>1 equals (sum c_q/q)/u, so this scalar sum tends to
zero. Subtract (sum c_q/q){1/u}, which tends to zero in
norm because {1/u} is in L^2(0,infty). Balanced
combinations are precisely finite spans of b_q. Thus 1
is approximable on C.

For each fixed N we can impose exact prefix equality by
finite correction without losing arbitrarily close
approximation. For e_m=1-K(m), e_0=0, put
delta_d=sum_(k|d) mu(d/k)(e_k-e_(k-1)). Divisor inversion
gives sum_(d<=N) delta_d floor(m/d)=e_m for m<=N. Use

    C_N=delta_1 b_(N+1)
         +sum_(d=2)^N (delta_d/d)(b_(N+1)-b_d).

It agrees with e_m on that prefix. Each |e_m| is bounded
by sqrt(m(m+1))||1-K|| due to its exact cell measure;
each delta and ||C_N|| are bounded by a finite N-dependent
multiple of ||1-K|| (||b_q||<=q-1). Thus choosing
arbitrarily close approximants then correcting at each
fixed N gives a cofinal exact-prefix sequence. This is
an RH equivalence with existence of tail corrections,
not convergence of canonical path (7).

No finite path can be identically one in C. At L=lcm of
its finite set of scales, all b_q(L)=0, so its squared
error is at least 1/[L(L+1)] on that cell. Exact local path
equality alone cannot imply the limiting inverse.

## TPR-T7. Actual gcd correlation, exact critical tail budget

For integer-scale K, the metric is

    ||K-1||_C^2=sum_(m>=1)|K(m)-1|^2/[m(m+1)].

We need not enumerate the huge common period.
In any common period for q,r, define the centered residue
v_q(m)=b_q(m)-(q-1)/2. Then

    mean(v_q)=0,
    mean(v_q v_r)=(gcd(q,r)^2-1)/12.                 (10)

Indeed conditional on residue h modulo g=gcd(q,r), the
quotients modulo q/g and r/g are independent by CRT.
The conditional means of both centered residues are
h-(g-1)/2. Their product has mean the variance of a
uniform residue modulo g. This is an exact integer-scale
correlation, not a statistical decorrelation assumption.

For K=sum c_q b_q, put u=sum c_q(q-1)/2-1. Then

    P=mean(|K-1|^2)
      =u^2+sum_(q,r)c_q c_r(gcd(q,r)^2-1)/12
      =u^2+(1/12)sum_(d>=2) J_2(d)(sum_(q:d|q)c_q)^2. (11)

Here the positive Jordan totient J_2(d)=d^2 product_(p|d)
(1-p^-2) satisfies sum_(d|g) J_2(d)=g^2 (check prime
powers and multiply); the second identity retains the exact
divisibility cut. Define

    Delta=2|u| sum_q |c_q| q(q-1)/2
      + sum_(q,r)|c_q c_r| lcm(q,r)
               [(q-1)(r-1)/4+(gcd(q,r)^2-1)/12].

An interval partial sum of a zero-mean periodic sequence
is bounded in absolute value by its period times its
absolute maximum (complete periods cancel). Apply this
to the centered linear and centered pair terms of
|K-1|^2; Delta bounds all centered partial sums.
Abel summation with decreasing weights w_m=1/[m(m+1)]
therefore proves the exact outward tail estimate

    |sum_(m>M)|K(m)-1|^2 w_m - P/(M+1)|
            <= Delta/[(M+1)(M+2)].                   (12)

Intersect with the crude upper bound
(1+sum |c_q|(q-1))^2/(M+1). No square-root cancellation,
global common-period enumeration or RH assumption.
This is an actual arithmetic pair-correlation budget in
the cumulative critical path space, distinct from SAC's
diagonal atomic norm. It does not show these norms vanish.

## TPR-T8. Finite source-preserving correction and exact tests

For q0=N+1, the directions b_q-b_q0, q>N, vanish on
[1,N+1) and preserve sum of coefficients. A minimum
quadratic correction on a declared finite carrier is the
Gram projection, with residual square equal to the
minimal square plus the square of the orthogonal
difference. This uses the earlier minimum-response
logic on this explicit carrier, not a physical law or
assumed minimization of the true infinite norm.

Two predeclared protocols:

1. Four-scale: q=N+2,N+3,2N+2,3N+3, exact rational
   normal equations on training cells then nearest
   2^-18 coefficient grid, mass exactly preserved.
2. Multiscale: q=N+2,...,N+min(N,48)+1 and
   2N+2,3N+3,4N+4,8N+8. Sixteen deterministic coordinate
   sweeps on prefix weights floor(2^44/[m(m+1)])/2^44
   plus exact period mean square divided by training
   cutoff+1. Grid 2^-20, exact integer descent and
   exact mass preservation. This is a tail proxy,
   not asserted to be the true global minimum.

For validation the cell numerator is exact rational,
weights are rounded outward at denominator 2^72, and
(12) supplies the full omitted tail AND a lower
bound. Zero binary floating-point proof margins.
Extended combined run N=4 through 256, train 2048,
validation cutoff 524288, certifies improvement for
all seven tested N (both four-scale versus canonical
and multiscale versus four-scale). Exact replay retains
rational bounds and coefficients and each fixed topology
prefix. The resulting squared errors are not monotone
down to zero; no asymptotic extrapolation. These are
constructive upper bounds from explicit discrete paths,
not tighter bounds than PGS's existing tiny inner-gap
upper bound and not an independent numerical zero test.

### Actual two-seed exponential-path certificate

A separate replay uses only the TWO seeds b2 and b3 and
rational dilation ratios r=p/4, p=4,...,40 (the scalar
normalization of S_log(r) does not change their span).
On cells [m/4,(m+1)/4) their exact values are
floor(m/p) mod q. Thus training and validation use rational
cell weights 4/[m(m+1)] and actual q,p periodic residues.
A predetermined 32-sweep integer coordinate projection
on a 2^-20 grid retains the first cell. Validation encloses
the full norm via exact pair periods lcm(pq,dr), mean square
and Abel tail budget as in (12), not just a finite prefix.

From the explicit J_q(0) in T4, independent exact rational
artanh log series give universal lower squared gaps for the
SINGLY generated modules, even if RH holds:

    q=2: [0.039093972,0.039093973],
    q=3: [0.094788279,0.094788280].

Actual exact finite path bounds (train cell 2048, validate
through cell 262144 plus full tail, no zero scan):

    seed 2 only: [0.091646810,0.091647152],
    seed 3 only: [0.225906445,0.225908929],
    both seeds:  [0.022437727,0.022441469].

These are the particular computed candidates, not alleged
optimal finite-bank bounds. Crucially the two-seed candidate
beats **both global theoretical single-seed lower bounds**.
This is a finite rigorous demonstration of the utility of
two arithmetic change paths, while not establishing zero
common inner residue. The protocol retained the actual b2/b3
source, performed 2336 exact nonincreasing two-seed coordinate
updates, and both replay modes agree.

Replay: python -B verify_two_seed_change_module.py --check.
## TPR-T9. One lifted two-path comparison which cannot hide zeros

Let X(z)=xi(1/2+z), real even entire. Choose the analytic
weight w(z)=-(1+z)^(-3), holomorphic on Re z>0. Let N0
be the fixed two-by-two nilpotent matrix with top-right
entry 1 and N0^2=0. For a zero-avoiding path gamma define

    U_gamma=exp[N0/(2 pi i) integral_gamma w(z)X'(z)/X(z) dz]
           =I+N0/(2 pi i) integral_gamma w X'/X dz.   (13)

The retained exponential terminates exactly, including
its additive complex path memory. This is the T43/T44
finite-termination mechanism on a declared actual
log-derivative connection, not reduction modulo 2 pi.
The ordinary exp(integral X'/X)=1 on every zero-avoiding
closed loop irrespective of enclosed zeros; (13) can see
the weighted period.

For a rectangle delta<Re z<1, |Im z|<T', with no zero
on its boundary, compare right edge upwards to the
other three edges going to the same endpoint. Relative
transport is I+N0 R where R is sum of multiplicity
times w(z_r) for zeros inside. This is the residue
theorem with the exact exponential cocycle. Conjugate
pairs give real residue sums. By the inherited
verified height T=3e12, every right zero
z_r=d+i gamma, 0<d<1/2, satisfies |gamma|>T, so

    Re w(z_r)=(1+d)[3 gamma^2-(1+d)^2]/
                     [(1+d)^2+gamma^2]^3 >0.

Choose nested exhausting rectangles with delta->0
avoiding zero abscissas, height increasing avoiding
zero heights. The single relative period limit is

    R_* = sum_(right zeros) multiplicity*w(z_r),
    0 <= R_* < 12(log T+1/3)/T^3 < 1.4e-35,
    R_*=0 iff RH.                                   (14)

A conjugate pair contributes <=9/gamma^4; count partial
summation gives sum_(gamma>T) gamma^-4
<=4(log T+1/3)/(3T^3). Absolute convergence follows also
from the cubic weight and count. The rational upper
bound uses log T<30 and is replayed; a very small upper
bound is NOT a proof of zero. No new verified heights.

There is a single limiting comparison to the known
Euler-side path with no uncontrolled horizontal edges.
For R0>=T choose T' in [R0,2R0] at distance
>=1/(16 log(4R0)) from all positive heights <=4R0.
The excluded intervals have total length <=R0/2 by
the inherited count. Take R0 increasing geometrically.
The even entire xi product supplies
X'/X=sum_(Im z_r>0) 2z/(z^2-z_r^2), with no real
nontrivial zeros (for 0<s<1 the alternating eta series
is positive and 1-2^(1-s)<0). At height +/-T',
the terms with gamma<=4R0 are O(log R0) per zero
by 1/(z-z_r)+1/(z+z_r); there are O(R0 log R0).
For higher gamma terms are O(R0/gamma^2), whose
sum is O(log R0) by count partial summation.
Hence horizontal integrals of w X'/X are
O(log^2 R0/R0^2) uniformly on delta<=Re z<=1,
tending to zero.

On Re z>=1, equivalent to Re s>=3/2, the Euler
log derivative is uniformly bounded by its absolutely
convergent series. The remaining gamma/polynomial
log derivative is O(log(2+|z|)); for digamma split
its ordinary convergent difference series at n>2|s|,
bound the tail terms by O(|s|/n^2) and prefix by
harmonic sums. Closing the right path to its right
by a large semicircle therefore gives zero limiting
integral, since X'/X has no pole there and the cubic
weight beats the arc length. The normalized limiting
upward integrals are consequently

    Euler-side (Re z=1): 0,
    critical-side (Re z=delta_j): -R_*.

Their lifted return equality is ONE criterion (14),
without every-eta rates. Equality of this additive
source period remains unresolved.

Synthetic negative control: even real polynomial with
zeros +/-d +/- i gamma, d=1/4,gamma=2, has ordinary
scalar exponential holonomy one but positive cubic
lifted right-pair period. An unshifted odd weight
-1/z^3 yields zero full symmetric quartet period by
reflection, while the right-pair period is positive.
Thus symmetric path equality can conceal precisely
the signed obstruction. Not a claim of actual off-line
zeros.

### TPR-T9b. Actual center-jet corrected path and one logarithmic integral

A second route uses the odd weight w0(z)=-z^(-3) on the
right half-plane. Unlike the shifted weight it vanishes
in real part on the critical boundary and scales with
actual transverse displacement. To remove its
center-boundary pole, retain the exact source jet

    l=X''(0)/X(0),
    A(z)=-X'(z)/(z^3 X(z))+l/z^2.

Evenness gives X'/X=l z+O(z^3); hence A is analytic at
z=0. The added term is the exact derivative of -l/z
on the right half-plane, so it changes no closed period.
This is a source-determined local correction (not fitted,
not a change of the completed source). The same contour
proof of T9 applies, with A, and

    R0 = sum_(right zeros) multiplicity Re(-z_r^(-3))
       >=0, R0=0 iff RH,
    R0 < 4(log T+1/3)/T^3 < 4.5e-36.                (15)

Indeed Re(-z_r^(-3))=d(3 gamma^2-d^2)/(d^2+gamma^2)^3
belongs to (0,3d/gamma^4]; combine conjugates and use the
same count. Holomorphic weight decays cubically; the
added exact derivative decays quadratically, so the
Euler-side path remains zero in the limit.

There is an exact single critical-line logarithmic integral
for this corrected period, entirely with actual X:

    R0 = (3/(2 pi)) integral_R
       [log|X(it)/X(0)| + (l/2)t^2] dt/t^4.         (16)

We prove it without exchanging unbounded principal-value
limits. Pair the Hadamard factors of even X:
X(z)/X(0)=product_(Im z_r>0) (1-z^2/z_r^2), counting
multiplicity; l=-2 sum z_r^(-2) is real. Set a_r=-i z_r
=gamma-i d; gamma>0. Then the numerator in (16) is the
sum of log|1-t^2/a_r^2|+t^2 Re(1/a_r^2).
For a=gamma-i d, the absolute integral on t>0 with
weight t^-4 is O(gamma^-3), uniformly for |d|<=1/2 and
large gamma: for t<=gamma/2 the linear log term is
canceled and the remainder is O(t^4/gamma^4);
for t>=2gamma bound the logarithm by C+2 log(t/gamma)
and the quadratic term by t^2/gamma^2. On the middle
interval scale t=gamma u and factor a^2-t^2:
the only possible unbounded log is bounded in absolute
integral by a constant plus |log|u-1||, whose integral
is finite. The finite low-height factors are also
integrable, and sum gamma^-3 converges by the count.
Hence Fubini on the sum of absolute integrals is lawful.
The numerator is O(t^4) near t=0 by exact subtraction,
not a singular value assigned by fiat.

For Im a!=0, integration by parts and elementary residue
integration give

    integral_0^infty [log|1-t^2/a^2|+t^2 Re(a^-2)] dt/t^4
       = -(2/3) Re[a^-2 integral_0^infty dt/(a^2-t^2)].

The latter rational integral is pi i/(2a) when Im a<0
(the upper pole is -a) and -pi i/(2a) when Im a>0.
For d>0 this yields (pi/3)Re(-z_r^-3); for d<0 it
yields (pi/3)Re(-(-z_r)^-3), the mirrored positive
contribution. For d=0 the value is zero, by the continuous
limit using the same scaled logarithm domination. Summing
over positive-height factors and doubling t integrates
each conjugation/reflection quartet into exactly the
two right-half zeros, giving (16).
Thus every individual critical-line factor contributes
zero to this center-jet-corrected integral; an off-line
quartet contributes strictly positive. Pointwise
nonnegativity of the integrand is NOT assumed.

This path period also binds precisely to the earlier PGS
divided-difference hierarchy. Write h(u)=B(sqrt(u))/sqrt(u)
from PGS-T3, analytically continued to u=0 by that normally
convergent high-height resolvent identity. Since
d/dr[-(r+i gamma)^(-3)]=3(gamma-i r)^(-4),

    -h'(0) = 2 sum_(right zeros) integral_0^d
                           Re[(gamma-i r)^(-4)] dr
           = (2/3) R0.

So already PGS-T3's strict two-anchor divided difference
is an RH-equivalent equality of two anchor quotients.
The corrected center-jet operator gives a single exact
derivative and an explicit global critical-line
integral realizing that same obstruction, without any
family of eta decay estimates. Neither the derivative
nor the integral is proved zero. The small bound,
reflection symmetry, two-path amplitude equality and
finite recovery are insufficient by themselves.

## TPR-T10. Ledger and exact replay

Closed: actual two-chart analytic amplitude, explicit
exponential-jet tails, single critical metric, exact
two-seed exponential module and SCI gap identity, chart
inverse-floor obstruction, bilateral closure with exact
boundary-preserving submodule, topology-forced finite paths,
gcd-correlated tail enclosure, lifted path criteria and
center-jet-corrected integral. Open: d=0, actual cofinal
discrete path completion, R_*=R0=0, and RH. We changed the proof target, not the truth value.
Classical approximation, factorization and argument-principle
tools are attributed; no priority assertion for them.

Replay:
  python -B verify_two_path_recognition.py --check --max-n 256 --train 2048 --validation 524288 --multi
  python -B verify_two_seed_change_module.py --check

Finite exact arithmetic verifies the chart coefficients,
topology and prefix restoration, rational CRT covariance,
tail enclosures, actual correction improvements and
negative controls. The infinite analytic arguments are
the written proofs, not deductions from finite runs.
