# CIC-T1–7 — Critical-line information conservation by exact source-space inverse energy

29 December 2026 (IST). Stacked on PGS PR #381 exact head
c645ecfc34825bc8398b46a167d77f004d94477f. Goal: derive a
constructive critical-line conservation test for I_m=P_m from
the actual Euler source, not only another zero-location equivalence.
We convert the PGS logarithmic gap into the limiting minimum of
positive, finite inverse-filter energies. The entire Gram matrix
of this inverse problem has an exact real arithmetic representation
with a controlled tail, so it can be certified without numerical
integration of log|zeta| near its zeros. An explicit source-tail
repair and exact finite Gram certificates are given. The naive
Euler-product inverse fails for an exact arithmetic reason.
Neither source faithfulness nor the existing EMK compensation
proves the vanishing of the limiting energy. No RH proof.

## 0. Source, normalization and precise objective

Use [PGS-T1–7](PRIME_GAMMA_DIRECTED_STRAIN.md),
[PML](PRIME_MASS_LOCAL_GENERATOR.md),
[FSO](FIXED_ORIGIN_SHUNYA_METRIC.md),
[RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md),
[SIF](SHUNYA_INFORMATION_FLATNESS.md) and the pinned SSFT
in FSO. The actual source and all original signed readouts
remain retained; the positive energy introduced here is a
separate comparison norm, not a replacement for B_L.
The archive pin is
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.
The inherited T=3e12 height theorem and count are NOT newly verified.

PGS introduced F(s)=(s-1) zeta(s)/s, G(s)=F(s)/s; G is bounded
by 4 in Re s>1/2. Its critical-line logarithmic gap after the
zero-free Gamma factor and explicit denominator are removed is

    B(b)=sum_(delta>0) nu log |(b+delta+i gamma)/(b-delta-i gamma)|,

with both height signs and multiplicities. PGS established
B(b)=I_0-P_0 up to the normalization 1/b, with the general
divided-difference relation I_m=P_m+D_m. B(b)=0 at any positive
b would force H=0 (LTN/RPT) and all these exact equalities.
At b=1/2, s_b=1, the pole-removable values F(1)=G(1)=1
give the classical BSY integral with B(1/2). We use this
anchor for an exact real-space finite inverse algorithm,
not an extra normalization premise that the integral is zero.

## CIC-T1. Exact source kernel from actual Euler continuation

Write y=log x>=0, r(y)={exp(y)} (fractional part), and

    R(y)=integral_0^y r(t) dt,
    g(y)=1-r(y)+R(y).

Euler summation already used in PGS gives

    zeta(s)/s=1/(s-1)-integral_0^infty r(y) exp(-s y) dy.

Multiply by (s-1)/s. By the usual Laplace integral of an
antiderivative, valid absolutely for Re s>0,

    G(s)=integral_0^infty exp(-s y) g(y) dy.       (1)

This is exactly the actual Euler source by Euler summation
and the absolute Euler product on Re s>1, then analytic
continuation of the pole-removed function. No approximation
to the prime factors in the critical strip is substituted.
In particular integral exp(-y)g(y)dy=G(1)=1, by the pole
removal, an exact scalar conservation law. That scalar
law alone says nothing about the logarithmic conservation.

On log n<=y<log(n+1), directly integrating the floor function,

    R(y)=exp(y)-1-n y+log(n!),
    g(y)=n(1-y)+log(n!).                         (2)

The kernel is nonnegative by its defining expression. At
y=log n it has value g_n=n(1-log n)+log(n!), slope -n
until the next cut and a jump +1 at log(n+1).
The concavity trapezoid bound for log x on each interval
[k,k+1] yields log(n!)<=integral_1^n log x dx+(log n)/2.
Consequently 0<=g(y)<=1+y/2 everywhere (take right limits
at jumps). This sharper actual bound requires no RH.
The actual prime source is bound to (1) also certificate-wise:
fresh Euler product intervals at s=29 and independent truncated
Laplace evaluation with positive tail are checked for overlap.
Overlap is consistency, not the proof of (1).

## CIC-T2. Exact critical-line inverse energy and its source-faithful limit

