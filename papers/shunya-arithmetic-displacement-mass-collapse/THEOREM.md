# SADMC-1–4 — Śūnya arithmetic displacement mass collapse

1 January 2027 IST · Author: Monty.

Direct continuation of [PR #481, SSRD](https://github.com/Monty-Dabas/Publications/pull/481)
at head `997c78a49bf2828cb9d6d541d660904e11d3968e`.
Pinned parent theorem, verifier, receipt blobs respectively:
`60ef8eb54d38deb13520b73359cfa5a067462530`,
`0aad19356b1ec339361738a93f463e3d96a26589`,
`d76ed89daa7a3860fd438d0d0db440bf53ae52bc`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.

**Status.** Unconditional arithmetic displacement collapse on a set of
locations of asymptotic relative measure one, with a quantitative
upper bound uniform in the Gaussian scale and choice of local adverse
subset. New pointwise positive sector on these locations, using
actual prime–Gamma local counts and a sharper remote bound.
No new conjecture, zero-height input, assumed distribution of phases
or replacement divisor. This step **imports the established classical
Selberg zero-density theorem**, not a new native proof of that theorem.
It does not prove absolute weighted displacement collapse, collapse
at every location, or positivity for fixed fine scale. RH remains OPEN.

## 0. Exact inherited source

Use the actual completed logarithmic derivative and folded marks of SSRD:

    J(s)=xi'(s)/xi(s)
        =1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    X_b(m)=sqrt(4pi b) K_b(m)
          =sum_mu nu exp[-(a+id)^2/(4b)],
    mu=(gamma-i delta)^2=c+id,
    delta=beta-1/2, a=c-m, d=-2 gamma delta,
    d²<=c+1/4, c>=0.

Zeros of positive ordinate are counted with multiplicity, including
both reflections. Pair conjugate folded marks before comparing signs.
Let m=R², log R>=2^15, B=9R/2, W0=exp[-B²/(4b)].
Local means |a|<=8R, implying |gamma-R|<=9; actual local
multiplicity <=40 log R. For every b>0 the actual prime–Gamma
Poisson count (SCWC-4, independent of b) supplies a core
mark with |gamma-R|<2, |a|<=B. Use SSRD normalized amplitudes

    w=2 nu exp[(d²-a²)/(4b)]/W0, theta=ad/(2b), p=w cos(theta)

for a conjugate pair, and w=nu exp[-a²/(4b)]/W0, theta=0
for a real mark. At least one local w>=1 for every b>0.
The actual SANM-1 unit-radius estimate is

    # {rho : |gamma-v|<=1} <= (5/4) log(2+|v|)+10.

These core and count inequalities are inherited arithmetic facts,
not assumptions about the unknown zero displacements.

## SADMC-1. Quantitative exceptional-set estimate

Use Selberg's unconditional zero-density bound, uniformly for
1/2<=sigma<=1 and sufficiently large T:

    N(sigma,T) = # {rho : 0<gamma<=T, beta>sigma}
               <= C T^(1-(sigma-1/2)/4) log T.         (1)

See A. Simonič, *Explicit zero density estimate for the Riemann
zeta-function near the critical line*, J. Math. Anal. Appl. 491
(2020), 124303, DOI 10.1016/j.jmaa.2020.124303,
https://arxiv.org/abs/1910.08274, for Selberg's classical bound;
the uniform zero-density formulation is also stated on p. 5 of
S. Baluyot, *On the density of zeros of the Riemann zeta-function
near the critical line*, CNTA XV,
https://maine-quebec.mat.ulaval.ca/CNTA_XV_website/docs/baluyot.pdf.
Only the uniform asymptotic bound is used, not a numerical
constant or a check of RH up to a finite height.

Reflection beta -> 1-beta at the same positive gamma then gives,
for 0<x<1/2 and T>=9 sufficiently large,

    # {rho : 0<gamma<=3T, |delta|>x}
        <= 2 C (3T)^(1-x/4) log(3T)
        <= 12 C T log T exp[-x log T/4].

On the full dyadic location interval [T,2T], define

    D(R)=max {|delta| : |gamma-R|<=9}, max(empty)=0.

If D(R)>x, then R lies in the union of intervals of length 18
centered at actual ordinates with |delta|>x and gamma<=3T.
The union bound (even when many intervals overlap) yields

    |{R in [T,2T] : D(R)>x}|/T
        <= min(1,216 C log T exp[-x log T/4]).         (2)

Here and below vertical bars on sets denote Lebesgue measure.
Write L=log T and eta=16 log L/L. For all sufficiently large
T, 0<eta<1/2, and

    G_T={R in [T,2T] : D(R)<=eta},
    |[T,2T] minus G_T|/T <=216 C L^(-3).               (3)

In particular this good set is chosen solely from actual
arithmetic, independently of b or the signs of any residues.
It is not asserted to contain every large R.

There is also an aggregate arithmetic moment bound, without
any localization assumption. For every integer k>=1, reflection,
the layer-cake formula and extension of a positive integral to
infinity imply

    sum_(0<gamma<=T) |delta|^(2k)
      <= 2 C T L (2k)! (4/L)^(2k).

Indeed integrate 2k x^(2k-1) times the bound
2 C T L exp(-xL/4) on 0<x<1/2. Hence the corresponding
unweighted folded moment is at most

    sum_(0<gamma<=T) |d|^(2k)
      <= 2 C T L (2k)! (8T/L)^(2k).                  (4)

This does not justify replacing a Gaussian-weighted local
moment by an unweighted global mean.

## SADMC-2. Actual weighted displacement and stationary exclusion

For ANY subset I of the local pairs and real marks define

    A_I=sum_(i in I) w_i, M_I=sum_(i in I) w_i d_i².

For R in G_T all local gamma<=R+9<=2R and |delta|<=eta.
Independently of b>0, the exact positive amplitudes therefore give

    M_I <= 16 m eta² A_I.

With the empty-set quotient convention this is

    M_I/(m A_I) <= 4096 (log log T / log T)².          (5)

In fact the same argument gives <=16 D(R)² at every R of
sufficiently large height. Thus the normalized weighted mass
converges to zero in location measure on dyadic blocks,
simultaneously for ALL positive scales and ALL local subsets.
It also converges in location mean: integrate the bound (2) via
the layer-cake formula,

    (1/T) integral_T^(2T) D(R)² dR
       <= eta² + 432 C L exp[-eta L/4]
                    (4 eta/L+16/L²)
       = O((log L/L)²).

The integral estimate uses the layer-cake weight 2x dx,
and extends the positive tail to infinity. This uniformly
bounds the mean of the supremum of M_I/(m A_I), with the
same empty-set convention. The supremum is bounded by the
measurable function 16D(R)² (indeed the singleton subsets
achieve the maximum local d²/m).

For comparison with SSRD-3 choose the actual adverse subset
with cos(theta)<0 and |cos(theta)|>=alpha>0, putting the
unresolved marks in Z exactly as in the parent. Use the
parent stationary notation P,N,U,V,D,Z,T_j (D_plus/minus
are signed curvature masses, not the function D(R) above).
Define

    H = max(0,V_minus-V_plus+
            (|U_plus+Z1|-T1)_+²/N-U_plus²/P+
            D_plus-2b(N-P)-Z2-T2).

Whenever N>0 and 0<b<=m/(256 log m), the parent inequality
(8) requires M_minus>=alpha H at a negative stationary
minimum, with the same convention for empty P. On G_T this
forces

    alpha H <= 16 m eta² A_minus.                    (6)

Thus any adverse configuration violating (6) is excluded by
actual arithmetic; in particular normalized discriminant
demand bounded below by any fixed positive fraction of
m A_minus is excluded for sufficiently large good locations.
This improves the order-m edge bound on displacement in SSRD-3
to o(m) relative to amplitude. The statement is simultaneous
in fine b, not restricted to a fixed selection of phases.
However (6) does not exclude a vanishing normalized H, and
A_minus itself may be huge. Neither absolute weighted mass
nor the sign of an arbitrary fine-scale minimum follows.

## SADMC-3. Pointwise positive sector (no spatial average of K)

A separate consequence of (2) gives an actual positive
value at each good location, rather than averaged kernel
positivity. We sharpen the remote estimate for b larger than
the fine sector of SSRD; no use is made here of (6).

For a local mark at R in G_T,

    |theta|<=8R(R+9)eta/b <=16m eta/b.

Hence for b>=32m eta every local cosine is >=7/8, by
cos t>=1-t²/2. Since at least one core mark has w>=1,
the normalized local sum is >=7/8.

For any remote mark x=|a|>8R, use d²<=c+1/4,
c<=m+x, B²=81m/4. For R>=128,

    a²-d²-B² >= x²/2+m.

The remaining expression x²/2-x-(89/4)m-1/4 at x=8R
is (39/4)m-8R-1/4>0 and increases for x>=8R.
Moreover |gamma-R|>1 for these remote marks: otherwise
|gamma²-R²-delta²|<=2R+5/4<8R. Thus

    x>=R |gamma-R|-1/4 >= R |gamma-R|/2,
    a²-d²-B² >= m + m (gamma-R)²/8.

Consequently, counting individual zeros with multiplicity,
the absolute normalized remote sum is bounded by

    exp[-m/(4b)] sum_(gamma>0) nu exp[-m(gamma-R)²/(32b)].

Here the sum is over distinct individual marks (not pairs).
If b<=m/32, the final sum is <=16 log R: for integers n>=0
split into the two unit intervals with n<=|gamma-R|<n+1.
The inherited SANM-1 count bounds their total multiplicity
by (5/2)log(R+n+3)+20 <= 4log R+3n at log R>=2^15,
using log(R+n+3)<=log R+n+3. Since e^(-n²)<=2^(-n),
the geometric sums bound the count-weighted sum by
8log R+6<16log R. Therefore the remote sum is at most

    16 log R exp[-m/(4b)].

For b<=m/(16 log log R) this is <=16/(log R)^3<1/8;
this upper b also implies b<=m/32 for the inherited height.
Combining the local and remote estimates proves:

    R in G_T,
    32m eta <= b <= m/(16 log log R)
      ==> X_b(R²)> (3/4) exp[-81m/(16b)] > 0.         (7)

The sector is nonempty for all sufficiently large T since
eta log log(2T) -> 0. This is a finer *density-one*
positive sector, not a location-uniform theorem. It even
admits one common b for the entire block: take
b_T=128 T² eta. Then b_T>=32m eta for every R in [T,2T]
and b_T<=m/(16 log log R) eventually since
2048 eta log log(2T)->0. Hence

    |{R in [T,2T]: K_(b_T)(R²)<=0}|/T = O(L^(-3)).    (8)

Equivalently, for a common b with b<=T²/(16 log log(2T))
and 0<b/(128T²)<1/2, (2) bounds the nonpositive location
fraction by min(1,216C L exp[-b L/(512 T²)]).
Use D(R)<=b/(128T²) in the preceding proof. At fixed b
this last bound eventually becomes trivial. Nothing in
the density estimate removes exceptional locations or
an isolated adverse minimum there (or at much finer b).

## SADMC-4. Exact certificate and remaining target

The verifier pins all three parent artifacts by their Git
blob hashes. Exact rational controls verify the constants,
remote geometry, count shell bounds, normalized comparison,
and phase gate; negative controls prevent interpreting a
relative bound as an absolute displacement bound or density-one
as universal. It also freshly encloses the actual
P_2(t)=Re J(2+it) using the absolutely convergent Euler
product, the real digamma series and rational elementary
function bounds at finite real ordinates (two independent
truncations). These real arithmetic tests are separate from
the asymptotic zero-density theorem and are not certificates
of global sign. No numerical zero list or previous computed
receipt is used for the fresh evaluations. All 7,472 exact checks pass on Python 3.12.16;
normal and optimized runs produce byte-identical receipts. Remote CI
is not claimed.

**Open gate:** obtain location-uniform weighted displacement
control at the actual fine b, or exploit the signed covariance
in (6) to eliminate those negative configurations whose
normalized discriminant demand itself vanishes. A density-one
theorem cannot rule out even one actual exceptional off-line
zero. The frozen cut definition is unchanged; RH is not proved.
