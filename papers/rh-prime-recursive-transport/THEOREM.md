# PRT-1–8 — Prime-word transport, primitive recognition and the actual RRG forcing

30 December 2026 IST. Stacked continuation of [RRG-1–7, PR #414, exact head
1187b95ad600398670cf79b8ff3f931a33f5558f](https://github.com/Monty-Dabas/Publications/blob/1187b95ad600398670cf79b8ff3f931a33f5558f/papers/rh-recursive-recognition-gate/THEOREM.md).
No new foundational or arithmetic cancellation assumption. RH remains open.

**Purpose.** Try to force the actual RRG leakage ell to zero by using
Śūnya preservation and actual prime-power transport on the recursive
binary source. Exact signed prime cancellation and fixed-prime transport
compatibility are obtained, but a nonuniformity of recognition is proved:
one fixed prime transport sends a sequence of actual periodic source states
with vanishing critical norm to a sequence converging to the negative
constant. After the unchanged source quotient the discrepancy recovers
precisely the retained RRG obstruction, with explicit geometric accuracy.
This supplies a stronger *actual arithmetic obstruction* to closing RH
by a pointwise or signed preservation argument. It is not another numerical
zero verification or a proof that the obstruction is nonzero.

## 0. Source and notation

Retain the original C=L²([1,infinity),dx/x²), its integer-step subspace,
b_d(m)=m mod d, zero extension below 1, e=1 and the actual two-seed module V
of RRG (not a manually selected positive signed-source realization).
Use P=P_V, Q=I-P, p=P e, q=Q e, d=||q||, M=M_(b2), and D_a g(x)=g(x/a)
for a>=1. RRG writes D=D_2, A=(I-M)D, C_Q=Q A|_(ran Q).
Its actual fixed-state relation is

    ell=Q M D p=-(I-C_Q)q,   ||C_Q||<=1/sqrt(2),
    ell=0 iff q=0 iff RH.                              (0)

Use [TPR](../layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md)
for the unitary Hardy map T, z=1-1/s, evaluation norm
|Tg(z)|<=|s| ||g||/sqrt(2 Re s-1), and the common inner factor J.
Use [ATC-T1](../layered-shunya/prime-gamma-flux/ARITHMETIC_TOPOLOGY_SIGNED_CORRELATION.md)
for I=-mu and the identity I*Lambda=-(I log).
[SSFT](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md)
requires retaining the original signed source when adding complementary
channels. [PML](../layered-shunya/prime-gamma-flux/PRIME_MASS_LOCAL_GENERATOR.md)
uses actual logarithmic von Mangoldt insertion rather than ordinal prime
steps. The positive comparison carrier of PML is distinct from C.
[RROC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/a91a5099de37325f79e037a24c03cae15ff2167a/calculus/00-recognition-residue/rroc/THEOREM.md)
requires guards and quotient descent for added operation objects.
The following residue transports are constructed on periodic *jump*
records, with depth and orientation retained. They are not identified
with unrestricted physical translations or with bounded operators on C.

All arithmetic below uses elementary divisor/character orthogonality,
Dirichlet convolution, the existing TPR/RRG comparison metric, not any
unproved facts on primes in progressions or the zeros of Dirichlet L-functions.
No literature-wide priority claim.

## PRT-1. Prime-word closure of periodic jump records

For N=2^n, n>=2, take a periodic jump record j(m) (period N, indexed by
positive integers) with period sum zero. Its marked primitive is
F(m)=sum_(k=1)^m j(k), F(0)=0, periodic and extended to C_int on
integer cells [m,m+1). For odd a define the exact residue action

    j_(R_(a,N)F)(m)=j_F(a^(-1)m mod N).

Integrate from the same mark F(0)=0. These are finite linear permutation
actions on jumps; R_a R_b=R_ab, R_1=I, preserving the total jump exactly.
They do not in general preserve the C norm of the integrated primitive.
The marking prevents a hidden additive constant.

For n>=3 let L=N/4. The prime 5 has order L modulo N: induction gives
v_2(5^(2^k)-1)=k+2, using that 5^(2^k)+1 has valuation one.
Consequently powers of 5 exhaust the units congruent to 1 mod 4,
and their 3-multiples exhaust the other coset. Thus actual prime words
3^epsilon 5^k (epsilon=0,1; 0<=k<L) cover every unit exactly once.
For N=4 use 3 alone. No equidistribution of varying primes is needed.

The exact unit-average operator G_N=|U_N|^(-1) sum_(a in U_N) R_a
projects jump records onto gcd(m,N)-invariant jumps. Indeed multiplication
by units is transitive on each gcd orbit, by reducing modulo N/gcd.
Write any such invariant jump as

    j(m)=sum_(c|N) alpha_c 1_(c|m)

by ordinary divisor inversion on the divisors of N. Zero period mean
gives sum alpha_c/c=0. Its marked primitive is therefore

    F(m)=sum alpha_c floor(m/c)
        =-sum_(c|N,c>1) (alpha_c/c)b_c(m).              (1)

Every b_(2^j) is in V: D_2 b_(2^j)=(b_(2^(j+1))-b2)/2 and b2 is
the admitted seed. Thus G_N maps the entire specified finite periodic
jump carrier into the old arithmetic module V. Conversely the functions
b_(2^j), 1<=j<=n, have invariant jumps, and span this finite range by
(1). This is an unconditional exact prime-word recognition completion,
with retained complementary jump memory F-G_N F. It does NOT assert
continuity of the family G_N uniformly in N in the critical norm.

## PRT-2. Exact principal and primitive dyadic decomposition

Set u_N(m)=1-1_(N|m), RRG's recursive binary union at depth n.
Its jump is 1_(m=1 mod N)-1_(m=0 mod N).
The principal/unit-averaged jump is (2/N)1_(m odd)-1_(N|m).
Integrating or checking jumps gives

    g_N=G_N u_N=(b_N+b2)/N.                          (2)

It belongs to V. It tends to zero in C: for m<N use |b_N+b2|<=m+1;
for m>=N use |b_N+b2|<=N. Hence
||g_N||² <= 2(N-1)/N²+1/N <3/N.
Meanwhile u_N→e with ||e-u_N||²=E_N<2/N² (RRG-1).
Thus the nonprincipal retained memory h_N=u_N-g_N tends to e in the
critical norm, notwithstanding exact cancellation under G_N.
In the old quotient Q h_N=Q u_N. Balancing the unit average without
retaining this channel would change the target. This is the exact
Śūnya preservation issue.

A sharper layer is the primitive dyadic increment

    B_N=(2/N)(b_N-b_(N/2))=D_(N/2)b2 in V,
    w_N=2h_N-h_(N/2)=2u_N-u_(N/2)-B_N
       =1_(1<=m mod N<=N/2).                         (3)

Here h_(N/2) is defined as above also for N/2=2, for which h_2=0.
The last equality follows by testing the residue 0, the midpoint N/2,
and the two open halves. Its marked jump is

    j_N(m)=1_(m=1 mod N)-1_(m=1+N/2 mod N).            (4)

The full positive C norm has ||w_N||<=1 and
||e-w_N||²<=1/(N/2+1)<2/N (all cells through N/2 agree).
For the actual quotient there is a stronger geometric bound:
2(u_N-e)-(u_(N/2)-e) is a signed unit pulse exactly on multiples
of N/2; its squared norm is E_(N/2). From Q B_N=0,

    ||Q w_N-q|| <= sqrt(E_(N/2)) < 2 sqrt(2)/N.       (5)

No actual projection coefficient is fitted. The source-preserving
principal channel is retained even though it is blind to Q.

## PRT-3. Actual prime Euler transport in the primitive channel

For Re s>1, summation of the jumps gives
T F(z)=sum_m j_F(m)m^(-s) for any bounded periodic primitive; partial
summation gives the same identity for Re s>0. Write chi for Dirichlet
characters modulo N, extended by zero on even numbers. Ordinary character
orthogonality on U_N gives the exact decomposition

    T u_N = [(1-2^(-s))/(N/2)-N^(-s)] zeta(s)
              +(2/N) sum_(chi nonprincipal mod N) L(s,chi).
    T w_N = (4/N) sum_(chi primitive mod N) L(s,chi).  (6)

For the second identity, the coefficient of chi is
[1-conj(chi(1+N/2))]/|U_N|. Reduction from units mod N to units mod N/2
has kernel {1,1+N/2}; a character factors through the lower modulus iff
it is trivial there. Since N is a power of 2, nontriviality there is
exactly primitivity modulo N. Its value there is -1; all other
characters drop out. The formula holds also at N=4. The primitive
characters are exactly N/4 in number. Thus T w_N is their arithmetic
MEAN, not an arbitrary extra analytic amplitude.

These twists use every actual prime power, with Euler factors
(1-chi(p)p^(-s))^(-1) in Re s>1. In particular, for every n and every
chi (including zero values on even integers) complete multiplicativity
gives the twisted ATC identities

    (I chi)*chi=-delta,
    (I chi)*(Lambda chi)=-(I log) chi.                (7)

For example each term at n on the left of the second identity equals
chi(n) I(d) Lambda(n/d), so the inherited finite divisor identity
proves it. This is signed source conservation in EACH sector with
the exact prime labels and weights. It provides no forced equality
between the different sectors' transformed data.

At a hypothetical actual off-line zero rho (Re rho>1/2), T B_N(rho)=0
and T of every V vector vanishes there. Use the RRG-5 actual bound
|T u_N(rho)-1|<=3R/N^(3/2) for |rho|<=R. Equation (3) then gives

    |(4/N)sum_(chi primitive mod N) L(rho,chi)-1|
       <= (6+3*2^(3/2))R/N^(3/2) < 15R/N^(3/2).      (8)

So on every finite right-half-plane zero head with |rho|<=R,
choosing N^3>900 R² forces the primitive mean's modulus >1/2 at
EVERY hypothetical zero on that head. This is conditional on the
existence of such a zero, not new actual zero evidence.
Even exact signed identities (7) cannot be used to set this mean
to zero: it would contradict (8) if such a zero exists. The requested
prime cancellation must control the original quotient, not simply
combine independently preserved character sectors.

## PRT-4. Exact actual prime-power cancellation and noncancelling memory

For n>=3, L=N/4, J_N=L/2=N/8.
The unique order-two element in the 5-cycle is
5^(J_N) mod N = 1+N/2. For the jump (4) this action exchanges its
two support classes with their signs, hence

    R_(5^J_N,N) w_N = -w_N.

Pair word lengths k and k+J_N. Since the actual von Mangoldt weights
Lambda(5^k)=log 5 are equal for k>=1, there is an exact signed
prime-power balance

    sum_(k=1)^L Lambda(5^k) R_(5^k,N) w_N = 0.        (9)

This is a balance on a single actual prime tower, not a statistical
claim about all primes; the all-prime signed identity is (7).
Neither (9) nor G_N w_N=0 kills the retained w_N in C.
In fact ||w_N||²>=1-1/(N/2+1) tends to one.
For the actual quotient Q the two opposing paths add to zero but
their separate states are Q w_N and -Q w_N, with limit ±q by (5).

Prime-power dilation D_a is a different lawful operation on C:
||D_a||=a^(-1/2) and D_a V⊆V. Residue relabeling R_(a,N) preserves
jump algebra but must not be identified with D_a.

## PRT-5. Fixed-prime transport: pointwise compatibility without uniformity

For odd integer a with 1<=a<N/2, R_(a,N) w_N is the periodic indicator
of a<=m mod N<a+N/2. It agrees with D_a w_N on every cell below
a+N/2: both are zero until a and one thereafter on that prefix.
Both take values in {0,1}. Hence

    ||R_(a,N) w_N-D_a w_N||² <= 1/(a+N/2)<2/N.       (10)

Thus every fixed odd prime word transports the primitive layer
compatibly in the full critical norm as N grows. This does not
give a joint uniform estimate under iteration through a moving cut.

There is a stronger concrete obstruction than simply using a
large prime word. Let

    f_N=R_(5^(J_N-1),N) w_N,   J_N=N/8,   n>=3.

Write a_N=5^(J_N-1) mod N in [1,N-1], and r_N=a_N mod (N/2).
The residue r_N is the positive inverse of 5 modulo N/2; indeed
5 a_N=1+N/2 mod N. Hence 5 r_N=1+t N/2 for some t in {1,2,3,4}.
In particular r_N>=N/10. If a_N<N/2, f_N is an indicator of the
half-length interval [r_N,r_N+N/2) in each period; otherwise it is
its negative, because the marked jumps are reversed. Thus |f_N|<=1
and it vanishes on every cell before r_N; consequently

    ||f_N||² <= 1/r_N <= 10/N,
    R_(5,N) f_N = -w_N.                              (11)

It follows that the ratio ||R_(5,N) f_N||/||f_N|| is at least

    sqrt((1-1/(N/2+1))*N/10),

which tends to infinity. One FIXED actual prime residue transport on
these progressively refined finite carriers admits NO common bounded
extension respecting their integrated C norm. The apparent contradiction
with (10) is resolved by the changing input: (10) concerns w_N at a
fixed word, (11) the source-derived penultimate prime-word state.
All jumps and marks are explicit. This is an unconditional
nonuniform-recognition obstruction, not an assumed source defect.

## PRT-6. Direct arithmetic recovery of the actual ell

Define the single fixed-prime discrepancy on the old quotient

    t_N=Q(R_(5,N) f_N - D_5 f_N),  n>=3.

By (11) and (5),

    ||t_N+q|| <= 2 sqrt(2)/N + sqrt(2/N).             (12)

Since D_5 maps V into V, Q D_5 f_N=Q D_5 Q f_N; no new quotient is used.
The full-state discrepancy R_5 f_N-D_5 f_N tends to -e, independently
of RH. The old quotient is what distinguishes a genuine zero from
this enlarged operation's endpoint.

More precisely the actual RRG forcing satisfies

    ell_N=(I-C_Q) t_N,
    ||ell_N-ell|| <= (1+1/sqrt(2))
                           (2 sqrt(2)/N+sqrt(2/N)).  (13)

This follows directly from (0), not a new comparison of different
Hilbert source norms. There is an even faster estimate if one retains
the exact residue transport endpoint instead of its bounded dilation
comparison: ell'_N=(I-C_Q)Q R_(5,N) f_N, and

    ||ell'_N-ell|| < 5/N.                            (14)

Equations (12)–(14) give explicit convergence of a *specific actual
prime-generated* family to ell. They do not bound the unknown actual
projected endpoints by quantities tending to zero. The source values
f_N are explicit; P and Q are still the original global Hardy
projections, not finite guessed recognition matrices.

In particular, uniform boundedness of the blind response
||Q R_(5,N) f_N||/||f_N|| along these actual inputs would yield ell=0.
In fact the critical amplification has a sharp subsequence law. For
each n write t in {1,2,3,4} from 5 r_N=1+t N/2. Since 2^n is periodic
modulo 5, t is constant on each congruence class of n modulo 4.
From (11)'s exact support,

    N ||f_N||² = sum_(k>=0) [1/(k+r_N/N)
                              -1/(k+r_N/N+1/2)].

On each of these four subsequences r_N/N→t/10. The positive
summands for k>=1 are bounded by 1/(2k²), and the k=0 summand is
bounded since r_N/N>=1/10. Dominated convergence proves

    N ||f_N||² -> C_t = sum_(k>=0)
            [1/(k+t/10)-1/(k+t/10+1/2)] in (0,infinity).
    ||Q R_(5,N) f_N||/(sqrt(N)||f_N||) -> d/sqrt(C_t).  (15)

Here the numerator tends to d by (5). The constant C_t can be
enclosed by its rational partial sum through k=K plus the tail
bound 1/(2K) for K>=1. Thus if RH is false the quotient amplification
grows exactly on the sqrt(N) scale along every such subsequence,
with explicit positive constants; if RH holds the quotient is zero.
This is an actual source-dependent growth dichotomy, not a finite
rank or norm-normalization proxy. No value of d is inferred from
the full-space blow-up.

Trying to deduce the boundedness merely from source preservation is
invalid: (11) proves the corresponding full-space bound false.
The remaining arithmetic target is whether the entire norm blow-up
lies in the *original* V and is invisible to Q. No result of ATC,
Śūnya signed preservation or recursive admission supplies that
annihilation automatically.

## PRT-7. An analytic actual-source negative control

Use RRG's one-seed module V_2, whose cutoff zero is
s*=1+2 pi i/log 2 (not an alleged off-line zero of zeta).
All b_(2^j), hence B_N, belong to V_2. The RRG actual bound at s* is
|T u_N(s*)-1|<28/N². For N=32, (3) gives

    |T w_32(s*)-1|<168/32²=21/128,
    |T w_32(s*)|>107/128,
    dist(w_32,V_2)>107/1792,

using |s*|<14 and Re s*=1. Both (7) and (9) are exact arithmetic
identities regardless of the source-module cutoff; the retained
primitive response demonstrably does not vanish in this actual
one-seed module. Repeating an unguarded prime-pair averaging rule there
would erase a real analytic obstruction. This is not evidence of an
off-line Riemann zero.

Finite exact checks additionally test actual CRT residue actions,
marked integration, character orthogonality (integer cyclotomic
reduction), signed Möbius/von Mangoldt coefficients on actual
integers, negative-control sign and wrap mutations, and rational
weighted tail bounds. None evaluates new Riemann or Dirichlet zeros.

## PRT-8. Ledger and next action

Closed: actual prime-word projection and its principal span, exact
primitive-character layer, all-prime twisted convolution, exact
von Mangoldt-weighted half-turn cancellation, fixed-word compatibility
with explicit tail, unbounded fixed-prime moving-cut transport, the sharp quotient amplification
dichotomy (15), and the direct forcing reconstruction (12)–(14).

Open: vanishing of Q w_N in the original two-seed arithmetic module,
equivalently the exact actual ell forcing. The analysis does not
derive the required quotient-specific uniform bound from the existing
preservation laws. No new foundational assumptions are adopted; no
original numerical upper bound on the RH gap is improved.
The next meaningful task would be to bound the actual primitive
character average confined to the OLD Hardy quotient using a genuinely
new arithmetic estimate, not to identify its signed average with a
zero norm. The unconditional prime identities instead expose why this
cannot be asserted by formal closure alone.

Reproduce using python3 -B verify.py --check and python3 -OB verify.py
--check. Frozen RRG and all antecedent proof/certificate files are
untouched. Independent proof review and independent replay remain open.
