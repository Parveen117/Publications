# SII — Śūnya Intrinsic Infinity: refinement-invariant native cut law
28 December 2026 (IST). Continuation of [SCR](COMPLEMENTARY_RESIDUE.md),
[GSC](GENERATIVE_SEAM_CLOSURE.md), [DGT](DIAGONAL_GENERATOR_TRANSPORT.md)
and [SDT](DIAGONAL_TANGENT.md).
Reviewed predecessor: Publications PR #360, head
279470cc4838601a54319e30e33d6b10b73110a1.

**Status.** Exact source-faithful refinement intertwiner, intrinsic
complementary cut and shear, and arbitrary-word-length original
source positivity for a restricted native cut family. Seven
unrestricted exceptional native cuts may be attached to any
word in that family, in a scalar base; a separate signed quartic
base theorem is proved. Every finite rational native cut word being
positive is equivalent to RH. Unrestricted mixed positivity
and zero actual shear remain open. All refinement identities
are exact for the original, undamped source.

## SII-T1. Intrinsic infinity and chart change

Every open finite rational interval (l,r) admits the bijection
x↦(x−l)/(r−x) onto the positive real ray and an analogous
rational bijection on rational points. Refining l,r does not
impose a maximum number of distinct readings. This formalizes
an aspect of the intrinsic-infinity intuition but is NOT a
positivity theorem: re-expressing a source and discarding all
its modes outside a subinterval are different operations.

Use actual ξ canonical-pair parameters as in SCR:

    μ=(γ−iδ)², δ=β−1/2, q(a)=Q(1/2+√a)/(2√a),
    u_a=a/(a+μ), k_a=ν a μ/[q(a)(a+μ)^3],
    Q(s)=1/s+1/(s−1)−(log π)/2+ψ(s/2)/2
         −Σ_(p,ell≥1) log(p)p^(−ell s), Re s>1.

The canonical product gives q(a)=Σν/(a+μ), real and
positive for a>0 (conjugacy and Re μ>0). Use the canonical
source through analytic continuation, not the Euler sum
outside its convergence domain. Re μ>0 follows, e.g., from
the prior Platt–Trudgian height verification; all actual heights
γ≤T=3×10^12 lie on the line, and γ>T implies Re μ>0.
The grouping is over positive heights, including conjugate
partners and positive multiplicity ν. In particular
|u_a|<1 and |1−u_a|<1, and all sums below for bounded
observers converge absolutely from the zero count.
For actual modes |Im μ|≤Re μ: this is immediate on the
line and for γ>T follows from |Im μ|≤γ and
Re μ≥γ²−1/4. Hence |1/(a+μ)|≤2 Re(1/(a+μ)).
Summing gives Σ|ν/[q(a)(a+μ)]|≤2 and therefore
Σ|k_a|≤2 (we use the conservative bound 4) at every
positive anchor.

Let A=λa, λ>0 and d(u)=1+(λ−1)u. Exact transport is

    u_A=φ_λ(u_a)=λu_a/d(u_a),
    d=(A+μ)/(a+μ),
    q(A) k_A = λ q(a) k_a / d³.                            (1)

The Möbius maps form a multiplicative action
φ_λ∘φ_ρ=φ_(λρ). Since Re μ>0, all denominators are nonzero.
This is a change of finite seam chart, not an assumption
that the source changes.

## SII-T2. Half-density intertwiner and complementary curvature

Work with the unnormalized original source forms

    B_a(p,h)=q(a)Σ k_a p(u_a)h(u_a),
    E_a(p)=q(a)Σ |k_a||p(u_a)|².

Take real-conjugacy-preserving bounded observer functions on
the node set. For A=λa define the *transported observer*

    (U_(A←a)p)(u_A)=λ^(-1/2) d(u_a)^(3/2) p(u_a).          (2)

