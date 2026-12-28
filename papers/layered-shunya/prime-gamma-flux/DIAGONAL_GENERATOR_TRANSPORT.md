# DGT-1–8 — Real-shear clearance, all-order regulated curvature, and the undamped arithmetic gate
28 December 2026 (IST). Continuation of [SDT](DIAGONAL_TANGENT.md),
[NCR](NONCOLLAPSE_RATE.md), [CSO](CHANGE_SIGN.md), [PGF](THEOREM.md),
and earlier [CWR](../../../RH_CUT_WAVE_RETURN.md),
[CCI](../../../RH_CONJUGATE_CANCELLATION_INDEX.md),
[CSS](../../../RH_CURVATURE_SQUARE_SYMMETRY.md) and
[CEM](../../../RH_CUT_EQUILIBRIUM_MEMORY.md).
Pinned SDT head: `43391edbda2a33967939019d359bf4f17ea779cd`.

**Status: RH and zero undamped real shear remain open.** We attack the real
part of the actual logarithmic derivative in its Cayley disk. A new
arithmetic-geometric clearance estimate controls a nearly full disk
using the retained finite-height input and the actual canonical
product. It gives an all-order positive Poisson-regulated Λ tower,
including an exponential monic Schur floor on every fixed complementary
blind ideal. Fresh prime-power/Gamma interval arithmetic supplies its
normalization and high-source mass budget. The damping is strictly
positive, however; its removal is not proved. A synthetic comparison
and an exact blind-leakage identity show why the regulated result cannot
be substituted for the original signed source.

## DGT-T1. Prime–Gamma, exponential tangent, and the real-part gate

At fixed b=√a≥57/2 put s0=1/2+b, W=s−1/2, Q(s)=ξ'(s)/ξ(s),
q(a)=Q(s0)/(2b), δ=β−1/2, μ=(γ−iδ)² and u=a/(a+μ).
Retain the unconditional canonical product and CWR normalization
w_μ=ν_μ/[q(a)(a+μ)], Σ|w_μ|≤2. Use CWR's integer returns r_n and
the Möbius map

    W(z)=b(1−z)/(1+z),
    F_a(z)=Q(1/2+W(z))/Q(s0)
          = 1+2 Σ_(n≥1) r_n(a) z^n.                 (1)

The last equality holds near z=0, with the actual source as
meromorphic continuation. The unnormalized generator Q on Re s>1 is
the same prime–Gamma expression used throughout PGF:

    Q(s)=1/s+1/(s−1)−(log π)/2+(1/2)ψ(s/2)
         − Σ_(p,ell≥1) log(p) p^(−ell s).           (2)

The logarithmic derivative is real at the real anchor; Q(s0)>0.
Do not extend the Euler term by absolute convergence to Re s≤1.
Its continuation is through the actual meromorphic Q, not an
unchanged convergent prime sum.

For an analytic F on the unit disk with real coefficients, F(0)=1,
positivity of Re F is equivalent to the positive semidefinite Toeplitz
condition for every dimension on its half-coefficients. Directly:
if analytic on a smaller closed disk |z|≤r, the Fourier coefficients
of Re F(r e^(iθ)) are 1 and r^n r_n at ±n. A nonnegative real part
therefore gives positive Toeplitz forms by integrating absolute
squares. Conversely all Toeplitz forms positive imply that the
coefficients have modulus ≤1 (test rows 0,n) and their Fejér means
are nonnegative. At any smaller radius the Poisson convolution of
these means converges to Re F and is nonnegative. The positive
normalization and harmonic minimum principle imply strict positivity
in the open disk. Equivalently (F−1)/(F+1) is analytic and contractive.

If RH holds, Q has no poles in Re s>1/2 and its paired canonical
product gives Re Q(s)>0 there. Conversely if F is positive-real on
the disk, it has no interior pole; an off-line zero with δ>0 maps
to such a pole with nonzero multiplicity residue. Hence RH, a zero
SDT real shear, and the undamped positive-real condition coincide.
This is the classical positive-real/Herglotz reformulation of the
source, not a new proof of that condition.

## DGT-T2. Exact EMK complementary real-part clearance

