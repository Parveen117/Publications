# PCO — Prime change as object: positive singularity generation and the signed-cut obstruction

28 December 2026 (IST). Exact written continuation of [PSC](PRIME_SEAM_COHERENCE.md) and the [thin-seam audit](THIN_SEAM_CLOSURE_AUDIT.md). Source lineage: RKF [T24 clock-free transition calculus](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/24_clock_free_recognition_seam_cut_calculus.md), [T59 prime-letter operators](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/59_prime_letter_operators_theorem.md), [SC-05 seam-Stokes memory](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/singularity_calculus/05_seam_stokes_memory.md), [MR-01 typed residues](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/morphic_recognition/01_typed_residue_non_cancellation.md), [MR-07 area scaling](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/morphic_recognition/07_holonomy_area_scaling.md), and [F00H Möbius/prime factorization](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorems/foundation/F00H_NATIVE_NATURAL_ARITHMETIC_AND_PRIME_FACTORIZATION.md).

**Status:** actual arithmetic, not a surrogate. An exact finite-prime interpolation decomposes the change current into separately nonnegative singular and bulk channels, each decreasing under every new prime letter. The signed difference is not monotone: the very same insertion has opposite signs at two exact cuts. A new sharp worst-sign asymptotic shows why arbitrary sign robustness on any fixed finite prime block cannot provide the PSC cancellation estimate. These are unconditional results; no RH proof, new zero verification, or all-depth K_T removal.

## PCO-T1. Exact finite-prime change current

For x>=1, set E(x)=psi(x)-x+1, F(x)=log(floor(x)!)-x H_floor(x)+floor(x), and extend both by zero on 0<x<=1. Here log is real and H_m=sum_(j<=m) 1/j, with H_0=0. PSC proved F(x)=sum_(k<=x) E(x/k). Let P be the square-free product of any finite set of distinct primes (P=1 allowed), and define

    F_P(x)=sum_(d|P) mu(d) F(x/d),
    G_P(x)=sum_(d|P) mu(d) d^(-1/2) G(x/d),
    G(x)=integral_1^x F(v) v^(-3/2) dv (zero for 0<x<=1).

The unweighted arrow is dilation D_p f(x)=f(x/p); the weighted arrow T_p=p^(-1/2) D_p is the PSC half-rate chart. Unique factorization implies that these commuting prime letters compose independently of order, and F_P=prod_(p|P)(I-D_p)F, G_P=prod_(p|P)(I-T_p)G. Consequently G'_P=x^(-3/2)F_P almost everywhere. All these rules are finite, with no pointwise Euler expansion on the critical strip.

The change object is the signed distributional derivative of the actual right-continuous F_P. Define

    b_P(x)=sum_(m<=x, gcd(m,P)=1) 1/m,
    a_P(n)=sum_(d|gcd(n,P)) mu(d) log(n/d).

Then on x>1,

    dF_P = sum_(n>=2) a_P(n) Dirac_n - b_P(x) dx.       (1)

Both component measures are nonnegative and

    a_P(n) = log n   if gcd(n,P)=1,
             log p   if exactly one distinct p|P also divides n,
             0       if at least two distinct p|P divide n.  (2)

Proof. F has slope -H_floor(x) between integers and jump log n at n>=2: the factorial jump is log n, the H jump contributes -1 and the floor jump +1. Under dilation by d the jump of F(x/d) at n is log(n/d) when d|n, and its bulk slope is -H_floor(x/d)/d. The bulk sum equals

    sum_(d|P) mu(d)/d H_floor(x/d)
      = sum_(m<=x) (1/m) sum_(d|gcd(m,P)) mu(d)=b_P(x)

by native divisor cancellation. For the atoms, write log(n/d)=log n-sum_(p|d) log p. If the intersection of prime supports is empty the coefficient is log n; if its size r is positive, the log n terms vanish by (1-1)^r, and the coefficient of log p is (1-1)^(r-1) for each intersecting p. This proves (2). The singularity formula (1) follows by distributional differentiation and is locally finite. In the SC-05 sense the singular mass is the jump ledger, not the value of the function at the zero-thickness seam.

## PCO-T2. Exact complementary generation and first omitted seam

