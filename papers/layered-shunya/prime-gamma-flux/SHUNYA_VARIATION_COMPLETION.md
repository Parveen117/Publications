# SVC-T1–7 — Recognition completion, entropic cancellation and native curvature of the actual RH variation tower

29 December 2026 (IST). Follow-on to Publications PR #370,
head 6958e76c2c02250e34a22251239608247a80ea6c (SSC-T1–6).
This packet records the reverse-engineered fixed-anchor variation
criterion, derives two exact native adapters and attempts its uniform
bound. The actual-source finite-horizon bound below is proved;
the uniform bound at one fixed anchor for *all* depths is NOT proved.
No new zero verification or RH claim.

## Source pins and coordinates

Use ILC-T2 (native-infinite-layer-cut), CEM (RH_CUT_EQUILIBRIUM_MEMORY.md),
SPT (RH_SHUNYA_POTENTIAL.md), LSG (layered-shunya/LI_SEAM_GEOMETRY.md),
Layered Shunya T1–5, prior SSC, and the exact arithmetic gate (RH_ARITHMETIC_GATE.md).
From RKF at 2d93a432fa170a5c3d7d4db54ce8b7355c10ccec use
[T28](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/28_recognition_complete_finite_to_infinite_cut_theorem.md)
and [T54](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/54_infinite_face_recognition_completion_theorem.md).
Use Publications [entropic gates Proposition 1](../../entropy-gates/THEOREM.md)
(the Gram/Lagrange identity and explicit admission rule), Layered Shunya
T2's least-cost midpoint, and RKF
[SE29 curvature blindness](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/papers/rkf_completed_weil_endpoint/development/SE29_CURVATURE_BLINDNESS_AND_SOURCE_DIAGONAL.md).
The existing results have hypotheses, not universal physical selection
axioms. All source attachments below are explicit algebraic adapters.

For a finite anchor a>=a0=3249/4 write X(w^2)=xi(1/2+w),
q=X'/X, c_n=(-a)^n q^(n)(a)/(n!q(a)). Retain the actual LSG/CEM
functional L_a[p]=sum_mu w_mu p(y_mu), with
    mu=(gamma-i delta)^2, delta=Re rho-1/2,
    y_mu=a/(a+mu), w_mu=nu_mu/[q(a)(a+mu)].
The sum retains distinct mu with multiplicity nu_mu, conjugation
symmetry, only accumulation point y=0, nonzero weights,
q(a)>0, c_0=sum w_mu=1, |y|<1 and sum |w_mu|<=2.
Also |1-y|<1 (since |a+mu|^2-|mu|^2 =
a(a+2gamma^2-2delta^2)>0 for a>=a0 and |delta|<1/2).
No sign of complex weights or of the source pairing is assumed.

## SVC-T1. Fixed-anchor signed completion and exact amplification

The existing ILC readings and their binomial masses are
    D_(r,k)=sum_(i=0)^k (-1)^i binom(k,i)c_(r+i),
    omega_(n,k)=binom(n,k) D_(k,n-k),
    V_n=sum_(k=0)^n |omega_(n,k)|, S_n=(V_n-1)/2.
They are real by conjugation. Include n=0, omega=1.
For a binary word with k ones at depth n its ungrouped signed
cylinder mass is D_(k,n-k). Since
D_(r,k)=D_(r+1,k)+D_(r,k+1), these masses are projectively consistent.
Equivalently, Bernstein degree elevation gives
    omega_(n,k)=[(n+1-k)/(n+1)] omega_(n+1,k)
                  +[(k+1)/(n+1)] omega_(n+1,k+1).     (1)
The refining-to-coarse matrix has nonnegative entries and unit column
sums; call it P_n. Sum of the masses is always 1, so V_n>=1.
Triangle inequality gives V_(n+1)>=V_n. No RH positivity is used.

**Completion in variation.** On the compact binary path space
{0,1}^N (product topology), the consistent masses define a linear
functional on locally constant cylinder functions. Its norm on
depth n functions in the supremum norm is exactly V_n (choose
the cylinder signs). Such functions are uniformly dense in the
continuous functions. Thus sup V_n<infinity is equivalent to a
bounded extension and to a finite real signed Borel measure by
Riesz representation. Its TV norm is sup V_n. The limit is unique.
This is a common recovered carrier with exact finite identity;
boundedness, rather than the identity, is the missing completion.
It is not the operator-norm T28 theorem with unverified hypotheses.