Use the canonically grouped derivative

    Q(1/2+W)=Σ_(μ) ν_μ[1/(W−w)+1/(W+w)],
    w=δ+iγ, μ=−w².                                (3)

At compact sets away from zeros, summands are O(γ^−2) and the
retained zero count makes (3) locally absolutely convergent.
For an off-line quartet group separately the two poles at +γ
and the two at −γ. For W=x+it, x>0 and d=|δ|>0,

    Re [1/(x−d+i(t−γ))+1/(x+d+i(t−γ))]
      = 2x[x²+(t−γ)²−d²] /
        {[(x−d)²+(t−γ)²][(x+d)²+(t−γ)²]}.       (4)

The same identity holds at −γ. Multiplicity is positive and the
same for reflection partners. The sign in (4) is nonnegative outside
the open disk of radius d centered at iγ. A line atom of height γ
has contribution x/[x²+(t−γ)²]+x/[x²+(t+γ)²]>0.

For 0<r<1 the closed Cayley disk W(|z|≤r) is the closed Euclidean disk

    c=b(1+r²)/(1−r²),   L=2br/(1−r²),   c²−L²=a.

It avoids the interiors of both forbidden d-disks for a quartet
whenever sqrt(c²+γ²)≥L+d, equivalently

    2Ld ≤ a+γ²−d².                                (5)

At strict clearance there are no poles in the Cayley disk and
every off-line quartet contributes a nonnegative real part there.
If the actual source had only line zeros this condition is vacuous.
This is an unconditional sign theorem for the grouped actual
canonical product, not an assertion that individual signed terms
are positive in the whole right half-plane.

Use the retained Platt–Trudgian finite-height theorem T=3×10^12
(all 0<γ≤T on the line) and 0≤d≤1/2. Define the explicit rational
damping, for every admitted b,

    L0=a+T²−1/4,   r_T(a)=1−b/L0.                  (6)

Here L0>b and 0<r_T<1. If e=b/L0, then L(r_T)=2L0(1−e)/(2−e)<L0.
For every possible off-line quartet γ>T,
a+γ²−d²>L0≥2Ld when L=L(r_T). Thus (5) holds strictly.
The entire regulated disk is positive-real, including its
boundary, at every finite admitted anchor, independently of RH.

## DGT-T3. All-depth positive regulated source with a prime–Gamma margin

Let r=r_T. Set D(θ)=Re F_a(r exp(iθ)).
This density is continuous, real, even and has average 1.
Define the Poisson-regulated wave return r_n^[r]=r^n r_n. Then

    T_m^[r]=(r^|i−j| r_|i−j|)_(0≤i,j<m)
      = [∫ exp(i(i−j)θ) D(θ) dθ/(2π)].

At a real line atom its contribution to (1) is w_μ/2 times the
sum of the two elementary Carathéodory kernels
(1+ω z)/(1−ω z), (1+ω^(-1) z)/(1−ω^(-1) z).
Here |ω|=1 and w_μ>0; each kernel's real part is the Poisson
kernel and on |z|=r is at least (1−r)/(1+r).
By T2 all remaining off-line contributions to D are nonnegative.
The imaginary parts of the high weights cancel under conjugation.
Write W_low=Σ_(0<γ≤T)w_μ. Then

    T_m^[r] ≥ η I_m for EVERY m,
    η = W_low (1−r)/(1+r) >0.                     (7)

One retained verified simple line zero 32<γ<33 (SE48) already
gives W_low≥1/[q(a)(a+33²)]. We can do much better at the
actual anchors with a direct arithmetic estimate.

Set A=T², S0=1/2+T. At γ>T, x=A+γ²−d² lies between γ² and 2γ²,
and |Im μ|≤γ. Hence

    Re 1/(A+μ) = x/(x²+(Im μ)²) ≥ 1/(2x)
                       ≥1/(4γ²)
                       ≥|1/(a+μ)|/4.

