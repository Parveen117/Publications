# NCR-1–6 — Quantitative zero–infinity rate and the complementary exponential gate

28 December 2026 (IST). Continuation of [SGCut](SIGNED_GAP.md),
pinned predecessor `cf93539cbc68a424058fb22473c8e58b4a2505f3`.
The Riemann Hypothesis and exponential non-collapse remain **open**.

## Result

On the unchanged actual ξ-source and at every fixed finite admitted
anchor, classical zero counting and positive-proportion critical-line
results sharpen the supergeometric dichotomy:

    RH:        ε_n=2 for all n,
    not RH:    lim_(n→∞) log(1/ε_n)/(n log n)=4.

The constant 4 arises from the scale of the source coordinate
u=a/(a+μ) and a squared change reading, not from a new ontology
axiom. In particular an improvement below 4 on any unbounded
subsequence suffices for RH, even if an exponential bound
ε_n≥c exp(−Cn) is unavailable. The unconditional lower bound obtained
here has the coefficient 4, not 0. Fresh complete prime-power/Gamma
Taylor evaluation also certifies arbitrary signed degree≤37 at s=29
and degree≤38 at s=31, with normalized deficits below 2.7·10^(-16). This identifies the exact scale
of the gap left by the present spectral and counting method.

The finite complementary blind ideal admits an explicit two-sided
depth-shift comparison for the gap. Thus the exponential problem can
be restricted to that ideal without losing an exponential rate.
A separate scalar Schur-innovation criterion isolates the remaining
relative source estimate. No arbitrary sign reversals are suppressed
in these statements.

## 1. Source and classical inputs

Use [SGCut](SIGNED_GAP.md),
[CSO](CHANGE_SIGN.md), [CCI](../../../RH_CONJUGATE_CANCELLATION_INDEX.md)
and [PGF](THEOREM.md). At fixed a≥3249/4,

    μ=(γ−i(β−1/2))², u=a/(a+μ),
    w_u=ν_u/[q(a)(a+μ)], k_u=w_u u(1−u).

S is the distinct conjugation-symmetric source support, accumulating
only at zero, Σ|w_u|≤2, Σ|k_u|≤4. Each real atom is from a
critical-line zero and has 0<u<1, k_u>0. Write

    M[p]=Σ k_u p(u)², E[p]=Σ |k_u||p(u)|²,
    P[p]=Σ (Re(√k_u p(u)))²=(E[p]+M[p])/2,
    ε_n=min_(p≠0, deg p<n) 2P[p]/E[p].

The roots can be chosen conjugate-paired. Both E,P are positive
definite on each finite real polynomial bank (infinitely many
real atoms), E≥P. The absolute form E is not substituted for
the original signed prime–Gamma functional M.