A bounded V_n also gives a signed measure on [0,1] with moments c_r:
apply weak-* compactness to
sum_(k=0)^n omega_(n,k) Dirac_(k/n), and use the finite identity
sum omega_(n,k)(k)_r/(n)_r=c_r of ILC-T2. The uniform approximation
of (k/n)^r by the factorial ratio and the TV bound justify the limit.
Its Stieltjes response has the actual germ and is holomorphic off the
nonpositive real t-axis, even for a signed measure. By ILC-T2's
pole argument this implies RH. Conversely ILC-T2 implies all
omega>=0 under RH, hence V_n=1. This is the signed completion
dichotomy, not a proof that the bound holds.

**Sharper exact spectral rate.** Write
    M(a)=sup_mu (|y_mu|+|1-y_mu|).
Then
    limsup_(n->infinity) V_n^(1/n)=M(a)
      =sup_rho [1-4a delta^2/(a+gamma^2+delta^2)^2]^(-1/2). (2)
The upper bound follows by binomial expansion, triangle inequality
and sum |w|<=2. For the lower bound, a point y with
|y|+|1-y|>1 admits a unit complex z!=1 for which
|b|=|1-y+zy|=|y|+|1-y| (align the two summands). In
    p_n(z)=sum_k omega_(n,k) z^k
          =sum_mu w_mu b_mu^n, b_mu=1+(z-1)y_mu,
the coefficients have |p_n(z)|<=V_n. The generating germ is
sum_mu w_mu/(1-t b_mu). For z!=1 distinct y give distinct b;
the only accumulation of b is 1, and weights are absolutely
summable. On compact subsets of |t|<1 avoiding its isolated
poles this series is locally uniformly convergent. At t=1/b
the chosen nonzero weight gives a nonremovable simple pole.
The Taylor radius is at most |1/b| by uniqueness of analytic
continuation, so Cauchy--Hadamard gives the required lower
bound. Take the supremum; the M=1 case follows from V_n>=1.
Finally |y|+|1-y|=(a+|mu|)/|a+mu|, and the difference between
the squares of numerator and denominator is 4a delta^2.
This proves (2). In particular V_n subexponential is already
equivalent to RH; if RH fails, V_n is unbounded with positive
limsup exponential rate. No monotone exponential lower at every
depth is asserted. The SSC dyadic seam exponent is a different
coordinate; only its zero condition is equivalent.

## SVC-T2. Exact recognition memory flux and summability obligation

For row k of (1), put u=(n+1-k)omega_(n+1,k)/(n+1),
v=(k+1)omega_(n+1,k+1)/(n+1) and r=|u|+|v|.
Its signed output is u+v, and its lost unsigned mass is
    l=r-|u+v| = 0 for uv>=0, else 2 min(|u|,|v|).
Thus
    V_(n+1)-V_n=sum_k l_(n,k) = G_n>=0,               (3)
    S_(n+1)-S_n=G_n/2.
This exact conditional cancellation is the rejected memory on
coarsening. In refinement the same mass is revealed as additional
positive and negative channels. Set e_n=G_n/V_(n+1) in [0,1).
Then
    V_N=product_(n=0)^(N-1) (1-e_n)^(-1),
    log V_N=sum_(n<N) -log(1-e_n).
Since e<=-log(1-e), and for 0<=e<=1/2 the latter is <=2e,
the following are equivalent:
    sup V_N<infinity; sum_n e_n<infinity; sum_n G_n<infinity. (4)
If these hold, the exact remaining mass budget is
V_infty-V_n=sum_(j>=n) G_j. This is the T54-style summable tail
for this actual cut carrier. The local finite floor is one and
the recovered cylinder identity is unconditional, but no summable
actual tail follows. A uniform local e<1 alone fails just as T54's
constant-memory control fails. T28's operator-norm convergence,
target faithfulness and outward margin cannot be invoked from
this consistency identity.

## SVC-T3. Entropic gate: exact minimum-response loss budget

Use the Lagrange identity in entropic gates Proposition 1, with
a specifically declared two-branch normalized response for each
row with r>0. Let
    Y=(sqrt(|u|),sqrt(|v|)),
    C=(sgn(u)sqrt(|u|),sgn(v)sqrt(|v|))/sqrt(r).
