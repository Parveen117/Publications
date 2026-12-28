# SGCut-1–7 — Complementary blindness, the zero–infinity depth dichotomy, and arbitrary signed packets

28 December 2026 (IST). RH continuation of [CSO](CHANGE_SIGN.md),
pinned predecessor `cb92523486d7d7a0ef12aba9827ef3f85f5ea192`.
Not a proof of RH.

**Main results.** On the unchanged actual xi source, if RH fails, the
positive finite-depth orientation gap tends to zero faster than every fixed
geometric sequence. This strengthens the former uniform-gap criterion:
an exponential lower bound along *any unbounded depth subsequence*
would already prove RH. We derive the exact complementary blind ideal
at any finite verified real zero cut and show why an absolute high-tail
bound cannot alone provide that lower bound. On the positive side,
a new exact congruence of the prior complete prime–Gamma wave intervals
certifies normalized curvature greater than 1−1.1·10^(−16) for every
nonzero signed real polynomial of degree at most 30 at s=29 and s=31.
The same estimate extends to degree-unrestricted translated packets
y^r h (r≥0, deg h≤30), with an explicit geometric improvement in r.
In addition any signed mixture of up to five arbitrary monomial powers,
with no restriction on their separations or degrees, has κ>1−2·10^(−12)
at both anchors. The same sparse bound extends further to arbitrarily many
terms, at most four coefficient sign reversals, and arbitrary orders.
The full polynomial space remains open.

## 1. Retained source, native change and orientation gap

Continue [CEM](../../../RH_CUT_EQUILIBRIUM_MEMORY.md),
[CCI](../../../RH_CONJUGATE_CANCELLATION_INDEX.md),
[OQD](../../../RH_OBSERVER_QUOTIENT_DESCENT.md),
[S1–S2](../../../RH_POSITIVE_LAYER_SECTORS.md),
[LSG](../LI_SEAM_GEOMETRY.md),
[PGF](THEOREM.md), and CSO.

At a=(s−1/2)²≥3249/4 use

    q(a)=X'(a)/X(a)=Q(s)/(2√a),  Q=ξ'/ξ,
    μ=(γ−i(β−1/2))², u=a/(a+μ),
    w_u=ν_u/[q(a)(a+μ)], χ(y)=y(1−y), k_u=w_u χ(u).

The sum over distinct atoms with multiplicities ν_u is the actual
canonical-product source, not a positive measure assumed under RH.
0<|u|<1, Σ|w_u|≤2, Σ|k_u|≤4. Real atoms have 0<u<1 and k_u>0.
Conjugate atoms and weights are paired. The only accumulation point is 0.
In addition to the previously retained finite-height theorem through
T=3·10^12, this note uses Hardy's theorem (1914) that there are infinitely
many distinct critical-line zeros. This classical input implies infinitely
many real support points; it does not assume RH.

For real polynomial p keep CSO's signed curvature and absolute magnitude:

    M[p]=Σ k_u p(u)²,  E[p]=Σ |k_u| |p(u)|²,
    P[p]=Σ (Re(√k_u p(u)))², N[p]=Σ (Im(√k_u p(u)))².

Conjugate square roots are paired; real atoms have real roots.
M=P−N, E=P+N. The generator is CEM's
A=[[0,2χ],[-2,0]], cut Π=diag(1,0). Its transverse change is
(0,−2p), with E=0 iff p=0. No positive replacement of the signed source
is made. Define

    ε(p)=1+M[p]/E[p]=2 P[p]/E[p],
    ε_n(a)=min_{p≠0, deg p<n} ε(p).                  (1)

These are relative, dimensionless gap readings, not absolute cut energy.
Changing E would change the criterion. E is positive definite on every
finite polynomial bank. P also is: a nonzero polynomial cannot vanish at
all the infinitely many real atoms, by Hardy's theorem. Compactness of
the finite E-unit sphere implies

    0<ε_n(a)≤2 for each finite n, ε_(n+1)≤ε_n.      (2)

This holds even if RH is false.

## SGCut-T1. Zero–infinity duality: a supergeometric depth dichotomy

