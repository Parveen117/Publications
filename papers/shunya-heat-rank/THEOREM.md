# SHRP-1–8 — Śūnya uniform heat rank and index transport

31 December 2026 IST · Author: Monty.

Direct continuation of [SHUP, PR #454](https://github.com/Monty-Dabas/Publications/pull/454)
at 98ae9349ee29dca0d132218b46ed6ce93709c419, theorem
blob 5295cc2baf9a7db892b09b724821de37c2e0c0ee. Use SAAI interval
code blob 7cdc037d67f0ba0847a42172b3a874b9352c3566 and the
existing rigorous finite height T=3*10^12 (Platt–Trudgian,
[DOI](https://doi.org/10.1112/blms.12460)), not full RH. The
height is not reverified. Frozen definitions and evidence
remain unchanged. **RH OPEN.**

**Central results.** The entire actual derivative-recognition
tower has a negative index independent of positive heat time
and of any fixed discarded derivative prefix: exactly the
number of distinct off-real folded conjugate pairs. This is
an exact no-erasure/rank-transport result, not positivity.
An elementary damping closure proof avoids importing a
spectral representation assumption. The finite rank
propagation identity is the exact differential Jacobi
(Toda) identity; its missing input is curvature of the
log determinant, not scalar derivative positivity.
New actual prime–Gamma arithmetic supplies 16 separated
real marks. A real Gamma density estimate and a relative
polynomial tail inequality upgrade global all-shape heat
positivity from order five to order sixteen, without
enumerating zeros. Arbitrary finite rank is positive on a
rank-dependent sufficiently small-time interval. Neither
this nor the complete index-transport law closes RH.

## 0. Frozen definitions

Continue the actual folded source mu=c+id=(gamma-i delta)^2,
gamma>0, |delta|<1/2, c>0, |d|²<c+1/4, |mu|<c+1/2,
conjugate symmetry and positive integer multiplicities nu.
S=sum nu/(1+c)<infinity; inherited height gives d!=0
only if gamma>T. Each bounded c-prefix is finite by S.
Use H(t)=sum nu exp(-t mu), t>0, F_k=(-1)^k H^(k).
Local analytic differentiation follows from SHBU.
For nonnegative integer L and D>=1 define

    K_(L,D)(t)[i,j]=F_(2L+i+j)(t), 0<=i,j<D,
    Q_t(p)=sum nu exp(-t mu) p(mu)^2,

on real p(z)=z^L q(z), deg q<D. These analytic squares
are not absolute squares. The forms are real by conjugacy.
The case L=0 is the derivative Hankel bank used in SHUP.
Write D_n(t)=det K_(0,n)(t), D_0=1; the signed derivative
matrix [H^(i+j)] has the same determinant by congruence.

## SHRP-1. Exact heat lift and negative-index preservation

At fixed t>0 equip the space of conjugacy-compatible
evaluation sequences with the auxiliary estimate

    ||f||_t²=sum nu exp(-tc) |f(mu)|².

This weighted square-summability norm is only a convergence
estimate on the given source, not a new foundational metric
or a spectral postulate. Polynomial evaluations have finite
norm, and the actual bilinear trace B_t(f,g)=sum nu exp(-t mu)
f(mu)g(mu) obeys |B_t(f,g)|<=||f||_t||g||_t by Cauchy.
It therefore persists under convergence in this norm.

Let C_L be the closure of evaluations of real polynomials
divisible by z^L. For every real h with 0<h<t/2 and
every such polynomial p, Taylor polynomials for exp(-h z)
times p converge to exp(-h mu)p(mu) in ||.||_t.
Indeed the absolute partial sums and limit are bounded
by exp(h|mu|)|p(mu)|; the squared majorant is summable
since t-2h>0, |mu|<c+1/2, and S<infinity.
Multiplication by exp(-h mu) is a norm contraction
(c>0), so also maps C_L into C_L by passage to the
closure. Factoring any r>0 into finitely many such
increments proves exp(-r mu)p(mu) belongs to C_L
for arbitrary r, even when its single Taylor series
would not converge in that norm.

Now fix an arbitrary finite conjugate-symmetric set of
desired nonzero evaluations f, supported in a c-prefix
F={mu:c<=C0}. Include all marks at the cutoff. There
is a positive gap to the tail if nonempty, by bounded
prefix finiteness. For each r>0 interpolate a real
polynomial q_r of degree <|F| on F with data

    q_r(mu) = f(mu) exp(r(mu-C0)) / mu^L .

The mu are nonzero and the data are conjugacy-compatible.
Since c<=C0 these data are uniformly bounded in r, and
the fixed Lagrange basis bounds all q_r coefficients.
Thus

    f_r(mu)=exp(-r(mu-C0)) mu^L q_r(mu)

lies in C_L by damping transport and scalar multiplication.
On F it is exactly f. On the tail it tends pointwise
to zero, with a fixed polynomial bound in |mu| uniform
in r, square-summable with exp(-tc). Dominated convergence
gives ||f_r-f||_t->0. Hence every finitely supported
conjugacy-compatible sequence belongs to C_L, and
truncation proves density for the full normed sequence
space. This is a source-preserving lift: it does not
replace the source marks or assume their reality.

Let J_* be the number (possibly infinite) of DISTINCT
nonreal conjugate pairs of the actual folded source.
At a real mark Q_t contributes nu exp(-tc)x².
At a pair mu=c+id, conjugate(mu), let

    w=exp(-itd/2) f(mu).

The pair contributes 2nu exp(-tc)((Re w)^2-(Im w)^2).
In particular it has exactly one negative direction at
every positive time, no matter how small d or how large t.
If J_* is finite any negative subspace injects into its
J_* rotated imaginary evaluation coordinates, giving
negative index <=J_*. If infinite the upper bound is
automatic.

For the lower bound choose any finite number J of pairs.
Take finitely supported sequences f_j with rotated value
w=i on one selected pair and zero on all other marks
(and conjugate value at the other member). Their
B_t matrix is diagonal strictly negative. By density
choose polynomial evaluations divisible by z^L close
enough in ||.||_t to these J sequences. Continuity of B_t
gives strict negative definiteness on their span
(entrywise errors sufficiently small relative to the
smallest absolute diagonal); independence follows from
negative definiteness. They fit some finite degree D.
The negative indices are nondecreasing in D by restriction.
Therefore, in the extended nonnegative integers,

    sup_(D>=1) n_-(K_(L,D)(t)) = J_*    for ALL t>0, L>=0.     (1)

If J_* is finite the equality is eventually attained at
every fixed t,L. This is a full-tower invariant across
every positive heat scale and discarded derivative
prefix. It counts distinct pairs, not multiplicities or
SRCA's occurrence-slot feedback rank. The degree needed
to expose a pair is not bounded independent of the source.
No new assumption or unknown-source sampling is involved.

Consequently RH is equivalent to all-degree PSD of the
derivative bank at **any single fixed positive real time**,
even after any fixed discarded prefix. If RH is false,
every such time and prefix has some finite negative rank
witness. If RH is true, all these banks are strictly
positive: the actual source has infinitely many distinct
marks (H(t)->infinity as t decreases to zero from the
Gamma estimate of SHUP, impossible for a finite deck);
a nonzero polynomial cannot vanish on all of them.
This single-time proof differs from SAAI's bounded-radius
argument and SHBU's dyadic exponential-coordinate test:
the unbounded polynomial coordinate is handled by
iterated damping and absolutely controlled closure.

## SHRP-2. Exact rank recurrence and curvature obstruction

By differentiating the determinant D_n using columns,
all terms except the last vanish because F'_k=-F_(k+1).
So D_n' is minus the minor of the order-(n+1) matrix with
row indices 0,...,n-1 and column indices 0,...,n-2,n.
Differentiate this minor by rows; again only the final
row survives, giving D_n'' the minor with both row and
column indices 0,...,n-2,n. Apply the elementary
Desnanot–Jacobi identity to the order-(n+1) matrix
and its last two rows/columns (by polynomial identity,
it holds without any invertibility assumption):

    D_(n+1) D_(n-1) = D_n D_n'' - (D_n')².                 (2)

When D_(n-1),D_n>0 the next monic Schur pivot satisfies

    D_(n+1)/D_n = (D_n/D_(n-1)) (log D_n)''.              (3)

It is the exact local rank-transport formula. If all
preceding leading determinants are positive, a strictly
positive logarithmic curvature is necessary and sufficient
for adding the next positive direction. This is the
classical differential Hankel/Toda identity, not a
claim that Toda curvature is intrinsically positive.
All entries in (2) arise from actual H and its prime–Gamma
derivatives. The unknown sign has not been eliminated.
At a zero of D_n with D_(n-1)>0, (2) gives D_(n+1)<=0,
strict if D_n'!=0. More generally if D_n has a zero of
finite order r, then near it (log |D_n|)'' =
-r/(t-t*)²+O(1), so D_(n+1)<0 off the zero sufficiently
nearby if D_(n-1)>0 there.

For a simple exact synthetic control at t=0 use marks
1 and 2±i/2 of unit multiplicity. The moments give
D_1=3, D_2=1/2, D_3=-25/16. Indeed D_2'=1/2,
D_2''=-71/8, so (2) has D_3*D_1=-75/16.
The leading lower ranks are positive but the next
curvature is negative. These are exact rational jets
of a finite synthetic heat function, not actual xi
and not evidence of a low off-real zero. It disproves
a purely algebraic rank-positivity induction.

## SHRP-3. Sixteen actual separated real marks by prime arithmetic

Take D=16, B=10^22 and sep=2^-64. At fresh s=53 and s=55,
use actual prime–Gamma moments h_1,...,h_32, with two
prime-power cutoffs 128 and 256 and Gamma shifts 512 and
768. Intersect outward intervals. For a=(s-1/2)^2,
u=a/(a+mu), SHUP gives U=sum nu|u|<=A/c_T, and the
certificate fresh U,S upper bounds <32. The bounded
0<c<=B prefix is entirely real by B<T²-1/4. As in SHUP
enclose its h_k^B in h_k ± U(a/(a+B))^(k-1), k>=2.

For the real prefix Gram of powers u¹,...,u^16, choose
monic polynomials q_j of degree j=0,...,15 by rational
orthogonalization at the midpoint of the moment
intervals, rounding intermediate coefficients to a
2^-192 grid. Use basis polynomials b_j=u q_j(u) times
positive dyadic scales s_j, chosen to keep midpoint
diagonal sizes near one. This is just selection of
an invertible triangular preconditioner; midpoint
inertia is NOT evidence for positivity. Evaluate each
b_i b_j against the original outward prefix moments:
if coefficient v_k multiplies moment with midpoint
m_k and radius e_k, bound that entry by
sum v_k m_k ± sum |v_k|e_k, with exact fractions.
The fresh certificate proves for every row the diagonal
lower endpoint minus the sum of absolute off-diagonal
upper bounds >1/2. Thus the actual preconditioned
Gram exceeds (1/2) I (use 2|x_i x_j|<=x_i²+x_j²).
Any monic degree-16 polynomial in u with zero constant
term has last coefficient 1/s_15 in this basis.
Its squared norm on the actual prefix is at least
1/(2 s_15²), at both anchors 2^-63.

If there are no 16 marks mutually c-separated by sep,
choose a maximal separated set of J<=15. Every mark
lies within sep of a representative or is that mark.
The monic p(u)=u^(16-J) prod_(j=1)^J (u-u_j)
then obeys |p(u)|<=u sep/a on the whole prefix
(use |du/dc|<=1/a, all u in (0,1)).
Hence its squared norm <=U(sep/a)², which the exact
certificate places below the monic norm lower bound
at both anchors. Contradiction. Sixteen actual
distinct real marks in (0,B], pairwise separated
by at least sep, are proved without naming their
positions, simplicity, or count of remaining marks.

## SHRP-4. Direct real Gamma density and small-time rank bound

Use SHUP's exact formula H(t)=exp(t/4)+
[psi(1/4)-log(pi)+I(t)-2P(t)]/(4 sqrt(pi t)),
where g(v)=exp(-v/4)/(1-exp(-v)),
I(t)=integral g(v)(1-exp(-v²/(16t)))dv and
P(t)=sum Lambda(n)n^(-1/2)exp(-log(n)²/(4t)).
The classical Gaussian cosine integral implies that
the archimedean term, excluding exp(t/4), equals

    (1/(2 pi)) integral_(y>0) exp(-t y²) A(y) dy,
    A(y)=psi(1/4)-log(pi)+
         integral_(v>0) g(v)(1-cos(vy/2)) dv.             (4)

The inner integral is finite, since near zero
1-cos(vy/2)<=v² y²/8 and g(v)<=1/v+1; at infinity
g decays exponentially. It grows at most quadratically
in y. Nonnegative interchange for the integral of
1-cos and Gaussian integration prove (4); the
signed constant is separate. Polynomial derivatives
are integrable on compact positive t intervals.

Fresh exact rational Gamma/log intervals give
psi(1/4)-log(pi)>-7 and log(2)>2/3. In particular A>-7.
For y>=Y=2^20, integrate from v=2/y to 1, using
g(v)>=1/v-1/4 (SHUP). The subtractive term costs
at most 1/2. After w=vy/2, integration by parts
gives |integral_1^R cos(w)/w dw|<=3 for R>=1:
the boundary terms are bounded by 1+1/R and
the remaining integral by 1-1/R (the looser 3 is safe).
Thus A(y)>log(y/2)-21/2>2 for y>=Y.

Normalize the quadratic derivative form on scaled
polynomials p(t mu) by multiplying by 4 sqrt(pi t).
The pole exp(t/4) contributes a nonnegative term
(analytic square at the real node -1/4). Under x=t y²,
the Gamma contribution becomes exactly

    integral_(x>0) p(x)^2 A(sqrt(x/t)) dW(x),
    dW(x)=x^(-1/2)exp(-x)dx/sqrt(pi).

Write ||p||_W²=integral p² dW. The monic generalized
Laguerre polynomials for this weight are

    P_j(x)=sum_(k=0)^j (-1)^(j-k) binom(j,k) a_j/a_k x^k,
    a_j=(1/2)_rising(j).

They satisfy integral P_i P_j dW=delta_ij j! a_j,
by the Rodrigues expression (-1)^j x^(1/2) exp(x)
times the j-th derivative of x^(j-1/2)exp(-x):
integrate by parts j times against a degree <=j
polynomial, boundary terms vanish and the leading
coefficient is one. The certificate checks finite
Gram identities exactly as well.

If deg p<D and 0<=x<=1/(4D), then
a_k>=2^-k, so |P_j(x)|<=a_j(1+2x)^j<2a_j
for j<D, since exp(1/2)<2. Cauchy in this orthogonal
basis and a_j/j!<=1 give point evaluation bound

    |p(x)|²<=4D ||p||_W².

Hence whenever tY²<=1/(4D),

    integral_0^(tY²) p(x)^2 dW(x)
        <=8D Y sqrt(t) ||p||_W².

With the high and low bounds on A, the Gamma part
of the normalized form is therefore at least

    (2-72D Y sqrt(t)) ||p||_W².                           (5)

At t<=t0=2^-64 and D=16 the lower factor is 55/32>1.
This uses the exact real Gamma density rather than
entrywise estimates of its high derivatives, allowing
higher rank without severe monomial conditioning.

## SHRP-5. Prime perturbation and arbitrary finite rank near zero

For u_n=log(n)²/(4t), t<=t0, split u_n/2 into two
halves. Since log(n)>=1/2,

    u_n/2 >= 128 log(n) + 1/(64t).

Indeed the first half >=log(n)/(32t), the other
>=1/(64t). As Lambda(n)<=n,
sum Lambda(n)n^-1/2 exp(-u_n/2) <= exp(-1/(64t)),
using sum_(n>=2)n^-127 <1. SHUP's exact derivative
polynomials R_j(v) satisfy R_1=-v,
R_(j+1)=(v-j)R_j-v R_j'. The absolute derivative
bound for p(t), here P the PRIME SUM, is

    |t^j P^(j)(t)| <= b_j exp(-1/(64t)),
    b_0=1, b_j=sum_l |r_jl| 2^l l!, j>=1,

since v^l exp(-v)<=2^l l! exp(-v/2).
For the prime term -2P/(4 sqrt(pi t)), each k-th
scaled normalized derivative is bounded in magnitude
by E_k(t)=2 exp(-1/(64t)) sum_(j=0)^k
binom(k,j) a_(k-j) b_j, using Leibniz.

In basis P_j/j! with squared W norms a_j/j!, each
prime Gram entry is bounded by the sum of E_k(t)
times absolute coefficients of the product of the
two basis polynomials. For D=16 use
exp(-1/(64t)) <=16! (64 t0)^16 (elementary exponential
series). The certificate computes these rational
row bounds; their maximum is less than half the
smallest basis squared W norm. Hence the prime term
has absolute form value <(1/2)||p||_W². Equations (4),
(5), plus the nonnegative pole, prove K_(0,16)(t)
strictly positive for all 0<t<=t0.

There is a stronger unlimited-rank *local* statement:
for ANY fixed finite degree D, (5) exceeds 1 once
t is sufficiently small (choose tY²<=1/(4D),
72D Y sqrt(t)<1). The finite E_k coefficient sums
are fixed rational numbers, and exp(-1/(64t))<=64t
makes their preconditioned row error smaller than
half the positive minimum W norm for sufficiently
small t. These explicit inequalities give a
computable rank-dependent rational time threshold
(e.g. test t=2^-b by increasing even b). This proves
strict positivity of each finite rank on some whole
interval (0,t_D], WITHOUT fixing the rank in advance.
For arbitrary fixed L, apply the result at degree
D+L (size of the full matrix), then restrict to the
subspace z^L polynomials. It does not give one t_D
valid for all D. By (1), existence of a single
positive time at which every rank is PSD would
already imply RH.

## SHRP-6. Relative polynomial tail control, all large times

Take the 16 real witnesses c_j from SHRP-3. For an
arbitrary real polynomial p of degree <D=16, Lagrange
interpolation and Cauchy give

    |p(mu)|² <= D sum_j |p(c_j)|²
                [(1+c+B)/sep]^(2(D-1)).

This follows by bounding numerators |mu-c_k|<=1+c+B
and denominators |c_j-c_k|>=sep. The real-source
positive form Q_real >= exp(-tB) sum_j |p(c_j)|²,
strictly positive for p nonzero. For a nonreal mark
c>=C=T²/2>2B, also 1+c+B<=2(1+c). Thus after summing
the absolute contribution of all nonreal marks and
using S,

    |Q_nonreal|/Q_real <=
    D S (2/sep)^(2(D-1)) sup_(c>=C)
        (1+c)^(2D-1) exp(-t0 c/2),    t>=t0.             (6)

The supremum is at C because t0(1+C)>2(2D-1).
Here 1+C<2^85, log 2<1, t0 C/2>100000, and
(2/sep)=2^65. The log of the positive power factors
is at most 2(D-1)*65+(2D-1)*85<10000.
With S<32 the right side <D*32 exp(-90000)
<=D*32/90001<1/2. Thus strict positivity holds for
every t>=t0, and the proof gives a relative lower
bound Q_t>(1/2) Q_real, not a common Euclidean
eigenvalue bound or assumptions on the unknown
nonreal count. The relative interpolation inequality
has degree-linear exponent, instead of the
degree-squared determinant tail bound of SHUP.
It applies to arbitrary polynomial counters on the
same real witness span; no fixed p is assumed.

Combine with SHRP-5: the actual derivative bank is
strictly positive through order sixteen for EVERY t>0.
By SHUP-6's already proved two-step Wronskian-to-
collocation argument (now with n<=16), all ordered
positive nodes x_i,y_j satisfy

    det[H(x_i+y_j)] >0, m<=16.                            (7)

In particular the symmetric heat Gram is strictly
positive for any distinct positive time nodes of
size <=16, PSD for repeated nodes, without restriction
on scale, spacing or shape. This is actual arithmetic
global rank extension, not sampling 16 times.
There is no arbitrary-dimension conclusion.

## SHRP-7. Uniform finite-rank negative controls

The exact phase block in SHRP-1 has determinant
-(2nu exp(-tc))²<0 throughout transport. The verifier
checks rational unit phases (not actual zero weights)
and the rank recurrence on a separate exact rational
conjugate deck. A stronger high-pair control shows
even (7) cannot close RH on its own. Take D=16 real
marks 1,...,D and one pair C_s±i d_s with C_s=T²+1,
d_s=2^-25000, all unit multiplicity. The geometry is
admissible, S<32, and the large-time relative bound
(6) holds with B=D, sep=1 (or the weaker actual
constants) for t>=t0.

For 0<=t<=t0, first set d_s=0 in the finite labeled
Cauchy–Binet determinant (SHUP-5); the real prefix
subset gives D_m(t)>=exp(-D² t0)>1/4 for m<=D.
Vary displacement from 0 to d_s. Each subset has
at most D(D-1) Vandermonde factors, |factor|<=
R=2C_s+2<2^86, displacement derivative <=2;
the exponential derivative <=2t<=2. There are at
most 2^(D+2) subsets, and weights unit. So the
absolute derivative bound is
2^(D+2)(2D(D-1)+2)R^(D(D-1))<2^22000.
The total determinant perturbation <2^-3000<1/4.
This proves all-time rank <=16 and hence kernel
positivity through 16 on this synthetic deck, yet
at full interpolation rank its signed index is
exactly one at EVERY positive time by (1).
An exact rational full-rank proxy independently
checks inertia (17,1,0); it is not an evaluation
of the tiny displacement or of actual xi.

The same construction works qualitatively for any
prescribed finite D: take D real nodes 1,...,D,
a sufficiently high conjugate pair above T and
a sufficiently small nonzero displacement. For
t>=1 the bound (6) with t0=1, B=D and sep=1
goes to zero as the high pair real part increases;
for 0<=t<=1 all leading real-prefix determinants
have a strictly positive lower bound exp(-D²),
so continuity on the compact time-displacement
rectangle permits a nonzero displacement small
enough. This proves that no general finite-rank
induction can follow solely from strip geometry,
absolute summability and all-time finite positivity.
The synthetic decks do NOT obey the actual prime–
Gamma identity, so this does not rule out further
actual arithmetic theorems.

## SHRP-8. Exact remaining gate and replay

The finite tower has been advanced from order five
to sixteen. The complete tower negative index is
exactly transport-invariant (1), so heat stabilization
or rotating phase cannot erase a negative direction
that exists in the genuine completed source.
The exact propagation rule (3) reduces a strict
positive induction to the sign of (log D_n)''
at arbitrary rank, not an amplitude cutoff.
To close RH it still suffices to prove all-degree
PSD at one fixed positive time, or strict curvature
propagation with appropriate initial conditions there.
Neither the fixed-rank uniform bound nor a threshold
t_D depending on rank supplies that. No actual
negative count, exact off-diagonal elimination,
uniform arbitrary-rank margin or RH proof is claimed.

verify.py runs new outward actual prime–Gamma moments
at 53 and 55, rational preconditioner/cover inequalities,
Gamma density constants and Laguerre Gram/error bounds,
relative-tail inequalities, exact Toda controls and
finite synthetic index/perturbation controls. The
proofs (not finite computations) give the infinite
index and analytic all-time implications. No previous
certificate replay or unknown zero location calculation;
the inherited height is explicitly not reverified.

**RH OPEN.**