Map the right half-plane to the disk by z=(s-1)/s,
s=1/(1-z), and put f(z)=G(1/(1-z)).
By PGS, f is bounded analytic, f(0)=1, and its factorization
is f=J_in O, with inner Blaschke factor J_in and outer O;
PGS ruled out singular inner mass. Choose phase so O(0)>0.
The classical outer/Blaschke logarithmic integral at this anchor
gives log O(0)=B(1/2). We do not claim a new theorem about
Szego prediction or Hardy-space outer functions as such.

For N>=0 let

    S_N = min_(p polynomial, deg p<=N, p(0)=1)
                   ||p f||_(H²(disk))²,
    epsilon_N=S_N-1.

The real disk boundary norm is exactly the PGS Poisson
critical-line energy at b=1/2, Lebesgue measure dtheta/(2pi).
The constant coefficient of p f is 1. Thus

    epsilon_N=min ||p f-1||²>=0.                  (3)

S_N decreases with N and S_N>=O(0)²: boundary inner
modulus is one, so ||p f||=||p O||>=|(p O)(0)|=O(0).
The reverse limiting estimate is constructive. Let O_eta
be the zero-free outer function whose boundary modulus is
max(|O|,eta), eta>0, with positive center. Then
p_eta=O_eta(0)/O_eta is bounded analytic, p_eta(0)=1, and
||p_eta f||=||p_eta O||<=O_eta(0). As eta decreases to zero,
log O_eta(0) tends to log O(0), by integrability of log|O|
(and boundedness of O). Taylor polynomials of p_eta converge
in H², retain constant term one, and multiplication by
the bounded f is continuous. Taking N to infinity first
and eta to zero second gives

    lim_(N->infty) epsilon_N = exp(2 B(1/2))-1.   (4)

This proof makes no assumption that the actual source is
outer. The inner factor cannot be annihilated by an analytic
polynomial inverse; it is precisely the nonrecoverable
positive comparison-norm defect. The exact output of (4) is
the critical-line information conservation error, not a
signed pairing or a physical dissipation assumption.

The previously established total-shear bound (thin seam
T4–T5) gives B(1/2)<=H_T/2<0.75e-12, so
0<=lim epsilon_N<3e-12, using exp(x)-1<=2x for 0<=x<=1.
This is an inherited strictly positive upper bound, not a
zero limit. More directly, PGS-T3's first divided-difference
sign implies B(b)/b decreases in b. Thus at the actual
EMK anchor b0=57/2,

    ||H|| <= B(b0)/log 2
          <=57 B(1/2)/log 2
          =57 log(1+lim epsilon_N)/(2 log 2).

This is a quantitative link to the retained native
absolute metric, not an improvement of RPT's separate
small bound on ||H||. If one proves lim epsilon_N=0 for this exact
source then B(1/2)=0, H=0, and PGS gives I_m=P_m for every
admitted anchor/order. Nothing is asserted about a finite
polynomial degree being sufficient to prove that limit.

## CIC-T3. Actual arithmetic Gram matrix without log-integral quadrature

Let L be the Volterra antiderivative, L v(y)=integral_0^y
v(t)dt. Define

    W_r=L^(r+1) g,   V_j=(I-L)^j W_0
       =sum_(r=0)^j (-1)^r binomial(j,r) W_r.

By (1), G(s)/s is the Laplace transform of W_0. Multiplication
by z=(s-1)/s=1-1/s is exactly I-L on this kernel. On the
boundary s=1/2+it, the circle measure is
dt/[2pi(1/4+t²)]=dt/(2pi |s|²). Laplace/Fourier Plancherel
on y>=0 therefore gives the exact Gram identity

    c_j=<f,z^j f>_H² = integral_0^infty exp(-y) V_0(y)V_j(y) dy.
    T_N=(c_|i-j|)_(0<=i,j<=N).
    ||p f||² = a^* T_N a, p(z)=sum a_j z^j.      (5)

Coefficients and kernels are real and multiplication by z
is an isometry of the boundary norm, hence the Toeplitz
entries and real symmetric c_j. Complex minimizers add a
nonnegative imaginary contribution and cannot improve the
real minimizer. Strict positive definiteness of T_N follows
because a nonzero polynomial times the nonzero analytic
f cannot vanish identically. Thus the finite minimum in T2
is unique by strict convexity and equals

    S_N=c_0-v^T T_tail^-1 v,  v=(c_1,...,c_N)^T,