The complex fractional power uses the difference
log(A+μ)−log(a+μ) of right-half-plane principal logarithms;
therefore it is conjugacy-preserving and the factors compose
exactly. Both it and its inverse are bounded for fixed anchors
because (A+μ)/(a+μ) is bounded above and away from zero.
Equations (1)–(2) give term by term

    B_A(U p,U h)=B_a(p,h),       E_A(U p)=E_a(p).           (3)
    U_(L←A) U_(A←a)=U_(L←a),  U_(a←a)=I.

Thus all relative signed curvature readings B_a(p,p)/E_a(p)
and every Gram determinant in a transported observer frame
are invariant under arbitrary finite refinements, including
their inertia and blind ideals. This is true without any
positivity assumption. The absolute energy equality follows
because |λ^(-1/2)d^(3/2)|²=|d|³/λ.
For a continuous log-anchor τ=log a these same equations
give the covariant parallel-transport rule

    ∂_τ u=u(1−u),  ∂_τ log(qk)=1−3u,
    (∂_τ+u(1−u)∂_u)p=(3u−1)p/2.

The corresponding derivative of B_a(p,h) vanishes when both
observers are parallel. The finite identities (1)–(3), rather
than a differential limit, establish exact path independence.

For clarity about the required observer frame, set
r=1−1/λ, v=u_A. The transport of u^i, 0≤i≤m, is

    U u^i=λ^(-i−1/2) v^i (1−rv)^(-i−3/2)
         =λ^(-i−1/2) Σ_(j=i)^m binom(m−i,j−i)(−r)^(j−i)
                         v^j/(1−rv)^(m+3/2).

The last equality is a finite triangular change of basis.
Its determinant equals λ^(-(m+1)^2/2). Hence if G_A^cov
is the q-weighted Gram bank in the common-denominator
frame v^j/(1−rv)^(m+3/2), then
det G_A^cov = λ^((m+1)^2) det G_a. This does NOT assert
the same invariant for the raw untransported polynomial bank.

## SII-T3. Intrinsic native cut and shear

For a real cut label η>0 in the fixed μ-coordinate, its
appearance in chart a is t=a/(a+η)∈(0,1). Define

    C_η(u,t)=(u−t)/(u+t−2ut)=(η−μ)/(η+μ).                 (4)

This is an orientation-labelled residue with a completely
anchor-independent normalization. Its complementary
orientation is −C_η, with the same blind zero.
Under φ_λ, both u and t transport, and (4) remains unchanged.
Moreover the multiplication operator commutes with U:

    U_(A←a)(C_η p)=C_η U_(A←a)p.

Every finite word of these native cuts is therefore
refinement invariant termwise, not merely at a selected
tower depth. In particular the exact signed reading after
the word is invariant, and |C_η|<1 for every actual mode
since Re μ>0. Hence E_a[C_η p]≤E_a[p], with strict
inequality for nonzero energy. This absolute-energy
contraction does not prove signed positivity.

The intrinsic cut generator and relative-change law are:

    ∂_(log η) C_η=(1−C_η²)/2,
    (C_η2−C_η1)/(1−C_η2 C_η1)=(η2−η1)/(η2+η1).

Direct substitution verifies the identities and no branch
choice or privileged reference cut is needed.

The complementary separation has its own projective invariant:

    σ(μ)=Im(u_a)/(|u_a||1−u_a|)
         =−Im μ/|μ|=2γδ/(γ²+δ²).                         (5)

Indeed u/(1−u)=a/μ, and
Im(u/(1−u))=Im u/|1−u|². Thus

    (u−conjugate(u))²/[|u|²|1−u|²] = −4 σ(μ)²

represents the normalized negative pair separation and
is invariant at every anchor, even an arbitrarily refined
chart. In particular a hypothetical off-line mode cannot
become genuinely diagonal just because its displayed u is
very close to zero. The σ²-weighted absolute energy
Σ q(a)|k_a||p|²σ² and its ratio to E_a are likewise invariant
under (2). For p=1 at a reference chart the ratio vanishes
iff RH; its absolute modal energy is not a sign test obtained
from a finite holomorphic jet. Do not infer its vanishing
from invariance.

