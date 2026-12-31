# SAC-T1–7 — Signed arithmetic scale correlation via exact atomic EMK curvature and recognition completion

29 December 2026 IST. Continuation of ATC PR #385, exact head
88bfe98af7b55c7fd69a2f588b39a2b70d990131. The actual topology and
Euler-prime measures are unchanged. An exponential signed-correlation
tail is proved on a specified atomic comparison carrier without RH
or square-root cancellation. The cumulative SRE/ATC strip readout is
a different, unbounded observer; the RH-equivalent estimate remains open.

## Source pins and type discipline

- [ATC-T1–5](ARITHMETIC_TOPOLOGY_SIGNED_CORRELATION.md): I=-mu with
  I(1)=-1; I*Lambda=-I log; actual centered correlation R(t).
- [SRE](SHUNYA_COMPLEMENTARY_RESIDUE_ELIMINATION.md): signed Euler mass
  Lambda(n)/n at log n, with separately retained pole continuum.
- [SSC-T3–4](SHUNYA_SCALE_CORRELATION.md): exact bulk-scale energy,
  but its weighted scalar innovation estimate is still unproved.
- [Layered Shunya T1–3](../THEOREM.md): minimal positive-contraction
  dilation and second return; [CEM-T1/T4](../../../RH_CUT_EQUILIBRIUM_MEMORY.md):
  retained bilinear curvature y(1-y). [SVC-T3/T4](SHUNYA_VARIATION_COMPLETION.md)
  explicitly differentiates the absolute comparison from the source form.
- RKF [T28 §§2–5](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/28_recognition_complete_finite_to_infinite_cut_theorem.md)
  and [T54 §§2–3](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/54_infinite_face_recognition_completion_theorem.md).
  We prove the common-carrier Cauchy hypotheses for our scalar lift,
  not those of the original completed-Weil operator or T54 product.
- RKF [SE29](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/papers/rkf_completed_weil_endpoint/development/SE29_CURVATURE_BLINDNESS_AND_SOURCE_DIAGONAL.md):
  curvature magnitude alone is blind to signed orientation.

Scale j is a cutoff on the divisor index at 2^j, not physical time
or derivative depth. The Hilbert comparison below follows from the
explicit coordinate-square norm, not assumed Weil positivity.

## SAC-T1. Exact signed atomic topology/prime scale decomposition

Let H=ell^2(N) over the reals, with its actual integer/atom labels.
Write a(n)=Lambda(n)/n, a(1)=0, and let D_d a(n)=a(n/d) if d|n,
zero otherwise. D_d is an isometry, not a unitary on H for d>1.
The elementary bound a(n)<=log(n)/n proves a is in H.

For the dyadic divisor scale B_j={d:2^j<=d<2^(j+1)}, j>=0, define

    v_d = (I(d)/d) D_d a,
    W_j = sum_(d in B_j) v_d.                         (1)

At any output integer n there are only finitely many terms:

    W_j(n)= (1/n) sum_(d|n,d in B_j) I(d)Lambda(n/d).
    sum_j W_j(n) = -I(n)log(n)/n = W(n).             (2)

The second identity is ATC-T1, not a fitted cancellation rule.
More strongly, since |I|<=1 and sum_(d|n) Lambda(n/d)=log n,

    sum_j |W_j(n)| <= sum_d |v_d(n)| <= log(n)/n.     (3)

The majorant has summable squares. This retains the exact signed
transport at each arithmetic coordinate, including the n=1 anchor.
It does not include the continuum subtraction in the ATC primitive.

## SAC-T2. Actual prime overlap law, including signed orientation

For d,e squarefree (the only nonzero I), put g=gcd(d,e), b=e/g,
c=d/g. Then

    <D_d a,D_e a> = sum_(k>=1) a(bk)a(ck).            (4)

Indeed any common output is n=lcm(d,e)k. Since b,c are coprime
squarefree, nonzero overlap has exactly the following possibilities.

- b=c=1: S=sum_p (log p)^2/(p^2-1).
- b=p prime, c=1 (or reversed): k=p^h,h>=1, hence
  (log p)^2/[p(p^2-1)].
- b=p,c=q distinct primes: k=1 only, giving log p log q/(pq).
- otherwise: zero.

For example a compound squarefree b with two distinct prime
divisors cannot divide a prime power. Absolute convergence follows
from Cauchy-Schwarz or the prime-power geometric series. Thus
the signed Gram entries are exactly I(d)I(e)/(de) times (4).
An addition/removal of one prime carries negative sign; exchanging
one prime for another carries positive sign. No random-prime
decorrelation premise is used.