where T_tail is the bottom-right N-by-N block and N=0
means S_0=c_0. Equivalently S_N=1/(T_N^-1)_(0,0).
These are exact finite arithmetic observables. They do not
require estimating log|zeta| near boundary zeros, and the
matrix is NOT the prior Lambda positive-real Toeplitz
matrix: it is the actual H² boundary inner product of
this analytic source and its finite inverse filters.

There is no exact finite p f=1: otherwise f=1/p rational,
and G(s), hence zeta(s), would be rational by the Cayley
change and identity theorem. The zeta continuation has
infinitely many trivial zeros and is nonzero at s>1, so
cannot be rational. Accordingly every finite epsilon_N>0,
even in the RH case. The missing conservation is an
asymptotic statement, not a finite rank identity.

## CIC-T4. Exact interval construction at integer arithmetic cuts

For n>=1 put ell_n=log((n+1)/n), y_n=log n. With local
coordinate u=y-y_n, g=g_n-n u and g_{n+1}=g_n-n ell_n+1.
All W_r on such an interval are polynomials:

    W_0(y_n+u)=W_0(y_n)+g_n u-n u²/2,
    W_r(y_n+u)=W_r(y_n)+integral_0^u W_(r-1)(y_n+t)dt for r>=1.

Initial values at y=0 are g_1=1 and W_r(0)=0. Thus all
integer-cut endpoint values and local V_j are obtained by
polynomial arithmetic and the actual ell_n, bounded by the
positive artanh series with rational remainder. Every
prefix contribution to (5) is an exact finite weighted
polynomial integral, using for integer k>=0

    integral_0^ell_n e^-u u^k du
      = k! [1 - (n/(n+1)) sum_(r=0)^k ell_n^r/r!].

The external e^-y_n=1/n is exact. This is an arithmetic
cut-by-cut realization, not a grid approximation of a
critical-line function. Outward interval rounding will
be applied in the certificate.

## CIC-T5. Source-specific repaired tail and absolute finite-energy certificates

A crude tail bound from g<=1+y/2 suffices for convergence,
but loses substantial precision for high Volterra powers.
We instead retain the original fractional-part fluctuation.
For integer M>=2 put Y=log M and

    E(v)=integral_Y^(Y+v) (r(t)-1/2)dt, v>=0.

On each full integer-x interval [n,n+1], subtract 1/n
inside integral_0^1 (t-1/2)/(n+t)dt: its absolute value is
<=1/(4n²) from integral |t-1/2| dt=1/4 and t<=1.
The last partial interval is <=1/(2M). Therefore by
sum_(n>=M) n^-2<=1/(M-1) and M>=2,

    |E(v)| <=1/[4(M-1)]+1/(2M) <=1/M.             (6)

Since R(Y+v)=R(Y)+v/2+E(v), integration of
g(Y+v)=1-r(Y+v)+R(Y+v) yields

    W_0(Y+v)=W_0(Y)+(R(Y)+1/2)v+v²/4
                            - E(v)+integral_0^v E(t)dt.

At this integer cut R(Y)=g_M-1. Let P_0(v) denote the
displayed quadratic part and recursively set
P_r(v)=W_r(Y)+integral_0^v P_(r-1)(t)dt.
Repeated integration of the error proves

    |W_r(Y+v)-P_r(v)| <= M^-1 [v^r/r!+v^(r+1)/(r+1)!].

Hence with Q_j=sum_(r<=j) (-1)^r binomial(j,r) P_r
and positive polynomial U_j=sum_(r<=j) binomial(j,r)
[v^r/r!+v^(r+1)/(r+1)!]/M,

    |V_j(Y+v)-Q_j(v)| <= U_j(v).
    |V_0 V_j-Q_0 Q_j|
       <= |Q_0| U_j + |Q_j| U_0+U_0 U_j.        (7)