## SII-T4. Uniform signed native-word closure at the reference source

**Theorem.** At a=(121/2)² put P(μ)=∏(μ−η_j)/(μ+η_j)
(the opposite orientation of (4)). For every finite word
0<η_j≤T²/8, M_a[h(u_a)P]>0 for all nonzero real polynomials
h of degree ≤4. The same holds at every other anchor for
the transported base (2), because native multiplication
commutes with transport. Separately, with scalar base the
word admits up to **seven** additional native cuts with
arbitrary positive real η, repeated or mixed, without losing
positivity. These two allowances are separate, not combined.

This is genuine arbitrary-length native generation, with
a fixed parameter domain intrinsic to μ, not a chart-relative
root interval. The proof uses actual high-source survival.

Write S=Ση_j, V=max(T,√S), z=V²/γ², x_0=a/V².
For γ>T we have |μ|=γ²+δ², Re μ≥(99/100)γ²,
|μ+η_j|≤(113/100)γ², |Im(1/μ)|≤1/γ³.
Thus |η_j/μ|≤1/8, and 4(99/100)>3(113/100)² gives

    |(μ−η)/(μ+η)|²=1−4η Re μ/|μ+η|² ≤ 1−3η/γ²,
    |arg((1−η/μ)/(1+η/μ))|≤3η/γ³.

The latter follows by bounding both arguments by
(8/7)|Im(η/μ)|. Consequently

    |P|²≤e^(−3S/γ²), |arg P| (unwrapped)≤3S/γ³.          (6)

For γ≥V the lower bound follows from
log(1−s)≥−(8/7)s, log(1+s)≤s for 0≤s≤1/8:

    |P|² ≥ exp(−(30/7) Ση_j/γ²) ≥ e^(−30/7)>1/243.

The previous actual-source bounds from SCR are

    ν a/(18qγ⁴)≤|k|≤ν a/(qγ⁴), |arg k|≤3/γ,
    |u|≤a/γ², |Im u|≤a/γ³.

The entire γ≤T part contributes nonnegatively.
Put C=e^(i arg k/2)P/|P| (γ>T, P≠0).
Then |C−1|≤(3/2+3z)/γ, and

    Re(kP²h²)=|k||P|²[(Re(Ch))²−(Im(Ch))²].              (7)

Write h=Σ_(i=0)^d A_i(u/x_0)^i, d=4, K=Σ|A_i|>0.
The telescoping-power identity gives
|h|≤K(1+z)^d,
|Im h|≤dK(1+z)^d/γ, and therefore
|Im(Ch)|≤(d+3)K(1+z)^(d+1)/γ. As in SCR, split at V.
For T<γ≤V (empty if V=T), z≥1 and S=V²,
(1+z)^(2d+2)≤2^(2d+2)z^(2d+2);
e^(−3z)≤(2d+5)!/(3z)^(2d+5), so the factor γ^−6
turns into V^−6. For γ>V, use (1+z)^(2d+2)≤2^(2d+2),
drop the exponential, and use the dyadic zero count.
Specifically the earlier explicit Hasanalizade–Shen–Wong
count gives N(Y)≤Y log Y for Y≥T and
Σ_(γ>V) νγ^−6 <5 log V/V⁵ (SCR-T4).
The total negative part is therefore bounded by

    N_-≤(a/q)K² C_- log V/V⁵,
    C_-=(d+3)²2^(2d+2)((2d+5)!/3^(2d+5)+5).             (8)

Here and below all multiplicities are included.

For the positive lower bound use five disjoint bands
(l_i V,(l_i+w)V] with l_i=1,8/7,7/5,2,4,
w=1/20, M=81/20 the largest endpoint multiplier.
By the explicit zero count
|N(Y)−Y/(2π)log(Y/(2πe))|≤log Y+10 for Y≥T,
each band contains at least w V log V/32 zeros:
the main-term derivative on [V,6V] is ≥log V/16,
and combined endpoint error ≤3 log V+22≤w V log V/32.
No zero in these bands is assumed to be on the line.