For a new prime q not dividing P,

    F_(Pq)(x)-F_P(x)=-F_P(x/q),
    a_(Pq)(n)=a_P(n)-1_(q|n) a_P(n/q),
    b_(Pq)(x)=b_P(x)-(1/q)b_P(x/q).                     (3)

Use a_P(1)=0 and b_P(y)=0 when y<1. Each positive channel decreases under insertion: the atoms and bulk decrement are nonnegative by (1)-(2). There is no requirement that their signed difference decrease. Formula (3) is the exact T24 transition ledger specialized to the prime-letter dilation, with separate MR-01 residue types. It needs no external clock.

If P contains every prime <=X, then on [1,X] (2) gives a_P(n)=Lambda(n), and b_P(x)=1. Integrating (1) from F_P(1)=0 gives F_P(x)=E(x) there. More generally, expand the finite Möbius inversion of F:

    F_P(x)=sum_(k<=x,gcd(k,P)=1) E(x/k).                (4)

The coefficient of E(x/k) is sum_(d|gcd(k,P)) mu(d), proving (4) by a finite reindexing. Thus completion is EXACT at each finite cut once the relevant prime letters are included, but the prime set required by a new seam is not fixed.

Let P contain every prime smaller than the first omitted prime q. For q<=x<2q, every rough k>1 in (4) is a prime and 1<=x/k<2, so E(x/k)=1-x/k. Therefore

    F_P(x)-E(x)=-sum_(q<=p<=x, p prime, p not dividing P)
                                      (x/p-1)<=0.      (5)

The formula also holds if P contains additional larger primes. At x=q there is exact equality; afterwards the first omitted seam creates a genuine nonzero bulk deficit before any omitted composite can introduce a compensating jump. This is a sign-coherent finite-window result, not global E positivity.

**Exact opposite-sign control on the actual source.** Choose P=30 and q=7. Then F_P(2)=E(2)=log 2-1<0, F_P(5)=E(5)=log 60-4>0. The latter follows from e<11/4 (bound the exponential tail after degree three by 5/96) and (11/4)^4<60. On inserting 7, (3) gives

    F_210(14)-F_30(14)=1-log 2>0,
    F_210(35)-F_30(35)=4-log 60<0.

Thus a single actual prime change has both signed readings while BOTH typed nonnegative channels decrease. The positivity of the change object's channel magnitudes cannot be transferred to its signed source without retaining the arithmetic relation. This counter-control uses actual prime data, not a hypothetical off-line zero.

## PCO-T3. Prime–Gamma source transport

For Re s>1, D(s)=-zeta'(s)/zeta(s)-1/(s-1) satisfies D(s)=s integral_1^infty E(x)x^(-s-1) dx (PSC). Since E=O(x log x), the series/integral may be exchanged absolutely there by sum k^(-Re s)<infty. From (4),

    s integral_1^infty F_P(x)x^(-s-1) dx
      = D(s) sum_(k>=1,gcd(k,P)=1) k^(-s)
      = D(s) zeta(s) prod_(p|P)(1-p^(-s)).              (6)

The retained actual completed generator is
xi'/xi(s)=1/s-log(pi)/2+digamma(s/2)/2-D(s).
For first omitted q, the difference between the transform in (6) and D(s) is bounded by

    |D(s)| [q^(-sigma)+q^(1-sigma)/(sigma-1)], sigma=Re s>1.

Indeed every remaining rough k>1 is at least q, and compare the tail with an integral. This is source-faithful convergence in the honest absolute-convergence domain; it is not a local holomorphic limit on Re s>1/2. SC and MR do not license dropping the bulk channel or changing its bound.

## PCO-T4. Sharp fixed-prime-block arbitrary-sign obstruction

Let J(u,v)=integral_u^v E(x)x^(-3/2)dx. By PSC Möbius inversion and finite factorization k=d m with d|P and gcd(m,P)=1 (non-squarefree k have mu(k)=0), for all 1<=u<=v,

    J(u,v)=sum_(k<=v,gcd(k,P)=1)
       mu(k)/sqrt(k) [G_P(v/k)-G_P(u/k)].               (7)