All objects in (7) are known finite polynomials plus
rigorous interval endpoints. Bound absolute polynomials
by absolute coefficients for v>=0. Integrating e^-v v^k
over [0,infty) gives k!. The actual Gram tail thus equals
the exactly integrable polynomial product contribution
M^-1 integral e^-v Q_0 Q_j, with absolute error no more
than M^-1 times the factorial integral of the RHS of (7)
using coefficientwise absolute majors. No tail is set
to zero and no unknown zero is removed. For each fixed
j, W values at Y grow at most polynomially in Y by
g<=1+y/2, and this repair has error O_j(poly(log M)/M²).
This improves the crude tail's O_j(poly(log M)/M).
The certificate computes finite actual arithmetic Gram
intervals and their Schur complements with positive
interval pivots, plus explicit rational polynomial
multipliers. Using the same W_0 tail and integration by
parts, the replay independently encloses the exactly
conserved scalar integral integral exp(-y)g(y)dy=1. Finite N is not infinity;
the cert's bounds are not a measurement of (4).

## CIC-T6. Why naive actual Euler inverse transport does not close the proof

The natural normalized finite prime product multiplier
at the actual s=1 anchor is

    M_X(s)= product_(p<=X)(1-p^-s) / product_(p<=X)(1-p^-1).

It is bounded analytic in Re s>1/2 for finite X,
and M_X(1)=1. It is not a disk polynomial but is a
permitted bounded analytic inverse trial, so one could
approximate it by disk polynomials as in T2.

For any real fixed s>1, the numerator converges to the
strictly positive 1/zeta(s), while the denominator
tends to zero: its inverse is the positive sum of 1/n
over integers with all prime factors <=X, which includes
every n<=X, hence is at least the divergent harmonic sum.
Therefore |G(s) M_X(s)| tends to infinity for every such s.
Point evaluation in H² satisfies |h(z)|<=||h||/sqrt(1-|z|²)
by Cauchy–Schwarz on its Taylor coefficients. Fix any s>1
and corresponding interior z. The boundary norm of the
normalized inverse trial consequently diverges, rather
than approaching the conservation energy. This is an
actual arithmetic failure, not a synthetic prime model.

A more general obstruction if an off-line zero supplies
an actual interior disk zero z_rho !=0: every p f-1 with
p(0)=1 vanishes at 0 and equals -1 at z_rho. Applying
Cauchy–Schwarz to its nonconstant Taylor coefficients,

    epsilon_N >= (1-|z_rho|²)/|z_rho|² >0.        (8)

Thus inversion cannot erase the retained source pole/zero
information. This is consistent with (4) and with the
full native EMK distinction: curvature-compensated
residual and complete recoverability in FSO/SSFT do not
supply an analytic inverse in this positive norm. A
synthetic disk factor f(z)=1-a z (a>1), and its exact
Gram/Schur controls, make the same separation explicit;
it is NOT an actual Euler source, and its use does not
alter the original arithmetic.

## CIC-T7. Exact conservation result, attempted closure and decision

The constructive critical-line theorem is (3)–(7): actual
Euler coefficients define the exact real arithmetic
energy, full source tails are retained with explicit
precision, and the decreasing finite optimum has the
exact limiting strain in (4). Scalar source conservation
integral e^-y g=1 is proved and zero-free Gamma cancellation
from PGS is preserved. Native curvature control does
not imply that a bounded signed-source decoder is the
particular analytic inverse needed here.

To prove I_m=P_m, it is enough to construct explicit
actual-source p_N with p_N(0)=1 and ||p_N f-1||->0,
with a noncircular estimate controlling their full
arithmetic tails. Actual naive Euler inverse trials fail
(T6), while the outer-truncated inverse in T2 reaches only
the positive lower floor determined by B(1/2).
Finite Gram improvements or their inherited tiny limiting
upper bound cannot prove exact equality. This isolates a
concrete arithmetic recovery problem, rather than claiming
an RH-equivalent positivity premise as a newly proved law.

The finite certificates use integer-cut log intervals,
the actual source kernel and analytic tail bounds, direct
Euler/Laplace cross-control at a real anchor and exact
finite positive pivots. No independent critical-line
log integral was measured and no hypothetical zeros
were inserted into the actual source. Written proofs
establish general identities and convergence; finite
replay alone does not prove RH or the zero energy limit.

Replay: python -B verify_critical_line_information_conservation.py --check.