All terms of Re q(A) are positive since Re μ≥0 from the retained
line/height theorem. From (2), at the real S0 the Euler term is
nonpositive, −log π/2<0, and ψ(S0/2)≤log(S0/2).
The last inequality follows by Jensen applied to log of a
Gamma(S0/2,1) variable, whose mean is S0/2.
Since 1/S0+1/(S0−1)<1 and log(T+1)<30,

    Q(S0)<16,     q(A)<8/T,
    Σ_(γ>T)|w_μ| < B(a)=32/[T q(a)].

The real normalization Σw_μ=1 now yields W_low>1−B when B<1.
No estimate of an unknown high-zero phase has been inserted.
At each anchor where B<1 we obtain the explicit arithmetic floor

    η > (1−B(a)) (1−r_T)/(1+r_T).                 (8)

The new Python replay independently evaluates Q(s) and its
first eight Taylor derivatives from the complete prime-power/Gamma
source at s=29,31,61 (cutoff 32768, including the integral tail
over every omitted prime power). It uses directed rational
arithmetic and verifies the old first nine wave enclosures at
the two archived anchors. The exact q lower interval certifies
B<10^(-8) and η>1.5×10^(-24) at all three anchors.
This is fresh arithmetic at the real anchors, not a new zero
verification or a numerical continuation into the critical strip.

For each regulated bank and every m, det T_m^[r]≥η^m and all
its ordinary monic Schur norms are ≥η. Thus the all-order
integrated regularized return cannot cross the singular boundary.
A uniform positive floor at r=1 would instead prove RH; (7)
is at the nonzero damping (6).

## DGT-T4. Exact EMK curvature and blind ideal exponential floor

Use u(θ)=(1+cosθ)/2, χ(u)=u(1−u). For real polynomial p define
the regulated curvature reading

    M^[r][p]=∫ χ(u(θ)) p(u(θ))² D(θ) dθ/(2π).

This precisely substitutes the Poisson-regulated return into the
retained complementary wave-to-polynomial construction, because
T_n(2u−1)=cos nθ. It is a new regularized functional, not the
original signed M[p]=Σ w_μ χ(u_μ) p(u_μ)². In particular

    M^[r][p] ≥ η ∫ χ(u(θ)) p(u(θ))² dθ/(2π).      (9)

For a monic p of degree n the minimum of the last undamped
*uniform-circle reference* integral is attained by
P_n(u)=4^(−n) U_n(2u−1). Indeed U_n has leading coefficient 2^n,
χ=sin²θ/4, and sinθ U_n(cosθ)=sin((n+1)θ).
Orthogonality of these sines produces monic orthogonality and

    ∫ χ P_n² dθ/(2π)=1/(8·16^n).

Thus in the regulated source every monic Schur innovation satisfies

    h_n^[r] ≥ η/(8·16^n).                         (10)

Let F be any finite known real cut of size d, b_F=Π_(t∈F)(u−t)
monic. For every monic real h of degree n the exact complementary
blind ideal comparison gives

    M^[r][b_F h] ≥ η/(8·16^(n+d)).                (11)

All signed combinations are covered by (9), not just coefficient
cones. The exponential floor (10)–(11) is in the regulated
monic curvature norms relative to the arcsine reference; it is
NOT the unregularized arbitrary signed non-collapse ε_n from NCR.
A proof of such a transfer to unregularized E[p] is still missing.

### Relative to the ORIGINAL absolute source metric

The regulated curvature comparison can even retain the unregularized
absolute denominator E[p]=Σ |w_μ χ(u_μ)| |p(u_μ)|² from CSO/NCR.
This still does not recover the unregulated numerator. For deg p≤n
expand p(u)=Σ_(j=0)^n A_j U_j(2u−1). The preceding circle reference
curvature is M_arc[p]=Σ A_j²/8. At any source atom use
2u−1=(ω+ω^(-1))/2 and the polynomial identity

    U_j((ω+ω^(-1))/2)=Σ_(k=0)^j ω^(j−2k).

As every gain max(|ω|,|ω|^(-1))≤R(a)≤1/r_T (T1–3), each absolute
value is ≤(j+1) r_T^(−j). Cauchy–Schwarz and |u|<1,
Σ|w_μ|≤2 give

    |p(u_μ)|² ≤ 8 M_arc[p](n+1)^3 r_T^(−2n),
    E[p] ≤ 32 M_arc[p](n+1)^3 r_T^(−2n).

