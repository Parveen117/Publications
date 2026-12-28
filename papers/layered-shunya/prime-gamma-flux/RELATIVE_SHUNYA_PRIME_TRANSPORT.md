# RPT-T1–8 — Relative Śūnya prime transport and the faithful metric

29 December 2026 (IST). Follow-on to SIF PR #377 at exact head
970f434a161f64b701db47aa35c936f6e2381c09; uses the separate SSFT
PR #376 at 45d95a59c7c594148b75a7ea1dbeb29c72f65015 as a pinned
mathematical dependency, not an assumed merged branch. No predecessor
file is changed. The aim is to test whether a relative zero and the
actual prime arithmetic force metric stability. We construct the
scaled group on the retained source, bind its prime-power transport
to the original Euler source, prove uniform relative-frame metric
stability over ALL arithmetic scales with an explicit positive
reserve, and identify the exact unbounded absolute-frame obstruction.
We also prove an invertible, uniformly bounded transfer of the actual
signed arithmetic seam. Relative stability is not absolute stability;
the latter would prove RH and remains open.

## 0. Definitions and pinned inputs

Use [SIF-T1–7](SHUNYA_INFORMATION_FLATNESS.md), LTN-1–5
[pinned](https://github.com/Parveen117/Publications/blob/976a53a5d23860e5cf68c344a6bf6556dc493ebe/papers/lambda-tower-necessity/THEOREM.md),
[ACT](AGGREGATE_CURVATURE_TOWER.md), [SCRE](SHUNYA_CURVATURE_RECOVERY.md),
[SSFT-T1–7](https://github.com/Parveen117/Publications/blob/45d95a59c7c594148b75a7ea1dbeb29c72f65015/papers/layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md),
[PSC](PRIME_SEAM_COHERENCE.md), [SSC](SHUNYA_SCALE_CORRELATION.md)
and [PSB](PRIME_SIGNED_BALANCE.md). PCO's prime-letter and factorial
disintegration is not replaced (see PRIME_CHANGE_OBJECT.md). The
classical PNT in the all-fixed-log form used by PSB and the Euler
log-derivative identity are imported, not new prime-distribution
estimates.

At a=3249/4, b=57/2, let mu=(gamma-i delta)^2, delta=Re rho-1/2,
y=a/(a+mu), v=y(1-y), w=nu_mu/[q(a)(a+mu)]. Sum |w|<=2, sum w=1,
conjugate symmetry, nonzero w,v, |y|,|1-y|<1. Retain the actual
L_a[p]=sum w p(y), the signed pairing B_L and the positive comparison
completion of SIF-T4/T6. The latter consists of conjugation-symmetric
weighted l² sequences on the actual modes. In coordinates (p,s_mu q),
s_mu=2b(gamma-i delta)/(a+mu), s_mu²=4v, its norm and signed pairing
are respectively sum |w|(|p|²+|s_mu q|²) and sum w times the complex
bilinear dot product (real after pairing conjugates). The actual
scalar readout is continuous and E is dense by SIF-T6.

The LTN cuts Z,J have W=JZ, W^-1=ZJ. At a mode the rotation matrix
W=cI+s_mu R0 with c=2y-1 and R0=[[0,-1],[1,0]]. Eigenvalues
omega=(b+delta+i gamma)/(b-delta-i gamma) and omega^-1.
Write h_mu=log|omega|, h=sup|h_mu|=log R_a. The imported verified
height T=3*10^12 and zero-count inputs in ACT yield delta=0 below
T, |delta|<1/2 above T, and

    Delta_* = sum_mu |w|(cosh(2h_mu)-1)
             < 1200 a (6+1/25)/T^5 < 2.5e-56.

The actual source archive has SHA-256
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d;
L_a[v] in (0.115,0.116). These are inherited source/height facts with
exact bound arithmetic, not new global verification.

Use Lambda_vM(n)=log p for n=p^k and zero otherwise, psi(X)=sum_{n<=X}
Lambda_vM(n); do not confuse this arithmetic weight with the native
Lambda tower. X is a positive arithmetic cutoff, not physical time.

## RPT-T1. Relative zero, real logarithmic transports and the prime calibration

On each actual mode omega is in the strict upper half plane (its
imaginary part is 2b gamma/|b-delta-i gamma|²>0). Its inverse is in
the lower half plane; take the principal arguments at each individual
mode. Define L_mu=(log omega/i)R0, K_mu=L_mu/log 2, and K the bounded
direct-sum operator. Then exp(L)=W, ZKZ=-K, K^T=-K in scaled bilinear
coordinates. The conjugate modes give conjugate matrices: the
principal log of the upper eigenvalue at the conjugate mode is
minus the conjugate of log omega at the original mode. Thus K
acts on the real carrier, and its exponential preserves B_L.
Although omega can accumulate at -1, this is a bounded POINTWISE
spectral logarithm on the countable carrier; no holomorphic log on
a neighborhood of the entire spectrum is assumed. The choice of
branch and calibration at the prime 2 are declared, not selected
by literal uncut zero.

Set U(t)=exp(tK) for real t; t is a log-scale coordinate, not physical
time. U(log 2)=W. Each real x>0 defines a cut C_x=U(log x) Z. Then

    C_x²=I, T_(x->y)=C_y C_x=U(log(y/x)),
    T_(y->z) T_(x->y)=T_(x->z),
    T_(x->x)=I, T_(cx->cy)=T_(x->y) for c>0.       (1)

Proof by the group law and ZU(t)Z=U(-t). The same law restricted
to x=2^i gives C_x=W^i Z and relative counting W^(j-i). For
arbitrary prime powers, U(log p^k)=U(log p)^k, and distinct prime
factors commute in this retained scale transport. Native cut
actions C_x generally do not commute: C_y C_x-C_x C_y =
U(log(y/x))-U(-log(y/x)). At (x,y)=(1,2) this is SIF's F, whose
square has the nonzero original source reading. This construction
is not a Lorentz transformation and does not by itself imply a
positive invariant metric. Prime ranks are not prime gaps: the
chosen logarithmic calibration retains multiplication, rather
than treating all successive primes as one equal absolute step.

In the comparison norm K is normal with eigenvalues g_mu=
log omega/log 2 and -g_mu. Let H=K^dagger+K; its eigenvalues
are z_mu=2h_mu/log 2 and -z_mu, and d=||H||=2h/log 2. Thus

    U(t)^dagger U(t)=exp(tH), ||U(t)||=exp(d |t|/2). (2)

The exact source metric criterion is d=0 iff h=0 iff RH (LTN/SIF).
For the actual source, |tanh h_mu|<=b/T² on unverified high modes;
artanh x<=x/(1-x²) for 0<=x<1. From log 2>2/3 we get

    h<3.17e-24, d<1e-23, ||K||<5.                  (3)

The latter follows from |arg omega|<pi, pi<22/7 and log2>2/3
(the positive artanh(1/3) series for log 2).
All estimates are dimensionless and use imported T.

## RPT-T2. Original arithmetic data are not replaced by prime labels

U(k log 2)=W^k, so the signed original source return r_k=
B_L(e,U(k log 2)e)=L_a[T_k(2y-1)] is retained at the powers of
the base prime. Here T_k are Chebyshev polynomials from LTN.
Their leading coefficient in y is 2^(2k-1) for k>=1 (k=0 is
one), hence these returns recover every original moment L_a[y^k]
by triangular linear elimination. This is an exact algebraic
reconstruction, not a uniform condition-number estimate. It
does not use mere prime ordinal labels or a different zero source.

A second, independent arithmetic binding uses *all* actual prime
powers. In Re s>1+d/2 the operator series

    P(s)=sum_{n>=2} Lambda_vM(n) n^(-s) U(log n)
        = sum_{p,k>=1} log p p^(-ks) U(log p)^k

converges absolutely in comparison operator norm: the scalar
majorant is sum Lambda_vM(n) n^(-Re s+d/2), finite by psi=O(X).
In the fixed normal diagonalization its multiplier on an eigenvalue
g of K is

    P_g(s) = -zeta'(s-g)/zeta(s-g).                 (4)

This is the absolutely convergent classical Euler log derivative,
so the operator identity is obtained by diagonal evaluation (no
operator analytic continuation through poles is postulated).
The abscissa of absolute operator-norm summation is exactly
1+d/2: ||U(log n)||=n^(d/2), and partial summation with the actual
PNT gives divergence at the boundary and below. Subtracting the
linear bulk integral (s I-K-I)^-1 gives on each eigenmode the
centered logarithmic derivative D(s-g) used by PSC. Restoring the prime-independent pole/Gamma terms of PSC-T5 at
the scalar argument z=s-g yields the original Q(z) at that shifted
argument; at the unshifted scalar argument the source is precisely
Q(s). This is not a proof that a shifted source is positive. The two bindings use the same actual prime sequence;
the finite prime weights are obtained by factorization. The particular K
itself is defined by the actual spectral source, not computed independently
by a finite prime calculation.

## RPT-T3. Exact uniformly stable *relative* prime metric at all arithmetic cutoffs

For X>=2 define the probability on actual prime powers n<=X
by Lambda_vM(n)/psi(X). For real |z|<=d define the relative
moment and its symmetrization

    m_X(z)=sum_{n<=X} Lambda_vM(n)(X/n)^z / psi(X),
    a_X(z)=(m_X(z)+m_X(-z))/2.

The positive metric operators for the two relative orientations
are Q_X^+=m_X(H), Q_X^-=m_X(-H), since U(±log(X/n))^dagger
U(±log(X/n))=exp(±log(X/n)H). Their average A_X^rel=a_X(H).
These are true prime-power averages, retaining the log p weights
and taking the current cutoff as relative zero. Abel summation gives

    m_X(z)=1+(z/psi(X)) ∫_1^X psi(t)(X/t)^z dt/t.  (5)

We use elementary explicit Chebyshev bounds, proving them here to
avoid a hidden quantitative PNT constant:

    psi(t)<=4t for t>=1;  psi(X)>=X/24 for X>=2.

For integer n, each prime-power level contributes at most one
to v_p binom(2n,n); every p^k in (n,2n] contributes one.
Consequently psi(2n)-psi(n)<=log binom(2n,n)<=2n log2 and
psi(2n)>=log binom(2n,n)>=2n log2-log(2n+1). Dyadic summation
of the first bound up to the next power of two gives psi(t)<=4t.
For X>=16 choose y=2 floor(X/2)>=16, so y>=X-2. For y>=16,
log(y+1)<=y/4 (at y=16 use exp(4)>17 from the exponential
series; the derivative is at most 1/17). Thus
psi(X)>=(5/12)(X-2)>=X/3; for 2<=X<16, psi(X)>=log2>2/3>X/24.
All bounds also apply at noninteger cutoffs.

By (5) and the bounds, for |z|<=d<1,

    |m_X(z)-1| <= 96 d/(1-d).

For the symmetrized metric, a_X(z)-1 is nonnegative termwise.
Abel summation of cosh(z log(X/t))-1 (zero at t=X) yields

    a_X(z)-1 = |z|/psi(X) ∫_1^X psi(t)
                              sinh(|z|log(X/t)) dt/t
               <= 96 |z| ∫_0^∞ e^-u sinh(|z|u) du
               = 96 z²/(1-z²).                   (6)

Thus, in the actual source comparison operator order, uniformly
for every real X>=2,

    ||Q_X^±-I|| <= 96d/(1-d) < 9.7e-22,
    0 <= A_X^rel-I <= [96d²/(1-d²)]I < 9.7e-45 I.

This is a genuine all-scale metric bound from the actual arithmetic
and source geometry. It controls *relative-frame averaged* transport,
not every arbitrarily long transport with one fixed reference zero.
The positive reserve is not proved zero. For the original seed, using
log2>2/3 and cosh(2h)-1>=2h², the pointwise z_mu²≤(9/2)(cosh(2h_mu)-1)
gives the sharper actual weighted bound from ACT:

    0<= <e,(A_X^rel-I)e>_* <= 96(9/2)Delta_* /(1-d²)
                                  < 1.1e-53.        (7)

The comparison norm and weights are the *same* as SIF, with no
tilting, no loss of phase, and no selection of a single mode.
Equations (6)–(7) use no fitted arithmetic distribution or RH.

## RPT-T4. Actual PNT selects the relative metric limit, not its equality to unity

For |z|<=d, subtract (1-z)^-1 in (5). Put E0(t)=psi(t)-t
(PSC uses E(t)=E0(t)+1; distinguish them). The exact error bound is

    |m_X(z)-(1-z)^-1|
      <= d/psi(X) ∫_1^X |E0(t)|(X/t)^d dt/t
         + d/(1-d) [|X/psi(X)-1|+(X/psi(X)) X^(d-1)]. (8)

Proof: inserting psi(t)=t+E0(t) yields the main term
z (X/psi(X))(1-X^(z-1))/(1-z); subtract z/(1-z) and
use |z|<=d. The PNT input in PSB is psi(X)-X=
O_A(X/(log X)^A) for each fixed A>0. Split the integral
at sqrt(X); the lower range is O(X^((1+d)/2)) using the
elementary bound E0=O(t), and the upper range is
O_A(X/(log X)^A) by integrating t^-d. Dividing by psi(X)
shows uniform all-fixed-log convergence in (8).
Functional calculus of the bounded selfadjoint H gives in
operator norm

    Q_X^+ -> (I-H)^-1, Q_X^- -> (I+H)^-1,
    A_X^rel-I -> H²(I-H²)^-1,                    (9)
    Q_X^+-Q_X^- -> 2H(I-H²)^-1.

In particular the actual prime limiting information reserve
has operator norm d²/(1-d²)<1.01e-46; on the actual seed the
upper bound is (9/2)Delta_* /(1-d²)<1.13e-55.
The normalized metric limit is invertible, even when H!=0.
Equality of the two limiting metrics, or zero limiting
symmetrized reserve, is exactly H=0. The actual PNT therefore
establishes and calibrates relative completion but does not
by itself force equality. Both orientations cannot be
identified by discarding the operator strain in (9).

## RPT-T5. Compatibility with the exact complementary source memory

Reuse SSFT's forward complementary split Kc=4v, Gc=1-Kc,
lambda_mu=w_mu v_mu. The complete spectral carrier retains

    lambda_mu = sum_{j>=0} lambda_mu Gc_mu Kc_mu^j,

with |Kc|<=kappa=1-10^-7 by SCRE and
sum_j sum_mu |lambda_mu Gc_mu Kc_mu^j|<=2C, C=sum|lambda_mu|.
Apply the actual bounded scalar test f_X(mu)=a_X(z_mu).
It is real and conjugation invariant. From RPT-T3, uniformly
in X, |f_X|<=1+96d²/(1-d²)=B. Thus

    L_a[v f_X] = sum_{j>=0} sum_mu
                    lambda_mu Gc_mu Kc_mu^j f_X(mu),
    |omitted tail j>=J| <= 2 C B kappa^J.           (10)

Proof: absolute convergence and the geometric identity;
the tail estimate follows by factoring |Kc|^J from each
mode's full absolute sum. Here L_a[v f_X] denotes its absolutely convergent sum on the actual
support, extending the polynomial functional. The same holds for any
uniformly bounded spectral function, including multiplying by a specified
bounded polynomial readout. The norm-uniform prime limit
(9) commutes with the memory sum by the same dominator.
This is source-faithful prime-relative metric readout, not
replacement by a normalized tilted source. Original unweighted
moments are recovered by RPT-T2 or the SSFT-T6 decoder using
the preserved mass and c1. The signed curvature readout in
(10) is not the comparison metric energy using |w| in (7).
Neither is substituted for the other. On an absolute,
unanchored metric test the multiplier grows like X^d, and this
argument supplies no uniform cutoff-independent memory bound.

## RPT-T6. The actual unanchored prime metric has exact growth exponent

The fixed-origin comparison average is

    A_X^abs = (1/(2 psi(X))) sum_{n<=X} Lambda_vM(n)
                       (exp(H log n)+exp(-H log n)).

Its norm is exactly the scalar sum with cosh(d log n), since
this continuous even function increases with the absolute
spectral argument and the spectrum has supremum d. In terms
of the relative averages,

    ||A_X^abs|| = [X^d m_X(-d)+X^-d m_X(d)]/2.    (11)

If d=0 it is I for all X. If d>0, (9) gives

    ||A_X^abs|| ~ X^d / [2(1+d)],
    lim_{X->∞} log ||A_X^abs|| / log X = d.        (12)

This derives the exact global metric growth directly through
actual prime-power averaging, with no cancellation of phases
or alteration of the source. A uniform or subpower absolute
metric bound would force d=0 and RH, whereas (6) has already
been established without RH. The difference arises from the
reference factor X^H that is kept in (11) and removed in the
relative test. For finite X the unconditional estimate
||A_X^abs-I|| <= cosh(d log X)-1 follows termwise; it is not
an all-scale bound. For example, relabeling the moving
cutoff as zero cannot eliminate X^H in an absolute comparison.

## RPT-T7. Invertible covariant transport of actual signed prime arithmetic

We now test the signed arithmetic source rather than just its
positive prime-power count. Let E(t)=psi(t)-t+1, and on a
relative dyadic seam x>=2, 1<=r<=2, set

    J_x(r)=∫_x^(rx) E(t)t^-3/2 dt,
    L_x(r)=∫_x^(rx) E(t)t^-3/2 U(log(t/x)) dt.

These are the exact PSC/SSC half-rate primitive and its
relative-cut transport, using the *unchanged* arithmetic E.
The integrals are Bochner integrals on each finite interval,
as E is locally integrable and U norm-continuous. Integration
by parts, with J_x(1)=0, and differentiation of U(log r)
give the two reciprocal formulas

    L_x(r)=U(log r) J_x(r) I
       -∫_1^r K U(log u) J_x(u) du/u,            (13)
    J_x(r) I=U(-log r)L_x(r)
       +∫_1^r K U(-log u)L_x(u) du/u.            (14)

For the inverse, differentiate L_x almost everywhere:
dL_x(r)=U(log r)dJ_x(r); multiply by U(-log r) and integrate
by parts. No commutation with arbitrary outside operators is
needed. Since ||U(±log r)||<=2^(d/2)<2, ||K||<5 and log2<1,
the following operator-norm comparison is uniform in x:

    (1/12)sup_r |J_x(r)| <= sup_r ||L_x(r)||
                                      <= 12 sup_r |J_x(r)|. (15)

This is an exact invertible stable transfer of signed
arithmetic at each scale, not a heuristic representation of
the prime count. In particular, for x=2^j, PSC-T4 gives

    limsup_j log(1+sup_r||L_(2^j)(r)||)/(j log2)
      = sup_rho(Re rho-1/2) = Theta.              (16)

The constant factor (15) leaves the growth exponent and the
subpower property invariant. SSC's all-fixed-log prime
cancellation transfers by (15), but does not imply power-scale
cancellation. A uniform all-seam bound in the new transport
would force Theta=0 and hence d=0; proving it independently
from the actual prime sequence remains the missing arithmetic
estimate. Relativity and source-faithful transport neither
manufacture nor erase the signed residual. The same identity
uses the actual psi, not a prime model fitted to observed
zeros.

## RPT-T8. Independent proof attempt, countercontrol and remaining gate

The promising step was to derive (6) unconditionally from
actual arithmetic and then try to turn relative-frame stability
into fixed-origin stability using exact source retention. This
does not work: (11) contains an explicitly retained X^H, and
(15) shows the signed residual has exactly its original scale
growth. The ordinary PNT gives the nontrivial resolvent (9),
not equality of metric orientations. Complementary memory
(10) preserves the reserve and its original source rather than
annihilating it.

As a separating control keep the **true arithmetic prime-power
weights** but use a comparison two-mode generator
K0=diag(1/4,-1/4), Z0=[[0,1],[1,0]] and signed pairing with
matrix Z0. It preserves that pairing, Z0K0Z0=-K0, and its cuts
obey every relative composition law (1); d0=1/2. Relative
averages satisfy the same literal Chebyshev/PNT formulae and
have finite limits (2 and 2/3 on the first orientation). The
symmetrized relative reserve tends to 1/3 on both modes, and
the actual prime absolute average grows as X^(1/2)/3. This
generator is deliberately NOT the original completed-zeta
source and does not satisfy the LTN source-binding data. It
shows that even exact prime-power arithmetic plus the relative
composition and bounded-relative-metric properties by
themselves cannot establish metric flatness. It is not a
counterexample to RH or proof of an actual off-line zero.

The source-specific target remains a genuine zero of the
positive metric reserve (9), an absolute bound (12), or an
independent signed all-scale cancellation estimate on (13),
as in PSC/SSC. They are equivalent on the retained actual
source, not three independent assumptions. The advances
here are the genuine relative all-scale prime metric bound,
its resolved arithmetic limit, a source-preserving memory
transfer, the exact growth comparison and the signed
transfer/inverse with absolute constants. No new zero-height
verification, RH proof, physical time/relativity theorem or
priority claim is made.

Replay: python -B verify_relative_shunya_prime_transport.py --check.
Exact prime-power factorization and symbolic Abel replay,
rigorous rational log/square-root intervals on finite actual
prime lists, rational relative-cut and signed-seam inverse
controls, archived source data and outward actual constants.
The infinite statements are established by the written proof,
not by checking finitely many primes. Classical PNT, Euler
product, Abel summation, functional calculus and
Chebyshev estimates retain their standard attribution.
