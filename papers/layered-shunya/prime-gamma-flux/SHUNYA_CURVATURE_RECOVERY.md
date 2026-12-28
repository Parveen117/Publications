# SCRE-T1–7 — Śūnya curvature recovery, strict actual attenuation and normalized recognition completion

29 December 2026 (IST). Follow-on to ACT-T1–8, Publications PR #374,
exact head `88697696587809703324161cf2c47be3a6b9a423`. The original
fixed-anchor aggregate curvature polynomial estimate remains open.
We prove exact fixed-insertion polynomial recovery, a new actual
source zero-free interval and a strict impossibility theorem for
multiplicative polynomial recovery from the *raw* ACT moving diagonal.
We then prove summable entropic loss, recognition completion and an
explicit nonzero source-faithfulness defect on its normalized diagonal.
Thus the proposed raw recovery gate is not merely unproved: it is false.
The corrected normalized source-recovery gate remains RH-equivalent.

## 0. Source and theorem pins

Use ACT-T1–8, SVC-T1–7, ILC-T2, CEM/CSS, and the pinned actual
source at a=3249/4, with T=3*10^12 imported from Platt--Trudgian.
No extrapolation of finite ILC positivity. The prior actual ILC
certificate SHA-256 is
`1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d`;
the extracted intervals SHA-256 is
`efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d`.
Use RKF [T28 §§3–6 and 11](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/28_recognition_complete_finite_to_infinite_cut_theorem.md)
(recovered common carrier, Cauchy memory, source faithfulness),
[T54 §§2–4](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/54_infinite_face_recognition_completion_theorem.md)
(summable tail, not just a local gap), and
[entropic gates Proposition 1](../../entropy-gates/THEOREM.md)
(the squared reserve in SVC-T3). We use these with explicitly
specified carriers and loss budgets, not as universal physical laws.
T28's operator-norm and target-rank conclusion is not applied to
unevaluated infinite operators. T54's original product carrier is
not identified with the binary source carrier; the summability
argument is proved for the latter in T5–6 below.

Notation from ACT: mu=(gamma-i delta)^2, y=a/(a+mu),
w=nu/[q(a)(a+mu)], L_a[p]=sum w p(y), v=y(1-y), K=4v.
Here gamma>0, delta=Re rho-1/2, and conjugate modes are retained.
The exact arrays and signed row masses are

    B_(n,k)^[m] = binom(n,k) L_a[v K^m y^k(1-y)^(n-k)],
    W_n^[m] = sum_k |B_(n,k)^[m]|,
    s_m = L_a[v K^m] = sum_k B_(n,k)^[m].

The original aggregate is W_n^[0]. The archived exact intervals
imply 0.115<s_0<0.116, q(a)>1/100. ACT proved, for every n,m>=0,

    sum_(high)|wv| < A = 400a(10+1/9)/T^3 < 1.3e-31,
    |K| <= d = 4a/T^2 on high modes,
    |y|+|1-y| <= R=(1-alpha)^(-1/2), alpha=a/(a+T^2)^2,
    L=95*10^47, m(n)=ceil(n/L), L log R<48,
    d(11/4)^48 < 1/2.

High means gamma>T; verified low modes have y real in (0,1),
w>0, K in (0,1]. Also sum_low w<=1 since sum Re w=1 and Re w>0.
All these inherited height/count and source facts retain their
original attributions. The new local zero exclusion below is a
direct analytic certificate, not an extension of the verification
height T.

## SCRE-T1. Exact recovery from a fixed insertion order

For integers n>=2m and m<=k<=n-m, direct polynomial matching gives

    B_(n,k)^[0] = r_(n,k,m) B_(n-2m,k-m)^[m],
    r_(n,k,m)=binom(n,k)/(4^m binom(n-2m,k-m)).       (1)

This is a real positive diagonal inverse on retained coordinates,
with *exact* l1 operator norm binom(n,m)/4^m. Indeed the denominator
of the equivalent factorial ratio is (k)_m(n-k)_m. For m>0 its log
is a sum of log(k-j)+log(n-k-j), each concave on the interior; the
minimum on [m,n-m] is at a symmetric endpoint. For m=0 the norm is 1.
A unit vector at an endpoint attains the norm. This is sharp on the
coordinate space, not a claim of sharpness on the single actual row.