There is also a pointwise exact signed classification. If n is
squarefree, every n/d=p has I(d)=-I(n), so all its nonzero scale
contributions have the SAME sign. If n has exactly one repeated
prime p and n=p^h m, h>=2, m squarefree coprime to p, the only
possible nonzero d are m and pm. Their contributions are opposite:

    v_m(n)=I(m) log(p)/n,  v_(pm)(n)=-v_m(n).

If n has two or more repeated primes, all terms vanish. Higher
prime powers cancel only when both complementary divisor events
have been included, not by erasing the higher prime powers.
Actual controls: n=4 gives opposite signs in B_0,B_1; n=10 gives
the same sign in B_1,B_2. This identifies both directions of the
scale Gram from actual arithmetic.

## SAC-T3. Unconditional exponential signed scale-correlation budget

For any J>=0 let

    Q_J=sum_(j,k>=0,max(j,k)>=J) |<W_j,W_k>|.

In fact the stronger coordinatewise absolute bound holds:

    Q_J <= sum_(j,k:max>=J) sum_n |W_j(n)W_k(n)|
        <= sum_(n>=2^(J+1)) (log n/n)^2
        <= 2^(-J) [(J+2)^2+2(J+2)+3] = B_J.         (5)

Proof: if max(j,k)>=J a nonzero term requires d>=2^J in
one branch and n/d>=2, hence n>=2^(J+1). Sum nonnegative
terms by Tonelli and apply (3). In the output dyadic band
[2^l,2^(l+1)) there are 2^l integers and log n<(l+1)log 2
<l+1; its squared envelope costs at most (l+1)^2 2^-l.
Summing l>=J+1 uses sum 2^-r=2, sum r2^-r=2 and sum r^2 2^-r=6.
All constants in B_J are rational and explicit. In particular,
each pair obeys |<W_j,W_k>|<=B_max(j,k), and for ANY real
coefficients |c_j|<=1,

    ||sum_(j>=J) c_j W_j||_2^2 <= B_J.              (6)

The infinite series exists: by (3), bounded partial weighted sums
converge coordinatewise and dominated convergence applies to
their squares. Equivalently (5) bounds the square of any finite
tail uniformly. Also, for every 0<b<1,

    sum_(j,k>=0) 2^(b max(j,k)) |<W_j,W_k>| < infinity. (7)

Group by max(j,k)=l and use B_l; a geometric times quadratic
series converges. This is a genuine signed arithmetic scale
bound with the critical exponential square-energy rate on the
declared carrier. It needs only exact divisor identity and
elementary counting, not the PNT or square-root cancellation.
Its norm is NOT the SSC scalar weighted innovation norm.

## SAC-T4. Actual EMK two-cut curvature realizes the signed Gram

For a pair of scale fields a0=W_j(n), b0=W_k(n), define r=|a0|+|b0|.
If r=0 the contribution is zero. Otherwise choose the explicit
absolute comparison contraction y=|a0|/r in [0,1], keeping
sigma=sign(a0 b0) as a separate orientation label. Apply the
Layered Shunya T1 (or its continuous endpoint extension):

    Pi=[[y,sqrt(y(1-y))],[sqrt(y(1-y)),1-y]],
    Z=diag(1,-1), W_turn=(2Pi-I)Z,
    A_turn=(W_turn-W_turn^T)/2, A_turn^2=-4y(1-y)I.

The interior midpoint is the unique minimum cut-cost one by
Layered Shunya T2; at endpoints use its specified extension,
not a claim of uniqueness. The rescaled second return of
CEM-T4 is K=y(1-y). No original signed Weil positivity is
needed because this scalar comparison is positive by construction.

Restore the actual source weights and signed orientation BEFORE summing:

    sigma r^2 K = a0 b0,     r^2 K = |a0 b0|.         (8)

Thus <W_j,W_k> is exactly the signed, source-weighted EMK return
of these declared local cuts; its comparison absolute curvature
budget over max>=J is <=B_J by (5). Equivalently CEM's signed
bilinear functional here uses the weights sigma*r^2; it is
not the original spectral L_a functional. The equality and
convergence are source preserving for these particular readouts.
Discarding sigma changes negative overlaps (e.g. n=4) into
positive curvature. The signed return and its absolute budget
are both proved, unlike a bound on a normalized curvature alone.
The formula does not identify subdivision depth with j.

