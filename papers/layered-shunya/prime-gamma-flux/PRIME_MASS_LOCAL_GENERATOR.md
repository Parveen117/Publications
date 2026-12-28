# PML-T1–5 — Actual prime-mass local generator and quadratic/linear stability separation

29 December 2026 IST. Continuation of FSO PR #379 exact head
3357093075ee679da5ff34a9335493722cd3a040. This is an independent
arithmetic test of the proposed consecutive-cut induction, not an
assumption of exact local equality. It finds a stronger local law
directly using actual prime-power weights: after dividing the oriented
metric step by actual logarithmic von Mangoldt mass insertion, the
step tends to the original absolute generator H. The quadratic
consecutive-cut reserve is absolutely summable unconditionally, while
the directed source strain has no cancellation. Thus even summable
relative quadratic errors do not close RH. No new zero verification.

## 0. Actual source and arithmetic

Use [RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md),
[FSO](FIXED_ORIGIN_SHUNYA_METRIC.md),
[SIF](SHUNYA_INFORMATION_FLATNESS.md), and [SSC](SHUNYA_SCALE_CORRELATION.md).
Retain the exact original signed source and the positive comparison
carrier. H is FSO's bounded selfadjoint generator with reciprocal
fiber eigenvalues ±z_mu, |z_mu|<=d=||H||<10^-23. H=0 iff RH.
The actual archive pin is
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d.
FSO-T4 gives |z_mu|<=3 k_mu/100 for native k_mu=|4v_mu|,
and FSO-T5 preserves the complete unweighted source memory.
All height and source facts are inherited, not freshly verified.

Let p_j be the jth actual prime, p_1=2. Write X=p_j, Y=p_(j+1),
psi(X)=sum_(n<=X) Lambda_vM(n), with the actual log p weight on
every prime power including composite prime powers. Define actual
averaged fixed-origin metric

    A(X)=sum_(n<=X) Lambda_vM(n) n^H / psi(X)
        = X^H m_X(-H),

where m_X is RPT's relative metric function. Scalar spectral
expressions use A_X(z) and m_X(z) at any |z|<=d.
Define the positive operator B_j=A(Y) A(X)^-1, equal to the
FSO two-independent-window quotient, now at consecutive primes.
All operators here are functions of H, not general time-varying
noncommuting matrices. Define actual mass coordinates

    s_j=log(psi(Y)/psi(X))>0,
    eta_j=(psi(Y)-psi(X))/psi(Y)=1-exp(-s_j),
    ell_j=log(Y/X)>0.

The mathematical induction target is an invariant positive
metric on the actual carrier, not a declaration that each normalized
cut has unit scalar mass. All scale coordinates are dimensionless.

## PML-T1. All-log shrinking consecutive mass intervals

The classical PNT input already used in RPT and PSB gives for every
fixed A>0, psi(u)=u+O_A(u/(log u)^A). It gives the same bound for
theta(u)=sum_(p<=u) log p, since
0<=psi(u)-theta(u)<=sqrt(u) (log u)^2/log 2 for u>=2:
sum over exponents 2<=k<=log u/log 2; each involves at most sqrt(u)
bases and weights <=log u. For sufficiently large X and fixed A,
take y=X(1+C_A/(log X)^A). For a sufficiently large constant C_A,
the two PNT error estimates imply theta(y)-theta(X)>0. Thus
Y<=y and ell_j=O_A((log X)^-A). From the same psi asymptotic,

    s_j=ell_j+O_A((log X)^-A)
       =O_A((log X)^-A),  0<eta_j<=s_j.            (1)

In particular consecutive mass intervals shrink, without any
unproved prime-gap conjecture or RH. The identity

    sum_(j=1)^N s_j=log(psi(p_(N+1))/psi(2))

diverges as N->infinity. The quadratic mesh energy is nevertheless
finite. Partition j by p_j in [2^r,2^(r+1)). For all sufficiently
large r, Y<2X and by telescoping and psi(u)~u,

    sum_(j in block r) s_j <= log(psi(2^(r+2))/psi(2^r))=O(1).

