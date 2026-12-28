# GSC — Śūnya Generative Seam Closure
28 December 2026 (IST). Continuation of [DGT](DIAGONAL_GENERATOR_TRANSPORT.md),
[NCR](NONCOLLAPSE_RATE.md), [CSO](CHANGE_SIGN.md), [PGF](THEOREM.md),
and [CWR](../../../RH_CUT_WAVE_RETURN.md).
Base: DGT PR #358, head a645841b31ffad1f26ca6aac5f70fc4f57d54a97.

**Status:** unregulated, actual-source positivity-preserving generation for
specified root seams, with no upper bound on the number of cuts. A new
real-rooted rational-cut criterion is equivalent to RH. Universal mixed
generation and RH are not proved. All source calculations use the original
prime–Gamma source, not Poisson damping, a synthetic source, or a truncated
zero sum. The previously established finite-height verification and an
external explicit zero-count bound are imported.

## GSC-T1. Generative seams without a terminal layer

At s=61 put b=121/2, a=b², Q(s)=ξ'(s)/ξ(s), q=Q(61)/(2b).
As in PGF/DGT, set δ=β−1/2, μ=(γ−iδ)², u=a/(a+μ),
w=ν/[q(a+μ)] and k=w u(1−u)=ν u²(1−u)/(a q), where ν
is the positive multiplicity. Sum over the paired canonical source
with positive heights, including conjugate partners. In particular

    Q(s)=1/s+1/(s−1)−(log π)/2+ψ(s/2)/2
         −Σ_(p,ell≥1) log(p) p^(−ell s),    Re s>1.

Use the original EMK signed curvature and its absolute energy:

    M[p]=Σ k p(u)²,     E[p]=Σ |k| |p(u)|².                  (1)

The canonical product gives Σw=1, Σ|w|≤2 (see DGT), |u|<1,
|1−u|<1 and, conservatively, Σ|k|≤4. Conjugacy makes M real
for real polynomials. The sums converge absolutely for each polynomial.
The known finite-height theorem of Platt–Trudgian gives δ=0 for
0<γ≤T=3×10^12; at such nodes k>0, u∈(0,1). For γ>T,

    |u|≤R=a/(a+T²−1/4).                                      (2)

No hypothesis on zeros above T is imposed. The derivations below use
only this height input, the actual canonical product, and the
prime–Gamma interval arithmetic. See DGT-T2 for normalization and
DGT-T3 for the absolute high-source budget B=32/(Tq).

A seam is a finite multiset F of elementary cuts t, with polynomial
p_F(X)=h(X)∏_(t∈F)(X−t), where h is a signed base polynomial.
Insertion is multiplication, and cuts commute (with multiplicities
retained); any two finite words have a common finite refinement.
For h fixed, M[p_F] is the curvature of the resulting observer.
A cut is blind at its own node exactly, regardless of depth.
There is no preferred ordering or terminal word; the empty word is
only the algebraic identity, not a physical beginning. If a statement
holds for every finite word, it holds on their algebraic union without
any analytic passage to a terminal index. That is distinct from
asserting positivity of an arbitrary infinite product.

The affine chart X=A+(B−A)u, B>A, transports t to A+(B−A)t.
Every cut contributes a positive factor (B−A)² to squared curvature;
all signs and normalized curvature are preserved after also
transporting h. In particular a seam can be represented inside any
finite rational interval. This is a coordinate transport, not the
assertion that arbitrarily translating roots in the fixed u chart
preserves their signs.

## GSC-T2. Actual arbitrary signed base, arbitrary finite cut-word

The DGT-wide certificate reconstructs the unnormalized Gram form
Q(61) M[h] on degrees 0 through 66 using 320-digit interval arithmetic.
Let R_i(X) be its rational lower-triangular monic basis (entries
R_ij/S), d_i>0 the certified lower diagonal, Q_hi the upper bound
on Q(61). For each leading dimension m≤67, the relative controls

    |G_ij| < sqrt(d_i d_j)/(2·67),   G_ii ≥ d_i

give Q(61)M[h]≥(1/2)Σ d_i c_i² for h=Σ c_i R_i.
Indeed, 2|x_i x_j|≤x_i²+x_j² bounds the total cross term
by (m−1)/(2·67)Σ d_i c_i². This holds for arbitrary real signed
coefficients, not just sampled signs. For H>1 set

    u_H=a/(a+H²−1/4),  K_i(v)=Σ_j |R_ij/S|v^j,
    B_H=4 u_H Q_hi Σ_(i<m) K_i(u_H)²/d_i.