## SAC-T5. Recognition completion with explicit actual cut-tail budget

Let W^[J]=sum_(j<J) W_j. By (2),(5),(6),

    ||W-W^[J]||_2 <= sqrt(B_J).                       (9)

For the exact two-channel T28 lift on R into H direct-sum H, define
Y_J(s)=s((W^[J])^+,0), M_J(s)=s(0,(W^[J])^-), with nonnegative
positive and negative parts. The projection onto the first H is
fixed, and the bounded signed observer L(y,m)=y-m recovers the
whole vector coordinatewise. The limit Y,M uses W. For any real
u,v, (u^+-v^+)^2+(u^--v^-)^2 <= (u-v)^2, so

    ||Y-Y_J||^2 + ||M-M_J||^2 <= B_J.                 (10)

Both Cauchy tails are <=2 sqrt(B_J) using triangle inequality;
the recovered identity is the common integer label, holonomy zero,
corrections zero, and Smriti memories are the actual differences.
sqrt(B_J)=O((J+1)2^(-J/2)) is summable. T28 §5 therefore supplies
norm completion of these scalar lifts and their cut forms.
Their arithmetic recovery is exact via L. For J>=2 the n=6 positive
coordinate is already fully present, namely log 6/6, yielding
recognized floor R_J>= (log 6/6)^2 on the one-dimensional core.
This is a completion on the declared atomic carrier. No finite-rank
Weil observer, source positivity or support loss through normalization
is asserted; T54's distinct product theorem is not identified with it.
The local estimates prove its summability analogue here.

## SAC-T6. Why the actual scalar ATC gate is not yet closed

The actual ATC F(t)=sum_(d<=exp(t)) I(d)/d is a cumulative
observer on the topology atoms rather than the atomic transport
W=-I log/n. Nevertheless for n>=2 one can recover I(n)/n
exactly as -W(n)/log n. A finite scalar block [X,2X) is

    S_X=sum_(X<=n<2X) I(n)/n
       = -sum_(X<=n<2X) W(n)/log n.                  (11)

For integer X>=2 the observer vector in unweighted H has squared
norm sum_(X<=n<2X) 1/log(n)^2 >= X/log(2X)^2.
The norm is unbounded. Cauchy-Schwarz with
||W_(n>=X)||=O(log X/sqrt X) therefore supplies only an O(1)
bound for the signed block, not O(X^(-1/2+epsilon)).
The loss cannot be dismissed as a removable normalization of W.

This phenomenon persists for any power-weighted squared norm
||f||_beta^2=sum n^beta |f(n)|^2. For 0<=beta<1 the proof of
(5) works with the squared envelope sum n^(beta-2)log^2 n,
giving O_beta((J+1)^2 2^(-(1-beta)J)), whereas the block observer's
dual norm is at least (2X)^(-beta/2)*sqrt(X)/log(2X).
The combined available orders again allow O(1). There is no
fixed beta>=1 giving actual source membership: on each large
dyadic interval [X,2X), at least X/8 integers are squarefree.
Indeed nonsquarefree integers are covered by multiples of k^2,
2<=k<=sqrt(2X); their number is at most
X sum_(k>=2) 1/k^2 + sqrt(2X) <= 3X/4+sqrt(2X).
The last sum is bounded by 1/4+integral_2^infty t^-2 dt=3/4.
For sufficiently large X this proves the stated density.
Consequently the source norm on that interval at beta=1 is
at least (X/8)*(log X)^2/(2X)=(log X)^2/16; for beta>1
the lower bound is larger. Thus the true signed source is
not in the critical weighted atom carrier even under RH.

### Spectral consequence: quadratic-mean transport up to, but not across, the critical weight

The atomic bound also has an exact spectral interpretation without
asserting pointwise holomorphic continuation. For 0<=sigma<1/2 let
a_{J,N}(v)=sum_(n<=N) (W(n)-W^[J](n)) n^sigma exp(-iv log n).
For finite polynomials elementary integration gives

    lim_(T->infty) (1/(2T)) integral_(-T)^T |a_{J,N}(v)|^2 dv
      = sum_(n<=N) n^(2sigma) |W(n)-W^[J](n)|^2.