Actual boundary memory is independently bounded. For every actual
mode, Re mu>=|mu|/2 (low real, or gamma>T>|delta| sqrt(3)). Then

    |y|/(1-|1-y|) = (|a+mu|+|mu|)/(a+2 Re mu) <= 2,
    |1-y|/(1-|y|) = |mu|(|a+mu|+a)/(|mu|^2+2a Re mu) <= 2.

The first follows from |a+mu|<=a+|mu| and the second from the
same triangle bound and 2Re mu>=|mu|. For k<m,

    binom(n,k)|y|^k|1-y|^(n-k) <= 2^k

by replacing |y| by 2(1-|1-y|) and recognizing one binomial
probability (nonnegative and <=1). The right boundary is symmetric.
Put C=sum|wv|<=1/4+A. Then for every n>=2m,

    W_n^[0] <= [binom(n,m)/4^m] W_(n-2m)^[m]
                    +2C(2^m-1).                     (2)

The boundary term is independent of n for every fixed m. This is
an unconditional actual-source polynomial recovery theorem for a
*fixed* insertion order, with explicit boundary memory (no
infinite positive completion assumed). For fixed m, bounded
higher-order aggregate would therefore suffice for RH, but ACT-T3
already shows that fixed-order boundedness is RH-equivalent.
Using m growing proportionally to n does not give a polynomial
bound: the multiplier and boundary budget are no longer polynomial
with a fixed degree. In fact T3 gives a stronger raw impossibility
result for the ACT diagonal of the actual source itself.

## SCRE-T2. Strict actual local spectral gap: gamma is not 28.5

There is a strict curvature attenuation gap even on the verified
low-zero spectrum. We certify directly, using rational arithmetic,

    Re zeta(1/2+i t)>1  for every t in [2849/100,2851/100]. (3)

Here no tabulated low ordinate or float computation is used.
For N=64 and sigma=1/2 Euler--Maclaurin yields

    zeta(s)=sum_(k=1)^(N-1) k^(-s)
      +N^(1-s)/(s-1)+N^(-s)/2
      +(s/12) N^(-s-1) -(s)_3/720 N^(-s-3) + E,
    |E| <= |(s)_4| N^(-sigma-3)/(720(sigma+3)).       (4)

Here (s)_j is the rising factorial. The integral remainder is
bounded by sup|B_4({x})|/(4!) times the integral of
|(d/dx)^4 x^-s|, using B_4(u)=u^2(1-u)^2-1/30 on [0,1],
whose absolute maximum is 1/30. Formula (4) first follows for
Re s>1, then for Re s> -3, s!=1 by the uniformly converging
remainder on compact subsets and analytic continuation.
For this interval |s+j|<30, 0<=j<=3, and sqrt N=8. The rational
remainder bound is 30^4*(2/7)/(720*64^3*8)<1/1000.

For reproducibility all elementary functions in (4) are enclosed
as follows. For integer k=2^h x, 1<=x<2, write log k=h log2+log x.
With u=(x-1)/(x+1) in [0,1/3], use

    2 sum_(j=0)^39 u^(2j+1)/(2j+1) <= log x
      <= same + 2u^81/[81(1-u^2)].

Use the same formula for log2. Divide the real phase
-t0 log k (t0=57/2) by 256, so its magnitude is <1; enclose
exp(i phase/256) by the Taylor polynomial of degree 20 with
absolute remainder <=1/21!, from the integral Taylor remainder
on the real argument. Square eight times with outward real and
imaginary intervals. For all t in the declared interval,
|exp(-it log k)-exp(-it0 log k)| <= |t-t0| log k <= log k/100;
enlarge both coordinates by that bound. Enclose k^-1/2 by the
integer square root at scale 2^96. Each rational interval operation
rounds outward at that dyadic scale. Substitution in (4), including
its remainder, gives exactly the following enclosed real interval:

    [131576932841774943197431025023/79228162514264337593543950336,
     48624700236033248590160709581/19807040628566084398385987584].

Its lower endpoint exceeds 1. This proves (3) for the entire
continuous interval, not just sampled t. It is a new local
zero exclusion using a standard analytic method, neither a new
verification of RH to height T nor a new analytic continuation method.

