# SUCI-1–8 — Śūnya universal cut identity, marked layer invariance and sparse recognition

31 December 2026 IST. Additive continuation of [SMIN-1–8, PR #421, exact
head 55aff6a80f15bb05307a77538b642b65c0f3fb71](https://github.com/Monty-Dabas/Publications/blob/55aff6a80f15bb05307a77538b642b65c0f3fb71/papers/shunya-maximum-information-necessity/THEOREM.md).
RH remains open. No additional foundational assumption.

**Results.** Every zero has the same normalized local logarithmic cut
(one unit residue); its multiplicity and marked radial coordinate
remain separate. Actual Lambda source anchors carry the signed mark
exactly, even at arbitrary depth. Exact multiplicity-aligned power
observations of the existing scalar tower have *no cancelled poles*.
Their logarithmic derivatives are sparse subsequences of the
original prime–Gamma germ. Consecutive (or coprime) layers detect all
nonreal source poles without pairing labels; adaptive anchor
selection makes even an arbitrary single power layer faithful. A
sparse Hausdorff positivity test would therefore suffice for RH.
220 finite signs are certified using the inherited actual prime–Gamma
intervals, and an unconditional eventual positivity wedge follows
from the actual dominant line atom. The all-order sparse positivity,
marked reflection descent and exact signed radial zero remain open.

## 0. Fixed source, separate gradings

Use [LTN-1–7](../lambda-tower-necessity/THEOREM.md) for the existing
two-cut cyclic space, scalar moments, actual meromorphic atom
representation and the algebraic nondegeneracy of the whole
tower. Use [ILC](../native-infinite-layer-cut/THEOREM.md), the
actual source intervals as pinned in LTN, [SDIM](../shunya-diagonal-information/THEOREM.md)
for the marked diagonal balance and [SMIN](../shunya-maximum-information-necessity/THEOREM.md)
for the actual prime-energy threshold. [Zero-mode bridge](../zero-winding-bridge/THEOREM.md)
provides the inverse from the actual folded pole to (gamma,delta,nu)
and the native winding strain. The frozen [RRG](../rh-recursive-recognition-gate/THEOREM.md)
and [PRC](../rh-primitive-recognition-cancellation/THEOREM.md) retain
the original Hardy projection q and forcing ell; we write q_a
for the scalar meromorphic derivative value below, distinct from
the Hardy vector q.

At positive height gamma write rho=1/2+delta+i gamma,
mu=(gamma-i delta)^2, and nu_mu its multiplicity.
Distinct mu are retained; reflection sends mu to conjugate(mu)
and preserves gamma and nu. Let Xcal((s-1/2)^2)=xi(s) and
q(t)=Xcal'(t)/Xcal(t). Use the actual finite anchor a=b²>=3249/4,
q_a=q(a)>0. Then LTN/ILC give

    u_a(mu)=a/(a+mu), w_a(mu)=nu_mu u_a(mu)/(a q_a),
    c_j(a)=(-a)^j q^(j)(a)/(j! q_a)=sum_mu w_a(mu) u_a(mu)^j.

All u are nonzero, |u|<1, with only accumulation 0, Re u>0,
sum |w|<=2, c_0=1, and no zero weight. The original actual
prime–Gamma expression for q is inherited; for real s>1,

    2(s-1/2) q((s-1/2)^2) = xi'(s)/xi(s)
      = 1/s - log(pi)/2 + digamma(s/2)/2 - D(s),

where D(s)=-zeta'(s)/zeta(s)-1/(s-1) is the actual prime
logarithmic derivative as in PSC and SMIN. Therefore the derivatives
at the anchor are actual prime–Gamma germ data without requiring
a zero oracle. No positivity of the signed source is postulated.
Word radius, anchor a, power observation n, and physical scale R
remain distinct. The construction below uses polynomial powers
of the existing Y, not a replacement of the whole reciprocal
wave by Y or an identification of different physical quantities.

## SUCI-1. Universal intrinsic cut singularity; multiplicity retained

For any actual zero rho of multiplicity m>=1, locally
xi(s)=(s-rho)^m h(s), h holomorphic and nonvanishing. On a
small simply connected neighborhood choose an analytic m-th
root of h. The coordinate tau=(s-rho)h(s)^(1/m) has nonzero
derivative at rho and satisfies xi(s)=tau^m. Thus

    (1/m) d log xi = d tau/tau.                       (1)

This is an exact normalized *local* cut singularity. It is
independent of the height, multiplicity (after its declared
normalization) and the nonzero analytic unit. An invertible
analytic rechart preserves the residue 1; before normalization
the residue is m, and it cannot identify different multiplicities
by a biholomorphic equality of the original function germs.
Ramified charts of local order k multiply the unnormalized residue
by k, with that order recorded. No physical trajectory or
information measure is inferred from this meromorphic one-form.

Therefore the proposed "all zeros are the same cut" has a precise
unconditional local meaning: identical normalized logarithmic
singularity. It is not equality of different marked source
points. The regular analytic unit and the chart location are
not determined by the universal singularity. The actual
folded logarithmic source q has each pole at -mu, with
nonzero residue nu_mu, so the chart marks cannot be deleted
from the global source under the local identification.

## SUCI-2. Exact anchor invariance of the marked radial cut

For two finite admitted anchors a,a' the original atom carries

    u_(a') = a' u_a/[a+(a'-a)u_a],
    a'(1/u_(a')-1)=a(1/u_a-1)=mu.                    (2)

Both numerator and denominator are nonzero for actual atoms;
the inverse is the same formula with a,a' interchanged.
The weights carry the integer mark exactly:

    a q_a w_a/u_a = a' q_(a') w_(a')/u_(a') = nu_mu.

Let R>1 be any fixed physical/comparison scale, not anchor.
The zero-mode inverse gives

    gamma=sqrt((|mu|+Re mu)/2)>0,
    delta=-Im(mu)/(2 gamma)
          =-a Im(1/u_a)/(2 gamma),
    d_R=tanh(delta log R).                           (3)

In these equations delta and d_R are exactly anchor-independent.
If a->infinity, u_a->1 for each fixed atom, but the scaled
complement a(1/u_a-1) remains mu, not zero. Reflection conjugates
u, negates delta and d_R, and retains gamma and nu. The inherited
reciprocal wave mark omega=(b+delta+i gamma)/(b-delta-i gamma)
at a fixed anchor obeys omega_ref=1/conjugate(omega). At word
radius k>=1, log|omega^k|/k=log|omega| and the reflected sign
is reversed. The determinant/reciprocal product one is automatic,
even with nonzero radial mark. The anchor scaling, integer wave
return, and scalar power layers below preserve different typed
readings; they do not remove the mark by normalization.

Combining (3) with SMIN (7) gives the exact source-to-layer bridge

    Theta = sup_mu |a Im(1/u_a)|/(2 gamma)
          = limsup_j log(1+C_j)/(2 j log 2).

The first equality uses reflection symmetry. Its value zero,
not the equality of these two representations, is the open gate.

## SUCI-3. A no-cancellation cut law for arbitrary scalar power layers

For every integer n>=1 define the actual observation of Y^n
with source weight shifted by Y^(n-1). Its generating germ is

    B_(a,n)(z) = sum_(j>=0) c_(n(j+1)-1)(a) z^j
               = sum_mu w_a u_a^(n-1)/(1-z u_a^n).    (4)

This is generated from the existing cyclic scalar readout
L(Y^(n-1)(Y^n)^j) (equivalently L(y^(n-1+nj))).
No fabricated spectral weights. For |z|<1 the sums converge
absolutely, then meromorphic continuation follows on compacta:
u_a^n->0 and sum |w_a u_a^(n-1)|<=2. Since
w_a u_a^(n-1)=nu_mu u_a^n/(a q_a), a nonzero fibre
v=u_a^n contains finitely many atoms, at most n distinct u's,
and contributes exactly

    [v/(a q_a)] sum_(u_a^n=v) nu_mu /(1-zv).

All integer multiplicities are positive. Thus EVERY projected
fibre produces a nonremovable simple pole at 1/v, with residue
-M_v/(a q_a), M_v=sum_fibre nu_mu. No pole cancellation due
to competing complex weights is possible. In local form the
normalized logarithmic cut of a fibre is again unit residue,
with precisely the sum of multiplicities as its mark.

More explicitly define the entire product (normal convergence
follows from sum nu|u|^n = a q_a sum |w_a| |u|^(n-1)<infinity)

    P_(a,n)(z)=prod_mu (1-z u_a^n)^nu_mu,
    -(1/(a q_a)) P_(a,n)'/P_(a,n)=B_(a,n)(z).

Its local zero orders are exactly M_v. At n=1 the product is
Xcal(a(1-z))/Xcal(a), because their logarithmic derivatives
agree by (4) and both equal 1 at zero; extend the local equality
by analyticity. Thus for roots of unity omega^m=1,

    P_(a,nm)(z^m)=prod_(omega^m=1) P_(a,n)(omega z).    (5)

Indeed the finite factor identity prod_(omega^m=1)(1-omega z u^n)
=1-z^m u^(nm) holds, and normal convergence allows the finite
product of infinite products. This is an exact nested power
layer composition of the original source, with all multiplicity
accounted for. A root-of-unity fold may merge marks; it does
not prove an individual u is real. The observation is not
the physical power of xi at one s.

## SUCI-4. Mark recovery from consecutive / coprime layers, no pairing required

For a fixed admitted a and positive coprime integers n,m,
the following are equivalent:

  (i) RH.
  (ii) Every pole of B_(a,n) and every pole of B_(a,m) is real.
  (iii) Every pole of both is positive real.

If (i), all u in (0,1), so (iii) follows from (4).
If (ii), the no-cancellation theorem gives for each actual u
that u^n and u^m are real and nonzero, irrespective of fibre
collisions or whether the two observed pole lists are paired.
Bézout's identity gives integer r,s with rn+sm=1; hence
u=(u^n)^r(u^m)^s is real. Since Re u>0 it is positive, and
(3) gives delta=0. Reflection covers all nontrivial zeros.
This proves (i). In particular any two consecutive depths
suffice for a real-pole test. This does NOT prove those pole
sets real from the functional symmetry.

An arbitrary single marked power layer can itself be made
lossless by choosing its anchor. Indeed

    |arg u_a| <= arctan(2 gamma |delta|/(a+gamma²-delta²))
              < gamma/(a+gamma²-1/4)
              <= 1/(2 sqrt(a-1/4)).                  (6)

The first inequality is equality with the absolute argument;
use arctan v<=v, |delta|<1/2 and AM–GM for the remaining ones.
For a>=max(3249/4, n²+1/4) this gives n|arg u_a|<1/2.
Consequently all u^n lie in the sector |arg v|<1/2,
and the unique nth root in the source sector is u. Distinct
atoms cannot collide: same nth power would give equal modulus
and arguments differing by 2 pi k/n, impossible within the
sector. Every real projected pole is then positive and
implies delta=0. Formula (2) recovers the original marked
atom at any other finite anchor. Thus an adaptive anchor
gives exact full atom/multiplicity recovery at EVERY finite
power depth, not merely low depth.

At original a>=3249/4, the inherited verified height T=3e12
used by LTN and PSC places any hypothetical off-line atom
at gamma>T. Then |arg u_a|<1/T, since a>1/4 gives
a+gamma²-delta²>gamma². For all 1<=n<=3T,
n|arg u_a|<3<pi. The line atoms have argument zero.
Same-power collisions are impossible because the argument
difference after multiplication by n has modulus <6<2pi.
Hence this huge finite range is also alias-free at the
original fixed anchor, using the inherited height theorem
only (no new height verification). The adaptive-anchor
result above does not rely on that height threshold.
There is no uniform inverse stability over the whole atom
bank: d mu/dv=-a/(n u^(n+1)) diverges as u->0. A finite
unwrapping theorem is not an error estimate at infinite height.

## SUCI-5. Sparse actual arithmetic positivity test, including tail shifts

For a fixed layer put b_j=c_(n(j+1)-1)(a), and for j,r>=0

    D_(j,r) = sum_(k=0)^r (-1)^k binom(r,k) b_(j+k).
             = sum_mu [nu_mu/(a q_a)] (u_a^n)^(j+1)
                                             (1-u_a^n)^r.  (7)

If RH holds, all these numbers are positive. Conversely,
suppose for ONE alias-free layer and SOME integer J>=0
that D_(j,r)>=0 for all j>=J and r>=0. Then the sequence
d_j=b_(J+j) is completely monotone on N_0. By the Hausdorff
moment theorem it is the sequence of moments of a finite
positive measure on [0,1]. For completeness the moment
assertion follows from discrete measures on k/N with
weights binom(N,k) sum_(l=0)^(N-k)(-1)^l binom(N-k,l)d_(k+l).
All are nonnegative. Their total is d_0 by the binomial
identity. Their normalized falling-factorial moments
sum_k (k)_h/(N)_h times the weights equal d_h for h<=N,
by the same binomial identity. Replacing falling factorials
by (k/N)^h changes the moment by O_h(d_0/N); compactness
of finite positive measures on [0,1] yields the asserted
moments along a subsequence. For d_0=0 the same gives
the zero measure. No all-order positivity is assumed in
the actual source; this is an implication from a proposed
arithmetic estimate.

The generating function of d_j is therefore
int_(0)^1 1/(1-zt) dmeasure(t), analytic off the positive
ray [1,infinity). On the other hand, the shifted power
source has the exact same projected poles as (4):
the numerator of each fibre is multiplied by v^J, never
zero. Analytic uniqueness forces its poles to lie on the
positive ray. By SUCI-4 (alias-free layer) RH follows.
For arbitrary fixed anchor, the same positivity on two
coprime layers suffices. This is a sparse tail criterion:
discarding an arbitrary finite prefix J does not erase
the zero-location test. It is weaker in required data than
testing all unshifted original-source moments, but not
established unconditionally. In particular one need not
test Hankel determinants at every depth to state this
alternative exact proof target.

## SUCI-6. Actual finite positivity and an unconditional eventual wedge

The original prime–Gamma interval source
[LTN's pinned interval deck](../lambda-tower-necessity/ILC_SOURCE_INTERVALS.json)
contains c_0,...,c_15 at a=3249/4, computed in the earlier ILC
work independently of an assumed zero measure. We reuse those
exact outward rational intervals (SHA256
4e184a4f7d8bc12a41e6bfe96cf7b97eb32bbc17cf362c2cbfa12ea6c9ba4fb3).
For every available n,j,r with n(j+r+1)-1<=15, direct
alternating interval summation in (7) certifies D_(j,r)>0.
There are exactly 220 such tests, all positive at original
anchor; this is a new finite use of frozen intervals, NOT
new high-order prime–Gamma calculation or all-order proof.

There is also an actual unconditional eventual positivity
region. From the same inherited deck c_1>1/5 and sum|w|<=2,
the largest |u| is >1/10: otherwise |c_1|<=1/5.
The maximum is attained because u->0. At this anchor
off-line atoms have |u|<=a/gamma²<a/T²<1/10, using the
inherited verified height. Thus a largest atom is on the
line, with u=U>1/10 real and weight w_*>0.
It is unique among distinct atoms of maximum modulus:
on-line u=a/(a+gamma²) strictly decreases with gamma>0,
and no off-line atom can tie. Let V<U be the supremum of
all other moduli; V>0, and the strict gap follows from
discreteness with only accumulation 0. For any n>=1,
split this unique atom from (7). Its positive contribution is

    w_* U^(n(j+1)-1) (1-U^n)^r.

The absolute value of the sum of all remaining atoms is
at most 2 V^(n(j+1)-1) (1+V^n)^r. Thus for each fixed n,
D_(j,r)>0 for all sufficiently large j and all integers
0<=r<=kappa j, for ANY fixed

    0<=kappa < n log(U/V)/log((1+V^n)/(1-U^n)).        (8)

Proof: divide the second bound by the first and take logs;
the coefficient of j is
-n log(U/V)+kappa log((1+V^n)/(1-U^n))<0. The fixed
prefactor does not change eventual strict positivity.
In particular for each fixed r, arbitrarily deep j are
positive, unconditionally. The constants U,V,w_* are
not evaluated and no numerical wedge width is asserted.
This is NOT the rectangular region j>=J, r>=0 required
in SUCI-5; the order r must still be controlled without
growing restrictions. The largest real source atom can
mask hypothetical smaller nonreal atoms in high moments.
This exact theorem explains why more of the same finite
positive derivative layers is not yet maximum-information
necessity.

## SUCI-7. Marked cut descent and the actual sign memory

In the positive absolute-weight comparison of LTN/SIF
(normalize pi_mu=|w_a|/sum|w_a|), reflection is a permutation
of equal weights and acts as an isometric involution T_ref.
The observable d_R given by (3) is real, odd under this
involution, and bounded. The reflection-forgetting projection
A_ref=(I+T_ref)/2 is orthogonal on this comparison L². Hence

    sum pi_mu d_R(mu)=0,
    A_ref d_R=0,
    ||d_R-A_ref d_R||²=sum pi_mu tanh²(delta log R).    (9)

The first two equalities are unconditional signed pair
cancellation. The last is the exact information lost on the
unmarked reflection quotient, not a signed cancellation.
Since all weights are strictly positive, the norm vanishes
iff every delta=0. The local prime EMK turn from SDIM is
4 arcsin² sqrt(4p sinh²(delta log p)/(p-1)²); its zero set
is the same as that of d_R at each atom. This does not
identify the two Hilbert carriers or assert equality of
the norms. Thus marked radial descent through the unmarked
cut equivalence is precisely the missing necessity:
for an odd mark to descend it must belong to the even
subspace, forcing d_R=0. Source faithfulness requires the
odd mark to be retained unless this equality is proved.
Universal local unit residue (1) and the exact power cut
law (5) hold with or without the missing descent.

## SUCI-8. Negative controls and exact remaining obstruction

* Rational complex u=(1+i)/4 and its conjugate have the same
  universal multiplicity-normalized cut; their eighth powers
  are the same positive real number. At the ninth layer the
  mark is visible. Single arbitrary fixed-anchor layer reality
  without unwrapping cannot replace SUCI-4. This is a synthetic
  collision control, not a zeta zero.
* A finite model with atom u0=3/4 of multiplicity 3 and a
  conjugate pair u=(1/2+i/8),conjugate(u), each multiplicity 1,
  has |u|<u0, so all raw moments sum nu u^(j+1)>0 for j>=0
  by dominance. Every power product has real Taylor coefficients
  and multiplicity-aligned cut residues. Its n=1 poles are
  not all real. In this exact model the normalized difference
  D_(0,8)=-11783/54525952<0 at n=1. Thus even all raw positive
  moments, reflection
  symmetry and invariance of the universal local cut do not
  imply the all-order finite-difference positivity gate.
* Equal signed reflected gains cancel as in (9) while their
  squared memory remains. Testing only the unmarked scalar
  cut is strictly weaker than accounting for the actual mark.
* The exact source polynomial products in (5) are obtained by
  the actual germ coefficients in (4), not by assuming each
  projected pole on the positive axis. No use of a synthetic
  pole as an actual Riemann zero.

**Remaining task.** Prove the actual sparse all-order tail
positivity (7) for at least one alias-free layer, or equivalently
the actual marked reflection descent (9). The certified finite
signs and eventual wedge are insufficient. The actual prime
energy upper bound at every positive damping in SMIN also
remains open. No new numerical bound on q or ell, no RH proof,
and no actual new zero evaluation. The local cut type really is
universal; the marked signed radial property is not shown
identical across the reflected source points.

Exact Python: rational complex projective anchors, phase powers
and integer residue grouping, polynomial root-of-unity
composition (via exact integer power layer constructions),
finite difference interval tests on frozen actual source,
marked sign negative controls and rational unwrapping bounds.
Analytic product and meromorphic arguments are written proofs,
not conclusions from finite replay. Frozen #421 and predecessor
files remain byte-for-byte unchanged.

Replay: python3 -B verify.py --check; python3 -OB verify.py --check.
Independent proof review and replay pending.
