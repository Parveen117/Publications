# Śūnya Arithmetic Winding Certificate (SAWC-1–6)

31 December 2026 IST. Focused closure attempt following
[SCSRW, PR #442](https://github.com/Monty-Dabas/Publications/pull/442),
exact head d2be389244347548b7c29208e42cbec98d1150fd.
The [dynamic cut](../shunya-complementary-act-recognition/DYNAMIC_CUT_DEFINITION.md),
all frozen proofs, and classical RH are unchanged. No new foundational
assumptions. RH OPEN.

**Result.** Actual prime–Gamma coefficients admit an all-order, explicit
factorial majorant, including the infinite divisor tail. A finite rational
polynomial, coefficient error, and circular boundary mesh can transfer the
actual integer winding exactly. Certified real-seam sign changes then give
a rigorous integer upper bound on the relative winding. The same local
certificate can detect an off-seam zero without a zero oracle. The global
seam lower bound is not proved. A stronger negative control shows why even
arbitrarily many *exact* initial coefficient values and the generic
admitted geometry cannot alone ensure the remaining cancellation.
No new zero height is verified.

## 0. Frozen source and dependency boundary

Use the SCSRW and SCAR source with X((s-1/2)^2)=xi(s), q=X'/X,
a>3249/4, and P_a(z)=X(a(1-z))/X(a). Its actual germ for s>1 is

    2(s-1/2) q((s-1/2)^2)
      =1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
        -sum_(n>=2) Lambda(n) n^(-s),

where Lambda(n)=log p for prime powers n=p^j, zero otherwise.
All uses of this series are at s>1. The entire extension is obtained
through Taylor coefficients at a; no application of the Euler product
on the critical strip is assumed. The input includes the frozen
verified height T=3*10^12 and its consequent source sector bound.
There is no assumption of simple zeros, RH, or a global separation.

The SCSRW quantities W_a(R), L_a(R), H_a(R) count total, real-seam,
and half the remaining conjugate-paired multiplicity inside |z|<R,
respectively. Circles passing through zeros are excluded or handled by
one-sided limits as in SCSRW. Every original mark mu=c+id is in c>0,
the z mark is 1+mu/a and u=a/(a+mu). The product representation and
summability of |u| are frozen SUCI/SCSRW results. In particular

    P_a(z) = prod_mu (1-u_mu z)^nu,
    A_a = a q(a) = sum_mu nu Re u_mu > 0.

The products and sums count repetitions as multiplicity.

## SAWC-1. Actual all-order coefficient majorant

Write P_a(z)=sum_(k>=0) (-1)^k e_k z^k, with e_0=1.
Real marks contribute positive coefficients to P_a(-z).
Conjugate nonreal marks contribute
(1+2 Re u z+|u|^2 z^2)^nu, also with positive coefficients
because Re u>0. The product converges normally, so e_k>=0.
This fact is independent of the reality of the divisor.

The frozen sector estimate is |arg u|<1/T for any hypothetical
nonreal mark; real marks have arg u=0. The elementary cos bound gives

    c_T = 1-1/(2T^2)>0,
    sum_mu nu |u_mu| <= A_a/c_T = C_a.

For every finite multiset, the k-th elementary symmetric sum of the
absolute values is at most their total sum raised to k divided by k!,
because the corresponding k! permutations occur in the full power.
Pass to the normally convergent product. Thus

    0 <= e_k <= C_a^k/k!,  for EVERY k.                   (1)

No signed term is discarded in deriving an equality. It is a
majorant, not a real-rootedness result.

The inherited [SCAR s37 arithmetic certificate](../shunya-complementary-act-recognition/CERTIFICATE.json)
at a=5329/4 supplies an outward interval for actual q(a) with
all stated prime and Gamma tails. Its rational upper endpoint gives

    C_(5329/4) < 17.                                      (2)

The new support script checks (2) against the pinned upstream JSON;
it does not replay or replace the SCAR prime enumeration. For a
rational R>0 and truncation order N with N+2>C R, where C is
any rational upper bound on C_a, define

    E_tail(N,R,C) =
      (C R)^(N+1)/[(N+1)! (1-C R/(N+2))].

The ratio of successive terms for k>=N+1 is at most C R/(N+2).
Equation (1) and a geometric series prove

    sup_(|z|<=R) |P_a(z)-sum_(k=0)^N (-1)^k e_k z^k|
          <= E_tail(N,R,C).                              (3)

This explicit tail includes unknown off-line marks and holds for
all finite R, not just the Euler domain. At fixed R it tends to zero
as N increases. For example the pinned arithmetic majorant C=17
gives E_tail(100,6/5,17)<10^(-26) (checked exactly below). This
is a bound on omitted Taylor terms, NOT an evaluation of that
degree-100 polynomial or of the actual winding.

## SAWC-2. Finite coefficients from actual prime arithmetic

Write P_a(z)=sum b_k z^k, Q_a(z)=-a q(a(1-z))=sum g_j z^j
near zero. The identity P_a'=Q_a P_a gives the triangular recurrence

    b_0=1,
    (k+1)b_(k+1)=sum_(j=0)^k g_j b_(k-j),
    g_j=(-a)^(j+1) q^(j)(a)/j!.                           (4)

Thus a finite coefficient enclosure can be computed without
feeding any zero positions into the calculation. One can differentiate
the actual arithmetic germ at s_a=1/2+sqrt(a)>1, divide by its
nonzero conversion factor, and use d/dt=(2(s-1/2))^(-1)d/ds.
All high-order s derivatives of the prime term have convergent series
near the anchor: for any 0<eta<s_a-1 and M>=1,

    sum_(n>M) Lambda(n)(log n)^j n^(-s_a)
        <= (j+1)! eta^(-j-1) M^(1-s_a+eta)/(s_a-eta-1).  (5)

Indeed Lambda(n)<=log n and
(log n)^(j+1)<= (j+1)! eta^(-j-1)n^eta from the exponential
series; comparison with the integral from M to infinity gives
the bound. Derivatives have alternating signs before truncation;
(5) bounds their absolute tails. Finite prime powers can be
enumerated exactly; the logs and positive-real Gamma derivatives
can be enclosed to arbitrary precision using their convergent
series (polygamma and the harmonic/digamma series, with explicit
integral tails). At the fixed s37 anchor one may choose rational
eta with integer s_a-eta. The finite triangular operations in (4)
preserve interval enclosure and converge as input widths shrink.

For real rational approximate coefficients B_k with proven errors
|B_k-b_k|<=eps_k let B(z)=sum_(k=0)^N B_k z^k. Then

    E=E_tail(N,R,C)+sum_(k=0)^N eps_k R^k

bounds |P_a-B| throughout the disk. Such data are available in
principle at arbitrary finite degree using (4)-(5); neither
the new script nor this proof claims to have computed those
high-order intervals for the actual source. This distinguishes the
unconditional error theorem from a completed arithmetic winding
certificate at a new radius.

## SAWC-3. Rational circular recognition certificate

For rational R>0 and integer m>=1 take 4m points z_j on |z|=R
in counterclockwise order. Generate each quarter circle by

    z = R i^k (1-t^2+2 i t)/(1+t^2),
    k=0,1,2,3, t=j/m, j=0,...,m-1.

Append z_(4m)=z_0. These are exact Gaussian rationals. Any point
of the arc z_j to z_(j+1) is within d=2R/m of z_j, by the
derivative bound 2R/(1+t^2) <= 2R in that quarter.
Set D=sum_(k=1)^N k |B_k| R^(k-1). As the disk is convex,
|B(z)-B(w)|<=D|z-w| for points in it. Let w_j=B(z_j).

If every rational test

    |w_j|^2 > (E+D d)^2                                    (6)

passes, the actual P_a image arc lies in the open zero-free
disk centered at w_j of radius E+D d (or on its boundary,
which is also zero-free by strict (6)). The straight segment
w_j to w_(j+1) also lies there. Linear interpolation between
both paths, arc by arc, gives a continuous closed homotopy
avoiding 0. At vertices the adjacent interpolations agree.

Therefore W_a(R) equals the winding of the finite rational
polygon (w_j). Count its upward crossings of the positive real
ray as +1, downward crossings as -1. With half-open endpoint
convention count an upward crossing when y_j<=0<y_(j+1),
a downward crossing when y_(j+1)<=0<y_j, provided the affine
intersection with y=0 has positive x. Horizontal segments
contribute zero. Since the polygon avoids the origin this
is exact, including vertices on the ray. All tests and crossing
signs use rational arithmetic. This proves the integer count
from actual arithmetic data, when (6) is certified.

For any fixed admissible radius R the actual P_a has a
positive minimum modulus on the compact circle. By (3)-(5)
one may make E arbitrarily small on that fixed disk, then
fix the resulting B and increase m to make D d arbitrarily
small. So the winding part always admits a finite certificate,
even if zeros inside are multiple. No finite degree, accuracy,
or mesh bound uniform in R is asserted.

The same proof applies to an arbitrary rational center h
(real or complex, with rational real/imaginary parts)
and radius r, by taking all boundary points in |z|<=R
for rational R>=|h|+r, using d=2r/m and the coefficient
error and derivative bound on that enclosing disk. A certified
circle wholly in one open half-plane whose winding is positive
proves an actual nonreal zero. If any off-seam zero exists,
local discreteness permits such a rational circle; fixed-circle
eventual certification proves that an exhaustive search for
actual counterexamples would find one, without any separation
assumption uniform over all zeros. This is a mathematical
semidecision statement, not a counterexample found here.

## SAWC-4. Direct upper bound on the RH obstruction

On the real diameter, take ordered rational nodes
-R<x_0<...<x_l<R with |B(x_j)|>E. Their signs are the
actual signs of P_a(x_j). Each sign reversal between adjacent
nodes implies at least one real zero in that open interval
by continuity, and the intervals do not count any zero twice.
Call the number of sign reversals S. Then L_a(R)>=S.
Combining with the exact boundary count w from SAWC-3 gives
the unconditional finite-certificate inequality

    0 <= H_a(R) <= floor((w-S)/2).                         (7)

If w-S<=1 this forces H=0, *exactly*, with no small-error
interpretation of H. For positive real roots of even or
higher multiplicity the lower bound S alone can miss some
or all multiplicity. One may retain certified local symmetric
disk counts of 1 as real-seam witnesses, by conjugation.
Neither this disk rule nor sign reversals generally certify
that a positive local count of 2 lies on the seam.

When all actual zeros in a fixed disk are simple and real,
finite sign nodes enclosing each separately exist, and sufficiently
accurate Taylor data and mesh satisfy (6) and all sign tests.
Then w=S and the method gives an exact proof in that disk.
This is a conditional completeness statement for the finite
certificate, NOT a simplicity assumption in the theorem or
a claim that all fixed disks meet its hypothesis.

The proof does not have to set the circular act to a static point.
It transfers the changing output phase via a nonvanishing
homotopy and bounds its integer relative period. But the
absolute circulation can be certified even when a displaced
pair is present. The missing arithmetic estimate is precisely
a globally sufficient REAL-seam multiplicity lower bound,
or another valid way to get H<1 at every radius. Neither
positivity of e_k nor the factorial tail estimate supplies it.

## SAWC-5. Exact finite-jet non-identifiability control

For each integer n>=1 choose M=max(2,n+1) and positive real
numbers r,r_3,...,r_M with r<r_3<...<r_M, all very large.
Use synthetic products

    B_0(z)=(1-z/r)^2 prod_(j=3)^M (1-z/r_j),
    B_e(z)=B_0(z)+e z^(n+1), e>0.

They have EXACTLY the same Taylor coefficients of orders
0 through n, not merely close approximations. Their
logarithmic derivatives likewise have identical jets
through order n-1 near zero (by normalized power series
division). Thus at a fixed a their corresponding q jets
through n-1 agree under t=a(1-z).

Take disjoint small disks around all distinct roots, radii
strictly less than r and half the minimum spacing (if more
than one distinct root). The polynomial B_0 has a positive
minimum modulus on the union of the boundaries. For small
enough e, Rouche gives two roots in the r disk and exactly
one in each other disk. The degree is at most M, so these
are all the roots with multiplicities. Each other root is
real by reality of coefficients and conjugation-invariant
disks. Near r on the real axis, B_0>=0 (the remaining
factors are strictly positive) and e z^(n+1)>0. Therefore
the two roots in that disk cannot be real. They form a
nonreal conjugate pair. B_0 is fully on-seam and B_e is not.

Both normalized polynomials have all zeros in Re z>1.
By choosing the locations sufficiently high and the disks
sufficiently small, the folded marks mu=a(z-1) obey c>T^2,
gamma>T and |delta|<1/2, and their angles satisfy the same
sector bound. Indeed at real centers these inequalities
(except d=0) hold strictly, and the folded parameters
gamma, delta vary continuously in a neighborhood there.
Such large roots also make their finite total reciprocal
mass arbitrarily small. Both polynomials factor into
normalized real and conjugate-pair factors with positive
coefficients for B(-z), so the elementary coefficient
majorant derivation holds for both. If desired, place their
heights so high that their finite tail satisfies the frozen
B_p bound for every p>1: since B_p>30 T^(1-p), it suffices
that all gamma exceed max(T,M/30). These controls remain
finite synthetic sources, not the actual infinite xi divisor.

For any admissible common outer circle containing all these
roots, total winding is M for both; relative winding is 0
versus 1. No inference from finitely many exact initial
prime-style moments PLUS these generic geometrical, positivity,
and tail constraints alone universally forces relative winding
zero. A particular arithmetic identity of the actual prime
source might still prove RH. The example is not an alternative
meromorphic continuation of that source, does not match
the actual prime–Gamma germ, and does not prove independence
or the impossibility of a finite mathematical proof.

It also gives the boundary of sign-based certification:
a double real zero is just as silent in sign reversal
as a nearby conjugate pair, while full circular winding of
their common neighborhood is two in both cases. Arbitrarily
small error tolerance on a finite set of continuous observations
cannot separate those two models without more information.

## SAWC-6. Closure outcome and stopping point

The all-order tail and polygon criterion provide an explicit,
unconditional route from source arithmetic to the integer
winding, not merely another formal RH equivalence. They also
isolate the additional necessary information: seam multiplicity
rather than total circular activity. At the actual pinned
s37 anchor the existing prime arithmetic fixes the error
majorant globally in R and N; no fresh high-order source
replay or enormous radius computation was attempted.

The attached exact Python replay verifies the pinned rational
bound (2), the example remainder bound, rational polygon
winding/sign arithmetic on synthetic controls and arbitrary-
finite-jet controls for selected n, using only rational arithmetic.
The universal theorems are the written proofs above, not
established by testing. No actual high-radius W or S was
computed; the certified zero height is unchanged. The
algorithm is given as instructions and finite criteria,
not presented as a completed full-source coefficient engine.

**Remaining obstruction:** an unconditional arithmetic lower
bound for actual seam multiplicity that makes w-S<=1 at all
radii (or a substitute proof of the full relative period
vanishing). The current structure provides no such theorem,
nor does it justify assuming simplicity, discarding paired
sheet memory, or exchanging unbounded-radius and finite-
resolution limits. We stop this closure attempt here rather
than declare RH solved or introduce new foundational axioms.
Circular recognition geometry remains independently useful.