Cauchy–Schwarz and Σ_(γ>H)|k|≤2u_H give
E_(>H)[h]≤B_H M[h]. Here |1−u|<1 follows from Re μ>0.
The replay rounds the positive summands outward, thus records
upper bounds on B_H rather than floating-point estimates.

Choose U<T with B_U<1, and let v=a/(a+U²).
Then M_(≤U)[h]≥(1−B_U)M[h]>0 for any nonzero h.
For every finite multiset F of real cuts with |t|≤L,
0<L<(v−R)/2, write n=|F|. At retained line nodes |u−t|≥v−L,
whereas above T, |u−t|≤R+L. Therefore

    M_(≤U)[p_F] ≥ (v−L)^(2n)(1−B_U)M[h],
    E_(>T)[p_F] ≤ (R+L)^(2n)B_T M[h],
    E_(>T)[p_F]/M_(≤U)[p_F] ≤ α θ^(2n),
    α=B_T/(1−B_U),  θ=(R+L)/(v−L)<1.                         (3)

All other verified-height contributions are nonnegative. If α<1,
(3) gives strict positivity at every finite word, and the
conjugate-cancellation index obeys

    M[p_F]/E[p_F] ≥ (1−αθ^(2n))/(1+αθ^(2n)),
    1+M[p_F]/E[p_F] ≥ 2/(1+αθ^(2n)).                         (4)

This is a single unregulated proof for all finite n, not a numerical
extrapolation or a bound on merely the diagonal monomials. No
coefficients of h are required to have the same sign. The root
factors, including their signs and multiplicities, are arbitrary
inside the specified seam. At m=67 the exact replay chooses
U=234444, L=5549466438219567805503/250000000000000000000000000000,
α<2.035×10^−15, θ²<0.251. These last decimals are conservative
rational inequalities. In particular E_(>T)/M_(≤U)≤
(2035/10^18)(251/1000)^n. Degree of the resulting p_F is unbounded
although degree of its arbitrary signed base is bounded.

## GSC-T3. A wider five-node seam

Use the five actual critical-line zero intervals documented in the
earlier [SE48 source](../../native-prime-observation-closure/sources/SE48.md): γ∈(14,15),(21,22),(25,26),(30,31),(32,33).
For each i use the rational enclosure [x_i^-,x_i^+] for u and
lower weight k_i^-=(x_i^-)²(1−x_i^+)/(a q_hi)>0.
Let g_ij be the positive gap between the enclosures. For any real h
of degree at most 4, exact Lagrange interpolation and Cauchy–Schwarz give

    |h(u)|² ≤ C Σ_i k_i h(x_i)²,  |u|≤R,
    C=Σ_i (∏_(j≠i)(R+x_j^+)/g_ij)²/k_i^-.

The bound includes uncertainty of the actual nodes; no approximate
zeros are substituted into h. DGT's high-source absolute weight
budget gives Σ_(γ>T)|k|≤2RB, B=32/(Tq_lo).
Thus the same proof as (3) applies with M_(≤U)[h] replaced by the
five-node energy, α=2RBC, v=min_i x_i^-, L=3/8.
Exact arithmetic verifies α<6.70×10^−18 and θ²<0.899.
Consequently for **every** nonzero real quartic-or-lower h,
every finite product of real cuts with |t|≤3/8 is positive in
the original source, including repeated or negative cut positions.
This uses actual node existence and coarse enclosures from SE48,
not a new verification of those zeros.

## GSC-T4. A different unbounded seam: all high-root products

For any finite multiset t_j∈[1/4,1], with scalar base h≠0,
we prove M[∏(u−t_j)]>0. Rescale to the equivalent
P(u)=∏(1−u/t_j), let n be the number of factors and τ=1/4.
All verified line contributions are nonnegative.

For γ>T write X=a+γ²−δ², Y=−2γδ. Thus u=a/(X+iY),
γ²≤X≤2γ², |Y|≤γ, X²+Y²≤5γ⁴, and

    a/(3γ²)≤|u|≤a/γ²,  |Im u|≤a/γ³,
    |arg k|≤2/γ+2a/γ³≤3/γ,
    |arg(1−u/t)|≤2a/(τγ³).

The argument estimates follow from arctan z≤z for z≥0 and
Re(1−u/t)≥1/2; the positive multiplicity and normalization
have no phase. Also tX≥a and t≤1 imply

    |1−u/t|²
      =1− a(2tX−a)/(t²(X²+Y²))
      ≤1−a/(5γ²).                                            (5)