Off-diagonal terms vanish since their average is
sin(T log(m/n))/(T log(m/n)) -> 0 for distinct positive integers.
The same calculation gives the exact inner product for two finite
polynomials. With beta=2sigma, (5)'s weighted proof therefore gives
a well-defined limit of these polynomials in the quadratic-mean
completion (completion modulo zero mean-square norm), and

    ||a_J||_mean^2 = O_sigma((J+1)^2 2^(-(1-2sigma)J)).

At sigma=1/2 the actual full-source polys are not Cauchy in that
norm, by the squarefree lower bound above. For Re w>0, the
unweighted absolutely convergent Dirichlet series of W is
(-1/zeta(1+w))'=zeta'(1+w)/zeta(1+w)^2, by termwise
differentiation of the reciprocal Euler series. At negative
Re w the mean-square limit just constructed is a completion
of polys, not established to be a value of the meromorphic
function at each height. In particular isolated poles are not
ruled out by this norm. This explicates exactly why the
apparently critical square-energy exponent in (5) cannot be
promoted to the pointwise holomorphic gate.

### Actual cumulative scale bound obtainable without RH (classical input)

The classical Vinogradov–Korobov Mertens estimate, already stronger
than the all-log input of ATC-T3, is
J(x)=sum_(n<=x) I(n)=O(x exp[-c H(log x)]), where
H(t)=t^(3/5)/(log t)^(1/5) for sufficiently large t.
See [Explicit Mertens estimates, Fields Institute](https://www.fieldsinstitute.ca/talks/Explicit-Mertens-estimates),
and [Kühn, Robles and Roy, pp. 1–2, Ivić §12](https://webpages.charlotte.edu/aroy15/image/krr-class.pdf#page=2).
Using the exact ATC-T3/T2 tail identities gives, for some c'>0,

    F(t)=O(exp[-c' H(t)]),
    R(t)=O(exp[-c' H(t)]),
    sup_(0<=h<=1)|R(t)-R(t+h)|=O(exp[-c' H(t)]).      (12)

For proof, H increases eventually and outgrows every constant
times log t. For each fixed nonnegative integer k,
integral_t^infty u^k exp[-c H(u)]du is at most
exp[-(c/2)H(t)] times integral_(t0)^infty
u^k exp[-(c/2)H(u)]du, whose latter factor is finite.
Apply first to the partial summation formula for F and then
to the weighted tail (ATC equation (6)); decrease c' if necessary.
Subtract R at the two cuts, uniformly for h in [0,1].
This is an unconditional actual cumulative signed block estimate,
but it imports a classical analytic theorem, is subexponential
in t, and is not a newly derived square-root-power estimate.
It does not supply ATC-T5.

This is a direct obstruction to a power-weighted Hilbert
completion argument for the *cumulative* observable. It is
not an impossibility theorem for signed prime cancellation.
Our proven weighted Gram bound is for integer-labelled atom
fields, not R(t)R(t+log 2), not the original CEM aggregate W_n,
and not the SSC-T4 scalar w_j. The exact cumulative ATC weighted
tail in ATC-T5 or the scalar SSC correlation remains the gate.
A new argument must retain coherent signs across DISTINCT output
integer labels (not just coincident labels in a Gram).

## SAC-T7. Exact finite controls and ledger

The replay computes I by divisor-incidence recurrence and Lambda
independently by prime-power enumeration. It checks (2), both
pointwise sign classifications, the finite overlap formula (4)
with actual cutoff, curvature identity (8) with symbolic log
polynomials, and the coordinatewise signed/absolute envelope.
It compares each symbolic dyadic correlation to an independently
summed direct divisor-pair Gram. For finite tail bounds it uses
the integer dyadic log majorants and the explicit geometric
remainder. It checks separate positive/negative actual witnesses
and sign/orientation / omitted-power mutations.
The infinite proofs above do not depend on finite verification.

As a mechanism control, the proof of (5) only uses |I|<=1, so
the same tail bound holds when I is replaced by |I|; its
squarefree cumulative sum diverges (density proof in T6).
The control has no arithmetic index convolution (2), and is
not an RH counterexample. It demonstrates why a bound relying
only on the absolute envelope cannot close the cumulative gate.

Replay: python -B verify_prime_scale_atomic_curvature.py --check.

Closed: actual signed multiplicative overlap, scale-resolved
atomic curvature, exponential aggregate tail, scalar-lift
recognition completion, exact recovery on H, and explicit
critical-weight observer obstruction. Open: true cumulative
signed power-scale cancellation and SCI complementary residue
zero. No RH claim, no new zero verification and no assumption
of square-root cancellation or spectral positivity.