This groups all complementary signs within the selected prime block exactly. On the remaining square-free rough k, allow arbitrary signs sigma_k in {-1,1} but keep support and all already-grouped small-prime signs. On the dyadic seam (u,v)=(x,2x) define the worst signed flux

    W_P(x)=sum_(k<=2x,gcd(k,P)=1) mu(k)^2/sqrt(k)
                         |G_P(2x/k)-G_P(x/k)|.

It is the exact supremum of the absolute modified (7), attained by choosing the signs to match each real kernel. This is a deliberately stronger condition than PSC on actual mu.

**Theorem.** For each FIXED finite square-free P,

    W_P(x) = 2 gamma_E (sqrt(2)-1) A_P kappa_P
                       sqrt(x) log x + O_P(sqrt(x)),    (8)
    A_P=prod_(p|P)(1-1/p),
    kappa_P=A_P prod_(p not dividing P)(1-1/p^2)>0.

Proof. Let m=floor v>=1. Elementary integral estimates give
1<=log(m!)-m log m+m<=1+log m and
0<=H_m-log m-gamma_E<=1/m, where gamma_E is Euler's constant (0<gamma_E<1).
Writing v=m+theta yields

    |F(v)+gamma_E v| <= 3+2 log v  (v>=1).

Here the fractional part contributes at most log v and v/m<=2. For v>=1 integration gives G(v)=-2 gamma_E sqrt(v)+R(v) with |R(v)|<=16: R(1)=2 gamma_E<=2, and integral_1^infty (3+2 log t)t^(-3/2)dt=14. For v<=1 define R(v)=2 gamma_E sqrt(v), so the same bound applies. Then

    G_P(v)=-2 gamma_E A_P sqrt(v)+R_P(v),
    |R_P(v)|<=16 L_P, L_P=prod_(p|P)(1+1/sqrt(p)).

Use ||a+b|-|a||<=|b|, followed by sum_(k<=2x) k^(-1/2)<=2 sqrt(2x), to obtain the explicit finite error

    |W_P(x)-2 gamma_E (sqrt(2)-1) A_P sqrt(x) H_P^*(2x)|
       <=64 L_P sqrt(2x),
    H_P^*(y)=sum_(k<=y,gcd(k,P)=1) mu(k)^2/k.           (9)

To compute H_P^*, count square-free rough integers. By mu(k)^2=sum_(d^2|k) mu(d), and inclusion-exclusion on the finite set P,

    A_P^*(y)=sum_(k<=y,gcd(k,P)=1) mu(k)^2
      = A_P y sum_(d<=sqrt(y),gcd(d,P)=1) mu(d)/d^2
                      + O(2^omega(P) sqrt(y))
      = kappa_P y+O_P(sqrt(y)).

The last step bounds the absolutely convergent tail by sum_(d>sqrt(y)) d^-2. The absolutely convergent Euler product defining kappa_P is positive since sum_p p^-2<infty. Summation by parts gives H_P^*(y)=kappa_P log y+O_P(1). Substitute in (9). QED.

An independent finite-window witness requires no asymptotic log estimates: on x<k<=4x/3, for every d>1, 2x/(dk)<1, so only d=1 contributes. For 1<=z<=2,

    G(z)=4-2(sqrt(z)+1/sqrt(z)).

For z>=3/2, |G(z)|>=10/sqrt(6)-4>1/16. Consequently

    W_P(x) >= #{x<k<=4x/3 : mu(k)^2=1, gcd(k,P)=1}
                     /(32 sqrt(x)).                  (10)

The denominator uses k<=4x. This is an explicit terminal-cut witness even though all selected prime-letter signs have been respected.

**Consequence.** For every fixed P, arbitrary signs on the remaining support fail the sub-power PSC bound for every epsilon<1/2. The true Mobius signs are not arbitrary. The theorem does not obstruct a growing prime set P=P(x) with genuine cross-block arithmetic cancellation; the O_P constant and factors in (8)-(9) are not uniform in P. It also does NOT establish that actual J(x,2x) grows at the worst-sign rate. No equivalence is promoted to RH proof.

## PCO-T5. Recognition-complete weighted change, and the exact integration loss