All actual zeros below T are on the line by the inherited theorem.
For each such mode, K=4a gamma^2/(a+gamma^2)^2 and

    1-K=((a-gamma^2)/(a+gamma^2))^2.

On gamma>0 the absolute ratio is decreasing up to sqrt a=28.5
and increasing thereafter. At the two rational endpoints in (3)
its square exceeds 10^-7 (exact checks). Thus for all verified
low modes, and also all high modes by |K|<=d,

    |K| <= kappa = 1-10^-7 < 1.                    (5)

This strict bound is stronger than the non-strict low K<=1 of ACT.
It holds on the entire actual discrete source, independently of RH.

## SCRE-T3. Actual raw diagonal: polynomial relative recovery is impossible

For n>=0 and m=m(n), verified low modes are positive and their
binomial absolute mass is one. Use (5) on that part and ACT's
actual high tail estimate to obtain

    W_n^[m] <= (1/4) kappa^m + A d^m R^n
             <= (1/4+A) kappa^m.                    (6)

The last step uses n<=Lm, R^L<(11/4)^48 and d(11/4)^48<1/2<kappa.
On the other hand W_n^[0]>=s_0>0.115 for every n by the exact
signed-row preservation. The archive plus rational A gives
s_0/(1/4+A)>2/5. Thus

    W_n^[0] > (2/5) kappa^(-m(n)) W_n^[m(n)].       (7)

The positive lower bound on s_m in T4 ensures the denominator is
nonzero. Exponential growth of kappa^(-ceil(n/L)) beats every
fixed polynomial. Therefore **no constants C,p finite** satisfy

    W_n^[0] <= C(1+n)^p W_n^[m(n)] for all n.        (8)

This is an unconditional obstruction for the actual Riemann
source itself, not a constructed counterexample and not conditional
on an off-line zero. Even if RH holds, raw curvature insertion
attenuates its positive source. T3 does not disprove a polynomial
bound on W_n^[0] alone, a recovery with an additive independent
reference term, or one based on different normalized observables.
In particular it corrects the interpretation of ACT-T7/T8:
relative polynomial recovery from the *raw* diagonal cannot be
the route; a normalization or independent reference is essential.

## SCRE-T4. Actual normalized diagonal: all-depth preservation and summable loss

Let s_m^low=sum_low wv K^m and s_m^high=s_m-s_m^low.
The archive of 16 source moments supplies s_0,s_1,s_2 by exact
polynomial interval evaluation. From the exact endpoints and A,d,

    s_0^low >= s_0-A > 0.115,
    s_1^low/s_0^low >= (s_1-A d)/(s_0+A) > b=3/4.  (9)

For the positive probability weights wv/s_0^low on the low
verified modes, Jensen for x^m (m integer >=1) gives
s_m^low>=s_0^low b^m; the m=0 case is exact. Also |s_m^high|<=A d^m.
As d<b and A<0.005, for every m>=0,

    s_m > (11/100) b^m >0.                          (10)

Define the actual normalized row

    P_(n,k)=B_(n,k)^[m(n)]/s_(m(n)); sum_k P_(n,k)=1.

There is no positivity assumption. The entire low row is positive,
and the high-row absolute mass is <=A d^m R^n. Hence the excess
variation is bounded by twice this term:

    0 <= W_n^[m]/s_m - 1 <= 2 A d^m R^n / s_m
      < 3e-30 (3/5)^m,  m=m(n).                    (11)

The exact rational facts used here are
`d*(11/4)^48/b<3/5` and `2A/(11/100)<3e-30`.
This is an all-depth normalized genuine same-source tilted row
bound, including its signed mass. It is not an original source
bound: dividing by s_m does not undo K^m in each mode.

Apply the declared two-branch reserve of entropic gates Prop. 1
as in SVC-T3 to the coarsening of the normalized row at n to
n-1, holding its current m fixed during that single comparison.
Let G_n be the lost variation and e_n=G_n/||P_n||_1. Both rows
have signed sum 1 and the coarsening is an l1 contraction, so
G_n<=||P_n||_1-1. The exact Lagrange comparison gives

    0 <= E_n <= 2e_n <= 2(||P_n||_1-1)
                  < 6e-30 (3/5)^ceil(n/L).        (12)