Zero entries are assigned sign zero. Then C^TC=1, Q=Y^TY=r,
f=C^TY=(u+v)/sqrt(r). The exact response reserve is
    Q-f^2=r[1-((u+v)/r)^2]
          =0 if uv>=0, else 4|uv|/r.
It is the squared two-channel wedge of the gate. Define zero
reserve if r=0. One has exactly
    l <= Q-f^2 = l(1+|u+v|/r) <= 2l.                (5)
Hence the aggregate dimensionless entropic response
    E_n = sum_k (Q_(n,k)-f_(n,k)^2)/V_(n+1)
obeys e_n<=E_n<=2e_n. Consequently
    RH <=> sum_(n>=0) E_n<infinity.                  (6)
This uses (2)--(4). Formula (5) is sharp: equal opposite masses
give the lower equality; the upper ratio approaches two in
an increasingly unequal opposite pair. The response is induced
from actual cylinder masses without assuming their positivity.
The underlying nonnegative squared norm is supplied by absolute
branch masses, not by assuming the bilinear xi source positive.

If branch sign is treated as a two-valued label with relative
mass |u|/r, |v|/r, the conditional minimum label-error mass
summed over rows and divided by V_(n+1) is e_n/2. Its binary
Shannon entropy (base 2) H_n satisfies
    e_n <= H_n <= h_2(e_n/2),
by concavity of h_2 and h_2(s)>=2s on [0,1/2].
Thus summable H_n is sufficient (and under RH all E,H vanish).
This does NOT assert entropy conservation/dissipation in a
physical device. Per-layer bounded entropy (<=1) or an optimal
finite decoder does not imply summability. The EG-5 restoration
and margin assumptions do not give an actual arithmetic
all-depth gate. E_n in (5) is an exact acquired response cost,
not identified with the EMK connection curvature.

## SVC-T4. Actual rescaled CEM curvature aggregates recover the TV exponent

Use CEM-T4 and SPT's source potential with the genuine bilinear
memory M_a(f,h)=L_a[y(1-y)fh]. It is the rescaled second cut-return
and transverse Hessian, not an assumed positive form. Define
the source-resolved aggregate
    W_n = sum_(k=0)^n binom(n,k)
                           |M_a(y^k,(1-y)^(n-k))|.
From the exact binomial pairing,
    W_n=sum_(j=1)^(n+1) [j(n+2-j)/((n+2)(n+1))]
                                   |omega_(n+2,j)|.  (7)
Indeed the curvature polynomial is y^(k+1)(1-y)^(n-k+1),
and the binomial coefficient ratio gives (7).
For every interior j this weight is at least 1/(n+2) and
at most 1. Both omitted endpoints have magnitude <=2, from
|y|,|1-y|<1 and sum |w|<=2. Therefore unconditionally
    W_n <= V_(n+2) <= 4+(n+2) W_n.                  (8)
In particular
    limsup (1+W_n)^(1/n)=M(a), by (2) and (8).
A polynomial (or subexponential) upper bound on the **aggregate
actual** native curvature response therefore proves RH.
Unlike a direct variation bound, only a subexponential curvature
estimate is needed: polynomial integration loss is harmless.
Individual absolute bilinear memory readings are bounded
unconditionally by 2, since |y|,|1-y|<1, but weighted
multiplicity in (7) cannot be dropped.

This identifies exactly the norm the old curvature results
would have to bound. Layered Shunya T2/T3's minimum-cost cut
and dyadic second-return estimates operate on an already
accepted positive source contraction at fixed source-depth N;
applying them at every N assumes the all-order ILC sign condition.
Seam subdivision is not source derivative depth. SE29 also
proves reciprocal gain blindness of its canonical curvature
attachment: its equal curvature of opposite signed diagonals
does not choose the correct sector. Neither theorem therefore
supplies (8)'s needed aggregate estimate unconditionally.
This is not an identification of the declared CEM return
observable with all EMK physical curvature constructions. The distinct
[native-relative-curvature R7](../../native-relative-curvature/README.md)
concentration theorem also requires a common smooth nondegenerate
source/reference realization and explicitly separates vanishing return
defect from concentration after area normalization; it provides no
unconditional source-depth TV estimate for this arithmetic carrier.