The projected coordinates y=Re(u)/x_0 for each band
lie in I_i=[(999/1000)/(l_i+w)²,1/l_i²] because
X_γ²+Y_γ²≤(1000/999)γ⁴, X_γ≥γ² (SCR).
Exact rational Lagrange interpolation gives, for one
point y_i in each enclosure,

    K≤C_interp max_i |Σ A_j y_i^j|,
    C_interp=Σ_i ∏_(j≠i)(1+upper(I_j))/gap(I_i,I_j)
             < C_0=2000.

The replay checks the strict inequalities on the enclosures.
Thus at least one whole band has real projected reading
greater than K/C_0 in absolute value. At γ≥V,
|h|≤K and |h−Σ A_i y^i|≤dK/V; together with
|C−1|≤(9/2)/V the error is <K/(4C_0).
The difference of squares in (7) exceeds K²/(2C_0²).
Using |P|²>1/243, |k|≥ν a/(18q(MV)^4), and the
count in this band gives

    Positive≥(a/q)K² log V/(C_+ V³),
    C_+=18M⁴·243·2C_0²·32/w.

Subtract (8) to obtain the quantitative lower bound

    M_a[hP] ≥ (a/q)K² log V/V³ [1/C_+−C_-/V²] >0.       (9)

The exact rational constants satisfy C_+ C_-/T²<0.132.
Thus this is an undamped positive Gram theorem of
dimension five for *every finite native word* in the stated
range. There is no numerical enumeration of the word length.

## SII-T5. Seven arbitrary exceptional native cuts

In the scalar-base case let R(μ)=∏_(i≤r) (μ−ζ_i)/(μ+ζ_i),
r≤7, each ζ_i>0 entirely arbitrary. On γ>T each factor
has modulus <1, regardless of ζ_i, and imaginary part
bounded by

    2 ζ_i γ/(γ²−1/4+ζ_i)² ≤ 1/γ.

For the last inequality maximize ζ/(c+ζ)² at ζ=c,
giving 1/(4c); c=γ²−1/4. The product telescoping identity
then yields |R|≤1, |Im R|≤r/γ. Equation (7) applied
to R gives |Im(CR)|≤(r+3)(1+z)/γ.
The same split and dyadic bound used in (8), now
with d=0 in the exponent and prefactor (r+3)², proves

    N_-≤ (a/q) C_- log V/V⁵,
    C_-=(r+3)²·4(5!/3^5+5) ≤178000/81.

For the positive contribution, at γ≥V set v=V²/μ,
α_i=ζ_i/V². Then R=H(v)/J(v) where

    H(v)=∏(1−α_i v)/(1+α_i),
    J(v)=∏(1+α_i v)/(1+α_i).

H has real coefficients, degree ≤7, and coefficient ℓ¹
norm exactly 1 (alternating coefficients). Also |J|≤1 and
|arg J| unwrapped≤r/γ because Re v>0 and each
(1+α_i v) has argument between 0 and arg v.
Choose eight disjoint bands with multipliers
1, 5123/5000, 1381/1250, 12631/10000, 15557/10000,
4257/2000, 33799/10000, 5; width w=1/100;
M=501/100. As above the projected y=Re v lies between
(999/1000)/(l_i+w)² and 1/l_i²; this follows directly
from Re μ=γ²−δ² and |μ|²=(γ²+δ²)².
The exact Lagrange coefficient-norm bound for degree ≤7
on these disjoint enclosures is <C_0=250000.
Again one whole band has |H(y)|>1/C_0.
At γ≥V, |H(v)|≤1, |H(v)−H(y)|≤r/V.
The error from the unit phase C |J|/J is at most
(9/2+r)/V, hence the total error is <1/(4C_0).
The real-minus-imaginary squared reading is >1/(2C_0²),
and the factor |J|^−2≥1 only improves this positive bound.
The same counting and positive-band argument yields (9)
with K=1 and these new constants. The replay verifies

    C_+ C_-/T² = 16821401034267/62500000000000 < 0.270.

