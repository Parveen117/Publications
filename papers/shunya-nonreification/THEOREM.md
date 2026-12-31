# Śūnya Non-Reification and Adaptive Recognition (SNRA-1–8)

31 December 2026 IST. Additive continuation of merged
[PR #438](https://github.com/Monty-Dabas/Publications/pull/438),
main merge `9b5248e1a12918110862729b33b3d291f2cc9bdd`.
RH remains OPEN. No new foundational assumption.

**Result.** The actual phase geometry collapses uniformly to the
reflection seam as the arithmetic anchor increases, and its
normalized squared recognition defect tends to zero at each
fixed Lambda layer, whether or not RH is true. Yet the
unnormalized displaced curvature mass increases to the exact
number of off-critical-line positive-height zeros, counting
multiplicity. Two natural limits (anchor stabilization and
seam recognition resolution) provably do not commute if any
off-line zero exists. A smooth recognition detector with
inverse-anchor resolution retains a regularized marked count;
resolution finer than this recovers the exact integer count.
These are unconditional structural statements about the
actual arithmetic source. They do not prove the count zero,
nor establish logical independence or Gödel incompleteness.

## 0. Frozen actual source

Preserve [SDRE](../shunya-dynamic-relational-exactness/THEOREM.md),
[SCSR](../shunya-continuous-self-recognition/THEOREM.md),
[SMMC](../shunya-mixed-moment-cancellation/THEOREM.md) and
all earlier proofs as merged. For real a>=3249/4 the
actual marked folded source is

    mu=(gamma-i delta)^2=c+id, c=gamma²-delta²,
    d=-2 gamma delta, u=a/(a+mu)=r exp(-i alpha),
    alpha=arg(a+mu), r=a/|a+mu|,
    q(a)=Xcal'(a)/Xcal(a)>0, S_1=a q(a)=sum nu Re u.
    V_(a,n)=sum nu (Im u^n)^2/(a q(a)).

Here gamma>0, |delta|<1/2, each distinct mu has integer
multiplicity nu>=1. Reflection exchanges d with -d,
preserving c and nu. If d!=0, gamma>T=3*10^12 by the
frozen verified-height bound. In particular c>0 for
all marks (also for real marks c=gamma²>0). For
p>1 use the inherited N(t)<=t log t envelope

    sum_(gamma>T) nu gamma^(-p)<=B_p
       =p T^(1-p)[30/(p-1)+1/(p-1)^2].

The actual entire product and curvature record of SDRE are

    P_(a,1)(z)=Xcal(a(1-z))/Xcal(a),
    P_(a,2)(z²)=P_(a,1)(z)P_(a,1)(-z),
    A(a,b)=(1/pi) int_0^infty
         log|P_(a,2)(exp(2i b) R²)| dR/R²,
    K_a=(1/2)(partial_b²+1)A(a,b)
       =sum nu r delta_alpha

on the phase circle R/(pi Z), with the principal
representative |alpha|<pi/2. This is the actual
unlabelled record, derived by the SCSR absolute
Mellin integral. Its total mass is R_1=sum nu r;
its seam mass L(a)=K_a({0}). The finite-coordinate
(displaced) mass is

    M(a)=K_a(C minus {0})=R_1-L(a)=sum_(d!=0) nu r.

All these finite quantities are fixed by the actual
prime–Gamma germ and its unique analytic continuation.
No numerical evaluation of A or K is asserted here.
We use the entire underlying recognition record,
not merely a finite approximate prime-moment table.

Let N_off be the number of positive-height off-line
zeros, with multiplicity, allowed to be infinity.
It belongs to {0,2,4,...} union {+infinity}, since
each nonreal mu has a distinct reflected conjugate
of the same integer multiplicity. In these conventions
RH iff N_off=0. No assertion that N_off is positive.

## SNRA-1. Uniform phase stabilization and exact retention

At every admitted anchor put A0=a-1/4>0. For each actual
mark, using a+c>=A0+gamma² and |d|<=gamma,

    |alpha|<=|d|/(a+c)
       <=gamma/(A0+gamma²)<=1/(2 sqrt(A0)).              (1)

The last inequality is (gamma-sqrt(A0))²>=0.
Thus the ENTIRE angular support converges uniformly to
the projective seam as a tends to infinity, regardless
of whether any off-line atom exists. This is stronger
than pointwise convergence of a single trajectory,
and it is not a conclusion of RH.

The exact anchor-scaled mark, however, is

    a sin(alpha)/r = d.                                (2)

Indeed sin(alpha)=d/|a+mu|; divide by r=a/|a+mu|.
An ordinary angle tends to zero, while (2) retains the
original signed transverse mark. Under reflection
both sides reverse signs.

This makes precise the distinction between stabilizing
a chosen representation and deleting the underlying
mark. Taking the limit of the unscaled coordinate first
discards information retained by scale-aware recognition.
No new ontology is required for this algebraic fact.

## SNRA-2. Exact normalized residual can vanish asymptotically
without excluding displaced cuts

For any integer n>=1 and finite admitted a,

    V_(a,n)=sum nu r^(2n) sin²(n alpha)/(a q(a)).

Use |sin(n alpha)|<=n|alpha|, r^(2n)<=r,
and a q(a)=sum nu r cos(alpha). From (1),
cos(alpha)>=1-1/(8 A0)>1/2 at each admitted anchor.
Therefore

    0<= V_(a,n) <= n²/[4 A0 (1-1/(8 A0))]
                  <= n²/(2 A0).                        (3)

In particular the limit V_(a,n)->0 as a->infinity
is unconditional at every fixed integer n, and even
along varying n=o(sqrt(a)). This is a theorem of
actual anchor stabilization; it is NOT finite-anchor
exact zero (which in the narrow power layer remains
RH-equivalent). The proof preserves all distinct marks.

One can improve the finite-anchor bound in the narrow
power regime by the earlier small arithmetic residuals;
the point here is the uniform anchor-dependence of (3).
Vanishing of such an asymptotic normalized statistic
has no logical implication for absence of displaced cuts.

## SNRA-3. Unnormalized curvature mass is a quantized count
in the infinite-anchor limit

For each marked atom

    dr/da=[c(a+c)+d²]/[(a+c)^2+d²]^(3/2)>0,
    lim_(a->infty) r(a)=1.

The derivative sign is strict since c>0 and a>0.
By positivity of multiplicities, M(a) is nondecreasing;
it is strictly increasing if a nonreal atom exists.
Monotone convergence for the countable marked sum gives

    lim_(a->infty) M(a)=sum_(d!=0) nu=N_off.             (4)

This remains valid if the count is infinite. In particular

    N_off=0 or N_off>=2 (including infinity).

There is a genuine positive integer gap in the LIMIT
count. There is no analogous uniform positive lower
bound for M(a) at a fixed finite anchor established
here, since the hypothetical first off-line height and
nonzero displacement are unknown.

The actual curvature profile supplies M directly:
by the integral of |sin| over a period,
R_1=(1/2) int_0^pi A(a,b) db.
At b=0, each seam atom contributes its own mass to
A'_+(a,0); each nonreal pair has cancelling derivatives.
One-sided differentiation of the sum is justified by
Lipschitz domination by the summable nu r, even if
nonreal phases accumulate at 0. Therefore

    M(a)=(1/2) int_0^pi A(a,b) db - A'_+(a,0).           (5)

The expression is exact and nonnegative by the actual
marked curvature identity. It is line-exact, retaining
only displaced mass. It is not a conjectured cancellation
between approximate numbers. The source profile remains
unevaluated at arbitrary anchors.

Equations (3) and (4) give the sharp structural distinction:
an arbitrarily small normalized residual, even a zero
limit, is compatible with survival of the entire
nonzero integer mark count. This does not demonstrate
that such marks exist on the actual source.

## SNRA-4. Noncommuting observation and anchor limits

For 0<epsilon<pi/2 on the principal phase chart define
the finite-resolution displaced-mass readout

    M_epsilon(a)=K_a({|alpha|>epsilon}).

Monotone measure convergence at fixed a gives
lim_(epsilon down to 0) M_epsilon(a)=M(a).
But by the uniform support bound (1), for each fixed
epsilon, all phase marks lie inside the tolerance region
once A0>1/(4 epsilon²). Thus M_epsilon(a)=0 for
all sufficiently large a. It follows exactly that

    lim_(a->infty) lim_(epsilon down to 0) M_epsilon(a)
        =N_off,
    lim_(epsilon down to 0) lim_(a->infty) M_epsilon(a)
        =0.                                             (6)

The two iterated limits coincide iff RH holds.
This is a noncommutation criterion, not a proof of
noncommutation for the actual xi-function. It explains
how an observer who stabilizes the representation at
fixed resolution can see a completely collapsed seam
in either case.

No appeal to a hypothetical infinitesimally thick seam
or logical incompleteness is made. Both limits and the
order in which they are taken are mathematically explicit.

## SNRA-5. Smooth recognition and adaptive resolution law

Replace the hard cutoff by the smooth pi-periodic
phase filter

    psi_epsilon(b)=sin² b/(epsilon²+sin² b),
    F_epsilon(a)=int_C psi_epsilon(b) d K_a(b).

It is zero at the seam, nonnegative, and <=1. Thus

    F_epsilon(a)=(1/2) int_0^pi
                  A(a,b)[psi_epsilon''(b)+psi_epsilon(b)] db
                =sum_(d!=0) nu r sin²(alpha)/
                                      (epsilon²+sin²(alpha)). (7)

The first equality is the distribution pairing on the
phase circle, including the curvature impulses exactly.
It gives a smooth observable of the actual prime–Gamma
source with no need to label individual zeros.

At fixed a, lim_(epsilon down to 0) F_epsilon(a)=M(a).
For fixed epsilon and a growing, use
sin²(alpha)<=gamma^-2, r<=1, and the summable
off-real B_2 bound. Each fixed term tends to zero,
so dominated convergence gives F_epsilon(a)->0.
The same noncommuting limits (6) therefore hold for the
smooth filter; they are not artifacts of a discontinuous
hard threshold.

Now choose an adaptive inverse-anchor resolution epsilon=C/a
for fixed C>0. By the exact mark identity (2),

    F_(C/a)(a)=sum_(d!=0) nu r [r² d²/(C²+r² d²)].

Each term is nondecreasing in a, since r increases,
and monotone convergence gives the exact regularized count

    lim_(a->infty) F_(C/a)(a)
        =sum_(d!=0) nu d²/(C²+d²).                      (8)

It may be infinite; no summability of d² itself assumed.
This mark-dependent count is strictly positive if
there is any nonreal atom. Further C down to zero
recovers N_off by monotone convergence again.

More generally, if epsilon(a)>0 with
a epsilon(a)->0, each nonreal term of (7) tends to nu,
since r->1 and d!=0. For N_off finite, finite summation
gives the exact count. Otherwise Fatou's lemma (or each
arbitrary finite subset) yields divergence to infinity.
Hence

    lim_(a->infty) F_(epsilon(a))(a)=N_off
                   whenever a epsilon(a)->0.          (9)

