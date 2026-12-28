# SCS — Śūnya conserved essence and complementary split defect
28 December 2026 (IST). Continuation of [SII](INTRINSIC_REFINEMENT.md),
[SCR](COMPLEMENTARY_RESIDUE.md), [GSC](GENERATIVE_SEAM_CLOSURE.md),
[SDT](DIAGONAL_TANGENT.md), and earlier
[ILC](../../native-infinite-layer-cut/THEOREM.md).
Base: Publications PR #361, head 1e2f88a0075d0fdbc3038cadb606dabd62cc9f90.

**Status.** An exact invariant mass law, nonnegative local
sign-cancellation increment, and quantitative finite-window shear
detector are proved for actual prime–Gamma complementary splits.
The observable total-variation growth exponent is exactly
log cosh of the maximal Λ real shear at the intrinsic split.
Unbounded branch-sign sectors and fresh exact source controls are
also proved. Absence of cancellation at every seam, zero shear,
and RH are NOT proved. No infinite terminal observer is assumed.

## SCS-T1. Invariant essence carried by complementary cuts

Retain SII's actual ξ source, at a=(121/2)² and s=61:

    μ=(γ−iδ)², δ=β−1/2, u=a/(a+μ),
    q(a)=Q(1/2+√a)/(2√a), Q(s)=ξ'(s)/ξ(s),
    w=ν/[q(a)(a+μ)], k=w u(1−u),
    c=q(a)k=ν a μ/(a+μ)^3.

The normalized weight w and actual prime–Gamma Q are the same
as in ILC/PGF/DGT. Positive-height canonical grouping counts
multiplicity ν and conjugate partners. By the published height
verification, every zero γ≤T=3×10^12
has δ=0; at γ>T, |δ|≤1/2. Thus Re μ>0, |Im μ|≤Re μ and
Σ|w|≤2, Σ|k|≤2 (we use the conservative 4).
q(a)>0; the fresh actual interval replay also checks q(a)<1.
We do not assume positivity of any individual complex residue.

For an intrinsic real cut η>0 define complementary components

    F=η/(η+μ)=(1+C_η)/2,
    G=μ/(η+μ)=(1−C_η)/2,   F+G=1,  F−G=C_η.

These commute with SII's exact refinement transport U: their
definitions depend on μ and η only, not on the observation
chart. Their ordinary readings sum to the original reading.
They preserve a common *linear* essence, while their difference
is the oriented cut. This is a mathematical realization of the
proposed retained essence, not a claim that all mathematical
laws follow from an ontological axiom.

For the reference observer, let

    b_{k,l}(η)=Σ_μ c F^k G^l,  k,l≥0.                    (1)

The c's and F,G have conjugate symmetry so (1) is real;
absolute convergence follows from |F|,|G|<1 and Σ|c|<∞.
This is a linear branch reading, not a squared observer
curvature; the weight c already includes EMK curvature.
If the anchor is changed and the reference observer is
transported by U, use the transported B-form weight, which is
exactly the same c mode-by-mode by SII-T2. Consequently all
the b's, signs and derived defects are intrinsic to the split.

At η=a, the two components are u and 1−u. In particular

    b_{k,l}(a)=q(a)Σ w u^(k+1)(1−u)^(l+1).

Thus the previously studied ILC Hausdorff/binomial split
coefficients give these EMK readings exactly as the *interior*
complementary branches. Positive finite ILC coefficients do not
assert all their signs, but the construction is not a new
arbitrary replacement of the arithmetic source.

## SCS-T2. Exact conserved essence and local cancellation residue

Since F+G=1, every current seam has the exact local relation

    b_{k,l}=b_{k+1,l}+b_{k,l+1}.                           (2)

A finite word of length n with k F cuts and n−k G cuts gives the
same reading under permutations. Define the total signed mass
and total absolute reading

    m=b_{0,0}=Σ_(k=0)^n binom(n,k)b_{k,n−k},
    V_n=Σ_(k=0)^n binom(n,k)|b_{k,n−k}|.                  (3)

The first equality is the binomial identity, so the mass m is
exactly conserved. The actual reference m>0 (the endpoint proof
below includes k=l=0, and finite arithmetic also verifies this).
The absolute reading is not assumed conserved. Pascal's identity
and (2) give the exact nonnegative increment

    V_(n+1)−V_n
      =Σ_(k=0)^n binom(n,k)
          (|b_{k+1,n−k}|+|b_{k,n+1−k}|−|b_{k,n−k}|)
      =2Σ_(opposite-sign child readings)
          binom(n,k) min(|b_{k+1,n−k}|, |b_{k,n+1−k}|).
                                                               (4)

This increment is the strict complementary cancellation residue.
All signs in (4) are ordinary real arithmetic signs, not assigned
from orientation labels. The total negative branch mass at depth n
is (V_n−m)/2. Thus the following statements are equivalent:

    V_n=m for all finite n;
    every local increment in (4) vanishes;
    every b_{k,l}(η) is nonnegative.