If the block is empty its sum is zero; otherwise the first and last
cutoffs lie in the stated range. Hence (1) gives for every A>1

    sum_(j in block r) s_j²=O_A(r^-A).

Sum dyadic blocks. For any prescribed B>0 choose A>B+1:

    sum_(p_j>=X) s_j²=O_B((log X)^-B).             (2)

Finite early intervals do not affect convergence. This is an
actual prime-power mass statement, not counting ordinal steps.

## PML-T2. Exact mass insertion law and a stronger local generator

Let N_j(z) be the normalized weighted average of n^z for X<n<=Y,
with the same actual von Mangoldt weights divided by psi(Y)-psi(X).
There is always positive mass, at least the weight of Y. Then

    A_Y(z)=(1-eta_j) A_X(z)+eta_j N_j(z),
    R_j(z)=N_j(z)/A_X(z),
    B_j(z)=1+eta_j(R_j(z)-1).                     (3)

The last equation is exact. Each new n is greater than each old n.
Therefore R_j(z)>1 if z>0, R_j(z)<1 if z<0, R_j(0)=1. These
strict inequalities hold for arbitrary real z in the admitted
interval; no cancellation between new positive prime weights.

Moreover N_j(z)/X^z lies between min(1,exp(z ell_j)) and
max(1,exp(z ell_j)). Thus uniformly for |z|<=d it equals
1+O_A((log X)^-A) by T1. RPT's PNT limit at every fixed log order
is m_X(-z)=(1+z)^-1+O_A((log X)^-A) uniformly on |z|<=d.
These functions and inverses are uniformly bounded. Hence

    R_j(z)=1+z+O_A((log X)^-A).

Now eta_j tends to zero, eta_j/s_j=1+O(s_j)
(using the exact eta=1-exp(-s)), and
log(1+eta u)=eta u+O(eta² u²) uniformly for bounded u
as eta->0. Apply this to u=R_j-1. By functional calculus,

    || log B_j / s_j - H || = O_A((log p_j)^-A)  (4)

for every fixed A>0. This is the new actual local generator
law: the step normalized by logarithmic von Mangoldt mass,
not by a prime's ordinal position, selects H. Unlike dividing
a coarse already-small relative error by an arbitrary step,
(3) keeps the same vanishing eta factor in both numerator
and denominator. No positive-metric invariance is presumed.

A quantitative finite-window bound useful for T3:
for all sufficiently large j, ell_j<=1. RPT's integral proof
gives pointwise |m_X(-z)-1|<=96|z|/(1-|z|)<=97|z|.
For q=|z|<=10^-23 the inequalities
|N_j(z)/X^z-1|<=2q, m_X(-z)>=1-97q imply

    |R_j(z)-1| <=99 q/(1-97q) <=100 q.

Use |log(1+u)|<=|u|/(1-|u|), |u|<=100q eta_j,
to obtain

    |log B_j(z)|<=101 q eta_j<=101 q s_j.         (5)

The last two constants use q<=10^-23. This estimates actual
small strain on individual modes, not only the whole norm.
For the finitely many initial larger gaps, the operator logs
are still bounded and the following summability is unchanged.

## PML-T3. Finite total quadratic reserve for the actual primes

Let L_j=log B_j and E_j=cosh(L_j)-I=(B_j+B_j^-1)/2-I.
E_j>=0. By (5), for large j ||L_j||<=101 d s_j<=1.
For |u|<=1, 0<=cosh u-1<=u², so

    ||E_j|| <=101² d² s_j².

Combine with (2). The series sum_j E_j converges absolutely
in operator norm UNCONDITIONALLY, and its tail is
O_B(d² (log X)^-B) for every fixed B>0 as X->infinity.
This is stronger than each consecutive relative error
tending to zero. FSO-T4 further implies on every actual mode
for large j

    |L_j(z_mu)| <=(303/100) k_mu s_j,
    E_j(z_mu) <=(303/100)^2 k_mu² s_j².

