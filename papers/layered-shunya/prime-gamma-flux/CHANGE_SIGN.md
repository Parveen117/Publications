# CSO-1–6 — Change as object: native cut magnitude, signed curvature and the missing orientation

28 December 2026 (IST). Continuation of [PGF](THEOREM.md) and
[LSG](../LI_SEAM_GEOMETRY.md), pinned predecessor
`f7eec04d9bab8818480028903b934502516f82b5`. RH only.

**Result.** In the actual xi-source the nonzero transverse change object has
a strictly positive auxiliary cut magnitude, unconditionally. Its
arithmetic signed curvature is a different reading. If an off-critical
zero pair exists, finite polynomial observers can approach completely
negative normalized curvature and can attain exactly zero signed
curvature with nonzero change. This yields an exact normalized sign
dichotomy and a no-false-zero criterion for RH, not a proof of their
arithmetic premises. The curvature-weighted anchor transport preserves
both readings up to the same positive normalization. The existing
64-return prime–Gamma certificate implies quantitative positive
normalized change for all polynomials of degree at most 30 at each of
the two certified anchors. At s=29 an unbounded-degree positive-coefficient
cut cone additionally has the uniform normalized sign κ>1/4, using the
retained high-zero remainder theorem; this is not a full vector-space bound.

## Source contract and earlier results

Use the actual source of [CEM](../../../RH_CUT_EQUILIBRIUM_MEMORY.md),
[CCI](../../../RH_CONJUGATE_CANCELLATION_INDEX.md),
[CSS](../../../RH_CURVATURE_SQUARE_SYMMETRY.md),
[MOR](../../../RH_MOVING_OBSERVER_RETURN.md),
[D1–D3](../../../RH_FINITE_OBSERVER_DETECTOR.md), and
[ILC](../../native-infinite-layer-cut/THEOREM.md).
Write a=b²≥3249/4, s=1/2+b,

    X(w²)=ξ(1/2+w), q(a)=X'(a)/X(a)=Q(s)/(2b), Q=ξ'/ξ,
    μ=(γ−iδ)², δ=β−1/2,
    u=a/(a+μ), w_u=ν_u/(q(a)(a+μ)),
    L_a[p]=Σ_u w_u p(u), χ(y)=y(1−y).

ν_u is the positive integer multiplicity. The distinct support is infinite
and conjugation symmetric, accumulates only at 0, and all u,w_u and χ(u)
are nonzero. |u|<1, q(a)>0, Σ|w_u|≤2. A real point has 0<u<1 and w_u>0.
There is at least one such point (e.g. the previously certified simple
critical-line zeros in [RKF SE48](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/main/papers/rkf_completed_weil_endpoint/development/SE48_DIAGONAL_SPECTRAL_PENCIL.md)). These are unchanged source facts, not
an assumed positive zero measure. In particular CCI already proves
the exact negative index, using finite polynomial isolation; CEM already
proves the zero radical and the second-return memory. Those results
are not claimed anew.

The CEM generator and cut in retained/complementary coordinates are

    Π=diag(1,0), A=[[0,2χ],[-2,0]], D=diag(1,χ),
    Π A Π=0, A²=−4χ I, A^T D + D A=0.

For x=(p,0), p a real polynomial, the transverse change (I−Π)Ax=(0,−2p)
is nonzero iff p≠0. Its signed source curvature divided by 4 is

    M_a[p]=L_a[χ p²],       k_u=w_u χ(u).                  (1)

This is also CEM's rescaled second-order return at every repetition depth;
it is not a new definition of xi, nor a Hermitian replacement for (1).

## CSO-T1. Magnitude is positive; signed recognition is not automatically positive

Define the auxiliary absolute-cut magnitude and square-root coordinates

    E_a[p]=Σ_u |k_u| |p(u)|²,
    z_u=√k_u p(u).