For every fixed finite retained anchor,

    RH:       ε_n=2 for all n;
    not RH:   lim_(n→∞) ε_n^(1/n)=0,
              lim_(n→∞) n^(-1) log(1/ε_n)=+∞.       (3)

Consequently RH is equivalent not just to a uniform positive lower bound,
but to existence of constants c>0, 0<b≤1 and an unbounded sequence of
integers n_j with

    ε_(n_j)(a) ≥ c b^(n_j).                         (4)

Equivalently the reciprocal gap has bounded exponential growth along
some unbounded subsequence. The same conclusion holds if (4) is replaced
by a positive root lower bound along that subsequence.

**Proof.** Under RH all k and all polynomial evaluations are real;
E=M and ε_n=2. Otherwise choose a hypothetical nonreal node v and its
conjugate. Fix *any* 0<α<1, choose η=α|v|, and form the finite set
F={u: |u|≥η}. F contains v, conjugate(v), is conjugation-invariant and
consists of distinct nodes. Let d=|F|, let L_t denote its Lagrange
polynomial, and choose d_v=i/√k_v. For j≥0 set

    p_j(y)=y^j [ d_v L_v(y)/v^j
                + conjugate(d_v) L_conj(v)(y)/conj(v)^j ].

p_j is real, deg≤j+d−1; the two selected square-root readings are i
and −i and all other F readings vanish. On the remaining atoms,
|p_j(u)|≤C_α α^j, where a finite explicit constant is

    C_α=|d_v| Σ_(t=v,conj(v)) Π_(z∈F,z≠t) (η+|z|)/|t−z|.

The selected pair has E=2 and M=−2; all other F atoms vanish.
The remainder satisfies E_tail≤4 C_α² α^(2j), |M_tail|≤E_tail.
Thus with n=j+d,

    0<ε_n ≤ ε(p_j) ≤ E_tail ≤ 4 C_α² α^(2(n−d)).    (5)

For every fixed α the prefactor is finite and independent of n.
Taking nth roots and then α arbitrarily small proves (3).
Positive finite gaps from (2) make the reciprocal logarithm legitimate.
The constants d,C_α may diverge as α decreases; no uniform rate
or finite off-line witness is inferred by exchanging these limits.
Condition (4) contradicts (3) if RH fails, and holds under RH. QED.

In particular the original target of a depth-uniform ε can be
weakened to an exponential lower bound only on a sparse bank
sequence. This result is a consequence of the old CCI finite
interpolation mechanism with arbitrary isolation radii, rather than
a newly assumed relation between the numbers zero and infinity.
Here zero is the limit of a positive normalized gap; infinity is
the reciprocal limit as polynomial depth increases. Anchor, depth,
physical time and spectral height remain distinct.

## SGCut-T2. Complementary blind ideal at a finite verified cut

Fix a finite set F of real atoms and define the low recognition
projection on polynomial evaluations by p↦(p(u):u∈F).
Its exact blind subspace is the ideal

    I_F=b_F R[y],   b_F(y)=Π_(u∈F)(y−u).             (6)

Indeed the factor theorem gives both inclusions. On I_F, all low
positive records vanish, while E[b_F h]>0 for h≠0. In particular
E_tail[b_F h]/E[b_F h]=1, exactly, when the tail is S minus F.
A finite-height verified cut has finitely many distinct low nodes,
so this obstruction applies to the cut at T as well. It applies
whether or not RH holds.

No matter how small an absolute bound on the omitted high weights,
it cannot imply a relative bound E_tail≤c E with c<1 on all
polynomials. Normalization can magnify the invisible complement.

There is an exact renormalization of the restricted source:

    k'_u=k_u b_F(u)² for u∉F,
    E[b_F h]=Σ_(u∉F)|k'_u||h(u)|²,
    M[b_F h]=Σ_(u∉F)k'_u h(u)².                    (7)

All tail weights remain nonzero, conjugation is retained, real
weights remain positive. The modified support and summability
hypotheses of T1 hold, together with infinitely many real atoms.
Hence T1 holds also for the restricted source. In particular any
hypothetical off-line pair survives removal of any finite set of
real modes, with its *normalized* negative orientation accessible
at increasing depth even when its absolute weight decreases.