Consequently sum_(n>=1) E_n is finite: there are L integers per
positive block, so the upper bound is 6e-30 L*(3/5)/(1-3/5).
This sum can be large; its finiteness, not smallness, is claimed.
It is the T54-style summable normalized diagonal sign-loss budget.
Because m changes at block boundaries, these coarsenings alone
are NOT a projective completion of the original source, or even
exact consistency of the normalized diagonal. T5 addresses that
separate requirement.

## SCRE-T5. Recognition completion on the tilted diagonal, with a specified limiting carrier

There are finitely many verified low modes. Let K_* be their
maximum K, which satisfies b<K_*<=kappa by (5),(9). Let J be the
set of maximizers; put H=sum_(J) wv>0. Define the probability
weights eta_mu=wv/H on J. The limiting complete carrier is the
binary path law given by the finite positive mixture of Bernoulli
laws with parameters y_mu, mu in J. More explicitly its row is

    P^*_(n,k)=sum_(J) eta_mu binom(n,k)y_mu^k(1-y_mu)^(n-k).

It is exactly projectively consistent under SVC's matrix, has
unit mass and norm one. The top set J has at most two distinct
values y, since K=4y(1-y) is quadratic. No assumption about
which zero maximizes K or about a unique top mode is necessary.

Set r=max(K_mu/K_* : verified low mu not in J), with r=0 if
there is no such mode; r<1. Let C_l=sum_low wv<=1/4. The low
nonmax row absolute norm after m insertions is <=C_l K_*^m r^m.
The high part on the ACT diagonal has norm <=A K_*^m (3/5)^m
by T4 and K_*>b. The maximizer row is exactly H K_*^m P^*_n.
Hence write B^[m]_n=H K_*^m P^*_n+D_n with

    ||D_n||_1 <= K_*^m [C_l r^m + A(3/5)^m].       (13)

For all sufficiently large m, the bracket is <=H/2. Then
s_m>=H K_*^m/2, and after normalization,

    ||P_n-P^*_n||_1 <= (4/H)[C_l r^m + A(3/5)^m].   (14)

Indeed |sum D_n|<=||D_n||_1, and subtracting P^*_n introduces
one more copy of this bound. The finite number of earlier n
have finite norm by (11). The RHS in (14) is summable over n
(block length L), and tends to zero. At the single actual
boundary comparison P_{n+1} -> P_n the l1 projective defect
is <=||P_{n+1}-P^*_{n+1}||_1+||P_n-P^*_n||_1, since the positive
column-stochastic coarsening sends P^*_{n+1} exactly to P^*_n.
Thus both consistency defects and distance to a common specified
positive carrier are summable, with a geometric Smriti tail
from (14). No external clock or positive original source is
needed. The exact row can be seen as a finite signed measure on
binary words (equal weights for words with equal counts); extend
uniformly conditionally on future coordinates by fair independent
bits, or compare on cylinder functions directly. For any fixed
cylinder, projected distance to the corresponding P^* cylinder
is bounded by (14). Stronger: extending each row using the
conditional future law of the reference mixture P^* (positive on
all finite words) gives signed finite measures whose TV distance
to that reference is exactly the row l1 distance. Hence this is
recognition completion in the *declared tilted-source variation
carrier*, with exact mass floor one and summable material tail.
For an explicit T28 scalar lift, denote the reference law by nu_*
and the resulting signed density of the extended n-row by h_n.
It satisfies integral h_n dnu_*=1 and
integral |h_n-1| dnu_* = ||P_n-P^*_n||_1 = epsilon_n.
Use the common Hilbert carrier L2(nu_*) direct sum L2(nu_*),
with fixed orthogonal cut into its two channels. From the scalar
source core R, define Y_n(t)=t(sqrt(h_n^+),0) and
M_n(t)=t(0,sqrt(h_n^-)), with h_n^+=max(h_n,0),
h_n^-=max(-h_n,0). These have exact signed norm difference one.
With Y(t)=t(1,0) and M=0, the elementary inequality
(sqrt(u)-sqrt(v))^2<=|u-v| for u,v>=0 gives

    ||Y_n-Y||^2 <= epsilon_n,
    ||M_n-M||^2 <= epsilon_n/2.

