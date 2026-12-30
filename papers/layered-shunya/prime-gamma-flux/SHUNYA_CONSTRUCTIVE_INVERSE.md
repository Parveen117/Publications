# SCI-T1–8 — Śūnya-preserving constructive inverse and complementary recovery of the actual Euler source

29 December 2026 IST. Continuation of CIC PR #382 exact head
71fe3baa261cd4fee5cddd54250ae5bbc456047a. Objective: an actual
constructive, increasing-depth, finite-precision inverse mechanism
that preserves the original source and its complementary information.
We derive an explicit polynomial recognition-correction iteration
with unconditional strong convergence of the recovered output,
an exact positive complementary ledger, explicit precision schedules,
and an actual inverse-cost lower bound from a verified line zero.
The limiting complementary channel is identified exactly, but its
vanishing is NOT proved. Thus infinite-depth recovery of the
optimal output and of the complete two-channel decomposition is
proved, not exact one-channel inversion or RH.

## 0. Source, prior memory and metric

Use [CIC](CRITICAL_LINE_INFORMATION_CONSERVATION.md),
[PGS](PRIME_GAMMA_DIRECTED_STRAIN.md), [FSO](FIXED_ORIGIN_SHUNYA_METRIC.md),
[PML](PRIME_MASS_LOCAL_GENERATOR.md), [RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md),
[SIF](SHUNYA_INFORMATION_FLATNESS.md) and the pinned SSFT complementary
memory theorem in FSO. The original signed Euler/Lambda source
and EMK carrier are unchanged. The positive comparison introduced
below is the critical-line Hardy norm of CIC, not a replacement
for the signed source pairing.

CIC uses s=1/(1-z), z=(s-1)/s, f(z)=G(s)=(s-1)zeta(s)/s².
It is the actual pole-removed Euler source, f(0)=1, ||f||_infty<=4,
with exact source kernel g(y)=1-{exp(y)}+integral_0^y{exp(t)}dt
and actual Gram coefficients c_j. The factorization from PGS/CIC is

    f=J_in O,  O(0)=exp(B), J_in(0)=exp(-B)>0,
    B=B(1/2),

where J_in is the inner Blaschke factor and O is outer, with
no singular inner factor. This is a theorem about the actual
source, not an admission that J_in is constant. The integrated
directed strain B(b) is PGS's retained zero sum; its vanishing
at one positive anchor forces RH and H=0.
CIC gives B<0.75e-12 from the prior thin-seam bound. Its actual
archive pin is
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.
The verified height/count and known line zero inputs are inherited.

## SCI-T1. Actual source residual and explicit recognition corrections

In the real-coefficient subspace of H² on the disk write

    u=1-f,   A_N q = f sum_(i=1)^N q_i z^i,
    T_N=(c_|i-j|)_(1<=i,j<=N),   b_N=(-c_i)_(i=1)^N.

The complex Hilbert version is identical with conjugate pairing.
A_N maps finite coefficients into the zero-constant subspace.
CIC-T3 gives T_N=A_N^* A_N (strictly positive definite)
and b_N=A_N^*u, since z^i f has zero constant coefficient.
We have ||A_N||<=4, 0<T_N<=16 I, ||u||²=||f||²-1<=15,
||b_N||<=4 sqrt(15)<16. Let tau=1/16 and start q^(0)=0.
At fixed degree N define the exact iteration

    r_j=u-A_N q^(j)=1-f p_(N,j),
    p_(N,j)=1+sum_i q_i^(j) z^i,
    q^(j+1)=q^(j)+tau A_N^* r_j
           =q^(j)+tau(b_N-T_N q^(j)).             (1)

All finite data in (1) come from the actual Gram coefficients
of CIC; no spectral positions of unknown zeros enter the
update. The constant p_(N,j)(0)=1 is exactly preserved.
In particular the original scalar source mass f(0)=1 is
never removed or renormalized. This is a constructive
recognition correction in a declared analytic comparison
space, not a physical evolution or a new axiom that an
inverse can reach zero error.

At fixed finite N, I-tau T_N is a positive contraction with
norm strictly below one by finite strict positivity. Hence
q^(j) tends to T_N^-1 b_N and the trial converges to the
unique finite inverse-energy minimum of CIC. The actual
Euler Gram is sufficient for this finite inversion.

## SCI-T2. Exact complementary energy and source retention

Define the two effects on the output comparison carrier

    K_N=tau A_N A_N^*,   G_N=I-K_N.

They are commuting positive contractions and K_N+G_N=I.
By (1), r_(j+1)=G_N r_j. Thus the exact complementary
ledger is

    u=r_k+sum_(j=0)^(k-1) K_N r_j,                (2)
    Delta q_j=tau A_N^* r_j,
    K_N r_j=A_N Delta q_j.

Each correction's original coefficients are retained,
and the unreleased component r_k is kept. The signed
source is not quotient out; it is still the input f.
The quadratic source-information accounting is exact:

    ||r_j||²=||r_(j+1)||²+||K_N r_j||²
                               +2 <r_j,K_N G_N r_j>.