## SVC-T5. Actual arithmetic progress: explicit fixed-anchor finite-depth envelope

Use the pinned previous verified-height theorem in
[RH_VERIFIED_HEIGHT_FRONTIER](../../../RH_VERIFIED_HEIGHT_FRONTIER.md):
Platt and Trudgian, *The Riemann hypothesis is true up to
3·10^12*, BLMS 53 (2021), 792--797, Theorem 1,
https://doi.org/10.1112/blms.12460 (T=3·10^12).
This is an imported rigorous verification, not a new zero test.
Use the coarse Rosser bound from RH_LARGE_DIFFERENCE_TAIL,
    |N(t) - (t/(2 pi)) log(t/(2 pi e))| <= log(t)+10
for t>=e, counting all zeros with multiplicity. In particular
N(t)<=t log t for t>=T (pi>1, log t>1 and t>=1000).
At the fixed actual anchor a0 the upstream exact ILC source
q0 interval implies q(a0)>1/100 (replayed by the certificate).

For gamma>T, |a+mu|>=a+gamma^2-delta^2>=gamma^2. Thus the
entire unknown high-zero absolute normalized weight budget is
    B_T = sum_(gamma>T)|w_mu|
        <= (1/q(a0)) sum_(gamma>T) gamma^(-2)
        <= (2/q(a0)) integral_T^infty N(t)t^(-3)dt
        <= 200(log T+1)/T < 6200/T.                   (9)
Here partial summation subtracts the nonnegative lower
endpoint and the upper endpoint tends to zero. The elementary
bound log T<30 follows from e>8/3 and (8/3)^30>T, a rational
control. No zero ordinate above T is enumerated.

Set alpha=a0/(a0+T^2)^2. For every gamma>T, formula (2) per
zero gives |y|+|1-y| <= (1-alpha)^(-1/2). Also
    |w|-Re w = |w| [1-X/sqrt(X^2+4gamma^2 delta^2)],
    X=a0+gamma^2-delta^2>=gamma^2.
The elementary bound 1-(1+x)^(-1/2)<=x/2 therefore gives
|w|-Re w<=|w|/(2T^2). The low-height weights are positive and
all their binomial kernels have absolute mass 1. Summing
termwise upper bounds for the *whole* actual row and subtracting
sum Re w=1 yields
    0<=S_n <= (B_T/2) [(1-alpha)^(-n/2)-1+1/(2T^2)]. (10)
If n alpha<=1/2, Bernoulli and
(1+x)^2(1-x)>=1 on 0<=x<=1/2 show
(1-alpha)^(-n/2)-1 <= n alpha. All constants rational:
    0<= S_n <= (3100/T)[n alpha+1/(2T^2)].          (11)
In particular the exact rational check gives
    S_n < 11/10^11, uniformly for 0<=n<=10^46.
Equivalently V_n<1+22/10^11 on that entire finite horizon.
Moreover, by T2--T3 and log(1+x)<=x, the whole cumulative
actual entropic response cost up to N in that horizon is bounded:
    sum_(j<N) E_j <= 2 log V_N <= 4 S_N < 44/10^11.
The signed sum of the curvature terms in (7) is always
L_a[y(1-y)]=c_1-c_2, and the coefficient there is <=1/2
since j(m-j)<=m^2/4 for m=n+2>=2. Thus
    0<= W_n-(c_1-c_2) <= S_(n+2) < 11/10^11
for n+2 within the same horizon. This directly controls the
aggregate native CEM readout, not just individual curvature.
The archived exact intervals give 115/1000<c_1-c_2<116/1000.
The fixed-anchor limsup log-amplification is also <=-log(1-alpha)/2
<=alpha, but alpha>0; the bound is not zero.
These are analytic bounds, NOT a computation of 10^46 layers,
not a proof S_n=0, and not uniform for unbounded n at a0.
All finite unknown high-zero signs are allowed. Using a very
large finite height cannot eliminate the factor growing in n.
This is new quantitative progress within this packet using the
imported height/count theorem and archival actual source norm.

## SVC-T6. Uniform bound on a moving anchor, and its exact recovery cost

At any a>=a0, without the height input, |delta|<1/2 in (2)
gives M(a)<=(1-1/a)^(-1/2). Consequently for each n and
a>=max(a0,2n), Bernoulli gives the actual uniform diagonal bound
    V_n(a)<=2(1-1/a)^(-n/2)<=2 sqrt(2)<3.            (12)
