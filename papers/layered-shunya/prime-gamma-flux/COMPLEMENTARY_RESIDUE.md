# SCR — Śūnya Complementary Residue and mixed generation
28 December 2026 (IST). Continuation of [GSC](GENERATIVE_SEAM_CLOSURE.md),
[DGT](DIAGONAL_GENERATOR_TRANSPORT.md), [NCR](NONCOLLAPSE_RATE.md)
and the actual prime–Gamma Λ tower. Base: Publications PR #359,
head a4553e896e0671a39ddb0bcbfb80a0adeb78a083.

**Status.** A strictly stronger unregulated mixed-generation theorem
is proved for the actual ξ-source: arbitrary-length words with
roots in [10^−21,1] admit three additional arbitrary real cuts, or
any nonzero signed cubic base. In particular the four-dimensional
local Gram gate is strictly positive at every word in
that broad seam. An exact blind determinant finite-window theorem
characterizes off-line shear, without requiring a sign of a
single curvature reading. Universal mixed closure, zero off-diagonal
shear and RH remain open.

## SCR-T1. Complementary orientations versus curvature

Retain GSC's actual normalization at s=61:
b=121/2, a=b², Q(s)=ξ'(s)/ξ(s), q=Q(61)/(2b)>0,
δ=β−1/2, μ=(γ−iδ)², u=a/(a+μ),
k=ν u²(1−u)/(a q). Summation is over positive heights, with
conjugate partners and positive multiplicity ν.
The prime–Gamma generator on Re s>1 is

    Q(s)=1/s+1/(s−1)−(log π)/2+ψ(s/2)/2
         −Σ_(p,ell≥1) log(p) p^(−ell s).

The undamped EMK form is M[p]=Σ k p(u)², real for real p;
Σ|k|≤4, |u|<1, Re u>0 and |1−u|<1.
As in GSC, use Platt–Trudgian's rigorous finite-height verification
T=3×10^12 and the explicit count from Hasanalizade–Shen–Wong.
The latter counts positive heights with multiplicity and does not
assume RH. No additional zero heights are verified here.

For each cut t let C_t^+=X−t, C_t^−=t−X. The two
orientations have the same zero ideal and opposite linear reading.
Their squared curvature reading is identical, even for independent
orientation reversals throughout any finite word. This formalizes
the sign as a cut residue, not a second point at zero. It is an
algebraic identity, not a claim that a complex square is positive.

At any generated p, write m_j=Σ k p(u)²u^j. Then

    M[p(A+B X)] = A²m_0+2ABm_1+B²m_2,
    D[p]=m_0 m_2−m_1²
        =Σ_(i<j) k_i k_j p(u_i)² p(u_j)² (u_i−u_j)².     (1)

The double series converges absolutely. Equation (1) follows by
symmetrizing m_0 m_2 and subtracting m_1².
It is the exterior square of the residue Gram matrix. In particular,
an isolated conjugate off-line pair has exterior contribution

    −4 (Im u)² |k p(u)²|².

A sign reversal C_t^+ ↔ C_t^− cannot change this contribution.
Thus orientation symmetry alone cannot eliminate shear. Positivity
of the 2×2 Gram matrix is equivalent to m_0>0 and D[p]>0
in the strictly positive case.

## SCR-T2. Broad mixed-sector theorem