In particular the simple choice epsilon(a)=1/a²
recovers the quantized full count through a smooth
actual-source observable. This is an exact
adaptive-recognition law. It does not prove that its
limit is zero. No classification of arbitrary slower
resolution schedules with infinite off-line count is
claimed.

## SNRA-6. Actual source bounds and the missing asymptotic estimate

For any admitted fixed a, the count estimate and
sin²(alpha)<=alpha² give

    0<=F_epsilon(a)<=M(a)<=a B_2,
    F_epsilon(a)<=a B_4/epsilon².                       (10)

The last inequality uses r<=a/gamma²,
sin²(alpha)<=gamma^-2 and the inherited off-real tail
bound. Alternatively,
sum nu r sin²(alpha)<=2(R_1-S_1) follows from
sin²(alpha)=(1-cos(alpha))(1+cos(alpha)).
These are unconditional finite-anchor arithmetic
bounds, not an estimate making (9) zero; substitution
epsilon=1/a² into (10) gives a growing envelope a^5 B_4.
This explains precisely why the existing verified-tail
bound cannot justify interchange of limits.

As an equivalent actual source closure criterion,
a proof that F_(1/a²)(a)->0 would prove RH.
Equivalently, by (4), a proof of limsup M(a)<2 would
force N_off=0 via the positive integer gap.
Neither is derived from earlier prime–Gamma holomorphic
moment bounds. In particular finite small M(a) does
not imply finite small M at all future anchors.