This does not satisfy a fixed-anchor RH criterion: the functional
and normalized jet change with a.

To test recovering a fixed anchor a from b>a, put t=a/b,
u=1-t, z=y_b. Directly,
    y_a=t z/(1-u z), 1-y_a=(1-z)/(1-u z),
    w_a/w_b=[q(b)/q(a)]/(1-u z).
For all fixed n,k expand (1-u z)^(-n-1). Since |z|<1 and u<1,
absolute convergence against sum |w_b|<=2 holds (domination
by (1-u)^(-n-1) times constant). This gives the exact
source-faithful positive-coefficient transfer
    omega_(n,k)(a) = [q(b)/q(a)] sum_(l>=0)
             binom(k+l,l)t^k u^l omega_(n+l,k+l)(b). (13)
The coefficient simplification follows from
binom(n,k)binom(n+l,l)/binom(n+l,k+l)=binom(k+l,l).
The normalized coefficients
    P_l=binom(k+l,l)t^(k+1)u^l
sum to one, with mean l=(k+1)u/t (negative binomial identity).
Thus (13) consumes arbitrarily high source degrees at b.
For k=n and b/a large, the mean degree consumed is of order
(n+1)b/a, not order b alone. The diagonal bound (12) covers
only degree <=b/2. The actual elementary upper envelope at b
is R_b^m with R_b=(1-1/b)^(-1/2); its average over this
transfer kernel is
    R_b^n [t/(1-u R_b)]^(k+1)
when uR_b<1 (true here since a>=a0).
For b tending to infinity at fixed a,n,k this tends to
    [a/(a-1/2)]^(k+1),
not a depth-independent bound when k=n grows.
The q(b)/q(a)/t normalization and the sum over k also remain.
This explicitly shows why this particular estimate/transfer
does not close fixed-anchor TV. It does not rule out a more
refined signed arithmetic estimate.

## SVC-T7. Matched finite controls and final source obligation

For the synthetic conjugate pair y=(1+i)/2, ybar with weights
1/2 each, c_n=Re(y^n); L[1]=1, both |y| and |1-y|<1, and
the same cylinder identities, gate formulas and CEM polynomial
transport all hold. Yet for n odd V_n=2^((n-1)/2), and for
positive even n V_n=2^(n/2-1): expand the binomial products
and their phases, or evaluate p_n(-i)=(1-i)^n/2 for n>=1.
The absolute-value formula follows since the real phase is
(n-2k)pi/4, with equal even/odd binomial mass at even n.
Here y(1-y)=1/2, so W_n=V_n/2 and the local normalized
preservation cannot supply summable curvature.

A family y=e(1+i), conjugate, weights 1/2, 0<e<1/2 has
|y|,|1-y|<1, |y(1-y)| tends to zero as e tends to zero,
and |y|+|1-y|>1 for each nonzero e by strict triangle
inequality. Thus arbitrarily small single-mode curvature and
bounded individual curvature readings do not force bounded
aggregate variation. These are controlled surrogate functionals,
not the Riemann source; no actual off-line zero is claimed.

The exact actual-source interval replay uses the already
outward-certified 16 ILC moments at a0 and original q0, with
no fresh tail evaluation. It independently verifies all
136 binomial weights are strictly positive (n<=15), their
normalization via exact algebra, the induced zero gate loss
through the certified depths, and the native aggregate relation.
Consequently V_n=1 there. The certificate also replays the
matched synthetic loss/curvature identities, geometric rate
witnesses, rational depth/height inequalities, and finite
anchor transfer algebra. None constitutes an infinite check.

The strong new sufficient target is ANY one of:
* fixed-anchor summable recognition or entropic loss (3)--(6);
* fixed-anchor aggregate CEM curvature subexponential in n (7)--(8);
* fixed-anchor subexponential total variation (2).

Recognized floor, zero holonomy, bounded per-row loss,
minimum midpoint of already positive banks, and the proven
finite/moving-anchor envelopes do not prove these requirements.
The arithmetic gate remains the actual signed high-depth
correlation. No RH proof, no claim that general thermodynamics
forces the xi source, and no new priority for classical compact
moment, generating-function, entropy, or Bernstein tools.
