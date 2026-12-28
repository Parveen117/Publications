# SDT-1–6 — Śūnya diagonal tangent transport and the actual ξ-source
28 December 2026. Continuation of SGC, CWR and NCR; reviewed parent
`da9dc2b1f3ce7351bdbcd2e3adbb7ec654c1812b` (Publications PR #356).
This is a research reduction, not an RH proof or an evaluation of an
unknown off-line zero. All exact source rates refer to fixed arithmetic
anchor unless an anchor variation is explicitly indicated.

## SDT-T1. Constant *relative* change, not constant absolute tangent

For a positive scalar object x, (d/dt) log x=k, with constant k, is
equivalent to x(t)=x(0) exp(kt). Constant x' gives affine motion instead.
The raw derivative of the exponential is kx(t), not a constant; the
normalized tangent x'/x is constant. Neither a constant norm of a
vector tangent nor the equation J²=I selects a constant generator.
SGC-T1 obtains D_tG=0, G=(D_tJ)J from the stationary quadratic cut
action in an affine seam coordinate; this gives J(t)=exp(tG)J(0)
in its parallel frame, not a universal numerical generator.

For two complementary cumulative readings A,B with dT=dA+dB and
T a valid local coordinate, equal increments dA=dB imply
dA/dT=dB/dT=1/2. The equal-increment diagonal in (A,B) has slope 1
(45 degrees for equal axis scales), not slope 1/2. A half-rate is the
slope against total T. The initial balanced reading must also be
specified to conclude A=B. A real scalar exponential has slope k
in (t,log x), which is 45 degrees only at k=1 for equal scales.
These statements do not identify source-depth n, return t, and
arithmetic anchor a.

A negative control is J_n=[[0,2^n],[2^(-n),0]], for integer n:
J_n²=I and J_(n+1)J_n=diag(2,1/2), a constant invertible relative
change. It is self-adjoint for the indefinite swap pairing, but
not for the positive Euclidean pairing at n>0. Its complementary
product remains exactly one while its two readings diverge.
Thus balance of a product and a constant generator alone cannot
prove that either reading stays on the diagonal. SGC's positive
acquired metric is a material condition, not a free axiom for
the all-depth signed source.

## SDT-T2. Exact half-rate transport from the existing Λ anchor

Let w=δ+iγ, δ=β−1/2, γ>0, μ=−w², b=√a>0, τ=log a.
In the existing CWR convention define

    u=a/(a+μ),   ω=(b+w)/(b−w),
    (ω+ω^(-1))/2=2u−1.

For each fixed zero, ω is nonzero and finite; choose any local
continuous logarithm g=log ω. At fixed anchor the integer returns
are ω^n=exp(ng), a constant relative exponential generator. For
continuous return t this is a chosen lift; distinct branches can
differ by 2πi, but Re g and integer returns are unambiguous.

Differentiating the actual Möbius anchor law gives

    ∂_τ u = u(1−u),
    ∂_τ log(u/(1−u)) = 1,
    ∂_τ g = −(ω−ω^(-1))/4 = −(1/2)sinh(g).       (1)

Indeed ∂_τ b=b/2 and d_b log ω=1/(b+w)−1/(b−w).
Both sides of the last equation are branch independent. No
stationary positive source is needed. This is an exact appearance
of the half-rate; it holds on and off the critical line.

Write g=h+iθ. Then

    ∂_τ h=−(1/2)sinh(h)cos θ,
    ∂_τ θ=−(1/2)cosh(h)sin θ.                     (2)

The diagonal h=0 is invariant under this real differential
system. But invariance of a submanifold does not prove the
actual source begins on it. Nonzero h is also allowed. In fact

    tanh h = 2bδ/(a+δ²+γ²),                      (3)
    ∂_τ h = bδ(δ²+γ²−a)/[(a+δ²+γ²)²−4aδ²].    (4)

The denominator is strictly positive for γ>0. In particular
h=0 at one finite positive anchor iff δ=0. A hypothetical
off-line atom has a *horizontal tangent* of h at the one anchor
a=δ²+γ²; zero derivative at a single anchor is not diagonal
balance. Two distinct anchors with ∂_τ h=0 for that same atom
force δ=0. (4) follows from differentiating (3).

The reciprocal and conjugate pairing of ω always preserves
the source's reflection symmetry. Equation (1) and this symmetry
do not force h=0. A source-faithful positive unitary master at
all depths would force it, but that is the outstanding positivity
gate (SGC-T3, CWR-T3), not proved by declaring positive change.

### Two reciprocal tangent readings and spectral blindness

For a fixed mode and chosen continuous return lift, put
A(t)=|exp(tg)|²=exp(2ht), B(t)=|exp(−tg)|²=exp(−2ht).
The product AB=1 is invariant for every h, but the normalized
complementary fraction is

    f(t)=A(t)/(A(t)+B(t))=(1+tanh(2ht))/2,
    f'(0)=h.

Thus f(0)=1/2 for every mode, even an off-line mode; keeping the
fraction at 1/2 for subsequent returns is equivalent to h=0.
The normalized tangent *of the fraction* at the initial cut
detects the real part of the constant exponential generator.
For conjugate-reflected modes these first derivatives can cancel.
The reflection-even change object K(t)=(A(t)+B(t))/2=cosh(2ht)
instead has K''(0)=4h²≥0. Consequently the absolute-source
reading

    K_a(t)=Σ |w_μ| cosh(2t Re log ω_μ) / Σ |w_μ|

satisfies K_a(0)=1, K_a'(0)=0 and
K_a''(0)=4Σ|w_μ|h_μ²/Σ|w_μ|, with equality to zero exactly
under RH. All sums, including the first two derivatives on
compact t intervals, converge by the source absolute budget
and uniform bound on |h| from CWR. This is a no-cancellation
tangent-curvature formulation, not a sign theorem: absolute
weights and real logarithmic moduli are nonholomorphic and
cannot be substituted into the prime–Gamma analytic generator
without a new faithful comparison. The synthetic exact replay
tests the reciprocal readings at integer return indices.

## SDT-T3. Actual zero–infinity tangent envelope

Use CWR-T2–3, with actual normalized wave returns r_n=L_a[T_n(2u−1)]
and q(a)=X'(a)/X(a), X(w²)=ξ(1/2+w). The inherited canonical source
has absolute weight sum ≤2 at a≥3249/4. CWR proves

    R(a)=limsup_(n→∞)|r_n(a)|^(1/n)
        =sup_μ max(|ω_a(μ)|,|ω_a(μ)|^(-1)) ≥1.

Define λ(a)=log R(a) and the normalized real tangent shear

    H(a)=tanh λ(a)/√a
        =sup_ρ 2|δ|/(a+δ²+γ²).                  (5)

No upper bound on H tending merely to zero as a→∞ proves RH;
the fixed finite anchor is essential. The source has finitely
many zeros of bounded height, and |δ|≤1/2. If RH is false, H(a)>0
at every finite admitted anchor and the supremum is attained;
terms from large γ tend uniformly to zero on compact anchor
intervals. Otherwise H≡0.

More precisely, for a2>a1≥3249/4, choose an atom attaining H(a2).
If H(a2)>0 its own function in (5) is strictly decreasing, so

    H(a1)>H(a2)>0.                              (6)

Thus RH is equivalent to any ONE of these actual-source tests:
H(a)=0 at one anchor; H(a2)≥H(a1) at any distinct pair of anchors;
H constant on any nontrivial interval. The second form is a
zero–infinity transport comparison of the normalized real growth,
not a claim that the complex generator is constant as a changes.

If H>0 put G(a)=1/H(a). Equivalently

    G(a) = min_(δ≠0) [(a+δ²+γ²)/(2|δ|)].         (7)

Each affine line has slope 1/(2|δ|)≥1. The minimum is concave,
and G(a2)−G(a1)≥a2−a1: use the minimizer at a2 and compare its
value at a1. Locally there are finitely many active lines because
H has a positive lower bound at the right endpoint of any fixed
compact interval. Distinct lines cross at most once; identical
lines correspond to identical (|δ|,γ) and are merged. Consequently
G is locally piecewise affine, with slopes nonincreasing as a
increases. On an open segment G=ma+c the dominant absolute
horizontal defect and positive spectral height are exactly

    |δ|=1/(2m),   γ²=c/m−1/(4m²).                (8)

This reconstructs the *dominant* hypothetical off-line mode from
two exact normalized exponential-rate readings in one active
segment. At switches use one-sided tangents. No multiplicity or
subdominant atom is reconstructed. This is a geometric refinement
of CWR's already-established growth and infinite-anchor laws,
not a new evaluation of the actual source's zeros.

The old CWR verified-height premise T=3×10^12 gives
H(a)≤1/(a+T²+1/4), and G(a)≥a+T²+1/4 if H>0. Indeed the
ratio 2d/(a+γ²+d²) increases for 0≤d≤1/2 and decreases in γ.
Also aH(a)→2 sup|δ| by comparison with any fixed zero and
the bound 2|δ|≤2 sup|δ|. This is consistent with CWR-T4.
A small H is not H=0.

## SDT-T4. Fixed-window, no-cancellation exponential detector

The previous CWR-T3 gives a limsup, allowing oscillatory
cancellation at individual n. We improve the detection of any
hypothetical off-line zero at a fixed anchor.

Assume R>1. There are finitely many distinct dominant
multipliers z_j of modulus R, j=1,...,m. They are selected from
ω_μ and ω_μ^(-1); different μ cannot share a multiplier since
(z+z^(-1))/2=2u−1 determines μ. The nonzero coefficients
c_j=w_μ/2 (w_μ is the normalized source weight) cannot cancel
for identical multiplier; repeated source atoms are combined
with their positive integer multiplicities. The remaining
multipliers have modulus at most R_2<R, since their gains tend
to 1 at increasing height. From the absolute source budget,

    r_n=Σ_(j=1)^m c_j z_j^n + e_n,
    |e_n|≤2 R_2^n.

Set ζ_j=z_j/R. The m×m Vandermonde V=(ζ_j^k)_(0≤k<m,1≤j≤m)
is invertible. For every n, the vector of normalized leading
readings in the m consecutive positions is V(c_j ζ_j^n)_j,
whose infinity norm is at least
C= max_j |c_j| / ||V^(-1)||_∞ >0. The error in the normalized
readings is ≤2(R_2/R)^n (choose R_2≥1). Therefore for all
sufficiently large n,

    (C/2) R^n ≤ max_(0≤k<m)|r_(n+k)| ≤ 2R^(n+m−1).   (9)

In particular the fixed-window logarithmic growth limit is λ,
rather than only a limsup potentially hidden on some n.
Under RH, |r_n|≤1 and log(max(1,max window))/n→0.

Except for the locally finite switching anchors of (7), a unique
(|δ|,γ) is dominant, and the two dominant multipliers form one
nonreal conjugate pair (γ>0, b>0 ensure nonzero imaginary part).
Then m=2. Thus at a nonswitch anchor with an off-line zero,
even arbitrary unbounded subsequences of *two consecutive*
returns cannot hide its exponential growth. This strengthens
the earlier subsequence detector; there is no finite bound on
the unknown threshold n supplied. At switches use all dominant
multipliers. We have not established that either s=29 or 31 is
a nonswitch anchor in the non-RH alternative.

## SDT-T5. Actual prime–Gamma source and the remaining gate

CWR-T2 supplies the exact arithmetic generating series
(initially at small |z|):

    Σ_(n≥0) r_n(a) z^n
     = 1/2 + [1/(4√a q(a))] (ξ'/ξ)(1/2+√a(1−z)/(1+z)).

On Re s>1 the latter is the rational pole term plus the Gamma
logarithmic derivative plus the Euler prime-power term, exactly
the source used in PGF and NCR. The CWR exponential growth
rate is the reciprocal analytic radius. Equations (5)–(9) now
make the raw relative-tangent intuition a source-level test.
Proving a reverse inequality H(a2)≥H(a1) from actual source
arithmetic would suffice. The stationary SGC motion at a fixed
acquired fibre does *not* prove it, and finite certified
congruence banks only bound finitely many r_n. Extending a
prime-series inequality from Re s>1 to the whole disk whose
image is Re s>1/2 is precisely a nontrivial zero-free problem.
We do not perform that extension without proof.

NCR's non-collapse ε_n concerns polynomial bank dimension n,
whereas r_n concerns integer-return index n. Their RH gates
are equivalent for the actual source, but the two indices must
not be identified or their rates directly substituted. A proof
that H(a)=0 would give RH and hence ε_n=2 for every depth;
the exact half-factor in (1) itself does not establish H(a)=0.

## SDT-T6. Replay and claims ledger

Run Python 3.12+ (standard library only):

    python -B verify_diagonal_tangent.py

The replay tests rational complex Möbius identities, half-rate
derivatives, two distinct anchors and a stationary off-line
tangent, a constant-generator indefinite counterexample,
exact synthetic piecewise-affine tangent switches/reconstruction,
a two-return rational Vandermonde lower bound with its explicit
subdominant control, and the retained actual finite-height
upper bound at s=29,31. Synthetic atoms are not actual ξ zeros.
No new prime/Gamma jet or zero catalogue is evaluated here. In addition, the
pinned PGF source extract (SHA-256 verified) directly certifies
|r_n|<0.537 at s=29 and |r_n|<0.523 at s=31 for every integer
1≤n≤63, by exact rational division by the positive Q(s) interval.
The PGF arrays have the alternate sign orientation s_n=(-1)^n r_n,
which does not affect this absolute bound. This reuses arithmetic
evidence rather than evaluating the unbounded sequence or H(a).
The analytic proof, not the finite fixtures, establishes the
conditional and unconditional general statements.

Open: the actual all-order arithmetic monotonicity reversal,
or equivalent no-real-shear estimate. RH not proved.