Besides the canonical product and the earlier finite-height
inputs, use the following unconditional classical theorems:
the Riemann–von Mangoldt estimate
N(X)=X/(2π) log(X/(2π))−X/(2π)+O(log X), and the positive
proportion result N_0(X)≫X log X (Selberg; the stronger
positive fraction in [Levinson, 1974](https://www.math.ntnu.no/emner/MA3001/2020v/2022v_MA3004/Levinson.pdf)
is more than sufficient). N counts nontrivial upper-half-plane zeros
with multiplicities; N_0 counts those on the critical line.
The first estimate also gives N(X+1)−N(X)=O(log(X+2)).
Only these orders of magnitude are needed; no numerical density
constants or new zero verification are asserted.

In particular for every fixed σ>1/2,

    S_σ=Σ_(u∈S)|u|^σ < ∞.                          (1)

Indeed |u|=O_a(γ^−2) at high γ; the dyadic shells contribute
O_a(2^((1−2σ)j)(j+1)). This geometric series converges.
Repeated zeros cannot increase the distinct-support sum beyond
the multiplicity-counted estimate.

## NCR-T1. Factorial-scale upper bound if any off-line pair exists

Suppose v is a nonreal atom. Take F_0={u:|u|≥|v|/4},
d=|F_0| and use its finite Lagrange polynomials L_v,L_conj(v).
Beyond F_0, order the remaining atoms in conjugation blocks,
of size one or two, by decreasing modulus. At each n≥d+2,
take the maximal initial block collection A_m of total size
m≤n−d. Then n−d−1≤m≤n−d, and every omitted atom y
has |y|≤|u| for all u∈A_m.

Define the real polynomial

    R_v(y)=Π_(u∈A_m)(y−u)/(v−u),
    p(y)=d_v L_v(y) R_v(y)+conj(d_v) L_conj(v)(y) R_conj(v)(y),
    d_v=i/√k_v.

Conjugation symmetry makes p real, deg p≤n−1, and
its weighted square-root evaluations at the selected pair
are i and −i. It vanishes on the rest of F_0 and on A_m.
For any omitted y and every u∈A_m,

    |(y−u)/(v−u)| ≤ (8/(3|v|))|u|.

The fixed F_0 Lagrange factors are bounded on |y|≤|v|/4.
Thus there is a finite C_v independent of n with

    |p(y)| ≤ C_v (8/(3|v|))^m Π_(u∈A_m)|u|
           ≤ C_v (8/(3|v|))^m (S_σ/m)^(m/σ).       (2)

The last step is AM–GM applied to |u|^σ. The selected pair
has E=2,M=−2. The other surviving terms have absolute energy
e≤4 sup|p(y)|² and signed energy in [−e,e]. Consequently

    ε_n ≤ 4 C_v² (8/(3|v|))^(2m) (S_σ/m)^(2m/σ). (3)

This is an explicit bound in terms of the hypothetical pair
and fixed source summability; the constants do not require
lower bounds on the separations among newly added small atoms.
Since m=n−O_v(1),

    liminf log(1/ε_n)/(n log n) ≥ 2/σ  for every σ>1/2,

and hence this liminf is at least 4. All n sufficiently large
are covered, not merely an unspecified subsequence. No off-line
zeta zero has been exhibited.

## NCR-T2. Unconditional lower bound for arbitrary signed polynomials

For all sufficiently large n there exist n distinct real
critical-line zero heights 1≤γ_1<...<γ_n≤D n with
γ_(i+1)−γ_i≥1, for some D independent of n.
To see this, partition [1,X] into unit half-open intervals.
N_0(X)≫X log X and an interval contains at most O(log X)
zeros (multiplicities included). Thus ≫X intervals contain
a critical-line zero. Choose whichever parity of occupied
interval indices is more numerous and one zero in each:
heights in different such intervals are separated by at
least one. Taking X=D n suffices. No claim about simplicity
or tiny-scale spacing is needed.

Let t_i=a/(a+γ_i²). For X≥γ≥1,

    |d/dγ [a/(a+γ²)]|
        =2aγ/(a+γ²)² ≥ d_a/X³,   d_a=2a/(1+a)²,
    k_(t_i) = ν_i aγ_i²/[q(a)(a+γ_i²)³]
              ≥ k_a/X⁴,        k_a=a/[q(a)(1+a)³].

Hence |t_i−t_j|≥d_a|i−j|/X³. Ordinary Lagrange
interpolation for every real p of degree<n gives

    sup_|y|≤1 |p(y)| ≤ Σ_i B_i |p(t_i)|,
    B_i≤ (2X³/d_a)^(n−1)/[(i−1)!(n−i)!]
       ≤ (4X³/d_a)^(n−1)/(n−1)!.

Here all t_i are in (0,1), all samples contribute to P as
positive real squared readings. Using E≤4 sup|p|² and
Cauchy–Schwarz,

    ε_n ≥ [2 Σ_i B_i²/k_(t_i)]^(−1)
        ≥ k_a ((n−1)!)² /
            [2 n X⁴ (4X³/d_a)^(2(n−1))].          (4)

This proves a strict bound on every real coefficient vector,
with arbitrary signs and reversals. Since X≤D n, elementary
factorial bounds (or Stirling) give

    log(1/ε_n) ≤ 4 n log n + O_a(n).               (5)

The argument produces a factorial-scale non-collapse, not the
requested exponential bound. D and the implied constants
depend on unconditional classical zero-distribution estimates;
their numerical values are not evaluated by the Python fixture.

Together T1 and T2 prove the dichotomy announced above. Hence
for any δ>0, a lower bound ε_n ≥ exp(−(4−δ)n log n) along
an unbounded subsequence, or even a strictly smaller liminf of
the normalized logarithmic gap, suffices for RH. In particular
ε_n≥c exp(−Cn) would suffice, but is stronger than necessary.

The matching leading rate 4 explains why this positive sampling
argument alone has no exponential conclusion. It is not an
impossibility theorem for using the actual prime–Gamma arithmetic
to improve it.

## NCR-T3. Exact finite-depth transfer through the complementary blind ideal

Let F be any finite collection of d distinct real source atoms,
b_F(y)=Π_(u∈F)(y−u), and let E_F denote their positive
contribution to E and P. Let ε_m^F be the minimum of 2P[b_F h]/E[b_F h]
over nonzero h of degree<m with the unchanged full source.
The ideal b_F R[y] is the exact complementary blindness
kernel by SGCut-T2.

Every p of degree<m+d has a unique division p=r+b_F h,
deg r<d, deg h<m; r interpolates the F readings of p.
There is a fixed L≥1 with E[r]≤L E_F[r]; e.g.

    L=max(1, 4 Σ_(u∈F) B_u²/k_u),
    B_u=Π_(v∈F,v≠u)(1+v)/|u−v|.

This follows by the finite real interpolation estimate in T2.
Since E_F[r]=E_F[p]≤P[p], we have E[r]≤L P[p].
The square-root P and E forms are norms, P≤E. Thus

    sqrt(P[b_F h])≤(1+sqrt L) sqrt(P[p]),
    sqrt(E[p])≤sqrt(E[r])+sqrt(E[b_F h])
              ≤[sqrt L+sqrt(2/ε_m^F)(1+sqrt L)]sqrt(P[p])
              ≤sqrt(2/ε_m^F)(1+2sqrt L) sqrt(P[p]),

where 0<ε_m^F≤2. The inequalities also hold if h=0.
Consequently the exact depth comparison is

    ε_m^F/(9L) ≤ ε_(m+d) ≤ ε_m^F.                  (6)

The upper bound restricts the full bank to the blind ideal.
The constant 9L is deliberately conservative and independent
of m. This upgrades the previous uniform-gap reduction
to an exponential (and factorial-rate) equivalence, for
any fixed finite real cut. The proof retains the full
complementary norm, rather than subtracting a large visible
contribution and ignoring the denominator.

For the five actual SE48 critical-line zero disks, the
source-specific interpolation constant is bounded with exact
rational interval comparisons in the associated verifier.
The finite cut does not prove positivity of every complementary
packet; it isolates the missing source estimate without losing
the requested asymptotic rate.

## NCR-T4. A scalar innovation gate for the exponential attempt

Use the real Gram banks E_n and P_n on 1,y,...,y^(n−1).
Both positive definite and P_n≤E_n. Write

    e_j = min_(monic p of degree j) E[p],
    p_j = min_(monic p of degree j) P[p],
    r_j=p_j/e_j∈(0,1].

These are positive Schur innovations in the respective actual
metrics. Finite triangular elimination gives

    D_n=det(P_n)/det(E_n)=Π_(j=0)^(n−1) r_j,
    (ε_n/2)^n ≤ D_n ≤ ε_n/2.                       (7)

The determinant inequalities follow from the generalized
eigenvalues of P_n relative to E_n, all in (0,1], with minimum
ε_n/2. A sufficient exponential gate is therefore

    Σ_(j<n) −log(r_j) ≤ C n + C_0                  (8)

along any unbounded subsequence. For example a depth-uniform
positive lower bound on the innovation ratios suffices.
A factorial-scale bound with coefficient strictly below 4
for this accumulated cost would already force RH by T1.

This is a precise scalar target corresponding to the older
Λ-source innovation programme, but note the distinction:
M_n is determined directly by the prime–Gamma derivatives;
P_n=(E_n+M_n)/2 also needs the nonholomorphic absolute
source metric E_n. A positive monomial coefficient norm or
an independently chosen Euclidean metric cannot substitute
for E_n without a faithful comparison theorem. Existing
finite signed M_n certificates do not establish (8).
The proof attempt closes the reductions, not this arithmetic
inequality.

## NCR-T5. Fresh complete prime–Gamma signed curvature jets

We also attack the finite unrestricted-sign gate directly, with a
more economical actual-source Taylor evaluation than the prior Cayley
wave composition. Set b=√a, s=1/2+b, and Q_k=Q^(k)(s)/k!.
Since q(a(1−z))=Q(1/2+b√(1−z))/(2b√(1−z)), the actual normalized
source moments satisfy

    Q(s)c_l = [z^l] Q(s+b(√(1−z)−1))/√(1−z)
             = Σ_(k≤l) Q_k b^k A_(l,k),
    A_(l,k)= Σ_(j=0)^k (−1)^(k−j) binom(k,j)
                  (−1)^l binom((j−1)/2,l).

All A_(l,k) are computed as exact rationals by the binomial identity.
The raw arithmetic curvature entries are
H_ij=Q(s)(c_(i+j+1)−c_(i+j+2)).
This gives a direct curvature Hankel construction from Q rather than
converting a high-order ill-conditioned Toeplitz bank.

For the Euler term, compute all prime powers p^ell≤C using

    Q_k^(prime) = (−1)^(k+1)/k! Σ_(p,ell≥1)
                       log(p) (ell log p)^k p^(−ell s).

Represent every retained term by the inherited directed rational
log and multiplication arithmetic. In contrast to the previous
Eulerian summation over all powers of finitely many primes, truncate
the integer prime-power value p^ell at C. Since log p≤log(p^ell)
and each prime power has a unique prime base, the entire omitted
sum in absolute value is at most

    (1/k!) Σ_(m>C) (log m)^(k+1) m^(−s)
    ≤ C^(1−s)/k! · Σ_(j=0)^(k+1)
        [(k+1)!/(k+1−j)!] (log C)^(k+1−j)/(s−1)^(j+1).

The integral bound holds when s log C>k+1 (decreasing integrand);
it is checked by directed arithmetic on every run. This tail
includes high powers of retained primes and all powers of omitted
primes, not just missing prime bases. The inherited rigorous
Gamma remainder and rational pole terms remain unchanged.

An exact unit lower triangular grid proposal R is independently
checked by enclosing A=R H R^T in the *original Q coefficient
intervals*, collecting all repeated Taylor coefficients before
interval multiplication. The coefficients of the dyadic Taylor
map are combined with an exact common denominator, and congruence
uses integer arithmetic with outward endpoints. For a leading
block of size m, positive lower diagonal d_i and
(2m |A_ij|)^2<d_i d_j imply A≥(1/2)diag(d_i), as in SGCut-T4.
The relative high-tail and arbitrary signed change bounds then follow
by precisely the same acquired-basis proof (SGCut equations 10–13).
No direct source sign is inferred if a relative diagonal enclosure
is incomplete.

Fresh results at degree request 40 dimensions, cutoff C=131072,
are below; 12,251 primes and 12,370 prime powers were retained,
with all remaining contributions enclosed. All 64 prior raw wave
intervals overlap at each anchor, via the old Cayley Taylor map.
The old 31-dimensional signed record is not used as sign input.

| Original s | Certified dimension | Arbitrary signed degree | Strict upper 1−κ |
|---:|---:|---:|---:|
| 29 | 38 | 37 | 2.370·10^(−16) |
| 31 | 39 | 38 | 2.612·10^(−16) |

Thus at both anchors κ>1−2.7·10^(−16) for their respective
certified polynomial spaces, with the same bound for every
translated packet y^r h multiplied by 15^(−r).
There is no restriction on coefficient signs or sign reversals
within these spaces. The 40-dimensional request remains
incompletely certified, not negative. An earlier independent
cutoff C=65536 at s=29 certifies dimension 36; the expanded
cutoff tightens the source enclosure. The finite verification
does not bound any depth beyond its certified dimensions.

## NCR-T6. Verification, limitations and finite-height input

The mathematical rate theorem uses actual classical zero density
and count estimates, not unknown off-line zeros as data.
The Python checks reproduce exact algebraic comparisons,
the fixed-five-cut interpolation constant derived from existing
SE48 disks, blind-ideal transfer and determinant/innovation
identities on synthetic conjugate-symmetric examples. These
synthetic controls are not actual zeros. The exact numerical
constants in (4) depend on the imported asymptotic zero-counting
bounds; no numeric value for D is claimed.

Replay:

    python3.12 -B verify_noncollapse_rate.py
    python3.12 -B verify_noncollapse_source.py --dimension 40 --anchors 29 --cutoff 65536 --output NONCOLLAPSE_SOURCE_CERTIFICATE.json
    python3.12 -B verify_noncollapse_source.py --dimension 40 --anchors 29 31 --cutoff 131072 --output NONCOLLAPSE_SOURCE_WIDE_CERTIFICATE.json

The rate verifier checks six finite blind comparisons, eight exact
innovation determinant ratios, and five synthetic factorial-isolation
controls. The wide source replay checks 1,444 off-diagonal relative
congruence inequalities and 128 prior wave overlaps. No full exponential lower bound is supplied. The new unconditional
rate bound permits exactly the leading coefficient 4 in the
non-RH alternative; excluding that alternative requires new
actual-source control of the normalized blind orientations.
There is no new ontology axiom that turns a positive change
magnitude into positive signed curvature. The full signed flux,
all-width Weil positivity and RH remain open.
No Yang–Mills work is involved.