All three are local generative statements, independent of an
imagined terminal layer. In fact a no-cancellation split rule
applied to a nonnegative parent propagates its sign to both
children by (2). Exact conservation of the signed sum on its
own does NOT prove that additional rule. SCS-T3 proves that
this exact missing rule for even a single fixed η is equivalent
to RH for the reference actual source.

## SCS-T3. Observable split capacity and intrinsic shear detection

For each mode the complementary amplitude capacity is

    S_μ(η)=|F|+|G|=(η+|μ|)/|η+μ| ≥1,
    S_μ(η)² = 1/[1−4ηδ²/(η+γ²+δ²)²]
             = cosh² h_μ(η),

where h_μ(η)=Re log[(√η+δ+iγ)/(√η−δ−iγ)]
is the real Λ shear of SDT at this intrinsic label (sign of h
is immaterial). This follows from |μ|=γ²+δ² and
Re μ=γ²−δ². The amplitude capacity is exactly one for
line modes and strictly greater than one for off-line modes.
Write S_* = sup_μ S_μ(η). If RH fails then S_*>1, attained at
finitely many nodes, since S_μ→1 as γ→∞ with |δ|≤1/2.
The actual observable (3) satisfies the upper bound

    V_n ≤ (Σ |c|) S_*^n.                                (5)

We now derive a lower bound from the same observable, without
access to phases of individual unknown zeros in the measurement.
In the proof only, under not-RH choose a maximizing node μ_*
and two unit complex numbers α,β such that αF_* and βG_* are
both positive real. Since μ_* is nonreal, α≠β. For each mode let
L_μ=αF+βG. Then |L_μ|≤S_μ≤S_*, equality holds for the selected
node, and L is injective on distinct μ because F is injective
and α≠β. At large γ, L_μ→β with |β|=1. Hence the finite dominant
set |L_μ|=S_* has remaining modes uniformly bounded in modulus
by S_2<S_* with S_2≥1. The actual b-bank encodes the complex
test sum through the exact binomial identity

    Z_n = Σ_(k=0)^n binom(n,k) α^k β^(n−k) b_{k,n−k}
        = Σ c L_μ^n,   |Z_n|≤V_n.

Extract the dominant power,
Z_n/S_*^n = B_n + e_n,
B_n=Σ_(dominant) c_j ζ_j^n, ζ_j=L_j/S_* distinct unit phases,
|e_n|≤(Σ|c|)(S_2/S_*)^n. All dominant c_j≠0 because a>0
and μ_j≠0. Put H_2=Σ_(dominant)|c_j|²>0. The finite
geometric-sum identity over any W consecutive n gives

    mean |B_n|² ≥ H_2−A_2/W,
    A_2=2 Σ_(i≠j)|c_i c_j|/|1−ζ_i conjugate(ζ_j)|.

Choose finite W≥1 such that A_2/W≤H_2/2. Choose finite N
such that (Σ|c|)(S_2/S_*)^N≤sqrt(H_2/8).
In every W-consecutive window starting at n≥N there is some
integer j with |B_j|≥sqrt(H_2/2). Hence

    V_j ≥ sqrt(H_2/8) S_*^j.

By (4), V_n is nondecreasing. Applying this to the previous
window for every n≥N+W−1 gives the uniform finite bound

    V_n ≥ sqrt(H_2/8) S_*^(n−W+1).                       (6)

Thus for nonzero shear some finite seam must have V_n>m and
therefore some finite local split has a strictly positive
cancellation residue. No appeal to an observer at an infinite
endpoint is needed. Under RH all c,F,G are positive real, so
(3) gives V_n=m at every seam. Consequently

    RH iff V_n=m for all finite n at any fixed η>0.
    RH iff the local cancellation residue (4) vanishes everywhere.

Equations (5)–(6) give in particular the measurable rate
lim_(n→∞) log(V_n/m)/n = log S_* for all cases, or equivalently
the two-sided finite exponential bounds when S_*>1.
This strengthens the ILC sign criterion with an exact
quantitative characterization of the observable split defect.
It is not an independent proof of the missing all-split sign.

For fixed η, using the verified height T,

    S_*² ≤ 1/[1−η/(η+T²)²].

Maximizing a single mode over η (elementary derivative, maximum
at η=|μ|), and then taking the supremum over all modes, gives

    sup_(η>0) S_*(η) = sqrt(1+sup_μ δ²/γ²)
                     ≤ sqrt(1+1/(4T²)).

Thus the largest possible split-capacity excess quantitatively
represents the intrinsic inclination δ/γ. Even a tiny nonzero
excess eventually produces a finite sign-cancellation witness.
No measurement of an actual nonzero excess is claimed here.

## SCS-T4. Actual unbounded positive branch sectors

Use η=a, so b_{k,l}=Σ c u^k(1−u)^l. For γ>T, the
unconditional bounds already derived in GSC/SCR are

    |arg c|≤3/γ, |arg u|≤1/γ,
    |arg(1−u)|≤2a/γ³, |u|≤R=a/(a+T²−1/4),
    a/(3γ²)≤|u|≤a/γ²,
    ν a/(18γ⁴)≤|c|≤ν a/γ⁴,
    |1−u|²≤1−a/(5γ²).