**Theorem (actual unregulated source).** Let τ=10^−21. For any
finite multiset t_j∈[τ,1], put P(X)=∏(1−X/t_j). For every
nonzero real h of degree at most 3, M[hP]>0. In particular the
4×4 Gram matrix (m_(i+j))_(0≤i,j≤3) is strictly positive definite,
so m_0>0, D[P]>0 and M[P∏_(j≤r)(X−t_j')] >0
for arbitrary real t_j', 0≤r≤3, including zero and arbitrarily small
positive/negative t_j'. The word can have arbitrary length and
arbitrarily mixed root positions in [τ,1]; there is no maximum
number of cuts. This extends GSC-T4 from the scalar base and its
[1/4,1] interval to a signed four-dimensional base and a much larger
root seam. It also permits three additional cuts completely outside
that seam. It does not permit arbitrarily many exceptional cuts.

**Proof outline.** A phase-based sign test on a single complex
mode is insufficient for arbitrary h. Instead bound the total
negative complementary residue using its imaginary reading, and
lower-bound the actual source contribution on four distant,
separated height bands. Those bands need not consist of
critical-line zeros. They are separated sufficiently to prevent
a nonzero cubic reading from being blind on all four.

## SCR-T3. Phase and amplitude estimates at the high source

Put S=Σ_j 1/t_j (zero for the empty word), V=max(T,√(aS)),
x_0=a/V². Write h(X)=Σ_(j=0)^3 A_j(X/x_0)^j,
K=Σ |A_j|>0, an invertible coordinate change for each word.
Set d=3. For γ>T put z=V²/γ².
Write X_γ=a+γ²−δ², Y_γ=−2γδ and u=a/(X_γ+iY_γ).
Then, as in GSC,

    γ²≤X_γ≤2γ², |Y_γ|≤γ,
    a/(3γ²)≤|u|≤a/γ², |Im u|≤a/γ³,
    |arg k|≤3/γ,
    ν a/(18qγ⁴)≤|k|≤ν a/(qγ⁴).

Here |1−u|≥1/2, Re μ>0, and the phase estimate follows
from |arg u|≤1/γ and |arg(1−u)|≤2a/γ³.
In fact (1+a/T²)²+1/T²<1000/999, hence
X_γ²+Y_γ²<(1000/999)γ⁴. All t_j≥τ>2a/T²,
so |u/t_j|<1/2 and t_j X_γ≥2a. Therefore

    |arg(1−u/t_j)|≤2a/(t_j γ³),
    |1−u/t_j|²
      =1−a(2t_j X_γ−a)/(t_j²(X_γ²+Y_γ²))
      ≤1−a/(t_j γ²).

For the strengthened last inequality use 2t_j X_γ−a≥
(3/2)t_j X_γ≥(3/2)t_jγ² and 1000/999<3/2.
Taking products gives

    |P|²≤exp(−aS/γ²),  |arg P| (unwrapped)≤2aS/γ³.      (2)

Define C=e^(i arg(k)/2) P/|P|; P≠0 at γ>T because
|u/t_j|<1/2. A square in the original undamped source satisfies

    Re(k P² h²)=|k||P|² [(Re(C h))²−(Im(C h))²].          (3)

Since |C−1|≤3/(2γ)+2aS/γ³ and |h|≤K(1+z)^d,
the telescoping power identity gives

    |Im h| ≤ K d z max(1,z^(d−1))/γ ≤ K d(1+z)^d/γ,
    |Im(C h)| ≤ K(1+z)^d(3/2+2z+d)/γ
               ≤ (d+2)K(1+z)^(d+1)/γ.

For the first inequality subtract h(Re u); the two normalized
arguments have modulus ≤z and differ by at most z/γ.
This holds for arbitrary signed cubic coefficients and
any finite word. For γ≤T, u is real and k>0, hence all
contributions there are nonnegative.

## SCR-T4. Uniform negative budget and four actual positive bands

Use the published estimate of Hasanalizade, Shen and Wong
([JNT 235 (2022), 219–241](https://doi.org/10.1016/j.jnt.2021.06.032)):

    |N(Y)−Y/(2π)log(Y/(2πe))|
      ≤0.1038 log Y+0.2573 log log Y+9.3675, Y≥e.

For Y≥T the error is bounded by log Y+10 and N(Y)≤Y log Y.
Let (l_i,h_i] be the following four bands relative to V:

    (1,21/20], (6/5,5/4], (33/20,17/10], (3,61/20].

Their widths w=1/20 and largest endpoint M=61/20.
For V≥T each height band (l_i V,h_i V] contains at least
w V log V/32 zeros with multiplicities. Indeed the derivative
of the main term on [V,4V] is ≥log V/16 since 2π<8 and
V≥T; at each pair of endpoints the sum of the errors is
≤3 log V+22≤w V log V/32. The latter follows from
wT/32>25 and log V≥1. This proves the count, with no
requirement on the real parts of the band zeros.

Let N_- denote the sum of negative parts of Re(kP²h²) on the
high source. By (2)–(3),

    N_- ≤ (a/q)K² Σ_(γ>T) (d+2)² ν (1+z)^(2d+2)
                              γ^−6 exp(−aS/γ²).

If T<γ≤V, then V>T (otherwise this set is empty) and aS=V².
Here z≥1; (1+z)^(2d+2)≤2^(2d+2)z^(2d+2), and
exp(−z)≤(2d+5)!/z^(2d+5). Thus the summand excluding ν
is at most (d+2)²2^(2d+2)(2d+5)!/V⁶.
With N(V)≤V log V, this part has the required log V/V⁵ bound.
If γ>V then z≤1, drop the exponential and use
(1+z)^(2d+2)≤2^(2d+2). By dyadic bands and N(Y)≤Y log Y,

    Σ_(γ>V) νγ^−6
       ≤ (log V/V⁵) 2 Σ_(j≥0)(j+2)32^−j
       < 5 log V/V⁵.

Consequently

    N_- ≤ (a/q)K² C_- log V/V⁵,
    C_-=(d+2)²2^(2d+2)((2d+5)!+5).                       (4)

For the positive lower bound let y=Re(u)/x_0.
Since X_γ≥γ² and X_γ²+Y_γ²<(1000/999)γ⁴,
the projected coordinates on band i lie in
I_i=[(999/1000)/h_i², 1/l_i²]. All four rational enclosures
are disjoint inside [0,1]. Write I_i=[L_i,U_i], g_ij for
their strictly positive pairwise gaps. The real reading
H(y)=Σ A_j y^j has coefficient ℓ¹ norm K. For any choice
of one y_i∈I_i per band, exact cubic Lagrange interpolation
gives

    K ≤ C_interp max_i |H(y_i)|,
    C_interp=Σ_i ∏_(j≠i)(1+U_j)/g_ij < C_0=300.

Indeed the ℓ¹ norm of the coefficients of the i-th Lagrange
basis is at most the displayed product. Strict inequality
C_interp<C_0 is verified with rational arithmetic.
Thus at least one whole band satisfies |H(y)|>K/C_0 at
all its projected positions: otherwise choose a small reading
from each, contradicting interpolation. No sign or magnitude
restriction on the observer coefficients is made.

At every node in the selected band γ≥V, we have |h|≤K
and |h−H(y)|≤dK/V; hence |Ch−H(y)|≤(d+7/2)K/V<K/(4C_0).
Then |Re(Ch)|>3K/(4C_0), |Im(Ch)|<K/(4C_0), and the
difference of squares in (3) exceeds K²/(2 C_0²).
Since all |u/t_j|≤1/2, log(1−|u/t_j|)≥−2|u/t_j| and
Σ |u/t_j|≤aS/γ²≤1, we have |P|²≥e^−4>1/81.
In all bands γ≤MV, so |k|≥ν a/(18q M⁴V⁴).
Using the actual zero count in the selected band proves a
positive contribution larger than

    (a/q)K² log V/(C_+ V³), C_+=18 M⁴·81·2 C_0²·32/w.   (5)

The remaining positive modes can be dropped and the total
negative parts subtracted, giving the quantitative bound

    M[hP] ≥ (a/q) K² (log V/V³) [1/C_+−C_-/V²] >0.       (6)

Here C_-=255467552000, C_+=14534810048160, and the final
sign is the exact integer inequality C_- C_+<T².
Their product divided by T² is <0.413. All constants are
replayed with integer/rational arithmetic.
The factor q is the actual prime–Gamma normalization, not
an adjustable parameter. The proof does not require location
or verification of zeros at any of the variable band heights;
only their actual count. This completes SCR-T2 and the
positive four-dimensional Gram/Schur conclusion.

## SCR-T5. Off-diagonal shear as a finite-window blind determinant

A stronger reduction of the global mixed gate follows from
(1). Let h be a finite real-rooted blind polynomial and
p_n=h X^n. Then RH is equivalent to

    D[p_n] ≥ 0 for every n≥0 and every finite product h
    of elementary rational cuts in (0,1).                 (7)

Under RH, all nodes and weights in (1) are positive-real nodes
and positive weights, respectively. For nonzero p_n,
infinitely many distinct nodes survive. Every pair contribution
is nonnegative and at least one is strictly positive.

Conversely suppose there is an off-line zero. As heights tend
to infinity, |u|→0, so the maximum modulus r>0 of a nonreal
node is attained at finitely many nodes. All real nodes with
u≥r are a finite set. Choose a real-rooted polynomial H
vanishing precisely on them, one cut per node, and do not
blind any nonreal node. This choice is hypothetical; it does
not claim the number or location of off-line zeros is known.
Set c_i=k_i H(u_i)². The surviving maximal-modulus nodes
are all nonreal and come in conjugate pairs with c_i≠0.
All other surviving nodes have |u|≤r_2<r (if none, put
r_2=0). Write λ_i=u_i/r for dominant nodes. From (1)

    D[H X^n]/r^(4n)
      = Σ_(i<j dominant) c_i c_j(u_i−u_j)²
                           (λ_i λ_j)^(2n) + e_n,
    |e_n| ≤ 4(Σ_i |c_i|)² (r_2/r)^(2n)                  (8)

for n≥1. The sum of absolute c_i converges because H is fixed
and |u_i|<1. For any surviving distinct pair containing a
non-dominant node use |u_i−u_j|≤2 and the ratio bound.

The constant term of the finite dominant sum in (8) is exactly

    −J, J=4 Σ_(one per conjugate pair) |c_i|²(Im u_i)²>0. (9)

Indeed Re u_i>0, so the phase of each λ_i lies strictly in
(−π/2,π/2). For distinct dominant nodes (λ_iλ_j)²=1
if and only if they are conjugate; the alternative phase sum
±π is impossible. Equal nodes have already been aggregated
in multiplicity. Each conjugate-pair exterior term has the
negative sign in (9). Other terms oscillate. Let
B=2Σ_(nonconjugate dominant pairs)
    |c_i c_j (u_i−u_j)²| / |1−(λ_i λ_j)²|.
The mean of their terms over ANY W consecutive integers
has absolute value ≤B/W by finite geometric sums. Choose
a finite W≥1 with B/W≤J/4, and a finite N≥1 with
4(Σ |c|)²(r_2/r)^(2N)≤J/4. In every W-consecutive
window starting at n≥N, the mean of the normalized D in
(8) is ≤−J/2. At least one determinant is strictly negative.
No sign of m_0 is required, and the window argument is not
an inference from a finite test to an infinite endpoint.

Each such negative determinant uses a finite polynomial.
For that specific n the moment readings and determinant are
continuous functions of the finitely many cuts of H (absolutely
convergent source sums, or polynomial dependence on coefficients).
Approximate H's interior real roots by rational roots in
(0,1), preserving strict negativity. Hence (7) fails. If a
strict interior repeated cut rather than zero is desired,
replace each X by X−t for a sufficiently small positive rational
t, using the same continuity. This proves (7).

**Interpretation:** a genuinely off-line source cannot remain
hidden from the complementary exterior square after real-node
blindness, even if individual signed readings oscillate. The
universal nonnegative determinant statement (7) would force
all horizontal defects δ to be zero (Im u=0 iff δ=0, since
γ>0). But SCR-T2 establishes only words in the restricted root
seam with three exceptional insertions, not (7) for an arbitrary
blind prefix and arbitrarily many zero cuts. In particular
blinding all the large real nodes up to the hypothetical
maximum nonreal radius can require an unbounded number of
exceptional roots. The repeated zero generator is an algebraic
operation, not a physical start/end point.

## Replay and gate ledger

Run within the prime-gamma-flux directory:

    python -B verify_complementary_residue.py

Fresh complete prime–Gamma Q derivatives through order 30 at
s=61 with 320-digit interval arithmetic, cutoff 65536 and
bounded omitted prime/Gamma remainders verify raw leading cubic
Gram determinants, mixed-insertion identities, triple exceptional controls and independent
orientation reversals for finite diverse word controls.
Integer and rational comparisons certify all scalar bounds in
SCR-T3–4. An exact synthetic two-conjugate-pair fixture
tests the exterior identity, real-node blindness and negative
constant component. Synthetic modes are NOT actual ξ zeros.

Prior GSC and DGT results remain intact. External finite-height
verification (Platt–Trudgian, doi:10.1112/blms.12460) and explicit
count are imported; the all-order proof is symbolic, not an
enumeration by Python. Closed: the widened high-root monoid
with signed cubic base and up to three arbitrary mixed
insertions, plus an exact blind exterior RH equivalence.
Open: recursive arbitrary mixed extension and zero shear
on the actual unrestricted source. Do not report RH solved.
