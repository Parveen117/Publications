# Śūnya infinite-depth absorption (SIDA-1–7)

31 December 2026 IST. Additive continuation of [PR #427](https://github.com/Monty-Dabas/Publications/pull/427), pinned head
`8a81aebd2c8e1ca32511aeffda7929402b86c9ce`.
No new foundational assumptions. RH and the signed radial source closure
remain open. This note does not change the Yang–Mills results.

**Main distinction.** The complementary trace of the hypothetical negative
source converges exactly to zero at infinite recognition depth, unconditionally.
This is a statement about projection, not annihilation of the source. The
relative cost of absorbing the projected part into the selected genuine
positive line atoms is bounded at infinite depth if and only if RH is true.
In the off-line case this cost necessarily diverges, with a quantitative
two-consecutive-depth lower bound. The separation also holds at fixed narrow
Lambda power layers. We use standard analytic uniqueness, real Hardy-kernel
projection, positivity and arithmetic zero counting; no claim of priority for
these general methods.

## 0. Pinned objects and inputs

Use [SIMA](../shunya-intrinsic-attainment/THEOREM.md), [SIMP](../shunya-intrinsic-minimum/THEOREM.md),
[CCI](../../RH_CONJUGATE_CANCELLATION_INDEX.md), [SUCI](../shunya-universal-cut-identity/THEOREM.md)
and [SIGNED_GAP](../layered-shunya/prime-gamma-flux/SIGNED_GAP.md) unchanged.
Write, at fixed a >= 3249/4 and r=1/2,

    u_mu=a/(a+mu), mu=(gamma-i delta)^2,
    w_mu=nu_mu/[q(a)(a+mu)], c_j=sum_mu w_mu u_mu^j,
    z_mu=r u_mu, v(z)=(1,z,z²,...).

These are the actual prime–Gamma moment representation, not freely chosen
moments. Use summability sum |w_mu|<=2, distinct atoms grouped by
multiplicity, |z_mu|<r, accumulation only at zero, positive real line
weights, and Re w_mu>0 (CCI). Hardy's infinitely many critical-line zeros
is an existing analytic input in SIGNED_GAP. Also use the previous count
N(t)<=t log t for t>=T=3*10^12, and the inherited verified-height theorem.
The latter is not reverified here. The actual line nodes satisfy
sum x_j<infinity: for large gamma, x_j<=ra/gamma², and dyadic counting
gives a convergent sum O(sum_k (k+1)2^(-k)).

Consider the real Hilbert coefficient space, H[i,j]=r^(i+j)c_(i+j)=P-M,
with CCI decomposition into positive trace-class operators. For an off-line
pair at z, conjugate weights w=alpha+i beta, alpha>0, put

    g_z=Im v(z), kappa_z=2 alpha (1+(beta/alpha)^2),
    M=sum_pairs kappa_z g_z g_z^T.

The coefficient sum is finite: kappa=2|w|²/alpha and
|w|/alpha is bounded by CCI (in fact by SIMA's height bound).
M=0 iff no nonreal pair exists, equivalently RH. The line part P_L of P
is the sum w_j v(x_j)v(x_j)^T over all distinct line nodes. It is trace class.
For a nested selection of N distinct line nodes with infinite union,
let Q_N project onto their kernel span, R_N=I-Q_N, and
P_N=sum_(j<=N) w_j v(x_j)v(x_j)^T<=P_L. Work at a fixed anchor throughout.

## SIDA-1. Infinite-depth complementary trace absorption

If f is perpendicular to all selected line kernels, its analytic power
series F(t)=sum f_k t^k vanishes at infinitely many distinct points
accumulating at 0 inside the unit disk. By analytic uniqueness f=0.
Hence Q_N increases strongly to I. Define

    E_N=Tr(R_N M R_N)=sum_pairs kappa_z ||R_N g_z||²,
    U_N=Tr(Q_N M Q_N).

Then E_N decreases to exactly 0, by dominated convergence using the finite
sum of kappa_z ||g_z||². Moreover for every N,

    E_N+U_N=Tr M,     U_N increases to Tr M.

Indeed the two squared orthogonal projections partition each squared norm.
For each rank-one term the difference
g g^T-(Qg)(Qg)^T=(Rg)g^T+(Qg)(Rg)^T has trace norm
at most 2||g||||Rg||. Summing and using Cauchy–Schwarz gives

    ||M-Q_N M Q_N||_1 <= 2 sqrt(Tr M * E_N) -> 0.

This is the precise infinite-depth absorption identity: no defect is
lost in the bookkeeping. If M is nonzero, the entire defect transfers
into the increasingly ill-conditioned positive-direction span; it does
not disappear. In particular E_N->0 does not imply H>=0 or M=0.

## SIDA-2. Exact relative absorption capacity

Define the least relative cost

    A_N=min { b>=0 : Q_N M Q_N <= b P_N }.

It is finite since P_N is strictly positive on the finite kernel span.
For the SIMA cardinal functions

    L_j(z)=prod_(k!=j)(z-x_k)/(x_j-x_k)
                   *prod_k(1-x_k x_j)/(1-x_k z),
    d_z=(Im L_1(z),...,Im L_N(z))^T,
    W=diag(w_1,...,w_N),
    D_N=sum_pairs kappa_z d_z d_z^T,

we have the exact identity

    A_N=lambda_max(W^(-1/2) D_N W^(-1/2)).                (1)

Proof: SIMA (11) gives Q_N g_z=sum_j (d_z)_j v(x_j).
The evaluation vector (F(x_j)) ranges over all real N-vectors,
already on polynomials of degree <N by ordinary interpolation.
The two quadratic forms in the definition are thus precisely D_N
and W, proving (1). In particular for each pair,

    A_N >= kappa_z sum_j (Im L_j(z))²/w_j.                (2)

This computes the required relative capacity in terms of the actual
source; a finite archive of c_j is not an evaluation of that entire sum.

For 0<A_N<1, the positive-form inequality
M<=(1+eps)Q_N M Q_N+(1+1/eps)R_N M R_N follows from
weighted squared-norm Cauchy–Schwarz. Take eps=(1-A_N)/A_N. Since
P>=P_N, H>=-R_N M R_N/(1-A_N), and the negative-trace variational
formula yields Tr H_-<=E_N/(1-A_N). For A_N=0 the same result holds:
M^(1/2)Q_N=0 so M=R_NMR_N. In particular the actual 164-window SIMA
estimate gives A_164<=D S_J<1/10. At that depth this improves the
factor in the trace bound from 2 to less than 10/9, but not the
certified decimal exponent. There is no uniform capacity bound inferred.

## SIDA-3. Necessary and sufficient infinite-depth capacity

For EVERY nested infinite selection of actual line nodes,

    RH  => A_N=0 for all N;
    not RH => A_N -> +infinity.                          (3)

Proof of the second implication: if it fails, a subsequence with
unbounded N has A_N<=C. Since Q_N converges strongly to I,
Q_N M Q_N<=C P_N<=C P_L implies M<=C P_L on passing to
each fixed f. For any one nonreal pair, this yields

    |Im F(z)|² <= (C/kappa_z) sum_line w_j |F(x_j)|²

for every real polynomial F. The real linear functional
(F(x_j)sqrt(w_j))_j -> Im F(z) is well-defined and bounded on
the evaluation subspace of ell². Extend continuously to its closure
and use the real Hilbert representation (or extend by zero on the
orthogonal complement). There exists l in ell² such that
Im F(z)=sum_j l_j sqrt(w_j) F(x_j). The coefficients l_j sqrt(w_j)
are absolutely summable by Cauchy–Schwarz and sum w_j<infinity.
Apply this to F(t)=t^k for every k. The ordinary generating functions
agree near t=0:

    [1/(1-z t)-1/(1-conj(z)t)]/(2i)
             = sum_j l_j sqrt(w_j)/(1-x_j t).

The right side converges normally on compact subsets away from the
discrete real poles (the tail has x_j->0), while the left side has a
nonzero pole at 1/z which is not real. Analytic uniqueness on the plane
minus the discrete poles contradicts that pole. This proves (3),
without a sign or gap assumption on off-line atoms.

Thus bounded relative projected capacity even along one unbounded
subsequence would be sufficient for RH. It is also necessary (under RH
M=0). It is NOT proved by the projection identity. This is a precise
source-specific obstruction, not a premise we add to the framework.

## SIDA-4. Exact asymptotic scale of the complementary residual

Conditionally on a nonreal pair existing, let s_*=max_pairs |z|>0.
This maximum is attained because the atom bank accumulates only at zero.
Let B_N(z)=prod_(j<=N) (z-x_j)/(1-x_j z). By SIMA (12),

    ||R_N g_z||²=||Im[B_N(z) v(z)]||².

For all off-line z,

    |B_N(z)| <= s_*^N prod_(j<=N)(1+x_j/s_*)/(1-x_j s_*)
              <= C_* s_*^N.

The infinite product is finite since sum x_j<infinity. Therefore
E_N<=C s_*^(2N), using ||v(z)||²<=1/(1-s_*²) and sum kappa<infinity.
For a fixed pair z at the maximum,
B_N(z)/z^N converges to a finite nonzero number:
the factors (1-x_j/z)/(1-x_j z) are nonzero with summable deviations
from 1. For b complex, the real-linear map
b -> (Im b, Im(b z)) is invertible (determinant up to sign Im z);
its squared norm is at least c_z |b|² with c_z>0. The first two
coordinates of Im[b v(z)] thus furnish a uniform lower bound,
irrespective of the phase of B_N(z). Consequently

    0<c s_*^(2N) <= E_N <= C s_*^(2N)   for large N,
    lim_N E_N^(1/N)=s_*².                               (4)

E_N>0 at every finite depth if a nonreal pair exists, by the same
two-coordinate argument. Under RH E_N=0 for every N. Neither (4)
nor an arbitrarily tiny upper bound establishes RH.

## SIDA-5. Quantitative cost obstruction at ordered depths

Take the selected nodes in strictly decreasing x_j (increasing height).
For a fixed nonreal z the last cardinal function satisfies

    |L_N^(N)(z)| >= c_z |z|^(N-1)/prod_(j<N) x_j.          (5)

Indeed in its numerator prod_(j<N)|z-x_j| the ratio to |z|^(N-1)
is bounded below by a positive constant by summability and nonreality.
The remaining ratio prod_(j<=N)|(1-x_j x_N)/(1-x_j z)|
is bounded below by prod_j (1-r x_j)/(1+|z| x_j)>0.
The separation denominators |x_N-x_j|<=x_j give (5).

Write L_N^(N)(z)=c_N prod_(j<N)(z-x_j)/prod_(j<=N)(1-x_j z)
where c_N is a nonzero real constant. The ratio at the next depth is

    L_(N+1)^(N+1)(z)/L_N^(N)(z)
         =(c_(N+1)/c_N)(z-x_N)/(1-x_(N+1)z).

The absolute sine of the phase difference tends to |Im z|/|z|>0.
For any two nonzero complex numbers A,B this sine is at most
|Im A|/|A|+|Im B|/|B|, by expanding Im(B conj(A)).
At least one adjacent depth therefore has relative imaginary part
bounded away from zero. For large N, x_N<=|z|, hence (5) at N+1
is at least the same lower envelope as at N. With w_j<=2 and (2),

    max(A_N,A_(N+1)) >= c'_z |z|^(2(N-1))/prod_(j<N)x_j². (6)

For large j the actual height gamma_j obeys j<=N(gamma_j)<=
gamma_j log gamma_j; either gamma_j>=j or gamma_j>=j/log j.
Thus x_j<=ra (log j/j)^2 eventually.
Summing logarithms in (6) (sum log j=N log N-O(N),
sum log log j=O(N log log N)) yields

    liminf_N log(max(A_N,A_(N+1)))/(N log N) >= 4           (7)

if RH is false. This is a lower bound for the specific relative
projection capacity, not an asymptotic equality. The prior SIGNED_GAP
degree/curvature dichotomies are not replaced. In contrast to (4), the
cost grows at least supergeometrically across adjacent depths.

## SIDA-6. Explicit all-depth actual arithmetic envelope

Start with exactly the 164 disjoint verified line windows of SIMA;
append m distinct line nodes above T in increasing height, available
by Hardy's theorem (no new verified ordinates). For either archived
anchor let rho=ra/T², beta=2rho/(1-rho²), g=(1-rho²)^(-2).
Each appended node x<=rho, so its Blaschke factor and derivative
on |z|<=rho are bounded by beta and g. For the initial product set
P_B=prod b_j and K as in SIMA-3. Differentiation gives

    K_(164+m) <= K beta^m + P_B m g beta^(m-1)/(1-rho)
                <= K beta^m (1+C m),
    C=g b_last/(beta g_last).

The second inequality follows from
K>=P_B g_last/[b_last(1-rho)]. As in SIMA-3,
E_(164+m)<=D K_(164+m)^2, using the complete actual nonreal
arithmetic source bound D. At m=0 interpret the derivative added
term as zero. Both anchors use exact outward q records and actual
height windows. The rational certificate shows C<2 at both anchors,
beta<10^(-22) at s=29 and beta<2*10^(-22) at s=31.
The SIMA certificates 2 D K²<10^(-4243) and <10^(-4224)
therefore imply, for every integer m>=0,

    E_(164+m)(29) < (1/2) 10^(-4243-44m) (1+2m)^2,
    E_(164+m)(31) < (1/2) 10^(-4224) (2*10^(-22))^(2m)
                                          * (1+2m)^2.

These are bounds on the complementary trace, NOT on Tr M,
Tr H_- at every larger depth, or the SCME radial budget. One
cannot keep the old 164-window positive capacity and apply it
to the new projections: (3) proves exactly why that is invalid.

## SIDA-7. Fixed Lambda power layers and closure boundary

For any fixed admitted narrow SUCI/SASP power n, use unshifted sparse
moments c_(n-1+n k) with damping r^(n k), i.e. nodes z_mu^n and
weights w_mu u_mu^(n-1)=nu_mu u_mu^n/(a q(a)).
Under SUCI's n|arg u_mu|<1/2 sector condition these weights have positive
real part, nonreal nodes stay nonreal, and the power map is injective.
This holds at the original anchor for 1<=n<=T/2 by the inherited
height, or at any fixed adaptive anchor a>=max(3249/4,n²+1/4).
The source weights are absolutely summable, their coefficient kappa
sum is finite by the sector bound, and line nodes x_j^n are summable.
Their moment Hankel form has precisely the same paired decomposition.
The proofs of SIDA-1–5 apply verbatim: for that anchor and fixed n,
the complementary trace goes to zero, off-line cost diverges, and
in the off-line case its complementary Nth-root rate is s_*^(2n).
In (6), replace z,x_j by z^n,x_j^n; since
x_j^n<= (ra)^n(log j/j)^(2n), the liminf lower bound (7) becomes 4n.

This is the actual fixed sparse Lambda observation, not a new
normalization or an interchange of moving-anchor and infinite-depth limits.
There is no claim uniform in n or in a. Even though residuals become
smaller on deeper admitted layers, one cannot conclude a signed radial
residue is zero: bounded capacity, or another independent proof of
actual positive source transport, is still required. SIDA-3 shows
the bounded-capacity route is RH-equivalent, not an extra axiom.

## Certificate boundary

The exact Python replay checks the all-depth envelope constants against
the pinned actual prime–Gamma q records and 164 windows, together with
rational synthetic countercontrols for the projection/capacity identities,
the last-cardinal phase obstruction and narrow sparse layers. The
infinite conclusions follow from the analytic proofs above, not finite
sampling. No fresh prime moments, off-line atom, zero ordinate, universal
positivity, radial-budget closure, or physical continuum theorem is asserted.