One may also reduce the uniform epsilon gate exactly to the
blind ideal. In the auxiliary weighted sequence norm E, the
evaluations of I_F are dense in the real-conjugate-symmetric
tail coordinate space. To see this, specify arbitrary finitely
supported tail data, include those atoms and F inside a finite
outer set |u|≥η, and interpolate the values using real conjugate
coefficients and y^j / t^j at each chosen nonzero target t.
All outer points not selected are zero; on remaining points the
uniform error decays geometrically as in T1. Finite-support
vectors are dense because the weighted square sums converge.
This also proves density for arbitrary tail vectors by truncation.

Both E and M extend continuously in that absolute norm, since
|M(p,h)|≤sqrt(E[p]E[h]). If ε≥c>0 on I_F, it therefore holds on
the whole tail; the low real cut has ε=2. The combined ratio is
the E-weighted average, so the same bound (with c≤2) holds on
all polynomials. Conversely a bound on all polynomials restricts
to I_F. This is exact but does not prove the missing blind-sector
bound (or RH).

This is the concrete EMK complementary blindness obstruction in
the current arithmetic carrier. A positive diagonal or
nonzero-generator condition cannot erase the blind ideal.

## SGCut-T3. Attempt at the new exponential lower bound

A natural approach is to sample n distinct real atoms t_i at the
fixed anchor, with weights k_i>0, and use their Lagrange functions
L_i. Let B_i=Π_(j≠i)(1+t_j)/|t_i−t_j|. For deg p<n,
sup_|y|≤1 |p(y)|≤Σ |p(t_i)| B_i. Cauchy–Schwarz and Σ|k|≤4 give

    E[p] ≤ 4 P[p] Σ_i B_i²/k_i,
    ε_n ≥ 1 / (2 Σ_i B_i²/k_i).                    (8)

This proves positive finite gaps directly from positive real
samples, but the displayed lower bound cannot by itself meet
(4). Indeed for any fixed 0<δ<1 there are only finitely many
real atoms ≥δ, say K_δ. In every selection of n>K_δ+1 atoms,
choose a t_i<δ. At least n−K_δ−1 other nodes have distance
<δ, and all other distances are <1; all numerators ≥1.
Thus B_i≥δ^(−(n−K_δ−1)). Since k_i≤4, the right side of (8)
is ≤2 δ^(2(n−K_δ−1)). Its nth root tends to zero, regardless
of the selection, because δ can be arbitrarily small.
The bound is too crude even if RH holds.

This identifies the actual analytic task: a *relative*
positive-orientation estimate on the actual prime–Gamma source
with a merely exponential (or slower) depth loss, not a
coefficient-wise bound based on shrinking ordinary nodes. No
such full-space estimate follows from the existing source budget.

## SGCut-T4. Exact signed gap from the complete prior prime–Gamma source

The fixed-anchor signed curvature can be computed without a
zero catalogue. Put y=(2−z−z^(−1))/4; then
χ=(2−z²−z^(−2))/16. The PGF source supplies interval enclosures
of raw two-sided integer waves g_j=Q(s)L[T_j(1−2y)],
g_(−j)=g_j. Therefore the raw curvature Hankel entries are

    H_ij=Q(s)M(y^i,y^j)=Σ LaurentCoeff(χ y^(i+j),z^l) g_|l|.

This identity is checked by exact Laurent expansion. Use all
original wave intervals, collecting coefficients of each repeated
g before interval multiplication. An exact rational
unit-lower-triangular basis R is proposed by midpoint LDL
arithmetic and then checked via independent original-wave
interval congruence A=R H R^T. No sign decision uses the
midpoint. The verifier obtains positive lower diagonal entries
d_i and exact inequalities

    |A_ij|² < d_i d_j / (4 n²)  (i≠j),              (9)

with n=31. Scaling by diag(d_i)^(−1/2) and the row-sum
bound imply A≥(1/2)diag(d_i). All 31 leading blocks
inherit this lower bound. The resulting polynomial basis
f_i(y)=Σ_j R_ij y^j yields, for p=Σ v_i f_i,

    M[p] ≥ (Σ d_i v_i²)/(2 Q_hi).