Combine with (9) for EVERY real polynomial of degree at most n:

    M^[r_T][p]/E[p] ≥ η r_T^(2n)/(32 (n+1)^3).    (11a)

The right side is a depth-uniform exponential times a polynomial
factor. For p=b_F h replace n by deg h+d. Thus even when we keep
the ORIGINAL nonholomorphic absolute denominator, we can certify
an exponential regulated numerator bound without assuming RH.
This is not ε_n=(E+M)/E: the numerator has been changed by
Poisson smoothing, a distinction the synthetic counterexample
and the next leakage theorem enforce.

The finite replay tests exact rational Fourier constant terms
and every lower-monomial orthogonality for n=0,...,12. It cannot
replace the preceding general sine orthogonality proof.

## DGT-T5. Complementary blindness exposes unavoidable leakage

A real cut at u0=(1+cos θ0)/2 is exactly blind to p if p(u0)=0.
Let φ(θ)=χ(u(θ))p(u(θ))². Original contribution of this line atom
to M is zero. Its regulated reading is

    I_r = ∫ φ(θ) P_r(θ−θ0) dθ/(2π),
    P_r(v)=(1−r²)/(1−2r cos v+r²).

For nonzero p, φ≥0, not identically zero, so I_r>0 at any r<1.
This is an explicit loss of exact blindness: Poisson smoothing
spreads even an exactly annihilated atom. Moreover φ(θ0)=0 and
φ=O((θ−θ0)²) there, so dominated convergence gives

    lim_(r↑1) I_r/(1−r)
      = ∫ φ(θ)/(1−cos(θ−θ0)) dθ/(2π) >0.          (12)

Proof of domination: for r≥1/2,
P_r(v)/(1−r)=(1+r)/((1−r)²+2r(1−cos v))
≤2/(1−cos v), and the product is bounded near v=0 by
the quadratic vanishing. A symmetric line atom averages the
two Poisson kernels at ±θ0; φ is even so the values agree.
The finite Fourier formula for the same first coefficient is
−Σ_k |k| φhat_k exp(ikθ0), from differentiation of I_r.
This is computable exactly on rational synthetic nodes and
polynomials.

Consequently even a small order-(1−r) uniform positivity margin
can come from smearing a completely blind line reading. It
does not imply an order-one margin for the unregularized blind
source. A source-faithful removal estimate must restore the
blindness BEFORE taking the positive curvature conclusion.
The replay supplies a synthetic line node, an off-line pair,
and a real rational polynomial p vanishing on the line node
and reading i,−i at the pair. Its original M[p]<0 while
M^[r][p]>0, despite strict safe disk clearance. This is not
a supposed zero of ζ; it is a negative control for an inference
from a regulated source to its unregularized functional.

A general error bound also shows the obstruction. For deg p<n
put φ=χp² with Fourier coefficients φhat_k, degree ≤2n.
Since φ≥0, |φhat_k|≤φhat_0. From T2–3, |r^k r_k|≤1, hence

    |M[p]−M^[r][p]| ≤
       2 φhat_0 Σ_(k=1)^(2n)(r^(−k)−1).          (13)

The right side compared with the lower bound η φhat_0 in (9)
does not yield all-depth undamped positivity: for fixed r<1
it grows exponentially with n, and even as r→1 its linear
coefficient in 1−r grows quadratically with n. No compensatory
replacement by mere finite positive margins is valid.

### A complementary compensation hierarchy at fixed damping

There is an exact way to cancel the leakage order by order without
changing r. The multiplier P_r on the wave indices is r^|l|.
For integer k≥1 define the compensated reading
C_k=I−(I−P_r)^k, that is,

    C_k M[p] = Σ_(j=1)^k (−1)^(j+1) binom(k,j) M^[r^j][p].

Every component M^[r^j] is positive by T3–4 (further Poisson
convolution preserves the density floor), but the alternating
combination is not automatically positive. The exact multiplier
is 1−(1−r^|l|)^k. On a finite φ=χp², deg p<n,

    |C_k M[p]−M[p]| ≤
      2 φhat_0 Σ_(l=1)^(2n) r^(−l)(1−r^l)^k.     (13a)