The last term is real nonnegative since K_N G_N>=0.
Summing yields

    ||r_k||²+sum_(j<k)(||K_N r_j||²
                     +2 <r_j,K_NG_N r_j>)=||u||². (3)

In particular the released corrections have square-summable
energy; the cross channel cannot be silently omitted,
nor does this prove absolute l¹ summability of the norm
of all corrections uniformly across increasing N.
The SSFT/FSO complement principle is realized by (2)–(3)
in the analytic inverse problem. K_N is the new positive
finite-rank recognition effect; it is NOT identified
with the native complex EMK curvature factor Kc=4v, and
no change to the native curvature theorems is made.
Their preservation of the underlying full source and
distinction between signed/positive information are
essential to the interpretation.

## SCI-T3. Constructive diagonal infinite-depth convergence, no inner-factor oracle

Let J_N(q)=||u-A_N q||². For any trial v of degree <=N
and q_j from (1), write g_j=A_N^*r_j.
The exact quadratic expansion yields

    J_N(q_(j+1)) <= J_N(q_j)-tau ||g_j||²,

since tau||A_N||²<=1. Also
J_N(q_j)-J_N(v)<=2 Re<g_j,v-q_j>. Expanding
||q_j-v||²-||q_(j+1)-v||² gives

    J_N(q_(j+1))-J_N(v)
      <= [||q_j-v||²-||q_(j+1)-v||²]/tau.

Sum j=0,...,k-1 and use monotonicity from the first
inequality. Thus the actual constructive bound is

    J_N(q^(k)) <= J_N(v)+16||v||²/k.              (4)

Here v is a coefficient vector of a *fixed* analytic
polynomial trial, not an asserted unknown infinite inverse.
This is a polynomial iteration cost for matching a given
finite reference trial to prescribed excess energy.
It supplies no rate to an unproved zero optimum.

For increasing depth N take exactly k=N corrections,
q_N=q^(N) at this degree. Every fixed polynomial trial
v is eventually included. As N->infty, (4) proves that
J_N(q_N) tends to the infimum over all finite polynomial
trials, without choosing an unknown optimal degree or
accessing J_in or O in the algorithm. Let R be the closed
range generated by all z^j f for j>=1. By inner/outer
factorization, R=z J_in H²: the outer proof in CIC-T2
constructs polynomial multiples of O approaching its
nonzero center, so their shifts span a dense set of
H². Multiplication by the inner J_in is an isometry.
Decompose u=P_R u+r_* with r_* perpendicular to R;
Pythagoras gives

    ||u-A_N q_N||² = ||r_*||²+||P_R u-A_N q_N||².

The convergence of the scalar energies therefore proves
strong comparison-norm convergence of the recovered
outputs themselves. This is unconditional for the actual
infinite-dimensional Euler source, not a numerical
extrapolation from a finite Gram matrix.

## SCI-T4. Identification of the exact limiting two channels

Put h_*=exp(B) J_in. Because f=J_in O and O(0)=exp(B),
h_*-f is in z J_in H²=R. Moreover 1-h_* is orthogonal
to R: both 1 and h_* have zero pairing with z J_in H²
(the first by the constant coefficient, the second by
inner isometry). Thus P_R u=h_*-f and r_*=1-h_*.
Combining this with T3,

    f p_N -> exp(B) J_in          strongly in H²,
    r_N=1-f p_N -> 1-exp(B) J_in  strongly in H². (5)

The two channels together exactly recover the target 1
at every step and in the limit; the original f remains
retained as the source. The irreducible complementary
component is identified without erasing it:

    ||r_*||² = exp(2B)-1 <3e-12.

The equality follows from ||J_in||=1 and h_*(0)=1.
PGS-T3/T4 and CIC link this nonnegative gap to the native
EMK absolute generator at b0=57/2,

    ||H||<=57 log(1+||r_*||²)/(2 log 2).

The small upper bound is inherited, not a fresh proof
that it is zero. The full one-channel inversion
f p_N ->1 would be obtained precisely if r_*=0.
If r_*=0 then B=0 and all PGS I_m=P_m. No existing
source-faithfulness/EMK curvature/memory theorem proves
this last equality. Since (5) explicitly retains
r_*, recognizing the pair does not falsely close RH.

## SCI-T5. Finite-precision constructive diagonal schedule

CIC-T4/T5 gives arbitrary rational enclosures of each
fixed c_j with arbitrary absolute accuracy: at fixed
degree choose integer cutoff M large enough for the
rigorous repaired tail O_j(poly(log M)/M²), then take
sufficiently fine rational log and interval precision
for the finite prefix. Both stages can be searched
constructively, with known error tests. No zero list
is needed. The proof does not assert a polynomial cost
in degree N of generating all such Gram entries.

For the diagonal N=k algorithm choose

    rho_N=1/(32 N^5).

Use rational approximations of each c_0,...,c_N within
rho_N, and round each coordinate of each update to
within rho_N. Let T_hat,b_hat be the approximated
matrix/vector and q_hat start from zero; at each step

    q_hat_(j+1)=q_hat_j+tau(b_hat-T_hat q_hat_j)+e_j,
    ||e_j||<=N rho_N.