For real s>1 define the weighted total variation of a signed current
by ||A||_s=integral_(1,infty) x^(-s) d|A|(x). This is a norm on
measures with finite weighted mass. Unlike the signed primitive,
the two components of dF_P-dE are mutually singular positive atom
excess and negative bulk excess. Write R_P(s)=sum_(gcd(k,P)=1) k^(-s).
From (1)-(3), absolute summation of atom weights gives

    sum_(n>=2) a_P(n)n^(-s) = -zeta'(s) prod_(p|P)(1-p^(-s)),
    integral_1^infty b_P(x)x^(-s) dx = R_P(s)/(s-1).

The second identity follows by Tonelli on the nonnegative sum.
The actual atom sum is -zeta'/zeta(s) and the actual bulk integral
is 1/(s-1). Therefore the recognition-completion error is EXACT:

    ||dF_P-dE||_s =
        [-zeta'(s)/zeta(s)+1/(s-1)] [R_P(s)-1].        (11)

Every finite prime-insertion path P_0|P_1|...|P_m obeys

    sum_i ||dF_(P_i)-dF_(P_(i-1))||_s =
                                  ||dF_(P_m)-dF_(P_0)||_s,

because each atom excess and each bulk excess has a definite
orientation throughout the path. This is the typed monotone ledger,
not an ordinary signed cancellation of two overlapping measures.
It is independent of insertion order at fixed endpoints.

In particular at the PSC derivative weight s=3/2 the explicit
bound for first omitted prime q is

    ||dF_P-dE||_(3/2) <= 7(q^(-3/2)+2 q^(-1/2)).       (12)

Indeed Lambda(n)<=log n, and log t/t^(3/2) decreases for t>=2;
sum_(n>=2) log(n)n^(-3/2)<=1+integral_1^infty
log(t)t^(-3/2)dt=5. Add 1/(s-1)=2 and the tail bound used
in T3. This is a global weighted recognition-Cauchy completion
of the actual change current; not merely a finite-depth replay.
Both typed channels converge. It realizes the T28 completion idea
on this declared measure norm, without asserting the hypotheses
for any stronger norm.

Why does this NOT close the primitive signed seam? For 1<=u<=v,
integration of the derivative current gives the exact kernel

    J(u,v)=integral_(1,v] K_(u,v)(t) dE(t),
    K_(u,v)(t)=2(max(u,t)^(-1/2)-v^(-1/2)).

The same identity holds with F_P replacing E. This follows by
Fubini on the finite interval, since E(1)=F_P(1)=0.
For v=2u the norm of pairing with K on weighted signed measures is
sup_(1<t<=2u) t^s |K_(u,2u)(t)|. The upper bound is
2(2u)^(s-1/2). Evaluating at t=u>1 gives the lower bound
2(1-1/sqrt(2)) u^(s-1/2); a scaled Dirac atom attains that
reading. Thus the pairing has an unavoidable norm growth of
order u^(s-1/2) on this full declared change space, including
linear growth at s=3/2. This is an exact operator bound, not
an assertion that the actual prime source attains it. The
global completion (12) is unconditional but does not by itself
supply a uniform seam-depth control. An arithmetic signed
restriction stronger than this total-variation norm is necessary.
This identifies the integration loss rather than assigning
zero to the source's retained change.

## Replay and provenance

Run `python -B verify_prime_change_object.py` next to this file. Uses exact rational arithmetic and formal prime logarithms (unique prime exponent vectors). Independently replays 1,785 cut/ledger comparisons, 255 complete-source comparisons, 635 atom insertions, 1,275 bulk/signed changes, 52 first omitted seam identities, the two exact opposite-sign controls, 16 terminal arbitrary-sign witnesses and 12 weighted typed path equalities. [Certificate](PRIME_CHANGE_OBJECT_CERTIFICATE.json). The analytic all-order proof is written above; the finite tests do not prove an infinite-growth estimate by themselves.

The direct proof target remains the actual signed sum in (7), rather than its worst sign supremum. The reusable advance is the componentwise positive, exact singularity evolution of actual arithmetic and a quantitative obstruction to replacing signed generation with magnitude-only recognition. The classical divisor identity, distributional differentiation, Euler product, and partial summation are used explicitly; no claim of priority for those classical tools.
