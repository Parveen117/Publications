# SAAI-1–7 — Śūnya arithmetic Abel uniformity and signed moment inertia

31 December 2026 IST · Author: Monty.

Direct continuation of [SRCA-1–8, PR #450](https://github.com/Monty-Dabas/Publications/pull/450),
at 8a00789c7e3097476cbb8dc914056dbe3a7f6843. Its theorem blob is
c8a090807bd218666aae4bcacfd1626a22604dab. All SCAR/SCSRW/SAWC
antecedents and the verified height used here are inherited at the
pins listed there, not independently replayed or asserted merged.
No frozen definition, proof or certificate is changed. **RH OPEN.**

The exact Abel uniformity attempt has a new finite witness:
the negative index of the real bilinear arithmetic moment form is
the number of DISTINCT nonreal conjugate pairs of the folded source.
Every finite selection of such pairs forces a negative direction
at some finite degree, even if arbitrarily many initial moments
are discarded. This establishes an all-degree arithmetic
criterion for the Abel limit to vanish, NOT unconditional positivity
of that form. Fresh outward prime–Gamma Taylor arithmetic at s=39
and s=41 certifies the first twenty moments and positive definiteness
through degree ten at each anchor. Exact matched-moment controls
show why any finite positivity calculation is insufficient.

## 0. Actual source and normalization

Use precisely SRCA's a=(s0-1/2)^2, s0>29, actual folded marks
mu=(gamma-i delta)^2 and u=a/(a+mu)=r exp(i alpha).
Here 0<r<1, Re u>0, conjugates have equal integer multiplicities,
and sum nu r<infinity. Set A=a q(a)>0. Its original normalized entire
function is P_a(z)=X(a(1-z))/X(a). The actual divisor product and
normal convergence from SRCA imply, for |z| sufficiently small,

    log P_a(z) = -sum_(k≥1) h_k z^k/k,
    h_k = sum_mu nu u^k = -k [z^k] log P_a(z).              (1)

The branch is the analytic log zero at the origin. The sum is
absolute and real by conjugation. No RH assumption or evaluation
of unknown zero locations is used. In particular h_1=A.
The Abel limit of SRCA is

    Z=(1/A) sum_(Im u !=0) nu |u|²,

and Z=0 iff RH. Retain the original signed mixed residue
V=(1/A) sum nu (Im u)^2 without redefining it.

## SAAI-1. Actual arithmetic moment form and finite-window inertia

For finite D≥1 and L≥1 define the real bilinear form on
p(z)=sum_(i=0)^(D-1) x_i z^(L+i), with real x_i:

    Q_(L,D)(p)=sum_mu nu p(u)^2,
    K_(L,D)[i,j]=h_(2L+i+j).                             (2)

The sums converge absolutely, since p has zero constant term and
sum nu r<infinity. The squares here are analytic squares, NOT
absolute squares and NOT a claim of universal energy positivity.
The form is real by conjugation. Its entries come directly from
the actual prime–Gamma germ (1). For a finite original-radius
window, use only marks |1/u|<R and replace h_k by its window
version h_k(R) (the C_k(R) contour jumps of SRCA-5).

Let the finite window contain b distinct real marks and c
distinct nonreal conjugate pairs, of arbitrary multiplicities.
Write d=b+2c. If D≥d, then exactly

    inertia K_(L,D)(R) = (b+c, c, D-d),                 (3)

in the order positive, negative, zero. Proof: evaluation at the
d distinct nonzero nodes is surjective under conjugacy-compatible
values. Ordinary Lagrange interpolation of degree <d, after
dividing the desired values by u^L, supplies a real polynomial
multiplied by z^L. The kernel has dimension D-d. In evaluation
coordinates the real marks contribute nu x², and a conjugate pair
with values x±iy contributes 2nu(x²-y²). All nu are strictly
positive. Invertible real congruence gives (3). For any D,
the negative index is at most c by the same evaluation formula.

This is a signed trace form on the admitted arithmetic data, not
a substitute positive metric for EMK. Its negative index counts
distinct pairs, NOT H_a(R) with multiplicities. SRCA's occurrence
slot feedback rank is 4H_a(R); a repeated pair still has just one
negative direction here. Nevertheless negative index zero at
full interpolation degree iff H_a(R)=0 iff Z(R)=0. There is no
need to infer rank from a small decimal amplitude.

## SAAI-2. Full-source inertia convergence, arbitrary discarded prefix

Let c_* be the number (possibly infinite) of distinct nonreal
pairs of the entire actual source. For each fixed L≥1,

    sup_(D≥1) n_-(K_(L,D)) = c_*.                        (4)

Moreover the indices are nondecreasing in D by restriction of
the form. If c_* is finite, any negative subspace injects into
the c_*-dimensional vector of imaginary evaluations at the pair
representatives: on its kernel every pair and every real mark
contributes a nonnegative term. Thus n_-≤c_*. If c_* is infinite
the upper bound is automatic.

To prove the lower bound select any finite set of J distinct
nonreal pairs. Choose r_*>0 no greater than their minimum
modulus, and let F contain all nodes of modulus ≥r_*. This is
a finite conjugacy-symmetric set by summability and positive
integer multiplicities. The remaining nodes have moduli bounded
by some r'<r_* (if infinitely many occur, accumulation away from
zero would contradict summability; use r'=0 for an empty tail).

For each selected pair representative u_j let the desired values
on F be i at u_j, -i at conjugate(u_j), and zero everywhere else.
For n≥L, interpolate a real polynomial ell_(j,n) of degree <|F|
with values equal to these desired values times (r_*/u)^n.
These interpolation data have absolute values ≤1. In the fixed
Lagrange basis on F, the coefficients of ell_(j,n) are uniformly
bounded in n, so its supremum on the closed unit disk is bounded
by a finite C independent of j,n. Put

    p_(j,n)(z) = (z/r_*)^n ell_(j,n)(z).

These are admissible degree-finite polynomials divisible by z^L.
Their evaluation bilinear matrix on F is diagonal with entries
-2nu_j. For both j,k the omitted tail matrix entry is bounded by

    |sum_(u outside F) nu p_(j,n)(u)p_(k,n)(u)|
      ≤ (C²/r_*²) (r'/r_*)^(2n-2) sum_(outside F) nu |u|².    (5)

This tends to zero. Entrywise small error E on a J by J real
symmetric matrix has |x^T E x|≤J max|E_jk| ||x||² by Cauchy.
For sufficiently large finite n the matrix on those J polynomials
is negative definite. They are linearly independent (distinct
evaluation values) and embed in a finite D bank. Thus n_-≥J at
some D. Since J was arbitrary this proves (4), without assuming
any lower angular separation, simplicity, finite total count,
or convergence of a nonabsolute signed sum.

When c_* is finite, integer monotonicity even gives eventual
exact index c_*; no effective degree bound independent of the
unknown mark configuration is delivered by this proof. At every
fixed L the full form is PSD in all finite degrees iff c_*=0.

## SAAI-3. Lambda layers, Abel closure, correction and uniformity

At Lambda layer m replace u by v=u^m (combine coincident marks
by adding positive multiplicities, never by cancelling them).
The layer moment is h_(mk), so all its entries remain actual
arithmetic derivatives. The same finite and full index proofs
apply: sum nu |v|≤sum nu r. Thus for each fixed L all its
K^(m)_(L,D)[i,j]=h_(m(2L+i+j)) are PSD iff every powered mark is real.
A single layer may alias a nonreal mark to the real axis;
m=1 is alias free. For consecutive m,m+1, both powered marks
real implies m alpha and (m+1)alpha integer multiples of pi,
hence alpha integer multiple of pi; Re u>0 gives alpha=0.
Multiplicity aggregation does not invalidate that implication.

In particular, for every arbitrary fixed m,L there is the exact
equivalence on the ACTUAL source:

    Z=0
    iff K^(m)_(L,D) and K^(m+1)_(L,D) are PSD for every D
    iff their supremum negative indices both vanish.             (6)

The same holds for all finite windows when the local matrices
are built from the same original marks. This converts the
full-depth Abel question into an exact all-degree signed test
of the original prime–Gamma derivatives, robust to discarding
any finite initial segment. It complements, rather than
replaces, SUCI's prior all-order sparse Hausdorff positivity
criterion. The proof of inertia and its eventual negative
witness use the standard Vandermonde/interpolation mechanism;
no claim of a new general moment-problem principle is made.

SRCA's feedback preserves occurrence rank at each finite stage.
Here (3) and (4) are computed from original source moments, not
from the contracting state alone. Recovering the pre-correction
state via its correction ledger is compatible with the original
rank; it does not establish its zero. An inertia-negative
direction at an actual anchor would disprove RH, not prove it.
A finite positive bank is necessarily weaker than the
all-degree requirement. No full arithmetic positivity proof
follows from (6).

## SAAI-4. Quantitative finite-degree signed error

For fixed L,D write p(z)=sum_(i=L)^(L+D-1) x_i z^i.
For any mark put u=b+ic, b=Re u. Taylor's integral remainder for
the analytic polynomial f=p² along the segment b to u gives

    Re f(u)-f(b) = Re[(ic)^2 int_0^1 (1-t) f''(b+tic) dt].

Both b and the segment lie in the closed unit disk. The real
first derivative term vanishes from the real part. With
M=L+D-1, the absolute coefficient sum of p² is at most
(sum|x_i|)^2, so

    sup_|z|≤1 |f''(z)| ≤ (2M)(2M-1) D ||x||².

Summing over actual marks and using the original V gives

    Q_(L,D)(p) ≥ sum_mu nu p(Re u)^2
                 - M(2M-1) D A V ||x||².                (7)

No actual projected Gram eigenvalue is evaluated here. This
is an unconditional finite-degree near-positivity bound from
the tiny earlier actual V bound, but the error grows with
degree and does not give exact PSD. Even strict positivity of
any finite set of matrices cannot control (6).

## SAAI-5. Fresh actual prime–Gamma Taylor intervals

The executable calculates h_1,...,h_20 independently at s0=39
and 41. No previous certificate is executed. At each s0 two
prime-power cutoffs M=128,256 and Gamma recurrence shifts
N=96,128 give intersecting outward intervals. Use K=20,

    v(z)=(s0-1/2)(sqrt(1-z)-1),
    s(z)=s0+v(z),  (s(z)-1/2)^2=a(1-z).

The branch is analytic at zero. Expand log xi(s0+v) using
log s + log(s-1) - s log(pi)/2 + log Gamma(s/2) + log zeta(s)
(the constant -log 2 cancels). All nonconstant Taylor
coefficients are real, then h_n=-n[z^n] log xi(s(z)).

For k≥1 the elementary log coefficients from s(s-1) are
(-1)^(k-1)(s0^-k+(s0-1)^-k)/k. The -s log(pi)/2 term contributes
only at k=1. Let x=s0/2. Gamma coefficients are psi(x)/2
at k=1, and (-1)^k/(k 2^k) sum_(j≥0)(x+j)^(-k) for k≥2.
This follows from the defining digamma reciprocal sum by
termwise derivatives of normally convergent tails.

Here are the rigorous rational enclosures used for Gamma:
take y=x+N, p=6, B_j the Bernoulli numbers obtained by the
recursion sum_(j=0)^n binom(n+1,j)B_j=0 (n≥1), B_0=1.
The Bernoulli polynomial B_(2p)(t) has sup norm on [0,1]
bounded by Bmax=sum_j binom(2p,j)|B_j|. For k≥2,

    sum_(j≥0)(y+j)^(-k)
      = y^(1-k)/(k-1) + y^-k/2
        + sum_(j=1)^p B_(2j) (k)_(2j-1) y^(-k-2j+1)/(2j)!
        + R,
    |R|≤ Bmax (k)_(2p-1) y^(-k-2p+1)/(2p)!.

Use Euler–Maclaurin on the finite sum, with remainder the
integral of the periodic Bernoulli polynomial times the
2p-th derivative divided by (2p)!, and take the upper endpoint
to infinity. Integration of |f^(2p)| gives the displayed
bound. The finite version follows by integrating the periodic
first Bernoulli polynomial against f' over unit intervals
and successively integrating by parts, using B_j'=j B_(j-1)
and equality of endpoint values for j≥2. Likewise apply the
same finite formula to k=1 in the defining digamma limit,
subtracting the harmonic tail from log L; this gives

    psi(y)=log y-1/(2y)-sum_(j=1)^p B_(2j)/(2j y^(2j))
           + R_psi,    |R_psi|≤ Bmax/(2p y^(2p)).

Shift back via psi(x)=psi(y)-sum_(j=0)^(N-1)1/(x+j).
All tails are bounded explicitly; this is not a floating
discretization of Gamma.

For the Euler term expand log zeta in legitimate s>1:

    [v^k] log zeta(s0+v)
     = (-1)^k/k! sum_(p prime, ell≥1)
          log(p) (log(p^ell))^(k-1)/(p^ell)^s0.

Enumerate prime powers n=p^ell≤M by trial primality and
integer multiplication. The unsigned omitted sum is at most

    sum_(n>M) n^(k-s0) ≤ M^(k-s0+1)/(s0-k-1),

since log p≤log n≤n and s0>k+1. All logarithms use rescaled
atanh series with explicit positive tail, pi uses Machin
atan alternating intervals as in SRCA (freshly calculated).
Every operation is outward on a rational 2^-224 grid.
The sqrt Taylor series uses its rational binomial recurrence
and is composed as a truncated formal series; higher orders
cannot affect coefficients through K.

The certificate intersects the two cutoff enclosures component
by component, then performs interval Schur complements for
the symmetric 10 by 10 K_(1,10). For each pivot p, positivity
is certified by its strictly positive lower endpoint, and
the trailing matrix is updated by H_jk-H_ji H_ik/p with outward
intervals. Positive pivots imply positive definiteness by
real congruence. Every leading bank through D=10 is therefore
strictly positive at both actual anchors. In addition the verifier
checks all sparse Lambda banks with m(L+D-1)≤10 directly
by the same interval congruence; they also follow as principal
submatrices of K_(1,10). This is an exact
finite positivity result, not an evaluation of unknown c_*,
Z or winding. The selected degrees and anchors are computational
choices, not assumptions or a claimed finite RH criterion.

## SAAI-6. Exact finite indistinguishability and negative controls

There is a structural limit even to exact finite moments in
the admitted geometrical class (not a construction of a
different actual xi function). For any K≥1 choose K distinct
real marks x_i in (0,1), and a separate tiny real double mark r>0
whose folded height exceeds the inherited T. Replace the double
mark by r±i epsilon for sufficiently small nonzero epsilon.
Adjust the K real marks to y_i(epsilon) so that
for k=1,...,K,

    sum_i y_i(epsilon)^k + (r+i epsilon)^k+(r-i epsilon)^k
       = sum_i x_i^k+2r^k.                               (8)

The real equations are polynomial in y and epsilon; at zero
the solution is y=x and the Jacobian [k x_i^(k-1)] has
nonzero determinant by Vandermonde. The ordinary implicit
function theorem gives real solutions near zero; the real
marks remain distinct in (0,1) by continuity. One can choose
x_i with folded heights above the lower source threshold,
and r so small that the displaced pair stays in the admissible
high-height strip (strict c>T², d²<c in mu=c+id at epsilon=0
and continuity). All weights are positive integers, and
the total winding in a common containing window is unchanged.
At epsilon=0 Z(R)=0, for nonzero epsilon Z(R)>0. Thus even
the first K exact unnormalized prime-type moments and the
total winding cannot determine Z within that general class.
These synthetic sources need not share any later xi derivatives;
the result is not a counterexample to the actual RH.

An explicit rational K=2 control uses mid=5/12, g=1/6,
r=10^-26, t=10^-65. The first real pair is mid±g/2 with a
real double at r. In the displaced bank use real marks
mid±g'/2 where g'=g(1+t²)/(1-t²) and r±i epsilon where
epsilon=gt/(1-t²). The identity g'^2-g²=4epsilon² proves
exact matching of h_1 and h_2. At D=4 the real bank has
inertia (3,0,1); the displaced bank (3,1,0) with same
total multiplicity four. The verifier checks these directly
using rational congruence and the folded-chart conditions.
Repeated multiplicities change the weighted Abel count but
not the negative index per distinct conjugate pair.
For every finite D=1,...,6, a rational bank with D distinct
real marks plus the tiny displaced pair remains positive
definite at D, whereas at D+2 its inertia reveals exactly
one negative direction. These tests separate finite positivity
from all-degree positivity, not actual arithmetic from a
hypothetical substitute.

## SAAI-7. Exact obstruction retained

The all-order statement required to close RH on this route is
PSD of both consecutive layer banks for every degree at one
anchor, equivalently all-degree PSD of the original bank.
The full signed negative index theorem (4) excludes calling
small finite response a vanishing count. Equation (7) only
provides approximate, not exact, positivity. Equations (3)–(6)
are exact identities, not the missing arithmetic inequalities.

The finite certificate uses the pinned SRCA theorem and verifies
fresh arithmetic, exact finite inertia and matched-moment
controls. It does not run earlier certificate decks, compute
unknown signed directions, independently verify the inherited
zero height, count high zeros, or execute a new all-order
analytic positivity proof. No new foundational assumption,
energy claim or RH closure is made.

**RH OPEN.**