## SNRA-7. Synthetic finite-precision obstruction to static reification

For fixed gamma>T compare the symmetric synthetic
pair of folded marks

    mu_delta=(gamma-i delta)^2, conj(mu_delta),
    0<|delta|<1/2, both multiplicity 1,

to the single real mark mu_0=gamma² of multiplicity 2.
Both have the same total formal multiplicity and the
same limiting seam when delta tends to zero. They are
synthetic banks, NOT zeros of the actual source.
Their nonreal counts are exactly 2 and 0 respectively.

Let u_delta and u_0 be given by the same resolvent
formula. Uniformly in a>=3249/4,

    |u_delta-u_0| =
      a |mu_delta-gamma²|/[|a+mu_delta|(a+gamma²)]
       <=(delta²+2 gamma |delta|)/(a+gamma²-1/4).

Hence |r_delta-r_0| tends uniformly to zero as delta
tends to zero, and
|alpha_delta|<=2 gamma |delta|/(a+gamma²-1/4)
also tends uniformly to zero.
For any test function on the phase circle bounded by 1
and Lipschitz constant <=1,
the difference of the two finite curvature readouts is
bounded by 2|r_delta-r_0|+2r_delta|alpha_delta|.
Thus the full family is arbitrarily close in uniform
bounded-Lipschitz measurement across all admitted
anchors, while its exact count changes discontinuously.