Indeed the negative mass is (||h_n||_1-1)/2<=epsilon_n/2.
Triangle inequalities give T28 recognition-Cauchy bounds on the
same carrier; the square roots of the geometric tails in (14)
are also summable. Holonomy is zero in this declared common
identification, the recognized floor is at least one, corrections
are zero, and the tail is the actual difference of lifts.
Thus T28 §5 applies to this scalar signed-cut representation.
The native original-Weil source core, observer faithfulness and
five-label operator-rank hypotheses have not been established;
this is a scalar tilted-law completion only. No numerical estimate
of r or H is claimed, but finiteness and strict separation follow
from finite verified height, giving a rigorous geometric tail.

## SCRE-T6. Exact actual source-faithfulness failure even after normalization

A positive normalized limiting row is not sufficient to recover
its original source. To see this directly without conditional
off-line zeros, define the normalized original curvature readout

    F[p]=L_a[v p]/s_0.

The archive gives an actual strict spread at the original anchor:

    F[K^2]-F[K]^2=(s_0 s_2-s_1^2)/s_0^2 > 3/50.     (15)

This is a signed readout identity; the word variance is merely the
algebraic expression until positivity has been proved. The lower
bound follows from exact rational interval endpoints, with all
three s_j positive in those intervals. It is not a statistical
estimate. By contrast, on the completed limiting source from T5,
K is identically K_* so its normalized spread is exactly zero.
The difference exceeds 0.06 even if RH holds. This supplies an
explicit actual, low-degree, source-faithfulness failure rather
than just a general inverse ill-conditioning argument.

For these degree-2 and degree-4 observables, exact binomial
moment readout at n>=4 is obtained by the factorial identity
sum_k binom(n,k)y^k(1-y)^(n-k)(k)_j/(n)_j=y^j, where now
(k)_j denotes the falling factorial. This exposes the lost
original readout in the actual row carrier. A further exact
structural obstruction: the original curvature germ
sum_mu wv/(1-t y_mu) has infinitely many isolated nonremovable
poles (each residue nonzero, y_mu->0); the completed tilted germ
has <=2 distinct poles. ACT-T3 justifies non-erasure at isolated
poles by normal convergence. Hence even the entire original
moment germ is not retained by its tilted completion. A finite
summary would need additional original-source information.

The exact certificate includes a positive three-mode control with
two equal top K and one lower K. Its unnormalized mass shrinks,
normalized diagonal loses the third mode, and there is no signed
cancellation at any depth. This separates curvature attenuation
from sign loss without treating the control as actual zeta data.

## SCRE-T7. Corrected recovery requirement and scope

The requested "polynomial recovery cost" must specify its
observation and norm. For fixed m, T1 proves it in the precise
coordinate-plus-boundary sense, but no fixed m has been proved
bounded over all depths. For the raw moving diagonal, a polynomial
multiplicative relative cost is rigorously impossible by T3.
For the normalized diagonal cost, (11) implies

    1 <= ||P_n||_1 < 1+3e-30.

An inequality W_n^[0] <= C(1+n)^p ||P_n||_1 for every n would
therefore be equivalent to the original fixed-anchor polynomial
bound and to RH by ACT-T3 (conversely RH makes W_n^[0]=s_0).
A recovery with an independent polynomial additive reference
bound is likewise sufficient, but (15) shows that simply
identifying the recovered normalized carrier with the original
carrier is invalid. The actual independent readout-faithfulness
or signed correlation estimate is still missing. No RH proof.

Certificate: `python -B verify_shunya_curvature_recovery.py --check`.
Replays exact rational source pin, actual archived moment and
finite recovery identities, rational continuous-interval zeta
exclusion by (4), strict gap and damping constants, exact
finite coordinate inverse bounds, entropic and positive tilt
controls. Analytic infinite-depth proofs are supplied above;
finite controls do not verify every n. The new local zero-free
interval is separate from the imported global height theorem.
No new verified-height claim, novel priority for standard
Bernstein/Jensen/Euler–Maclaurin/interval methods, unproved
source-faithfulness, or RH proof is asserted.