Set H=max(T,(16an/τ)^(1/3)). For every γ≥H the phase
of k P² is at most 3/T+1/4<1/2 in absolute value, hence
Re(kP²)≥|kP²|/2. If H=T all high modes contribute positively;
there are infinitely many actual high modes by the zero count.
If H>T, the total potentially negative part from T<γ<H is
bounded by 4 exp(−an/(5H²))=4 exp(−H/320), using (5) and
Σ|k|≤4. It remains to exhibit a positive actual contribution
larger than this bound.

## GSC-T5. Positive source survival beats the negative intermediate band

Use the explicit zero-count estimate of E. Hasanalizade,
Q. Shen and P.-J. Wong, *Counting zeros of the Riemann zeta
function*, J. Number Theory 235 (2022), 219–241, Cor. 1.2:

    |N(Y)−Y/(2π) log(Y/(2πe))|
      ≤0.1038 log Y+0.2573 log log Y+9.3675,  Y≥e.

Source: https://www.math.nsysu.edu.tw/~pjwong/stuff/CountingRiemannZeros.pdf
The coarse error log Y+10 suffices. For Y≥T² the difference of the
main terms at 2Y and Y is at least Y log Y/16: use
2πe<24, sqrt(Y)>24 and 2π<8. The sum of the two errors is
at most 2 log Y+21, smaller than the main-term difference.
Consequently there exists an actual zero with H²<γ≤2H²,
whether or not it lies on the line. For this zero

    Σ_j |u|/t_j ≤ na/(τ H⁴)=1/(16H),
    |P(u)| ≥ ∏(1−|u|/t_j) ≥ 1−Σ |u|/t_j > 1/2.
    |k| ≥ a/(18 q γ⁴)>1/(288 H⁸).

Here q<1 follows from the certified Q enclosure, a>1,
ν≥1, and |1−u|≥1/2. The single mode therefore contributes
Re(kP²)>1/(2304 H⁸). The exact integer inequality

    9216·320^20·20! < T^12

implies 4 exp(−H/320) < 1/(2304 H⁸) for H≥T, through
exp(H/320)≥(H/320)^20/20!. This completes GSC-T4 for every
finite word, with no growth restriction on n, and does not
require verification at H² or any other n-dependent height.
The existence of a zero in the distant height band, not its
critical-line status, is all that is used. For n=0 positivity
also follows from H=T. The proof is unconditional given the
published finite-height and count inputs.

## GSC-T6. Complementary blindness and the mixed-cut gate

T3 and T4 jointly cover each real root position in (0,1),
but separately, not under arbitrary composition. For a given word F
let L_F[P]=Σ k p_F(u)²P(u), m_j=L_F[X^j]. Exact insertion is

    M[p_(F+t)]=m_2−2t m_1+t² m_0.                             (6)

For m_0>0 the minimum over t∈[0,1] is at t*=clip(m_1/m_0,0,1).
The entire one-step gate is therefore the scalar inequality
m_2−2t* m_1+(t*)²m_0≥0 (strict >0 suffices).
The unbounded-real-axis sufficient condition is the Schur residual
m_2−m_1²/m_0≥0. These readings are exact finite linear
combinations of the actual prime–Gamma jets. A zero of a cut
removes precisely that atom, but provides no sign for a complex
residual. The earlier EMK complementary-blind innovation problem
is now a one-step quadratic in the root location, at each word.

As a negative control, take synthetic nodes 3/4, 1/4±i/10,
w=u/Σu, k=w u(1−u). Exact arithmetic yields
M[X−1/4]=5483/200000, M[X−3/4]=111/5000, but
M[(X−1/4)(X−3/4)]=−111/500000. This is NOT an actual ξ source,
nor a counterexample to the full sector theorems T3–5.
It refutes the generic inference from individually positive
one-cut readings to their combined reading. It also shows
why (6) requires fresh sign control.

## GSC-T7. RH iff universal positivity of the rational cut monoid

The global mixed gate is exact, and needs only products of
elementary rational cuts, not arbitrary polynomial coefficients.

**Theorem.** At the fixed actual anchor s=61, RH is equivalent to
M[∏_(t∈F)(X−t)]≥0 for every finite multiset F⊂Q∩(0,1).
Under RH the inequalities are strict: there are infinitely many
distinct line nodes, and a nonzero polynomial has finitely many roots.