Hence arbitrary-length restricted native generation can
survive seven further cuts at completely unrestricted
positive native parameters. This is an analytic consequence
of actual source counts, not a claim that the original
restricted family can be reentered after each exception.
Both T4 and T5 commute with anchor transport.

## SII-T6. Native-word criterion: finite negative witness for off-line shear

**Theorem.** RH is equivalent to B_a(P,P)≥0 for every
finite word P of (4) with positive rational η. This is
anchor-independent with the reference observer transported
as in (2). Under RH all k>0 and only finitely many nodes
are blinded by a finite word, so B_a(P,P)>0.

Conversely suppose a nonreal μ exists. Its real part
α=γ²−δ² is positive, tends to infinity with height, and
the least real part α_0 among nonreal nodes is attained at
a nonempty finite set. Choose a finite native blind prefix
H=∏ C_η over real modes η≤α_0. H leaves all dominant
nonreal modes unblinded. The parameters of H may initially
be real rather than rational. Write c_i=q(a)k_i H(μ_i)²,
where here arguments are in the intrinsic μ-coordinate.
Then Σ|c_i|<∞, and for nonreal dominant μ_i=α_0+iβ_i

    B_a(H e^(−tμ), H e^(−tμ))
      = e^(−2α_0 t) [B(t)+e(t)],
    B(t)=Σ_(dominant) c_i e^(−2itβ_i),
    |e(t)|≤ (Σ|c_i|) e^(−2t g)

for a positive gap g between α_0 and every larger surviving
real part. Existence of the gap follows from discreteness
and growth of Re μ; duplicates are aggregated by multiplicity.
B is real, all coefficients nonzero, and all frequencies
β_i distinct and nonzero.

Choose a positive rational step ε so small that phases
ζ_i=exp(−2iεβ_i) are distinct, none equals 1. On the
finite dominant set this is possible by bounding all
|2εβ_i| and |2ε(β_i−β_j)| strictly between 0 and 2π
when the difference is nonzero. Let A=Σ|c_i|,
V_0=Σ|c_i|²>0. Over any W consecutive integers n, exact
geometric sums imply

    |mean B(nε)| ≤ A_1/W,
    mean |B(nε)|² ≥ V_0−A_2/W,

where A_1=2Σ|c_i|/|1−ζ_i|,
A_2=2Σ_(i≠j)|c_i c_j|/|1−ζ_i conjugate(ζ_j)|.
Choose finite W with A_1/W≤V_0/(8A) and
A_2/W≤V_0/2. Since |B|≤A, the mean of its negative part
is at least 3V_0/(16A). Thus every such window has some
B(nε)≤−V_0/(8A). Choose a finite starting n so that
the remaining-source bound ≤V_0/(16A). In the resulting
finite window one rational t=nε>0 has strictly negative
heat-reading curvature. This does not require finding the
hypothetical actual frequencies numerically.

Convert that negative reading into a finite native word,
not an infinite product observer. For a positive integer m
put L=2m/t, a rational native parameter. On every fixed
μ with |μ/L|≤1/2, the principal local logarithm satisfies

    log C_L = log(1−μ/L)−log(1+μ/L)
            = −2μ/L −2Σ_(j≥1)(μ/L)^(2j+1)/(2j+1),
    |m log C_L+tμ| ≤ (8/3)m(|μ|/L)^3.

