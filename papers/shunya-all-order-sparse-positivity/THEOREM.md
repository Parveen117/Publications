# SASP-1–8 — Śūnya all-order sparse positivity: exact negative memory, growth and edge cancellation

31 December 2026 IST. Additive continuation of [SUCI-1–8, PR #422,
exact head 2e4a16ba93c3d11a45d245bc48567d2d0dbeee88](https://github.com/Monty-Dabas/Publications/blob/2e4a16ba93c3d11a45d245bc48567d2d0dbeee88/papers/shunya-universal-cut-identity/THEOREM.md).
The actual all-order positivity theorem and RH remain open.
No new foundational assumption.

**Results.** A source-faithful sparse Bernstein deck obeys exact
stochastic deletion and a nonnegative complementary *negative-mass*
ledger. Its total variation has an exact limiting exponential growth
factor, the supremum of the actual atom's ellipse stretch. At n=1 this
factor is precisely the hyperbolic cosine of the maximum inherited
Lambda radial strain. Thus every off-line zero would force exponential
negative memory, irrespective of possible cancellations in individual
coefficients. An unconditional high-difference-order positivity
region and a sharp fixed-row asymptotic follow from the actual
Riemann zero count; together with SUCI's deep-moment wedge these
localize the possible missing signs to a genuinely joint limit.
A fresh actual prime–Gamma calculation extends the interval deck
to 32 coefficients and certifies 857 sparse signs. The uniform
subexponential bound itself is not proved.

## 0. Frozen source

Use [SUCI](../shunya-universal-cut-identity/THEOREM.md) for the
actual no-cancellation sparse power layer, marked anchor invariance
and sparse tail Hausdorff criterion; [LTN](../lambda-tower-necessity/THEOREM.md)
for the canonical scalar germ and the actual reciprocal wave;
[ILC](../native-infinite-layer-cut/THEOREM.md) for the original
prime–Gamma derivative adapter and binomial records; [SMIN](../shunya-maximum-information-necessity/THEOREM.md)
for the actual prime-energy growth criterion. All frozen source
weights, marks and multiplicities retained. This work adds
the total variation growth and complementary sign-loss ledger
for the sparse binomial records, not a new definition of the
original binomial transform.

At fixed admitted a=b²>=3249/4 and n>=1, use
u=a/(a+mu), mu=(gamma-i delta)^2, q_a=q(a)>0,
v=u^n, eta_v=M_v v/(a q_a) (grouped power-fibre
multiplicity M_v). Then sum |eta_v|<=2 and v!=0, |v|<1;
distinct v accumulate only at zero. The actual scalar sequence

    b_j=c_(n(j+1)-1)(a)=sum_v eta_v v^j

is real by conjugate symmetry. An alias-free n means power
recovery as in SUCI-4. When examining high difference-order
positivity below, a *narrow* layer additionally has |arg v|<1/2
for every atom. SUCI adaptive anchors a>=max(3249/4,n²+1/4)
guarantee this; at the original anchor the inherited height
T=3e12 also guarantees it for n<=T/2. These are proved
properties of those choices, not positivity premises.
All sums over actual zeros use multiplicities. No new zero
verification or signed-source positivity is introduced.

## SASP-1. Exact sparse Bernstein deletion and negative-memory ledger

For degree N>=0 let

    b_(N,k)=binom(N,k) sum_(j=0)^(N-k) (-1)^j binom(N-k,j)b_(k+j)
           =sum_v eta_v binom(N,k) v^k(1-v)^(N-k),
              0<=k<=N.

These are real numbers and sum_k b_(N,k)=b_0 by the binomial
theorem. At fixed power layer b_0 need not be assumed positive
for the following identities. Let

    V_N=sum_k |b_(N,k)|,
    L_N=sum_k max(-b_(N,k),0)=(V_N-b_0)/2.

Exact deletion of one Bernoulli label, algebraically valid for
complex atoms as well, gives

    b_(N,k)=alpha_k b_(N+1,k)+beta_k b_(N+1,k+1),
    alpha_k=(N+1-k)/(N+1), beta_k=(k+1)/(N+1).           (1)

This follows by adding the two binomial terms with factor
(1-v)+v=1. Each column of the deletion map sums to one
(including endpoint columns) and every entry is nonnegative.
Consequently V_N<=V_(N+1), L_N<=L_(N+1). More precisely,

    V_(N+1)-V_N=sum_(k=0)^N (|A_k|+|B_k|-|A_k+B_k|)
                =2 sum_(k=0)^N min(|A_k|,|B_k|) 1_(A_k B_k<0),

where A_k=alpha_k b_(N+1,k), B_k=beta_k b_(N+1,k+1).

This is an exact nonnegative complementary cancellation ledger,
not a claim that each signed coefficient is positive. L_N grows
by the cancellation cost on deletion. If every deck is
nonnegative then L_N=0; conversely L_N=0 forces positivity of
that whole degree. The original SUCI rectangle j,r>=0 is
exactly the union of these degree decks N=j+r. The identity
also holds after any fixed tail shift J by replacing eta_v
with eta_v v^J, with no lost nonzero atom. No claim of a
stochastic process with positive actual probabilities unless
the signs are proved.

## SASP-2. Exact limiting total-variation growth, not just a limsup

Define the actual ellipse stretch

    K= sup_v (|v|+|1-v|) >=1.

Triangle inequality gives V_N<=2 K^N. If K=1, all v are on
[0,1] (equality in the triangle inequality), hence 0<v<1
and all eta_v positive. Then V_N=b_0>0 exactly.

Suppose K>1. The maximum is attained at a finite nonempty set
because v->0 and |v|+|1-v|->1. Choose v_* attaining K and
choose zeta on the unit circle aligning zeta v_* with 1-v_*,
so |1-v_*+zeta v_*|=K. Necessarily zeta!=1. Define

    p_N(zeta)=sum_(k=0)^N b_(N,k) zeta^k
             =sum_v eta_v lambda_v^N,
    lambda_v=1-v+zeta v.

All lambda_v distinct because zeta!=1; they accumulate only
at 1. Their largest modulus is K. The exact generating germ,
also computed from the actual sparse prime–Gamma layers, is

    sum_(N>=0) p_N(zeta) t^N
      = (1-t)^(-1) B_(a,n)((zeta-1)t/(1-t)),           (2)

where B_(a,n)(z)=sum b_j z^j is SUCI's no-cancellation
meromorphic source. Equivalently it is
sum_v eta_v/(1-t lambda_v). The finitely many top lambda
yield genuine distinct poles of modulus 1/K, not cancelled.
The triangle bound and Cauchy–Hadamard already give
limsup V_N^(1/N)=K. We strengthen this to an actual limit:

Let lambda_1,...,lambda_h denote those at modulus K.
The rest have modulus at most K'<K (include accumulation
1). Let M be the h-by-h Vandermonde matrix
M_(j,i)=(lambda_i/K)^j, 0<=j<h. It is invertible.
The vector of top-mode contributions to
p_(N+j)(zeta)/K^(N+j), j=0,...,h-1, is
M times the vector eta_i(lambda_i/K)^N, whose Euclidean norm
is a strictly positive constant. Hence the maximum absolute
entry is bounded below by a fixed c>0. The residual vector
is O((K'/K)^N) by absolute summability. Eventually one of
N,...,N+h-1 has |p_(N+j)|>= (c/2) K^(N+j) >=(c/2)K^N.
Since |p_d|<=V_d and V_N nondecreasing by (1),
V_(N+h-1)>=(c/2)K^N. Reindexing proves for all sufficiently
large degrees V_N>=c'K^N. Therefore

    lim_(N->infinity) max(1,V_N)^(1/N)=K,               (3)
    if K>1, L_N has order K^N (positive constants).

This holds even if individual signed coefficients oscillate
or cancel and for every fixed tail shift J, since its weights
eta_v v^J remain nonzero. The same proof uses sum of their
absolute values <=2. If the layer is alias-free, K=1 iff
every original u is real positive iff RH. In that case V_N
is the constant positive b_0 and L_N=0. Consequently
a subexponential upper bound (even along one cofinal sequence)
for the actual V_N at one alias-free layer suffices for RH.
It is NOT supplied by the deletion identity. This gives a
single scalar growth criterion weaker in *form* than proving
every sign individually, with a precise lower rate if it fails.

## SASP-3. Exact bridge to Lambda radial strain and moving-anchor obstruction

At n=1, each actual v=u=a/(a+mu). Then

    K_mu=|u|+|1-u|=(a+|mu|)/|a+mu|,
    K_mu²=1+4a delta²/|a+mu|².

To verify: |mu|-Re mu=2 delta², so
(a+|mu|)²-|a+mu|²=4a delta².
Using LTN's signed reciprocal wave log-gain h_mu,
H=a+gamma²+delta²,

    tanh(h_mu)=2 sqrt(a) delta/H,
    cosh(h_mu)=H/sqrt(H²-4a delta²)=K_mu.

If R_a=sup exp(|h_mu|) is the exact LTN growth factor, then

    K=(R_a+R_a^(-1))/2,                               (4)

so the Bernstein negative-memory exponent is exactly log cosh
of the maximal absolute native radial mark. No equality of
signed and positive-norm carriers is inferred. Equations
(3)-(4) connect the actual prime–Gamma binomial deck directly
to Lambda layer strain, not an arbitrary ellipse model.

Using the inherited verified height T=3e12, any hypothetical
off-line zero has gamma>T and |a+mu|>=gamma² for a>=a0.
At a0=3249/4 this gives

    0<=K-1<=a0/(2 T^4)<(6*10^(-48)).

This is an upper bound on the new growth factor, not its
zero and not a numerical improvement of the frozen q or ell.
Even such a small positive rate distinguishes the infinite
problem; finite signs cannot resolve it.

Also for ANY a>=a0, |a+mu|>=a+gamma²-delta²>=a-1/4,
which gives K-1<=a/[2(a-1/4)^2]<=2/a.
Since the absolute source weight sum is <=2, the degree N
deck at a moving anchor a_N>=max(a0,N²) satisfies

    V_N(a_N)<=2 exp(2N/a_N),

unconditionally, even if RH were false. This bounded moving
anchor deck is NOT (3) at a fixed anchor. SUCI's exact marked
coordinate a(1/u-1) remains invariant and the inverse
transport cannot be silently declared uniformly bounded.
Thus normalizing Λ by runaway anchors is an explicit
adverse control for the proposed stability proof.

## SASP-4. Actual phase-localized generating polynomial: a narrow remaining arc

At n=1, expression (2) becomes directly the actual
prime–Gamma scalar germ

    sum_N p_N(zeta)t^N =
        q(a(1-zeta t)/(1-t))/[(1-t) q_a].             (5)

This is initially a germ; continuation is meromorphic, not
a bare Euler series through unknown zero poles.
For zeta=exp(i phi), -pi<=phi<=pi, direct expansion gives

    |1-u+zeta u|²-1 =
      -2(1-cos phi)(Re u-|u|²)-2 sin phi Im u,

where Re u-|u|²=a Re mu/|a+mu|²>0,
Im u=-a Im mu/|a+mu|². At phi!=0 an increase beyond one
requires |tan(phi/2)|<|Im mu|/Re mu and the appropriate
sign of sin phi Im u (at phi=pi there is no increase).
If the atom is on-line the modulus is strictly <1.
For hypothetical off-line atoms the inherited height gives
|arg mu|=2 arctan(|delta|/gamma)<1/T. Therefore an
increase can occur only for 0<|phi|<2/T. In particular
for every fixed 2/T<=|phi|<=pi and every degree N,

    |p_N(exp(i phi))|<=2,
    p_N(exp(i phi))->0 as N->infinity.

The limit follows by termwise decay and sum |eta|<=2.
At phi=0 the actual p_N(1)=b_0=1. The remaining arc is
tiny but nonempty: bounds only away from it cannot control
V_N, whose exact lower rate can use a phase within it.
This is an unconditional localization of the failed
prime–Gamma contour argument. No assertion that analyticity
of (5) across every t-singularity follows from safe
prime–Gamma arithmetic is made. That would eliminate
the poles whose absence is exactly the task.

## SASP-5. Actual high-order sparse positivity at fixed row (sharp asymptotic)

Fix a narrow layer n,a as specified above and any fixed
j>=0. Put m=j+1 and let r->infinity. From SUCI (7),

    D_(j,r) = (1/(a q_a)) sum_mu nu_mu v^m(1-v)^r.

The inherited Riemann–von Mangoldt count (used in NCR and
SJC) is N(Y)=Y/(2pi) log(Y/(2pi))-Y/(2pi)+O(log Y) over
positive heights with multiplicity. Let Y=sqrt(a) r^(1/(2n)),
L_Y=Y log Y/(2pi). For gamma=Y y with y in a compact
subinterval of (0,infinity), bounded |delta|<1/2 gives
uniformly r v -> y^(-2n) and r^m v^m -> y^(-2nm).
Also (1-v)^r -> exp(-y^(-2n)) by the logarithm expansion.
The scaled counting measures divided by L_Y converge on
compact intervals to dy by the zero count.

Here is a tail justification that does not assert RH.
For fixed a,n, |v| is comparable above and below to
gamma^(-2n) uniformly over actual heights (the smallest
height is positive, the finite head changes constants).
The narrow sector and |v|<1 give
|1-v|²<=1-(2cos(1/2)-1)|v|<=1-3|v|/4,
so |1-v|^r<=exp(-3r|v|/8).
Thus the rescaled summand is bounded in modulus by
C y^(-2nm) exp(-c y^(-2n)) for some c,C>0.
The count bound N(t)<=C t log(t+2) gives normalized mass
O(y) on [0,y] for y<=1, and O(y(1+log y)) for y>=1.
Summing over dyadic y shells gives uniformly vanishing
tails as y->0 or infinity: the small side is exponentially
damped and the large side summable since 2nm>=2.
This permits passage to the limit with the compact
convergence. Hence the exact asymptotic is

    D_(j,r) ~ [L_Y r^(-m)/(a q_a)] *
                 Gamma(m-1/(2n))/(2n).                (6)

The integral is obtained by z=y^(-2n):
int_0^infinity y^(-2nm)exp(-y^(-2n))dy =
Gamma(m-1/(2n))/(2n). It is strictly positive.
Thus at every fixed row j, ALL sufficiently large r
are positive unconditionally in a narrow layer, not merely
arithmetic positivity on a finite grid. The leading signal
comes from large heights irrespective of their unproved
locations: their relative phase tends to zero. It cannot
prove anything about finite or simultaneous intermediate
j,r at hypothetical off-line atoms.

## SASP-6. Unconditional joint high-order positivity wedge

The fixed-row limit extends to a nontrivial growing range.
For the same fixed narrow layer, any real beta with
0<beta<1/(2n+1) has the following property:
for all sufficiently large integer r and all integer
m=j+1 satisfying 1<=m<=r^beta,

    D_(j,r)>0.                                       (7)

Proof (uniform in this range). Pick alpha such that
1/(2n+1)<alpha<(1-beta)/(2n); this is possible by beta's
bound, and alpha>beta. Split actual atoms at gamma=r^alpha.
On the high side gamma>=r^alpha, for large r,
|v|<=C gamma^(-2n), |arg v|<=n/gamma (as in SUCI), and
|arg(1-v)|<=C |v|/gamma (since |v| small, Im v bounded by
|v| n/gamma, and Re(1-v)>=1/2). A continuous choice of
argument for the whole term gives

    |arg(v^m(1-v)^r)| <= C(m/gamma + r/gamma^(2n+1))
       <= C(r^(beta-alpha)+r^(1-(2n+1)alpha)) ->0.

Consequently all high-side terms have nonnegative real
part, and for sufficiently large r at least half their
modulus. There exists at least one actual zero in
[Y,2Y] with Y=sqrt(a) r^(1/(2n)), by Riemann–von Mangoldt,
and this interval lies entirely on the high side.
There |v| lies between c/r and C/r with c,C>0 fixed
and |1-v|^r>= (1-C/r)^r>=c'>0 eventually. Thus its
real contribution (multiplicity>=1) is at least
(c'/2)(c/r)^m. Its logarithmic scale is bounded below
by -O(r^beta log r), uniformly in m.

For the low side, comparison |v|>=c gamma^(-2n)
gives r|v|>=c r^(1-2n alpha). Narrow-sector damping
from SASP-5 bounds its total absolute contribution by

    sum_mu nu_mu |v| * exp(-c'' r^(1-2n alpha)),

since m>=1 and |v|<1. The sum is finite by LTN/SUCI.
The exponential exponent 1-2n alpha is strictly greater
than beta, so this absolute low-side error is eventually
smaller than the one stated high-side contribution,
uniformly in the claimed m range. The actual sum is real
by conjugation, and the high terms cannot cancel that
positive contribution. Divide by a q_a>0 to obtain (7).
No assumption on the location of high zeros beyond the
critical strip has entered this argument.

At original a0 with any fixed small narrow n, combine
(7) with SUCI-6's fixed-layer deep-moment wedge:
for sufficiently large j and r<=kappa j positivity holds;
for sufficiently large r and j+1<=r^beta positivity holds.
If RH is false, (3) forces negative mass at every
sufficiently high Bernstein degree. Any such negative
indices must eventually have BOTH j,r tending to infinity
and lie outside the two proved regions (r>kappa j
and j+1>r^beta for fixed admissible kappa,beta).
This is a genuine joint-scale restriction. It is not
an all-order covering: the intervening region includes
r of order j, where a hypothetical nonreal v can defeat
the positive real source. The beta and kappa bounds
are sufficient, not asserted sharp.

## SASP-7. Fresh prime–Gamma arithmetic at double derivative depth

Run the frozen native source adapter
[papers/native-infinite-layer-cut/source_layers.cjs](../native-infinite-layer-cut/source_layers.cjs)
at original s=29 and degree 31 (its supported maximum),
without changing any source module. ILC's
[SOURCE_EVALUATION](../native-infinite-layer-cut/SOURCE_EVALUATION.md)
proves the complete source formula and all omitted-prime,
Euler–Maclaurin and outward interval tail bounds; the same
implemented degree range and identities apply through
degree 31. The computation retains 564 primes through 4093,
all powers via exact Eulerian polynomials, and the full
signed omitted-prime bounds, as well as the Gamma and
elementary factors. No spectral assumption is used to
generate the Taylor coefficients. The fresh outward
110-place native rational interval calculation is recorded
in ACTUAL_MOMENTS.json. Its 32 c_j include 16 beyond the
previous SUCI deck. The Python verifier compares each
overlapping old/new interval (and q0) and performs direct
outward interval summation for every available
n(j+r+1)-1<=31. There are 857 sparse signs, ALL strictly
positive, of which 637 are additional to the previous
220 sparse tests (the earlier 220 are also replayed).
For each available degree N in each sparse layer it
additionally checks the interval-enclosed deck's total and
deletion compatibility, not guessed midpoint signs.
These are fresh finite arithmetic coefficients and
sign checks, not a new zero verification. Python can
optionally rerun the native exact source engine and
compare all interval endpoints with the saved deck.
Proofs of (3),(6),(7) are analytic, not extrapolated
from this finite deck.

## SASP-8. Scope, adverse controls and exact remaining theorem

A finite real-line layer has constant Bernstein mass,
while a conjugate nonreal rational pair plus a positive
atom eventually exhibits increasing negative mass.
The independent finite controls check deletion, phase
polynomial identity, no-cancellation and ellipse/radial
conversion, synthetic joint growth and moving-anchor
suppression of normalized stretch. Such models are not
actual Riemann zeros. The exact actual zero pole and
prime-energy criteria remain those of SUCI and SMIN.
Every reported finite interval sign is a certified
outward-bound sign, not a floating-point guess.

**Open**: actual V_N=exp(o(N)) (or an equivalent effective
subexponential upper bound along one cofinal fixed-anchor
sequence) at one alias-free sparse layer, or positivity
of the remaining genuinely joint indices. None of the
unconditional results (1),(5)–(7) yields this bound. If
established, (3),(4), SUCI and the frozen RRG gates give
signed radial residue exactly zero, q=0, ell=0 and RH.
There is no new claim of a sharper numerical bound on
the actual Hardy gap or a solution of RH. No prior
proofs/certificates rewritten.

Finite exact Python replay: python3 -B verify.py --check;
python3 -OB verify.py --check. Optional --fresh-source
recomputes the native source interval deck before checking.
Independent proof review and independent replay pending.