Proof of converse. For u not real put w=δ+iγ, so
2u−1=(a+w²)/(a−w²)=(ω+ω⁻¹)/2, ω=(b+w)/(b−w).
The gain max(|ω|,|ω|⁻¹)>1. For real line nodes the gain is 1,
and at heights γ→∞ the gain tends to 1 uniformly in |δ|≤1/2.
If any off-line node exists, a largest gain G>1 is attained at
a nonempty finite set, and the remaining gains have a uniform
bound G_2<G, G_2≥1. For each dominant node select λ=ω or
ω⁻¹ with |λ|=G. Distinct dominant nodes cannot have equal
λ²: equality λ_i=λ_j gives identical u, while λ_i=−λ_j
would give u_i=1−u_j, impossible since both have |u|≤R<1/4.
Likewise λ²/G²≠1 (real λ would make u real). Aggregate
multiplicity at each node; k≠0.

Let C_n(X)=T_n(2X−1), where T_n is the Chebyshev polynomial
of the first kind. Its n roots are real and strictly in (0,1).
The elementary identity C_n(u)²=(λ^(2n)+2+λ^(−2n))/4 gives

    M[C_n]=G^(2n) B_n + error_n,
    B_n=Σ_j c_j ζ_j^n,  c_j=k_j/4,  ζ_j=λ_j²/G²,
    |error_n|≤8G_2^(2n).

For the remaining nodes bound |C_n(u)|≤G_2^n; at the
dominant nodes the residual after extracting λ^(2n)/4
has modulus ≤3/4. Use Σ|k|≤4. The B_n are real by conjugacy,
the ζ_j distinct unit phases not equal to 1, c_j≠0.

Here is a finite-window sign proof rather than an appeal to
an infinite-depth limit. Put A=Σ|c_j|>0, V=Σ|c_j|²>0,
A_1=2Σ |c_j|/|1−ζ_j|,
A_2=2Σ_(i≠j)|c_i c_j|/|1−ζ_i conjugate(ζ_j)|.
Over any W consecutive integers the geometric-sum identity yields
|mean B_n|≤A_1/W and mean |B_n|²≥V−A_2/W.
Choose a finite integer W with A_1/W≤V/(8A), A_2/W≤V/2.
As |B_n|≤A, mean |B_n|≥V/(2A); the mean of the
negative part is ≥3V/(16A). Hence some n in every such
window has B_n≤−V/(8A). Choose finite N with
8(G_2/G)^(2N)≤V/(16A). In the window starting at N,
there is a strict negative M[C_n]. This is a finite witness
even if its required depth is unknown and arbitrarily large.

Divide out the nonzero leading coefficient to make C_n monic.
Approximate its real interior roots by rational roots in (0,1).
All evaluation magnitudes of individual factors at actual nodes
are at most 2. If the position errors are ≤ε, telescoping
gives |p−q|≤n ε 2^(n−1), |p²−q²|≤n ε 4^n.
Then |M[p]−M[q]|≤4 n ε 4^n, preserving a strict negative
value for sufficiently small rational ε. This contradicts
universal rational-word positivity. QED.

No assumption of positivity has been inferred from the fact
that each seam is finite. Rather, *a uniform local rule valid
at every generated seam* would imply all finite words, and
T7 shows this is sufficient for RH. T6 identifies the
unproved arithmetic rule exactly. The finite-window argument
uses arbitrary finite windows and finite witnesses; it does not
posit an observer at an infinite endpoint of the tower.

## Replay and provenance

Run from this directory:

    python -B verify_generative_seam.py

The standard-library replay independently reconstructs Q through
order 136 at s=61 (prime cutoff 65536; 6542 primes, 6635 prime
powers; bounded Gamma and prime remainders); checks the pinned
DGT-wide Q and basis digests, 67 positive diagonals and all 2211
relative cross-controls; proves rational constants for seven
signed-base seams and the wider five-node seam, checks integer
inequalities for T4–5 and the synthetic mixed-word and Chebyshev
identities. It writes GENERATIVE_SEAM_CLOSURE_CERTIFICATE.json.
The external height and count theorems and the symbolic
all-order argument are mathematical inputs, not claims that
Python enumerates every word or independently proves those
external results.

**Gate ledger:** closed — restricted unregulated generative
semigroups, arbitrarily long cut words, rational-cut RH equivalence;
open — the mixed-word local variance/endpoint condition for the
actual source at every word. No all-order signed-polynomial
positivity, real-shear clearance at the full unit disk, nor RH
is asserted.