For each fixed n and r>0 the right side tends to zero
geometrically as k→∞; its small-damping bound is of order
(1−r)^k since 1−r^l≤l(1−r). In the original blind ideal a
line atom with zero contribution now has only order-k leakage,
not the order-one leakage in (12).

This supplies an exact next arithmetic gate using only
regulated source readings at the same anchor: prove
C_k M[p]≥−the bound in (13a) for every real p and unbounded k
(for each p). On letting k→∞ this implies M[p]≥0, hence RH
by the retained curvature criterion. Conversely under RH that
inequality holds by (13a). The synthetic blind-polynomial fixture
has C_1 M[p]>0 and C_3 M[p]<0 in the exact fixture, even though all
constituent M^[r^j][p] are strictly positive. Cancellation of
blind leakage is therefore not a positivity-preserving cut
rule from geometry alone. No claim of proving the needed
inequality for the actual arithmetic source is made.

## DGT-T6. First positive-real loss strictly precedes off-line pole

Define the actual positive-real radius ρ_+(a) as the supremum
of radii 0<r≤1 on whose open disk F_a is analytic and Re F_a>0.
By T1 it is equivalently the limiting radius for all-order
Poisson-regulated Toeplitz positivity. To justify the latter:
if coefficient banks at r all are nonnegative, their 2×2
minors bound |r^n r_n|≤1, and their Fejér means give a
nonnegative harmonic real part on the open unit disk for the
series F_a(rz). By uniqueness of analytic continuation this
coincides with the actual F and is strictly positive by its
normalization; the converse follows by taking smaller radii
and continuity of finite matrices. This argument includes r
equal to an endpoint via open disks.

If RH holds ρ_+=1. Otherwise let R(a)>1 be the CWR growth
and ρ_p=1/R the first pole radius. A dominant off-line zero
w=d+iγ (d>0, γ>0) maps to a pole on |z|=ρ_p. Write
c_p=b(1+ρ_p²)/(1−ρ_p²), and let v=−1−iM with
M>(c_p−d)/γ. Then w+εv lies in the interior of the Cayley
disk at radius ρ_p for all sufficiently small ε>0, and still
has positive real part (d−ε>0). Indeed the directional
derivative of squared distance from c_p is
2[(d−c_p)(−1)+γ(−M)]<0.
The actual Q near w has a principal part ν/(W−w), ν>0,
plus an analytic bounded remainder. Along this approach
Re[ν/(εv)]<0 diverges to −infinity. Thus a point strictly
inside the first-pole disk already has Re Q<0, and

    ρ_+(a) < ρ_p(a) < 1                           (14)

whenever RH fails. Unlike an abstract pole detector, this shows
that the diagonal positive-real curvature gate fails STRICTLY
BEFORE the first pole is reached. No value for its unknown
actual location is claimed. A rational synthetic quartet
replays this strict inequality with an exact negative Q.

## DGT-T7. Exact zero–infinity law for positive-real radius

Under not RH let D_ξ=sup |δ|>0. Introduce clearance radius bound

    L_*(a)=inf_(d>0) (a+γ²−d²)/(2d),
    ρ_safe(a) = exp(−arsinh(b/L_*(a))).

Indeed 2b r/(1−r²)=b/sinh(log(1/r)), so T2 ensures
ρ_safe≤ρ_+. For each mode, its own first pole satisfies
ρ_p,mode=e^(−|Re log ω|). With L_s=(a+γ²−d²)/(2d),

    L_p²−L_s²=γ²,
    L_p=b/sinh(|Re log ω|).

Thus the clearance adjustment is exactly tied to the vertical
spectral height rather than being an arbitrary numerical damping.

By the retained height theorem γ²−d²>0 for all off-line modes,

    a/L_* = sup_(d>0) 2da/(a+γ²−d²) → 2D_ξ.