Even the corresponding synthetic holomorphic
log-derivative records differ only at second order:
with D=(a+gamma²-delta²)^2+4gamma² delta²,

    q_delta(a)-q_0(a)
       =2 delta²(a-3gamma²-delta²)/[(a+gamma²)D].        (11)

This is direct rational algebra from the conjugate
resolvents and is valid on the actual admitted real
anchor domain. It is not an ambiguity of the actual
prime–Gamma source: that exact analytic germ selects a
unique marked divisor. Nor is it a proof that no finite
certificate using additional actual arithmetic structure
could settle RH. It only disproves the generic implication
from small recognition discrepancies to an exact zero
count without further source information.

## SNRA-8. What is mathematical and what is still philosophical

The new representation-dependent distinction is exact:
(1) and (3) prove stabilization through change;
(4), (6), (8), and (9) prove that the mark-count
information can survive and be recovered by scaling
recognition resolution with the anchor. Equation (11)
provides a finite-precision negative control.
No statement is proved about Gödel incompleteness,
independence of RH, or the nonexistence of exact
mathematical statements. A dynamic representation need
not be static, and exact invariants for it are legitimate.

The Python certificate replays the merged SDRE/SCSR
actual arithmetic chain and checks new larger-anchor
prime–Gamma source intervals, actual tail-bound constants,
and rational synthetic mark-preservation, filter recovery,
two-limit and near-seam controls. The all-anchor and
infinite-limit statements are proved analytically.
The actual global curvature profile is not evaluated.

The actual arithmetic problem remains to exclude the
finite-coordinate displaced measure, or prove the
adaptive count limit in (9) vanishes. Merely proving
smallness or stabilization at a fixed observer resolution
cannot accomplish this. RH remains OPEN, with no justified
numerical measure of distance from a complete proof.
