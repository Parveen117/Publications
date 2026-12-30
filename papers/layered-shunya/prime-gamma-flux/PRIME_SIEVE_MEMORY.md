# PSM-T1–7 — Exact prime-sieve memory, scale correlation and signed repair

29 December 2026 IST. Follow-on to TDC [PR #390, 2630e3ea1d64cf43387e947304ccff885ec4410b](https://github.com/Parveen117/Publications/blob/2630e3ea1d64cf43387e947304ccff885ec4410b/papers/layered-shunya/prime-gamma-flux/TWO_PATH_DIRECTIONAL_CURVATURE.md),
TPR-T6/T7 [#388, 784b42de999ead88e5b6a60c2f001ad4890a25f7](https://github.com/Parveen117/Publications/blob/784b42de999ead88e5b6a60c2f001ad4890a25f7/papers/layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md),
ATC/SAC and DIF [#389, a081b678d2ced9534e31c829b3fa6a0611def342](https://github.com/Parveen117/Publications/blob/a081b678d2ced9534e31c829b3fa6a0611def342/papers/directional-information-flatness/THEOREM.md).
We test a different prime-selected refinement, retaining all signed
topology events. No assumption of square-root cancellation, RH, or Weil
positivity. Uniform periodic residue statistics and the actual critical
recognition norm are kept distinct.

## T1. Prime-selected finite source and exact complete-cut covariance

For integer y>=2 let P_y=product_(p<=y) p, k_y=pi(y),
r_y=product_(p<=y)(1-1/p), and
A_y(m)=#{1<=n<=m : gcd(n,P_y)=1}. Define the exact integer path

    G_y(m)=A_y(m)-r_y m
          = sum_(d|P_y,d>1) (-mu(d)/d) b_d(m).         (1)

Inclusion-exclusion proves A_y(m)=sum_(d|P_y)mu(d) floor(m/d);
expanding b_d=m-d floor(m/d) proves (1). Thus G_y belongs to the
actual TPR finite path module V, with coefficients summing to 1-r_y.
Its P_y-periodicity follows from (1) or A_y(m+P_y)=A_y(m)+phi(P_y).
It is not the actual cumulative F(t) of ATC.

For any integer q>=2, take the exact uniform average over a full
common period; set g=gcd(P_y,q). TPR-T7's CRT law gives

    mean(G_y)=r_y/2,
    Cov(G_y,b_q)=r_y [1-mu(g)g]/12.                   (2)

Indeed sum c_d d=1, sum c_d=1-r_y, so the mean is r_y/2.
For covariance,
sum_(d|P_y) mu(d) gcd(d,q)^2/d
=product_(p<=y)(1-gcd(p,q)^2/p)=r_y mu(g)g.
The d=1 term vanishes after subtracting 1.
This is exact complete-residue arithmetic, not stochastic prime
independence. An actual new prime q>y has zero covariance with
the old centered path. A composite containing old primes has the
explicit orientation term; dropping it changes the source.

## T2. Exact scale-to-scale source correlation and martingale memory

For z>=y, let the uniform residue m mod P_z restrict to m mod P_y.
For d|P_z factor d=g h with g|P_y and h|P_z/P_y. Conditional on
m mod P_y, CRT gives

    E[b_d-(d-1)/2 | m mod P_y]=b_g-(g-1)/2

(with b_1=0). Indeed the h possible residues mod d with fixed
residue mod g are a+g j, j=0,...,h-1, with equal weights.
Inserting this into (1) and summing the extra Möbius weights gives

    E[G_z | m mod P_y]=(r_z/r_y) G_y.                 (3)

The equality also retains the means r_z/2 and r_y/2.
From (2), or the Jordan divisor decomposition,

    Var(G_y)=r_y(2^k_y-r_y)/12,
    Cov(G_y,G_z)=r_z(2^k_y-r_y)/12,
    Corr(G_y,G_z)^2
        = (r_z/r_y)(2^k_y-r_y)/(2^k_z-r_z)
        <= 2^(-(k_z-k_y)).                           (4)

For example compute the variance by expanding (2) against the
coefficients of (1): sum_(d|P_y)mu(d)^2=2^k_y,
sum_(d|P_y)mu(d)/d=r_y. The covariance follows by (3).
The last inequality follows from r_z<=r_y and k_z>=k_y.
This proves an unconditional exponential normalized scale-correlation
bound in the NUMBER OF ADDED PRIMES on the complete-period carrier.
It is not an exponential cumulative ATC bound or a critical-norm bound.

The probability space is the inverse limit of finite CRT residues
(equivalently product of uniform p-residue spaces). The explicit
normalized memory H_y=G_y/r_y has constant mean 1/2 and is a martingale
by (3), but its variance (2^k_y/r_y-1)/12 diverges. Hence this exact
recognition/transport is not L²-bounded and does not complete in L².
No zero conclusion is allowed from normalized correlation decay alone.
This is an actual arithmetic instance of TDC's distinction between
flattening a comparison response and eliminating retained memory.

## T3. Exact signed correction over arbitrary finite multiplicative shell

To retain the first y cells, take finite corrections c_q supported
q>y, with total sum c_q=r_y, and let K=G_y+sum c_q b_q.
Then for every integer m>=1,

    K(m)=A_y(m)-sum_(q>y) q c_q floor(m/q).           (5)

In particular K(m)=1 for m<=y. Fix integer M with y<M<y².
In that region a positive integer coprime to P_y, other than 1,
is necessarily a prime greater than y. Thus A_y(m)-1=pi(m)-pi(y)
for m<=M. The condition K(m)=1 for all m<=M forces, uniquely,

    q c_q = sum_(p|q, p prime>y) mu(q/p)
    c_(p k)=mu(k)/(p k),     y<p<=M, 1<=k<=M/p,       (6)

with c_q=0 on other y<q<=M. Proof by subtracting consecutive
integer readings in (5): the divisor sum of q c_q must equal the
indicator of primes >y. Möbius inversion gives (6); q<y² means
at most one such prime can divide q. Conversely the same finite
divisor identity proves exact prefix equality. All terms may be
computed without enumerating the enormous primorial support.

The remaining coefficient mass is r_y-S where
S=sum_(y<q<=M)c_q. Place it at q=M+1. This gives a finite actual
arithmetic path in V which equals 1 on the whole real prefix
[1,M+1), with no source deletion. Define
N_prefix=sum_(y<q<=M) max(-c_q,0). Among ALL finite corrections
with this prescribed support region and exact prefix, the least
negative coefficient mass is exactly

    N_min(y,M)=N_prefix+max(0,S-r_y).                  (7)

Indeed the prefix coefficients are forced and all later coefficients
must sum to r_y-S, requiring at least max(0,S-r_y) negative mass.
One anchor attains the lower bound. This is minimum intervention in
total negative COEFFICIENT mass, not a minimization of critical energy.

In particular for M=2y and y>2, only k=1 contributes, so all forced
new coefficients are 1/p, y<p<=2y. Equation (7) then is
max(0,sum_(y<p<=2y)1/p-r_y). The sign of the complementary anchor
is not arbitrary; it is forced by the actual arithmetic prefix.

## T4. Unconditional first-shell negative memory and its scale law

The only analytic inputs here are the classical prime number theorem
and Mertens product theorem r_y ~ exp(-gamma)/log y. For the latter,
see Lichtman, Mertens' prime product formula, dissected, INTEGERS 21A
(2021), Theorem 1.1:
https://math.colgate.edu/~integers/graham17/graham17.pdf#page=1 .
By partial summation of pi(x)~x/log x, for fixed C>=1,
log y sum_(y<p<=C y)1/p -> log C.
For fixed integer L>=2 and M=L y (y>L), (6) therefore gives

    log y N_min(y,L y) ->
        sum_(2<=k<=L,mu(k)=-1) log(L/k)/k
        + max(0,sum_(1<=k<=L) mu(k)log(L/k)/k - exp(-gamma)).   (8)

For L=2 this equals log 2-exp(-gamma)>0 (approximately 0.1317).
Thus even the first doubling shell demands a negative correction
for all sufficiently large y, irrespective of RH. This does not say
every optimal global recognition approximant must have the same
coefficients; it is a theorem for the actual primorial prefix path.

Additionally, in the iterated limit y->infinity then L->infinity,
the leading term in (8) is (3/(2*pi²)) log² L. Proof: the squarefree
count is (6/pi²)x+O(sqrt x) by sum_(d²|n)mu(d); the elementary
unconditional Mertens sum o(x) follows from the classical PNT.
Half their difference counts mu=-1, hence has density 3/pi².
Partial summation gives sum_(k<=L,mu=-1)1/k ~ (3/pi²)log L;
integrating this with dL/L gives (3/(2*pi²))log² L.
The signed sum in the max tends to 1 by ATC-T3:
sum_(k<=L)mu(k)log(L/k)/k = -integral_0^log L F(t)dt ->1.
The limits are iterated, not a uniform estimate for L growing with y.

## T5. Actual critical-norm obstruction for nonnegative repairs

Now return to the TPR/TDC norm
E=||1-K||²=sum_(m>=1)|K(m)-1|²/[m(m+1)].
For arbitrary finite signed correction as in T3 let
N_- = sum max(-c_q,0), so total positive mass is r_y+N_-.
Since q floor(m/q)<=m and all negative c_q yield the opposite
contribution, (5) proves

    K(m)-1 >= pi(m)-pi(y)-m(r_y+N_-), for y<m<y².

For any integers y<L<=U<y², this gives the exact bound

    E >= [pi(L)-pi(y)-U(r_y+N_-)]_+²
                         (1/L-1/(U+1)).              (9)

This is a lower bound in the REAL critical norm, from the whole
chosen integer-cell window, irrespective of how far the correction
extends or how the later coefficients are chosen. It is not a
periodic average. For L=8y,U=9y the PNT and Mertens product give,
for ALL nonnegative repairs (N_-=0),

    liminf_(y->infty) (log y)^2 E/y
          >= (7-9 exp(-gamma))²/72 >0.                (10)

Thus the true critical norm diverges with this positive-only
prime-sieve correction rule, even though normalized full-period
correlations decay by (4). This rules out positive-only closure on
the actual prime primitive, not RH itself.

More generally for ANY family of such signed repairs with E=O(1),
take L=floor(t y), U=floor((t+1)y) at fixed t>1, and rearrange (9).
The term sqrt(E/(1/L-1/(U+1)))/(U) is O_t(y^-1/2).
After multiplying by log y, the prime count and product yield
liminf log y N_- >= (t-1)/(t+1)-exp(-gamma).
Let t->infinity AFTER y->infinity. Thus the unconditional necessity

    liminf log y N_- >= 1-exp(-gamma)                  (11)

holds for bounded critical norm. No square-root cancellation is
used. In particular any proposed prime-sieve exact-zero construction
must budget actual signed memory; small local response magnitudes
or the invariant mean (3) cannot eliminate this requirement.

## T6. Exact native recognition and remaining cancellation target

The explicit signed shell construction (6)-(7) eliminates the
actual prime-onset residual exactly at EVERY cut of the requested
multiplicative shell. It unconditionally provides a candidate K
on the SAME source module V, so TDC-T5 yields
d²<=||1-K||². But exact finite prefix agreement, complete-period
decorrelation (4), and minimal coefficient adjustment (7) do not
establish ||1-K||²->0 as a cofinal family. In particular (9) is
a lower obstruction, not a bound on the omitted signed tail.
The next arithmetic target is a signed tail repair controlling the
critical norm while preserving all forced coefficients (6), rather
than a positive-only contraction or an average-flatness argument.
No upper asymptotic prime correlation bound in the ATC cumulative
observer is claimed. Zero of the common TDC spectral atom and RH
remain open.

## T7. Exact certificates

The standard-library replay checks sieve source counts, independent
divisor inversion, complete-period CRT conditional memory and
covariance (including genuine new prime and composite controls),
exact shell coefficients and the minimum negative mass, and actual
rational critical-norm lower bounds (9). It avoids enumerating
large primorial periods by using exact coprimality and local
divisor sums. The asymptotic inequalities are the written proofs
using classical PNT/Mertens, not deductions from the finite run.

Replay: python -B verify_prime_sieve_memory.py --check.