The loose numerical factor follows by summing the geometric
majorant 2x³/(1−x²). For all actual nodes |C_L|<1 and
|e^(−tμ)|≤1. Given the strict negative margin ε_0, choose
a finite set of nodes with omitted Σ|c|<ε_0/8. The
difference of the two squared readings on the omitted tail
has absolute value <ε_0/4 for every m. On that finite set,
choose a sufficiently large but finite integer m so that
|μ/L|≤1/2 and the above explicit log-error bound makes
the difference <ε_0/4. For example |e^z−1|≤|z|e^|z|
applies to twice the error; m^−2 makes this attainable.
Then B_a(H C_L^m,H C_L^m)<0. Finally approximate
the finite real blind parameters in H by positive rational
numbers: each finite-node evaluation is continuous in
positive η, and |C_η|≤1 bounds tail differences uniformly.
A sufficiently accurate rational approximation preserves
the negative sign, using again a finite node set and
absolute tail budget. We obtain a finite rational native
word contradicting the proposed positivity.

The witness uses one finite blind prefix and a repeated
single native cut. No analytic assertion at an endpoint
called infinity is made. The native-word criterion is
strictly a characterization; T4 and T5 close only
restricted families and do not prove the required sign for
unrestricted η.

## SII-T7. Actual prime–Gamma rational readout and exact replay

For fixed anchor a=b² the identity

    Q(1/2+b√(1−z))/√(1−z)
      = 2b Σ_(j≥0) a^j z^j Σ_μ ν/(a+μ)^(j+1)

is obtained from the canonical product and a geometric
series near z=0. The left side has Taylor coefficients
enclosed directly by the prime–Gamma jets (NCR rows).
A native word times a polynomial moment is a proper
rational kernel in μ:

    q(a) M_a[u^j P] =
      Σ_μ ν a^(j+1) μ/(a+μ)^(3+j)
               ∏ (μ−η_i)^2/(μ+η_i)^2.

Its denominator factors have poles only at the negative
real anchors −a,−η_i. Exact rational partial fractions
reduce this reading to finitely many of the above actual
Stieltjes moments at the different anchors. This is a
direct arithmetic representation of native words; no
synthetic or truncated zero list is substituted.

Independent source transport also follows from (2):
for monomials of total degree j,
the transported reading at A is the q(A)-weighted
source evaluated on
λ^(-1-j)v^j(1−rv)^(-3-j), r=1−1/λ.
When |r|<1, expand the binomial series and truncate at N.
The omitted q-curvature is bounded by

    4 q(A) λ^(-1-j) binom(2+j+N,N)|r|^N /
       [1−|r|(3+j+N)/(N+1)]

provided the denominator is positive. This uses the
absolute source bound and the decreasing coefficient ratio.
The requisite Σ|k|≤4 follows at every positive anchor
from SII-T1.
No extrapolation of a finite series is used in the overlaps.

Run:

    python -B verify_intrinsic_refinement.py

The replay reconstructs fresh 320-digit prime–Gamma
interval jets at s=29,31,59,61 with all omitted tails
enclosed. It checks exact rational partial-fraction
numerator identities and native-word Gram pivots, plus
36 independent anchor-transport overlaps with tail bounds.
It checks rational constants for (9) and T5, and synthetic
transport/cut identities and a mixed-word negative control.
The control uses actual-like algebra but is not the ξ-source:
even when individual native cuts and their exact refinement
laws hold, their mixed signed curvature can be negative.
A finite blind/repeated native word in the synthetic fixture
also has negative curvature, illustrating T6.

External inputs: Platt–Trudgian, finite-height RH,
doi:10.1112/blms.12460; Hasanalizade–Shen–Wong, explicit
zero count, doi:10.1016/j.jnt.2021.06.032 (see SCR-T4).
No new zero determination is claimed. The unbounded-word
results are symbolic proofs with certified constants. The
finite actual source tests independently reproduce the
stated readout construction, not all words.

**Gate ledger.** Closed: exact refinement-invariant
signed/absolute form and native cut, intrinsic nonvanishing
shear signature, restricted arbitrary-length positive native
generation, and finite rational native-word RH equivalence.
Open: a source-derived condition that forces zero intrinsic
shear or unrestricted positivity for every native word.
Neither a change of chart nor an absolute contraction
replaces that arithmetic condition.