For any Ht≥1, set u_Ht=a/(a+Ht²−1/4).
The actual high-sector estimates used in S1 and MOR imply

    |u|≤u_Ht, |1−u|<1 for γ>Ht,
    E_(>Ht)[p] ≤ 2 u_Ht sup_(|y|≤u_Ht)|p(y)|².

Let K_i(Ht)=Σ_j |R_ij| u_Ht^j. Weighted Cauchy–Schwarz
in that acquired basis proves

    E_(>Ht)[p] ≤ B_Ht M[p],
    B_Ht=4 u_Ht Q_hi Σ_i K_i(Ht)²/d_i.               (10)

This captures arbitrary signed combinations in the bank,
not merely signed monomials: the entire high-sector magnitude
is controlled relative to the acquired actual signed form.
For Ht=T, every zero below the cut is known real, so
E−M≤2 E_(>T). Consequently

    κ[p]=M[p]/E[p] ≥ 1/(1+2 B_T).                  (11)

The independent rational congruence at s=29 and s=31 yields
the following conservative strict upper bounds at degree≤30
(n=31); rounded upward:

| s | E_(>T)/M upper | 1−κ upper |
|---:|---:|---:|
| 29 | 5.057·10^(−17) | 1.012·10^(−16) |
| 31 | 5.124·10^(−17) | 1.025·10^(−16) |

In particular at both actual anchors, for every nonzero real
polynomial of degree≤30,

    κ[p]>1−1.1·10^(−16),       ε(p)>2−1.1·10^(−16).

This is distinct from the previous conservative determinant/
coefficient bound in CSO-T4. It uses the acquired basis to bound
the possible high-tail evaluation directly, rather than comparing
its absolute weight to a tiny monomial-basis eigenvalue bound.
The data are the prior complete prime–Gamma wave intervals,
including their previously proved analytic tails. No new
prime-Gamma evaluation or finite-height verification is claimed.

## SGCut-T5. Degree-unrestricted, arbitrary signed *translated packets*

Let U=T/2. Use (10) also with Ht=U; the verified bound gives
B_U<1. The inner real block therefore obeys
E_(≤U)[h]≥(1−B_U)M[h] for every nonzero h of degree≤30:
M[h]≤E_(≤U)[h]+E_(>U)[h].
Let λ_U=a/(a+U²) and set p=y^r h, any integer r≥0.
Then

    E_(≤U)[p] ≥ λ_U^(2r)(1−B_U) M[h],
    E_(>T)[p] ≤ u_T^(2r) B_T M[h].

Only γ>T can carry negative branch energy. Since the full low
sector includes γ≤U, its magnitude dominates E_(≤U).
The high-to-low ratio is at most

    β_r = [B_T/(1−B_U)](u_T/λ_U)^(2r).

Thus for arbitrary signed coefficients of h,

    κ[y^r h] ≥ (1−β_r)/(1+β_r) ≥ 1−2β_r.           (12)

All quantities are positive rational bounds from the verified
wave source plus the old finite-height theorem. At both anchors
the certificate proves 2β_0 < 11/10^17 and
(u_T/λ_U)²<1/15. In particular

    1−κ[y^r h] < (11/10^17)·15^(−r),               (13)
    ε(y^r h) > 2−(11/10^17)·15^(−r).

This proves a near-maximal gap for arbitrary signed coefficients
in every 31-wide translated Λ packet, with no upper degree limit.
It is more general than CSO's chosen nonnegative-coefficient
cone in the type of signs permitted, and narrower in packet width.
It says nothing about arbitrary signed mixtures of multiple
packets; interactions can cancel the protected low records.
The shift r is a zero at the accumulation endpoint y=0, not
a declaration that the whole polynomial tower has positive sign.

## SGCut-T6. Arbitrary gaps between signed powers: a sparse all-exponent bound

The shifted-packet result bounds width. A different route bounds
only sparsity while allowing arbitrary index gaps, using the five
actual simple critical-line zeros certified in
[SE48 Section 5](../../native-prime-observation-closure/sources/SE48.md).
Their ordinate centres are 14.134725141735, 21.022039638772,
25.010857580146, 30.424876126791 and 32.935061722570, each
with certified radius 10^(-6). No new zero verification is assumed.

