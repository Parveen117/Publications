# Śūnya uniform capacity gap (SUCG-1–7)

31 December 2026 IST. Additive continuation of
[PR #430](https://github.com/Monty-Dabas/Publications/pull/430),
pinned head `f53481c1f1ed75fae1769437fc4d7b01951d6aa8`.
RH and signed radial source closure remain OPEN. No new foundational assumptions.

**Result.** Two depths must not be conflated. At either archived actual
prime–Gamma anchor, the 164 verified positive line directions have an
unconditional uniform capacity gap strictly greater than 1/4 at EVERY
admitted narrow fixed-anchor Lambda power. This is not a uniform gap
as recognition dimension tends to infinity. For genuine recognition
refinement, an exact source-change ledger relates each removed negative
trace to the new positive-direction novelty, with an exact shear
update of capacity. If any off-line pair exists, every fixed
nonreal-pair capacity mode grows at least at the log exponent 4n,
at EVERY sufficiently large ordered recognition depth in power n,
not only adjacent depths. The required infinite-recognition gap
remains unproved; the mechanism and its distinct depth parameters
are explicit.

## 0. Type discipline and frozen inputs

Use [SCC](../shunya-complementary-capacity/THEOREM.md),
[SIDA](../shunya-infinite-depth-absorption/THEOREM.md),
[SIMA](../shunya-intrinsic-attainment/THEOREM.md),
[SIMP](../shunya-intrinsic-minimum/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md), and
[CCI](../../RH_CONJUGATE_CANCELLATION_INDEX.md) unchanged.
TVSP post-cut exchange in SCC-1–3 is an exact dimensionless
coordinate/Legendre map on its supplied thermodynamic chart.
We use its matrix exchange/covariance structure, not an identity
between primes and physical heat, pressure or volume, nor a
physical stability law as an arithmetic premise.

At a fixed actual anchor a=(s-1/2)^2, r=1/2,

    u_mu=a/(a+mu), z_mu=r u_mu, w_mu=nu_mu/[q(a)(a+mu)].

The selected distinct actual critical-line nodes x_j in (0,r)
have weights w_j>0, sum w_j<=2, sum x_j<infinity. The
hypothetical nonreal pairs have vectors g_z=Im v(z),
v(z)=(1,z,z²,...), positive coefficients kappa_z=2|w_z|²/Re w_z,
and M=sum_pairs kappa_z g_z g_z^T. Use SIDA's Q_N, R_N=I-Q_N,
P_N=sum_selected w_j v(x_j)v(x_j)^T,
E_N=Tr(R_N M R_N), D_N=sum_pairs kappa_z d_z d_z^T,
d_z=(Im L_j^(N)(z))_j, W_N=diag(w_j).
Set G_N=W_N^(-1/2)D_N W_N^(-1/2), A_N=||G_N||,
epsilon_N=1/(1+A_N) exactly as SCC-4/5. The symbol N means
the number of selected genuine line directions.
The symbol n means the separate, fixed sparse Lambda power
(nodes z^n, weights w_mu u_mu^(n-1), at the SAME anchor).
The inherited height T=3*10^12 bounds hypothetical nonreal
|z|<=rho=ra/T²; no new zero-height verification. The actual
q intervals and 164-window certificates at s=29 and 31 remain frozen.

## SUCG-1. Observer change as a faithful mathematical object

On each finite evaluation carrier an invertible observer change
S acts on vectors by x=S x' and on the two forms by

    W' = S^T W S, D' = S^T D S.

For every x'!=0 the quotient x'^T D' x'/x'^T W' x'
equals the original quotient at x. By the min-max principle the
entire generalized eigenvalue list, hence A and epsilon,
is unchanged. This includes nonorthogonal rotations/recharts.
On a fixed two-copy carrier the SCC exchange acts by a swap
whose diagonal eigenspace is fixed and anti-diagonal is reversed;
the signed Legendre dual of its balanced adapter has exactly
the same normalized coupling. Thus faithful exchange cannot
create a new uniform bound by changing coordinate labels.
Deleting the complementary record is not an invertible map;
the resulting quotient is a different observation.

Actual refinement, on the other hand, enlarges the observed span.
Below we retain the map and its newly generated response, rather
than assuming the output alone completely specifies the change.
These are arithmetic operators; no thermodynamic constitutive
property is transferred to the arithmetic source.

## SUCG-2. Exact cut-induced innovation ledger

Write x=x_(N+1), w=w_(N+1). Let

    v_perp=R_N v(x), sigma=||v_perp||>0, e=v_perp/sigma,
    p_(N+1)=w sigma², delta_(N+1)=E_N-E_(N+1).

Distinct line kernels are independent by Vandermonde, hence
sigma>0. Since Q_(N+1)=Q_N+e e^T,

    delta_(N+1)=sum_pairs kappa_z |<g_z,e>|² >=0.         (1)

Define the new last cardinal function l(z)=L_(N+1)^(N+1)(z).
By SIMA's projection formula the coefficient of v(x) in
Q_(N+1)g_z is Im l(z); alternatively it is <g_z,e>/sigma,
since e=(v(x)-Q_N v(x))/sigma. Consequently

    h_z=sqrt(kappa_z/w) Im l(z),
    j_(N+1)=||h||²=delta_(N+1)/p_(N+1).                  (2)

This is an EXACT quotient: how much negative trace a recognition
change removes, per newly acquired positive-source novelty.
SIMA's Blaschke formula gives, with B_N(t)=prod_(j<=N)(t-x_j)/(1-x_j t),

    sigma²=B_N(x)^2/(1-x²),
    l(z)=B_N(z)(1-x²)/[B_N(x)(1-x z)].                   (3)

Proof of the second identity: the rational function has the
denominator of the N+1 kernel span, numerator degree N,
vanishes at old nodes and equals 1 at x, so is its unique
last cardinal. The first follows from R_N=T_B T_B^* and
T_B^*v(x)=B_N(x)v(x). These formulas need no new source parameter.

For N=0 set Q_0=0, E_0=Tr M, B_0=1. Summing (1) and using SIDA-1,

    sum_(j>=1) p_j j_j = Tr M,
    sum_(j>=1) p_j <= sum_selected w_j/(1-x_j²)
                         <= 2/(1-r²).                  (4)

No ratio bound follows from finite sums for both budgets.
The denominator novelty can decrease faster than the removed trace.

## SUCG-3. Retained change map and exact capacity update

Let F_N be the operator from R^N to the real pair coefficient
ell² space with entries sqrt(kappa_z) Im L_j^(N)(z)/sqrt(w_j).
It satisfies F_N^* F_N=G_N. The cardinal update is

    L_j^(N+1)(z)=L_j^(N)(z)-L_j^(N)(x) l(z), j<=N.

Proof: the old cardinal functions lie in the new kernel span;
subtracting the last cardinal times the new evaluation enforces
the N+1 required interpolation readings. For
b_j=sqrt(w/w_j) L_j^(N)(x), this gives

    F_(N+1)=[F_N-h b^T, h],
    F_N=F_(N+1) [I; b^T].                               (5)

The dimension-changing observer record consists of the real shear b
and new source column h, not only the terminal A. The transformation
[[I,0],[-b^T,1]] is invertible as a shear on the enlarged domain;
only the first N old columns plus the new column are necessary.
No unitary change of basis is conflated with (5).

Taking norms in (5) yields explicit bounds

    A_(N+1)>=max(j_(N+1), A_N/(1+||b||²)),
    sqrt(A_(N+1))<=sqrt(A_N)+sqrt(j_(N+1))*sqrt(1+||b||²). (6)

The second follows by adding [F_N,0] and h[-b^T,1]; the first
from testing the last unit vector and the norm of [I;b^T].
In particular a sufficient but unproved source budget for
uniform positive epsilon is

    sum_(N>=0) sqrt(j_(N+1)(1+||b_N||²)) < infinity.    (7)

If this series is finite with sum L, induction gives A_N<=L²,
epsilon_N>=1/(1+L²). This is not a new axiom. Under RH h=0,
and otherwise (7) cannot hold by SIDA-3. The exact identity (2)
makes the missing estimate an intrinsic change-to-novelty bound,
not a borrowed TVSP material stability condition.

## SUCG-4. Every-depth modal obstruction (sharpening SIDA and SCC)

Order the selected actual line nodes in decreasing x (increasing
height). Conditionally select any k distinct nonreal representative
atoms z_l, 1<=l<=k, and write s_k=min_l |z_l|>0. For N>=2k put

    f_N^0(t)=prod_(j<=N-2k)(t-x_j)/prod_(j<=N)(1-x_j t).

This is a rational function. Multiplication by any polynomial
q of degree <=2k-1 puts f_N^0 q in the N-kernel span Q_N.
Indeed its denominator is prod(1-x_j t), numerator degree <=N-1;
the partial fractions characterization is the one in SIMA-2.

For a fixed nonreal z_l, summability sum x_j<infinity gives

    |f_N^0(z_l)| >= c_l |z_l|^(N-2k), c_l>0,              (8)

uniformly in N: the product of (1-x_j/z_l) has nonzero limit
and the denominator product is bounded above. At the last 2k
line nodes x_j the numerator magnitude is at most
prod_(i<=N-2k) x_i, since x_j<x_i; the denominator is bounded
below by the positive product prod_i(1-r x_i). At earlier
nodes f_N^0=0.

Let F_N^k be the k chosen rows of F_N. For any unit real a in R^k,
select l with |a_l|>=1/sqrt(k). Interpolate a real polynomial q
of degree <=2k-1, zero at the other chosen pairs, and with
q(z_l)=i |f_N^0(z_l)|/f_N^0(z_l), q(conj(z_l)) its conjugate.
All 2k marked points are distinct, so this interpolation is
possible. Its coefficients and supremum on [0,r] are bounded
by a constant depending ONLY on the selected nonreal pairs,
since all prescribed values have modulus <=1 and the inverse
of the fixed Vandermonde matrix is a fixed finite operator.
For f=f_N^0 q, Im f(z_l)=|f_N^0(z_l)|, all other chosen imaginary
readings vanish, and the actual positive budget satisfies

    sum_j w_j |f(x_j)|² <= C_k prod_(i<=N-2k)x_i².

By the cardinal identity and weighted Cauchy–Schwarz,

    |sum_l a_l sqrt(kappa_l) Im f(z_l)|²
              <= ||(F_N^k)^T a||² sum_j w_j |f(x_j)|².

Combine with (8) and |a_l|>=1/sqrt(k); constants can be chosen
positive and uniform over N and a. It follows that

    lambda_min(F_N^k (F_N^k)^T)
       >= c_k s_k^(2(N-2k))/prod_(i<=N-2k)x_i².         (9)

Since G_N>= (F_N^k)^T F_N^k, min-max gives the same lower bound
for the kth largest eigenvalue A_(k,N) of G_N for all N>=2k
(up to adjusting c_k for the fixed small depths).
Use the actual zero count N(gamma)<=gamma log gamma above T:
x_j<=ra (log j/j)^2 eventually, as in SIDA-5. Consequently

    liminf_(N->infinity) log A_(k,N)/(N log N) >= 4.     (10)

This upgrades SIDA-5 (adjacent-depth bound on the maximum)
and SCC-6 (qualitative modal divergence): every fixed
hypothetical mode now has an every-depth lower bound.
In particular if any pair exists,

    limsup_(N->infinity) log epsilon_N/(N log N) <= -4.

At a fixed narrow alias-free Lambda power n, substitute z_l^n,
x_j^n and the positive paired weights of SIDA-7. The positive
weights remain summable; the modified fixed interpolation matrix
is nonsingular. The count bound becomes x_j^n<=
(ra)^n(log j/j)^(2n). Thus (10) is >=4n and the gap limsup <=-4n.
No moving-anchor or moving-power limit has been taken.

## SUCG-5. Actual arithmetic finite-observer power-uniform gap

This is a positive lower bound in the *other* depth parameter.
Keep exactly the 164 distinct genuine line nodes of SIMA-4
at either actual anchor (s=29 or s=31). Use the entire actual
nonreal source, conditional on any such atoms existing.
Set x_min=min x_j, eta=rho/x_min. The inherited window
endpoints imply x_min>=l_last=r a/[a+(X_last+100)^2].
The exact rational certificate verifies, at both anchors,

    eta <= rho/l_last < 9/10,
    eta^3 < 3/4,
    D S_J < 2/25.                                     (11)

Here D is SIMA's actual source envelope
sum_pairs kappa_z |Im z|² <= D; S_J is its interval
upper bound sum C_j²/W_j for the cardinal derivative and line
weight. The last bound follows from the *archived rounded upper*
2 D S_J<4/25, not merely the looser reported 1/5.
We replay the entire exact SCC/SIDA/SIMA envelope and
verify the rounded endpoint inequality afresh.

At a fixed admitted narrow Lambda power n,
z'=z^n, x_j'=x_j^n, w'_mu=w_mu u_mu^(n-1).
As in SUCI, |arg w'_mu|<1/2, so
cos(arg w'_mu)>=7/8 (cos t>=1-t²/2). For every pair,

    kappa'_z <= (8/7) (rho/r)^(n-1) kappa_z,
    |Im z^n| <= n rho^(n-1) |Im z|.

The first follows directly from kappa=2|w|/cos(arg w),
|u|<=rho/r and cos(arg w)<=1; the second by factoring
z^n-conj(z)^n. Hence a valid actual whole-source envelope is

    sum_pairs kappa'_z |Im z^n|² <= D^(n),
    D^(n) := (8/7) n² (rho³/r)^(n-1) D.                (12)

For clarity, use the exact-node derivative bound of SIMA:
at power 1 put

    U_j=prod_k(1-x_k rho)^(-1)
                        *prod_(k!=j)(x_k+rho)/|x_j-x_k|,
    C_j=U_j [sum_(k!=j)1/(x_k+rho)
                         +sum_k x_k/(1-x_k rho)].

Use the same expression with x_j^n, rho^n at power n.
Because all selected x_k>rho,

    x_k^n+rho^n <= x_k^(n-1)(x_k+rho),
    |x_j^n-x_k^n| >= max(x_j,x_k)^(n-1)|x_j-x_k|,
    (1-(x_k rho)^n)^(-1) <= (1-x_k rho)^(-1).

Therefore U_j^(n)<=U_j. Also

    1/(x_k^n+rho^n)
        <= (1+eta) x_min^(-(n-1))/(x_k+rho),
    x_k^n/(1-(x_k rho)^n) <= x_k/(1-x_k rho).

The first bound follows by x_k^n+rho^n>=x_k^n and
(x_k+rho)/x_k<=1+eta; the second from 0<x_k<1.
Thus C_j^(n)<=(1+eta)x_min^(-(n-1)) C_j.
Positive actual line weights satisfy exactly
w_j^(n)=w_j(x_j/r)^(n-1), and so

    sum_j (C_j^(n))²/w_j^(n)
       <= (1+eta)² (r/x_min³)^(n-1) sum_j C_j²/w_j
       <= (1+eta)² (r/x_min³)^(n-1) S_J.               (13)

For the last step the SIMA interval bound dominates the
exact-node derivative bound: expand the product-rule terms
with the differentiated factor removed before replacing
each numerator and separation by its outward endpoint.
Weight lower bounds apply termwise. No division by an unknown
zero or use of actual ordinates is required.

SIMA-3's weighted cardinal inequality, (12) and (13) give

    A_(164,n) <= (8/7)(1+eta)² n² eta^(3(n-1)) D S_J.   (14)

Using (11), n²(3/4)^(n-1)<9 for every positive integer n:
check n=1,...,7, and for n>=7 the successive ratio is
<= (8/7)^2*(3/4)=48/49<1. Therefore

    A_(164,n) < (8/7)(19/10)^2*9*(2/25)
                 = 12996/4375 < 3,
    epsilon_(164,n) > 1/4.                              (15)

The exact fraction comparison is certified. This is an
unconditional uniform gap across admitted narrow powers
at each original fixed anchor, e.g. 1<=n<=T/2 by SIDA-7.
It holds for every selection of one critical-line node in each
of the 164 inherited windows. No change of q normalization,
no fresh numerical ordinates, no physical stability premise.
It is not positivity A<1 at all powers, and does NOT extend
the number of selected nodes beyond the fixed 164.
It is not a claim about unrestricted n or moving anchors.

## SUCG-6. Finite-depth positive lower bound at arbitrary genuine depth

For any finite set of N genuine distinct line nodes at either
anchor, write x_min=min x_j and let delta_N be their smallest
separation (take delta_1=1, since no separation is used for N=1).
At power 1 the exact derivative estimate implies

    C_j <= [(r+rho)/delta_N]^(N-1)/(1-r rho)^N
                    *[(N-1)/(r+rho)+N r/(1-r rho)] = V_N.

Expand derivative terms as in SIMA, using |z-x_j|<=r+rho.
Actual line weights obey w_j=nu_j x_j/(ra q(a))>=
x_min/(ra q_high). Thus

    A_N <= D N V_N² ra q_high/x_min = U_N,
    epsilon_N >= 1/(1+U_N)>0.                          (16)

This finite-depth explicit positive lower bound uses actual
source envelope and the actual selected line geometry. It
requires actual separations to evaluate numerically at an
unverified set; no new locations are claimed. The same derivation
with r^n, rho^n, selected nodes x_j^n, q_high, a, and D^(n)
from (12) holds at admitted fixed power n (w'_j=nu_j
x_j^n/(r^n a q(a))). It is not uniform in N.
The geometric product obstruction in SUCG-4 explains why
suppressing the complementary trace alone cannot establish
such uniformity.

## SUCG-7. Closure boundary and testable target

The two parameter statements are deliberately separate:

* At fixed selected finite observer dimension 164, the actual gap
  is uniformly positive across admitted narrow Lambda powers:
  (15), unconditionally. This is not an RH-equivalent statement.
* For unbounded recognition N and one fixed admitted power/anchor,
  the gap stays uniformly positive along an unbounded subsequence
  iff RH, by SIDA-3/SCC-6/SUCG-4. Its positive lower bound at
  every finite N does not yield a positive infinite-depth infimum.

The remaining obstruction is actual change-to-novelty control,
e.g. independent proof of (7) or a comparably strong source
inequality. The exact cut action (5) carries the source and
its new innovation; faithful coordinate rotations preserve the
generalized response spectrum, and the finite-observer power
bound cannot be used to assert uniform recognition closure.
If any nonreal pair exists, (9) says every ordered-depth
recognition sequence violates the desired uniform bound.
We neither assume existence of such a pair nor prove its absence.

The Python certificate replays SCC/SIDA/SIMA, verifies (11),(15)
by exact fractions, checks the cardinal/innovation/shear identities
using exact Gaussian fractions and multi-mode countercontrols.
Infinite assertions follow from the written proofs. Synthetic
nonreal pairs are not zeta zeros. No new foundational assumption,
no physical thermodynamics-to-prime map, and no RH claim.