In particular the full source comparison-seed sum of E_j
is finite: seed norm squared sum |w|<=2. The signed readout
can also be bounded via its continuity. No original source
is erased and no claim about the sum of absolute metric
growth exponents follows from this quadratic convergence.

The normalized quadratic mesh diagnostic is exact in the limit:

    E_j/s_j² -> H²/2 in operator norm.            (6)

Indeed L_j/s_j is uniformly bounded by T2 and tends to H.
For |u|<=1, |cosh u-1-u²/2|<=u⁴ (by the same series),
so ||E_j/s_j²-(L_j/s_j)²/2|| <=101^4 d^4 s_j².
This yields (6). The local leading coefficient is not
forced to vanish by merely summable errors.

## PML-T4. Directed strain has no cancellation: exact path variation

Use the bounded scalar sign(H), with sign(0)=0, on the spectral
carrier. By the strict modewise inequalities in (3),

    |L_j|=sign(H) L_j.

Therefore for any finite sequence of consecutive prime cuts,

    sum_(j=1)^N |L_j|
      = sign(H) log(A(p_(N+1)) A(2)^-1)
      = | log(A(p_(N+1)) A(2)^-1) |.             (7)

The last equality uses the same sign on every step: all commute
and every nonzero mode has a consistent sign. This is an exact
operator variation identity, not just an upper bound or a sum
of norms on changing maximizing fibers.

Since A(2)=2^H and A(X)=X^H m_X(-H), the inverse and norm of
m_X(-H) are uniformly bounded by RPT. Its log is uniformly
bounded, and

    ||sum_(j=1)^N |L_j||| = d log(p_(N+1)/2)+O(1).
                                                           (8)

Specifically the error in (8) is at most ||log m_X(-H)||.
Consequently a single off-axis actual mode (d>0) would force
unbounded directed variation, in spite of T3's finite quadratic
reserve. The sum of operator norms of L_j also diverges in that
case, since it is at least the norm of (7). Neither the native
curvature bound in T3 nor positive insertion masses can cancel
this oriented variation. In the RH case H=0, each L_j=0 exactly.

This distinguishes the actual signed source pairing, which
U(t) exactly preserves, from the positive information metric
on the complete carrier, which is the unresolved constraint.

## PML-T5. Decision on induction and the actual open gate

One may propagate exact isometry of every consecutive cut by
induction; however, (1)–(8) prove that small, vanishing, even
absolutely summable consecutive quadratic errors do not supply
that premise. The correct source-specific local target is a
superquadratic estimate E_j=o(s_j²), or cancellation of the
leading directed generator log B_j=o(s_j). By (4) and (6) this
would force H=0, but it is not proved by the previous geometric
gates. In fact normalized actual prime-mass inserts recover the
same unresolved strain, rather than renormalizing it away.

Separating exact synthetic arithmetic control: use an oriented
scalar z=1 with ordinary uniform positive
integer masses on successive integers n=1,2,... (NOT a model
of the actual Riemann source or its weights). At z=1,
A_N=(N+1)/2, B_N=(N+2)/(N+1); symmetric defect
(B_N+B_N^-1)/2-1=1/[2(N+1)(N+2)]. The total quadratic
defect telescopes to 1/4 from N=1 indefinitely, but product
B_N=(N+2)/2 diverges. The separation is real, not an
implicit inference about the Riemann spectrum.

New proof results: the local source generator law with all-log
rates (T2), absolute convergence and tail bounds of the actual
prime-mass quadratic metric defect (T3), and the exact
no-cancellation oriented variation identity (T4). These go
beyond a further formal RH equivalence and identify why local
metric normalization cannot remove the required first-order
arithmetic strain. T5 is a research decision, not RH closure.
A future advance must use additional arithmetic information
capable of forcing that coefficient to vanish. Exact finite
replay checks actual prime-power support and insertion log
weights via rational enclosures, spectral surrogate identities,
source pins and numerical constants. It does not compute new
zeros, verify the infinite series, or prove RH.

Replay: python -B verify_prime_mass_local_generator.py --check.