Let x_1,...,x_m be distinct positive real source atoms, here m=5.
For a strictly increasing integer exponent list e_1,...,e_m≥0,
allow arbitrary real coefficients in p(y)=Σ c_j y^(e_j).
Any shorter list can be padded with zero coefficients at distinct
new exponents. Define the evaluation matrix V_ij=x_i^(e_j).
Its determinant is the usual Vandermonde determinant times a
Schur polynomial s_λ(x), where
λ_j=e_(m−j+1)−(m−j) is a partition. Both statements follow from
the classical alternant definition of Schur polynomials; their
equivalent semistandard-tableau formula gives nonnegative
monomial coefficients, so s_λ(x)>0 for positive x.
(See [Schur alternant and tableau formulas](https://mathworld.wolfram.com/SchurPolynomial.html).)
This is a classical algebraic input, not a new native axiom.

Cramer's rule expresses the generalized cardinal coefficient at
y as the determinant with row i replaced by (y^(e_j)) divided
by det V. Factor both alternants. For |y|≤u_T<min_i x_i,
the Schur factor has modulus at most its original value:
first take absolute values termwise in the nonnegative polynomial,
then increase |y| to x_i. The Vandermonde ratio is bounded by

    |L_i^e(y)|≤Π_(j≠i)(x_j+u_T)/|x_i−x_j| = B_i.    (14)

Crucially B_i is independent of the exponent list and the signs.
Thus

    sup_(|y|≤u_T)|p(y)|²
      ≤ (Σ_i k_(x_i)|p(x_i)|²) (Σ_i B_i²/k_(x_i)).

This controls the entire possible off-line high tail through the
protected real sample. Using Σ|w|≤2 and χ bounds as before,

    E_(>T) ≤ β E_(≤T),   β=2 u_T Σ_i B_i²/k_(x_i),
    κ[p] ≥ (1−β)/(1+β).                           (15)

The sample atom intervals follow by monotonicity of
x=a/(a+γ²). If x_i∈[l_i,h_i] and γ_i∈[g_i^−,g_i^+],
a lower k_i bound is 2 l_i(1−h_i)/(a+(g_i^+)²):
use multiplicity≥1 and q(a)<1/2 at s=29,31, from the
retained SE49 source bound |Q(s)|<10+s/2.
For B_i use upper numerators h_j+u_T and lower interval
separations max(l_i−h_j,l_j−h_i)>0. The Python replay verifies
these comparisons exactly and bounds (15) upward:

| s | upper 1−κ, any five signed powers |
|---:|---:|
| 29 | 7.074·10^(−13) |
| 31 | 1.515·10^(−12) |

Hence κ>1−2·10^(−12) at both anchors, uniformly over
all real coefficients not all zero and every selection of at
most five distinct nonnegative integer orders. The maximum
order, order gaps, and signs are unrestricted. This result
uses five retained actual source zeros and the entire
possible high sector, not a synthetic polynomial fit.
It is a sparse, not a full-width, result. Increasing the
number of terms requires protected samples and relative bounds;
the all-order blind ideal can have arbitrarily many terms.

## SGCut-T7. Unlimited signed terms with bounded sign reversals

The five-term bound actually extends to arbitrarily many terms
provided their ordered nonzero coefficients change sign at most
four times. In general use m protected positive samples,
allow at most m−1 coefficient sign changes, and give no cap on
the polynomial degree or number of nonzero terms.

For a polynomial with arbitrary real coefficients define the
radius-weighted coefficient envelope

    W(p)=Σ_j |c_j| u_T^j.

For the generalized cardinal polynomial in T6, its weighted
coefficient envelope obeys the stronger inequality
W(L_i^e)≤B_i. To check this, the Vandermonde factor is
Π_(j≠i)(y−x_j)/(x_i−x_j), whose envelope is B_i.
The Schur factor has nonnegative coefficients in the variable
y after all other variables are fixed positive. Its envelope
at u_T is its value there, divided by its value at x_i, ≤1.
The coefficient envelope is submultiplicative under polynomial
products by the triangle inequality for coefficient convolution.
This proves the strengthened cardinal inequality. Consequently
every at-most-m-term polynomial obeys

    W(p)≤Σ_i B_i |p(x_i)|.                          (16)

Now take any finite polynomial p with ≤m−1 coefficient sign
reversals. Keep the ordered list of exponent positions and
their signs σ_j, and fix the m sample values b_i=p(x_i).
Consider the nonnegative coefficient magnitudes t_j≥0
satisfying

    Σ_j σ_j t_j x_i^j=b_i   for 1≤i≤m.

The feasible set is nonempty and compact. If unbounded,
take an unbounded sequence, normalize by the sum of its
coordinates, and take a convergent subsequence on the
finite simplex. This would give a nonzero nonnegative vector
in the homogeneous kernel. The corresponding nonzero real
polynomial would have at most m−1 coefficient sign reversals
(zeros delete entries) but vanish at m distinct positive
points. Descartes' rule of signs excludes that outcome.
Thus the set is bounded, as well as closed.

The linear functional Σ_j t_j u_T^j has a maximum attained
at an extreme point of the compact polytope. Such a point
has at most m positive coordinates: if more, an admissible
nonzero null direction among those columns would give two
sufficiently small opposite feasible perturbations, contradicting
extremality. At that maximizer the polynomial has at most m
terms and the original sample values b. By (16) its envelope
is at most Σ B_i |b_i|; the original polynomial's envelope
cannot exceed this maximum.

Therefore (16) holds for every polynomial with ≤m−1
coefficient sign reversals, independently of term count and
degree. Since sup_|y|≤u_T |p(y)|≤W(p), exactly the same
arithmetic tail estimate (15) applies.

For m=5, the exact actual-source certificate consequently proves
at s=29 and s=31

    κ[p] > 1−2·10^(−12)

for every nonzero real polynomial with at most four coefficient
sign reversals, including arbitrarily large numbers of positive
and negative terms and arbitrary exponent gaps.

There is an exact limitation of this finite-sample argument:
the polynomial Π_(i=1)^5(y−x_i) has five coefficient sign
reversals and annihilates all five samples, while its envelope
is strictly positive. This is not an actual negative source
witness; it demonstrates the finite sample gate cannot by
itself control all signed changes. The blind-ideal analysis
in T2 is the full source version of this issue.

The mathematical inputs here are the classical Schur
alternant/tableau identities, Descartes' rule, polynomial
coefficient envelopes, and finite-dimensional linear programming.
No ontology premise about sign reversals has been postulated.

### Remaining gate / no new ontology axiom

The exact zero–infinity dichotomy (T1) and blind-ideal law (T2)
show how to pursue the all-order gate: derive a relative
positive-orientation inequality on arbitrary signed combinations
in the complete arithmetic source or its blind ideal, even with
exponential depth deterioration along a subsequence. Existing
prime–Gamma intervals give strong finite and shifted-packet
bounds but do not control unrestricted width. Adding an axiom
that all change readouts are positive would assume the conclusion.
No new ontology axiom is needed to state the reduced target.

The original integrated signed PGF flux, full-width Weil
positivity, and RH remain OPEN. No Yang–Mills work is involved.

### Replay

    python3.12 -B verify_signed_gap.py
    python3.12 -B verify_sparse_gap.py

Uses the prior PGF extract, with hash check against the source
summary and the full source wave data when available. The
rational interval congruence and tail comparisons are newly
executed; the prior prime–Gamma raw arithmetic is not rerun.
The exact controls cover the Laurent map on three real synthetic
atoms, rational synthetic nonreal-pair isolation with increasingly
small complementary tails, and the bound comparisons at both
anchors. Synthetic atoms are not presented as actual zeta zeros.
The sparse replay adds 60 rational synthetic generalized Vandermonde
and cardinal-envelope controls, three dense signed controls, one blind
annihilator negative control, and the two source bounds obtained from
the five retained disks, with no exponent or term cap for the
bounded-sign-reversal gate. The analytic dichotomy uses standard interpolation and Hardy's
theorem; Python finite controls do not certify an infinite
limit by numerical sampling.