Choose conjugate square roots for conjugate pairs; use a real square root
at positive real atoms. Either sign of each root gives the same squared
readings. Define

    P_a[p]=Σ_u (Re z_u)², N_a[p]=Σ_u (Im z_u)².

Then

    E_a[p]=P_a[p]+N_a[p]>0  (p≠0),
    M_a[p]=P_a[p]−N_a[p],
    |M_a[p]|≤E_a[p],        Σ_u |k_u|≤4.                 (2)

Proof: |χ(u)|≤|u|(1+|u|)<2, so all sums converge for polynomials.
The support is infinite and no nonzero polynomial vanishes on it.
The conjugation symmetry cancels imaginary parts in Σ z_u²; its
real part gives (2). In particular E=0 iff there is no transverse
change. This is the ordinary radial square of an explicit auxiliary
coordinate of the change object, not an assertion that the actual
signed source came from the positive native path pairing.

The normalized signed change and negative orientation share are

    κ_a[p]=M_a[p]/E_a[p],  θ_a[p]=N_a[p]/E_a[p]=(1−κ_a[p])/2.

A minus sign can record an orientation contribution while a nonzero
change still has strictly positive magnitude. Replacing M by E would
erase the precise source sign that must be tested.

## CSO-T2. Complete orientation dichotomy and exact false-zero criterion

For each n≥1 define V_n={p real, deg p<n}, and

    κ_n(a)=min_{0≠p∈V_n} M_a[p]/E_a[p].

The minimum exists by compactness of the positive-E unit sphere in
V_n. The sequence is nonincreasing and in [−1,1]. At each finite a,

    RH true:   κ_n(a)=1 for every n and N_a≡0;
    RH false:  lim_n κ_n(a)=−1,  sup_{p≠0} θ_a[p]=1.       (3)

In particular the following are equivalent:
(i) RH; (ii) existence of ε>0 with
M_a[p]≥(−1+ε)E_a[p] for every real polynomial p;
(iii) M_a[p]≠0 for every nonzero real polynomial p.
If RH holds, the signed response is strictly positive, not merely nonzero.

Proof: Under RH every atom and k is positive real, hence M=E.
Otherwise take a nonreal atom v and its conjugate. Put η=|v|/2
and choose the finite conjugation-stable set F={u:|u|≥η}.
Let L_v,L_conj(v) be its Lagrange polynomials. Set

    d=i/√k_v,
    p_j(y)=y^j [ d L_v(y)/v^j
                  + conj(d) L_conj(v)(y)/conj(v)^j ].

The polynomial has real coefficients, degree≤j+|F|−1, and
gives z_v=i,z_conj(v)=−i on the selected pair and zero on all other
points of F. On the rest of the support,

    |p_j(u)|≤C 2^(−j),
    C=|d| Σ_{t∈{v,conj(v)}} Π_{r∈F\{t}}(η+|r|)/|t−r|.

This is the same finite interpolation mechanism as CCI-T2 with
the new phase-resolved target. Thus E=2+e_j, M=−2+m_j,
where 0≤e_j≤4C²4^(−j), |m_j|≤e_j. In particular

    0≤1+κ_a[p_j]=(e_j+m_j)/(2+e_j)≤4C²4^(−j).          (4)

This proves (3) and the uniform-gap equivalence. The constant and
sufficient depth depend on hypothetical atom data, not on a located
off-line zeta zero.