Upper bound is immediate; lower limit follows by choosing one
mode with d arbitrarily close to D_ξ, fixed while a→∞.
Hence b arsinh(b/L_*)→2D_ξ. From CWR-T4,
b log R(a)→2D_ξ. Combining ρ_safe≤ρ_+<ρ_p with these two limits:

    lim_(a→∞) √a log(1/ρ_+(a)) = 2D_ξ.          (15)

Under RH both sides are zero, so (15) is unconditional.
This refines the earlier infinite-anchor exponential-wave marker
to the actual all-order positive-real curvature threshold. In
particular, an ALL-DEPTH proof of regulated positivity along any
a_j→∞ and dampings with √a_j log(1/r_j)→0 would prove RH.
The explicit finite-height-based r_T in (6) has the corresponding
limit 1, not 0. Neither letting a→∞ nor r_T→1 unscaled is enough.

### Fresh undamped finite-source extension

The independent `verify_shear_undamped.py` replay also attacks the
original signed M without damping at the new actual anchor s=61.
It first reconstructs the preceding nine DGT Q intervals at cutoff
32768, checks their frozen digest, and forms the nine raw wave
overlaps. It then increases the outward grid from 185 to 260 digits,
the atanh-log terms from 230 to 335, the Machin alternating series
to 225 terms, and the Gamma shift/terms from 512/44 to 1024/64.
The integer prime-power cutoff is 65536, retaining 6542 primes
and 6635 prime powers; the complete omitted tail is enclosed.
NCR-T5's exact binomial Taylor map and correlated integer
congruence are unchanged. The new source has a requested curvature
dimension 56. Every inequality is checked in the tightened original
Q-coefficient intervals, not in a rounded Cholesky proposal.

The standard profile certifies dimension 55 (arbitrary signed
polynomials of degree at most 54), 1485 relative diagonal
comparisons, nine earlier wave overlaps and the strict normalized
undamped deficit bound 1−κ<1.293×10^(-15). The all-depth signed
problem is still open; incomplete requested width is not a negative
curvature result. The higher precision and tightened analytic remainder
expose a larger finite bank without assuming an all-order law.
The wide profile raises the grid to 320 digits, logs to 420, Machin
terms to 280 and Gamma shift/terms to 2048/80, requesting 68
dimensions with the same complete prime-power cutoff. It certifies
**67 dimensions, arbitrary signed degree at most 66**, 2211
relative diagonal comparisons, nine wave overlaps and
1−κ<3.052×10^(-15). No conclusion at degree 67 is supplied.

## DGT-T8. Attempt to remove damping: precise arithmetic gate

The half-rate SDT source equation and invariant generator cut
transport hold through the synthetic indefinite comparison.
For a real-positive analytic function radial minima are
nonincreasing, by the harmonic minimum principle. Thus
stationarity, reflection symmetry, and positive endpoints do
not furnish a reverse radial flux inequality from the Euler
expression (2).

We have actually controlled the whole regulated positive-real
disk and every regulated blind curvature polynomial, not only
finitely many scalar Li coefficients. The next requirement is
either an all-depth source-faithful bound on the loss (13),
strong enough on the original blind ideal with its unsmeared
denominator, or a prime–Gamma estimate that pushes ρ_+(a)
at a sequence of anchors to √a log(1/ρ_+)→0. Both would exclude
the hypothetical real shear; we have not derived either.
Estimates of Q at Re s>1 cannot be analytically continued as
uniform real-part inequalities across the critical strip without
addressing poles and negative curvature.

Replay (Python 3.12+, standard library only, from the source directory):

    python -B verify_shear_damping.py
    python -B verify_shear_undamped.py
    python -B verify_shear_undamped.py --profile wide --dimension 68 --cutoff 65536

The replay is deterministic, using the inherited rigorous Gamma
remainder and prime-power integral tail, exact hashes, rational
geometry, exact synthetic negative controls, and Fourier
orthogonality. Imported analytic hypotheses: classical canonical
product, zero strip, bounded-height zero finiteness/count, retained
finite-height verification. No large actual-source pole location was
computed, no new zero verification, no claim of literature-wide
novelty. RH, the undamped exponential non-collapse inequality,
and the actual-source real-shear elimination remain open.