The last estimate is GSC-T4 with t=1. Verified-height line
contributions are nonnegative for all k,l. On any branch
satisfying 3/T+k/T+2al/T³<1/2, every high mode has
positive real contribution. In particular the exact rectangle
k≤T/8, l≤floor(T³/(16a)) is entirely positive.

More importantly, an unbounded sloped sector follows by
retaining one actual real source mode rather than extrapolating
finite tests. By the explicit Hasanalizade–Shen–Wong zero count
(SCR-T4), the band (T/4,T/2] contains at least one zero
(the difference main term dominates log-sized errors).
All modes there are certified line modes. Set

    x_-=a/(a+T²/4), x_+=a/(a+T²/16),
    L=floor(1/(2x_+)), c_-=x_-²(1−x_+)/a.

For any selected line mode in that band, its contribution
to b is at least c_- x_-^k (1−x_+)^l.
If k≥1 and l≤Lk then Bernoulli gives
(1−x_+)^L≥1−Lx_+≥1/2; the selected positive term
is at least c_- (x_-/2)^k. All high absolute mass is at
most 4R^k because Σ|c|≤4 (q(a)<1) and |1−u|<1.
The exact inequalities

    x_->3R,  4(2/3)^512<c_-

prove strict positivity whenever k≥512 and l≤Lk.
For 1≤k≤511 in the same sector, all contributions have
positive real part directly, because
(3+511)/T+2aL·511/T³<1/2. Therefore

    b_{k,l}>0 for all k≥1, 0≤l≤Lk, no upper depth bound.

L is positive and approximately 7.68×10^19. This is an
unbounded genuine branch sector, not a finite enumeration.

## SCS-T5. Endpoint and very one-sided branch survival

For k=0, put H=max(T,(8al)^(1/3)). For γ≥H,
|arg(c(1−u)^l)|≤3/T+1/4<1/2, hence the real part
is at least half the absolute contribution.
If H=T all high contributions are strictly positive.
Otherwise the potentially negative intermediate band T<γ<H
has absolute contribution at most

    4 exp(−al/(10H²)) = 4 exp(−H/80).

The explicit count guarantees a zero in (H²,2H²]; its
actual line status is immaterial. There |1−u|^l≥
(1−|u|)^l≥1−la/H⁴=1−1/(8H)>1/2
and |c|>1/(288 H⁸). Its real contribution is greater than
1/(2304 H⁸). The integer comparator
9216·80^20·20!<T^12 implies
4 exp(−H/80)<1/(2304H⁸), using the degree-20 term of
the exponential series. Thus b_{0,l}>0 for every l≥0.

The same mechanism yields a second unbounded sector with
arbitrary k. For l satisfying

    8al ≥ max(T,12[80(8k+20)]²)^3,

put H=(8al)^(1/3), which is at least T and at least 8k.
At γ≥H the phase bound is 3/T+1/8+1/4<1/2.
The possible negative part below H is still bounded by
4e^(−H/80) using |u|^k≤1. A single actual zero
in (H²,2H²] contributes strictly more than
1/[2304 H⁸ (12H⁴)^k] by the bound on |u| and the same
binomial lower bound on |1−u|^l. For m=8k+20, use
exp(H/80)≥(H/80)^m/m!, m!≤m^m. H≥12(80m)² implies

    H^(m−8−4k) ≥ 12^(4k+12)(80m)^(8k+24)
               > 9216·12^k (80m)^m
               ≥ 9216·12^k 80^m m!.

The strict middle inequality holds for every k≥0 by
12^12(80·20)^4>9216. This is precisely the exponential
comparison necessary to prove positivity in this sector.

Thus a hypothetical negative split branch must be outside
the positive slope wedge, endpoint, phase rectangle and
very-one-sided sector. For each fixed k, all sufficiently
large l are positive and all sufficiently small l in the
wedge are positive. This is not the missing global theorem:
the gap between the two sectors can contain arbitrarily deep
mixed branches. No estimate spanning that gap has been proved.

## SCS-T6. Replay, provenance and gate ledger

From the prime-gamma-flux directory run

    python -B verify_complementary_split.py

The exact standard-library interval replay reconstructs fresh Q
through order 40 at s=61, 320-digit grid, cutoff 65536 with
all omitted prime/Gamma remainders included. It verifies
positive actual binomial branch intervals through depth 36,
local child-parent and total-mass overlaps, and the exact ILC/EMK
interior reading correspondence. The analytic constants of T4–5
are checked with rational and integer inequalities. A canonical-style
synthetic fixture reproduces (2)–(4), strictly increasing cancellation
residue and the finite negative branch; it is not a ξ zero list.
The finite-window rate theorem is symbolic; the replay does not
enumerate unbounded branch trees.

External inputs: Platt–Trudgian finite-height verification
(doi:10.1112/blms.12460), and Hasanalizade–Shen–Wong explicit
zero count (doi:10.1016/j.jnt.2021.06.032). No fresh zero verification.

Closed: conserved complementary source mass, exact nonnegative
local cancellation defect, intrinsic observable shear-rate
characterization with finite witness, unbounded actual positivity
sectors. Open: actual sign coherence of every complementary
split in the remaining mixed sector, and consequently RH.