For (iii), construct a positive polynomial witness by the same
isolation of a real atom, with selected square-root value 1.
There are real polynomials p,q with M[p]>0 and M[q]<0. They
are independent since scaling by a real scalar cannot reverse sign.
Write M(p,q)=L_a[χpq] and replace q by
q'=q−M(p,q)p/M[p]. Then M(p,q')=0 and M[q']<0. The two nonzero
polynomials

    p ± sqrt(M[p]/(−M[q'])) q'

have M=0 but E>0. Conversely under RH (2) gives M=E>0.
This proves the no-false-zero equivalence.

A zero radical (CEM-T5) means there is no nonzero p such that
M(p,h)=0 for EVERY h. It does not rule out M(p,p)=0. Therefore
the no-false-zero condition is strictly different in logical type
from the previously established zero-radical result.

## CSO-T3. Anchor transport of the curvature-weighted change

Let a'=ρa with ρ≥1, r=1−ρ^(−1), h(y)=1−r y,
f=q(a')/q(a)>0. The fixed-source nodes obey
u_a=u_(a')/(ρ h(u_(a'))). Direct substitution gives

    w_a/w_(a')=f/h,        χ(u_a)/χ(u_(a'))=1/(ρ h²),
    k_a/k_(a')=f/(ρ h³).

The curvature-weighted MOR observer is

    (C_ρ p)(y)=ρ^(−1/2) h(y)^(−3/2) p(y/(ρh(y))).       (5)

Use the analytic power-series branch that is positive at y=0.
For ρ=1 this is the identity. For finite ρ>1 it is analytic on
|y|<1/r and has real Taylor coefficients. At corresponding atoms,

    f k_(a') (C_ρ p)(u_(a'))²=k_a p(u_a)²,

so absolute values give the same transport for E. Summing yields

    f M_(a')[C_ρ p]=M_a[p],   f E_(a')[C_ρ p]=E_a[p].    (6)

Consequently κ and θ are transported exactly, not just their overall
sign. P and N follow from (2). The transported observer need not
be a polynomial; no equality between arbitrary finite compression
depths is claimed.

For a constructive return to finite layers, choose
1<R<1/r (ρ>1) and let p_L be the Taylor polynomial of (5) of degree L.
If p(y)=Σ_j c_j y^j, a valid circle maximum is

    K_R=ρ^(−1/2)(1−rR)^(−3/2)
                 Σ_j |c_j| [R/(ρ(1−rR))]^j.

Cauchy's coefficient bound gives
sup_|y|≤1 |C_ρ p−p_L|≤K_R R^(−L−1)/(1−1/R).
The E-norm error is at most twice this bound by Σ|k|≤4.
Both M and E converge, because their quadratic difference in
absolute value is bounded by the E-norm of the difference times
the sum of the two E-norms (Cauchy–Schwarz for the absolutely
weighted scalar coordinates). Thus normalized signed change,
including a near-negative witness, is observable to arbitrary
accuracy at every finite larger anchor. This uses a classical
analytic estimate, not a postulated native infinite generator.

## CSO-T4. The actual prime–Gamma curvature and the finite quantitative gate

The unchanged complete-source coefficients are

    c_l=(-a)^l q^(l)(a)/(l!q(a)),
    M_a[p]=Σ_(i,j) p_i p_j (c_(i+j+1)−c_(i+j+2)),        (7)

with Q(s)=1/s+1/(s−1)+(ψ(s/2)−log π)/2+ζ'(s)/ζ(s).
For Re s>1 the last term is −Σ_(p prime,k≥1) log p · p^(−ks).
All terms and their tails are retained as in PGF. Equation (7)
is exactly the signed curvature; its positive absolute comparison
E was defined through the actual zero-sector adapter, not supplied
as a directly positive prime-power sum.

There is a direct, unconditional finite linear inclusion into
LSG's wave Toeplitz form. Put y=(2−z−z^(−1))/4 and, for deg p<n,

    F_p(z)=z^n (z−z^(−1))p(y)/4.

This is a real polynomial of degree≤2n. In the formal Laurent
algebra F_p(z)F_p(z^(−1))=χ(y)p(y)² because
χ(y)=−(z−z^(−1))²/16. Consequently

    M_a[p]=vec(F_p)^T T_(2n+1)(a) vec(F_p),             (8)

where T_m is LSG's normalized actual wave bank (s_0=1).
This is an exact congruence *compression*, not an assertion of
positivity for uncertified dimensions.

Here is an explicit conservative margin. If T_m≻0 with m=2n+1,
D_m=det T_m>0 and trace T_m=m imply
λ_min(T_m)≥D_m/m^(m−1). The rectangular coefficient inclusion
matrix F has a triangular n-row minor, using the exponents
n+1 through 2n, with diagonal (−1)^j/4^(j+1) for j=0,...,n−1.
Its determinant magnitude is 4^(−n(n+1)/2). Each full column's
coefficient ℓ¹ norm is at most 1/2 (the ℓ¹ norm of y is 1,
and that of (z−z^(−1))/4 is 1/2). Cauchy–Binet and the trace
bound tr(F^T F)≤n/4 therefore give

    λ_min(F^T F)≥4^(−n(n+1))(4/n)^(n−1).

For the coefficient vector p, E_a[p]≤4n||p||² since
Σ|k|≤4 and |u|<1. Combining these gives the certified finite bound

    κ_a[p] ≥ D_m / [m^(m−1)·4n]
                  ·4^(−n(n+1))(4/n)^(n−1) >0            (9)

for every nonzero p∈V_n whenever T_(2n+1) is positive.
This is an actual-arithmetic finite normalized sign bound, not
an extrapolation from an auxiliary positive norm.

The inherited PGF extract is replayed with the independent rational
interval congruence at s=29 and s=31. It certifies 64 positive wave
pivots at each anchor; hence (9) holds for each 1≤n≤31.

| s | n | m | strict D_m floor | strict M/||coeff||² floor | strict κ floor |
|---:|---:|---:|---:|---:|---:|
| 29 | 31 | 63 | 10^(-630) | 10^(-1365) | 10^(-1367) |
| 31 | 31 | 63 | 10^(-563) | 10^(-1299) | 10^(-1301) |

The floors are conservative lower bounds, not measured minimum
eigenvalues or estimates of the RH probability. Increasing n
without acquiring a further source sign certificate is not justified.

## CSO-T5. Recover an *unbounded-degree* positive-change cone from S1–S2

This step uses the older [positive layer sectors S1–S2](../../../RH_POSITIVE_LAYER_SECTORS.md),
not a finite PGF extrapolation. At a=3249/4 it retains the published
finite-height theorem through T=3·10^12, a critical-line zero in
(32,33), and the unconditional full-source estimates. For every
r≥1 and 0≤k≤60r, there is a low-sector contribution L_(r,k) and
an absolute high-sector tail H_(r,k), in the unnormalized q(a)D_(r,k),
with

    L_(r,k) > (1/2000)(2/5)^r 2^(−k),
    H_(r,k) < 10^(−22r).

S1's proof bounds the sum of absolute values, not merely the
absolute value of the tail's net sum. Set

    R=(5/2)·2^60·10^(−22).

The exact integer inequality 5000·2^60 < 6·10^21 yields
2000R<3/5, and 0<R<1. Hence uniformly in this sector

    H_(r,k)/L_(r,k) < 2000 R^r ≤ 2000R < 3/5.          (10)

Define the real polynomial cone of finite nonzero combinations

    p(y)=Σ_(i,j) α_(i,j) y^i(1−y)^j,
    α_(i,j)≥0,  i≥0,  0≤j≤60i+29,

with at least one coefficient positive. Its degree is unrestricted.
For each pair of terms, the curvature factor χ yields
r=i+i'+1≥1 and k=j+j'+1≤60(i+i'+1)−1≤60r.
The low sector is real and positive. Expanding the square,
q(a)E_low=Σ α_(i,j)α_(i',j') L_(r,k)>0,
while the triangle inequality gives
q(a)E_high≤Σ α_(i,j)α_(i',j') H_(r,k).
Equation (10) then gives E_high<(3/5)E_low, with no number-of-terms
or degree restriction. On the low sector M_low=E_low; in the high
sector M_high≥−E_high by (2). Consequently

    M_a[p]/E_a[p] ≥ (E_low−E_high)/(E_low+E_high) > 1/4,
    θ_a[p]<3/8.                                       (11)

Thus a uniform signed lower bound now holds for this explicit
infinite-degree cone of combined changes, and by (6) for its
exact transported analytic observers at any larger finite anchor.
It includes every monomial y^i and its negative (the reading is
quadratic), and many products with complementary factors.
The proof keeps the entire possible off-line high sector in the
remainder. It is contingent on the published finite-height
theorem already used in S1; no independent replay of that theorem
is asserted.

This estimate also gives a controlled **mixed-sign** family. For a
finite expansion in the same indices with real coefficients, form
the coefficientwise absolute envelope p_abs by replacing each
coefficient by its absolute value. Let u_* denote the retained
real atom in S2 (2/5<u_*<1/2). If

    |p(u_*)| ≥ η p_abs(u_*),     η>sqrt(3/5),

the same high-tail proof bounds E_high[p] by (3/5) times the
single-atom low magnitude of p_abs: the lower estimate for
L_(r,k) used in (10) came from that single atom alone. Meanwhile
E_low[p] dominates that atom's magnitude for p, which is at
least η² times its magnitude for p_abs. Thus

    κ_a[p] > (η²−3/5)/(η²+3/5) >0.                     (12)

For example the entire signed family
p(y)=y^i(1−y)^j(1−y/10), 0≤j≤60i+29,
has η≥19/21 on the retained atom interval and hence
κ_a[p]>241/1564. There is no upper bound on i.
This is a sufficient retained-atom cancellation gate, not a
uniform estimate for every signed polynomial.

The crucial restriction in (11) is the sign of the expansion coefficients;
(12) permits some controlled cancellations. The cone is not a vector space. Differences of cone elements
can cancel the low-sector witness, so (11) does not imply (3)(i)
or the all-order PGF relative barrier. In fact differences of
nonnegative monomial combinations span all real polynomials:
passing (11) to all such differences needs a new mixed-sign bound.
This is precisely where the old unbounded scalar signs become
useful, and precisely where their scope ends.

## CSO-T6. What is left to prove

The all-order *absolute* seam flux in PGF and the nonzero positive
magnitude in (2) are unconditional. Neither implies the signed
relative flux bound of PGF nor RH. A proof of any uniform ε>0
in CSO-T2(ii), using the actual complete prime–Gamma source and
the unchanged E, would suffice even without proving a positive
lower bound for M/E directly. Equivalently one could prove
no nonzero transverse change can have zero signed curvature.
Proving that assertion just by defining the arithmetic source
pairing to be positive is circular.

The prior native cut positive square, the classical shadow used
in the actual-source adapter, and (1) must be linked by a
source-faithful theorem, not identified by naming. This is the
arithmetic obligation, in addition to the explicit PGF relative
wedge-coherence target; both remain OPEN. No Yang–Mills claim.

## Reproduction and scope

Run in this folder:

    python3.12 -B verify_change_sign.py

The script checks 527 exact Laurent coefficient identities/controls,
three exact synthetic positive, negative and neutral nonzero
observers with a nondegenerate signed Gram, three synthetic
source-style atom transport checks, the exact rational comparison (10),
and replays the prior actual
prime–Gamma extract (128 positive pivots). It derives (9) for 31
orders at both anchors, and emits [CHANGE_SIGN_CERTIFICATE.json](CHANGE_SIGN_CERTIFICATE.json).
The fixture Gram determinant is −1/262144; the neutral control
has M=0, E=4. The synthetic atoms are not claimed to be zeta zeros.
No fresh expensive prime–Gamma arithmetic or all-order numerical
proof is claimed. Standard interpolation, polar square coordinates
and finite Gram estimates are used with explicit source hypotheses;
no general literature priority is asserted.