By elementwise control, ||T_hat-T_N||<=N rho_N,
||b_hat-b_N||<=N rho_N. The exact iterate satisfies
||q_j||<=j since I-tau T_N is a contraction and
tau||b_N||<=1. Difference E_j=||q_hat_j-q_j|| then
satisfies

    E_(j+1)<=(1+tau N rho_N) E_j
                         +tau N rho_N(j+1)+N rho_N.

For j<=N, (1+tau N rho_N)^N<=exp(tau N² rho_N)<2.
Iterating the scalar recurrence yields

    E_N <= 2 N rho_N [tau N(N+1)/2+N]
         <=4 N³ rho_N =1/(8 N²).

Since ||A_N||<=4,

    ||f p_hat_N-f p_N|| <=1/(2 N²).                (6)

Thus the rational, finite-precision, increasing-depth
algorithm has the same unconditional strong limit (5).
This explicitly separates finite numerical error from
the true analytic inner-component obstruction, which
cannot be set to zero by refining the arithmetic grid.
The finite certificate below uses measured Gram intervals
and a directly enclosed trial energy; it does not claim
that every reported experiment meets the conservative
diagonal schedule or that (6) supplies an overall rate
to the unknown limiting floor.

## SCI-T6. Actual line zero implies inverse information cost

This is an independent limitation, applicable even if RH
is true. Use an inherited actual verified line zero with
32<gamma<33 (DGT-T3, SE48). It maps to z0 on the disk
boundary, where f extends analytically and vanishes.
From CIC's actual Laplace source and g(y)<=1+y/2,

    |G'(s)| <= integral_0^infty y e^(-y/2)(1+y/2)dy=12
                  on Re s=1/2.

On the boundary s=1/(1-exp(i theta)), |ds/dtheta|=|s|²
=1/4+t². On the arc |theta-theta0|<=1/2048 we have
|t|<=34: if t first reached either endpoint of that
range the change would be >=1, but integrating the
derivative bound (1/4+34²)/2048 gives <1.
Hence |df/dtheta|<=12(1/4+34²)<14000 there. Since
f(z0)=0,

    |f(exp(i theta))|<=14000 |theta-theta0|.

Let p be any analytic polynomial with p(0)=1, with
output error eta=||pf-h_*||. The boundary modulus of
h_* is exp(B). On the arc of half-width delta<=1/2048,
triangle inequality and the actual zero's upper bound give

    eta >= exp(B) sqrt(delta/pi) - 14000 delta ||p||.

For 0<eta<=1/200 take delta=4 pi eta²/exp(2B);
delta<=1/2048 follows from pi<22/7 and B>=0.
It follows that

    ||p|| >= exp(2B)/(56000 pi eta)
           > 1/(176000 eta).                      (7)

For eta=0, letting delta->0 in the same inequality is
inconsistent with finite ||p||. This proves that ANY
constructive recovery sequence to the optimal output,
even when that output is 1, requires unbounded inverse
norm. In particular no bounded analytic all-state
inverse can be inferred from the previous polynomial
complementary packet counts. The cost lower bound uses
only the actual known line zero and pole-removed source
bound, not an off-line zero or a new height verification.
It is a lower bound on input coefficient norm, not a
bit complexity or a lower bound on native curvature.

## SCI-T7. Fresh finite arithmetic controls

Reuse CIC's exact integer-cut and retained-tail algorithm
at cutoff M=16384, extending the Gram bank from degrees
0..5 to 0..8. Pin the previous verifier by SHA-256 and
include its fresh arithmetic checks and its source archive
and Euler/Laplace consistency controls. Its scalar
conservation interval must contain 1. Compute interval
Schur complements where positive pivots exist. Use exact
rational midpoint Gram coefficients and quantized
successive corrections at degree 8, with true output
energies evaluated directly against the rigorous Gram
intervals at multiple checkpoints. This is an actual
source finite experiment, not a random synthetic matrix
benchmark or numerical zero finding. Any displayed
error improvements are certified only at reported
finite depths.

The replay also checks exact rational positive contraction
ledger, descent, regret and precision constants on
synthetic finite fixtures where all operators are exact.
Those controls are not models replacing the Riemann
source. The proof, rather than finite replay, establishes
the unconditional infinite-dimensional convergence.

## SCI-T8. Disposition of the attempted exact cancellation

This is a constructive advance over CIC's variational
limit: a specified diagonal polynomial algorithm, its
rational perturbation schedule and exact retained
complementary energy converge on the original actual
source. Inverse norm growth is proven even in the
hypothetical flat case. The remaining obstacle is not
implementation, finite arithmetic precision, or
retaining complementary information; it is the
mathematical vanishing of the actual inner factor's
nonconstant part. A proof that r_*=0 requires genuinely
new arithmetic information beyond the prior EMK
curvature bounds, not an assertion that convergence
toward the optimum implies that optimum is zero.

Replay: python -B verify_shunya_constructive_inverse.py --check.
