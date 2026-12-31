# SHDC-1–8 — Śūnya discrete intrinsic curvature and rank 2^28

31 December 2026 IST · Author: Monty.

Continuation of [SHLC, PR #456](https://github.com/Monty-Dabas/Publications/pull/456)
pinned at 1c893487ad3d22dfafff084b88026b7e3d8238d5,
theorem blob 47876dc2742a121a74915fe095a6c8eddcb8b510.
SAAI interval-code blob 7cdc037d67f0ba0847a42172b3a874b9352c3566.
All frozen definitions, actual source and previous proof files
unchanged. The inherited proved finite height T=3*10^12
(Platt–Trudgian, [DOI](https://doi.org/10.1112/blms.12460))
is not reverified. No new foundation, physics law or
unproved positivity assumption. **RH OPEN.**

**Central results.** Use the actual discrete source's absolute
weighted square estimate rather than a continuous reference
as the exact intrinsic comparison. Each new polynomial rank
adds a positive rank-one operator in the rotated imaginary
pair coordinates. This operator converges strongly to identity
on the full nonreal-pair coordinate space, without assuming
that that space is nonempty. The exact rank-update threshold
is 1/2; its completed trace budget equals the number of
distinct off-real pairs. An exact determinant and curvature
factorization identifies the residual quantity that must be
controlled. Separately, a sharper real Gamma lower estimate
and hard-edge polynomial bound improve the rank–time cone to
D t <= 2^-17. The weighted covering contradiction and
relative *discrete* interpolation bound then prove uniform
positive heat rank 2^28=268435456 for every positive real
time, without enumerating marks or allocating a huge matrix.
These finite bounds cannot settle the intrinsic completed
index or RH. No actual unknown pair count is evaluated.

## 0. Frozen source and forms

Use SHRP/SHLC's folded mu=c+id=(gamma-i delta)^2,
gamma>0, |delta|<1/2, c>0, |mu|<c+1/2, conjugacy,
positive integer multiplicities nu, and
S=sum nu/(1+c)<infinity. The inherited height implies
d!=0 only if gamma>T and then c>=C=T²/2. Bounded c
prefixes are finite. Fresh actual prime–Gamma h_1
intervals at s=46 and 48 with cutoffs 160,320 and
Gamma shifts 224,320 establish S<32 using the pinned
source norm formula. This is an actual arithmetic bound.

Let H(t)=sum nu exp(-t mu), t>0, F_k=(-1)^k H^(k),
K_(L,D)=[F_(2L+i+j)]_(0<=i,j<D), D_n=det K_(0,n),
D_0=1. Polynomial candidates p(z)=z^L q(z) with real
coefficients, deg q<D, for integer L>=0. The actual
analytic bilinear trace Q_t(p,q)=sum nu exp(-t mu)p(mu)q(mu)
is real by conjugacy. Local differentiation and absolute
sums justified in SHBU and SHRP. Do not replace analytic
squares by absolute squares in this trace.

## SHDC-1. Exact intrinsic pair-coordinate rank update

At any fixed t>0 use the auxiliary positive estimate
on the actual discrete source

    P_t(p,q)=sum nu exp(-tc) Re[p(mu) conjugate(q(mu))].

For nonzero polynomials this is strictly positive:
there are infinitely many distinct actual marks (the
small-time divergence H(t)->infinity from SHUP precludes
a finite deck), and a nonzero polynomial has finitely
many roots. For each distinct nonreal pair choose its
representative mu_j with d_j>0. Define coordinates

    a_j(p)=sqrt(2nu_j) exp(-t c_j/2)
                  Re(exp(-it d_j/2) p(mu_j)),
    b_j(p)=sqrt(2nu_j) exp(-t c_j/2)
                  Im(exp(-it d_j/2) p(mu_j)).

Real marks contribute analogous real coordinates
sqrt(nu)exp(-tc/2)p(c). Denote b_t(p)=(b_j(p)) in the
real square-summable pair-coordinate sequence space
(empty space if there are no pairs). Direct expansion
at each conjugate pair yields

    Q_t(p,p)=P_t(p,p)-2 ||b_t(p)||²,
    ||b_t(p)||²<=P_t(p,p).                               (1)

The positive square estimate is merely an algebraic
comparison in the existing deck, not a replacement
metric assumed for the system, and not a spectral
reality axiom.

For fixed L,t apply real Gram–Schmidt in P_t to
z^L,z^(L+1),..., choosing the positive leading coefficient;
let e_j be the resulting P_t-orthonormal polynomial
of degree L+j. Put w_j=b_t(e_j), and define finite-rank
operator on the pair space

    M_D=sum_(j=0)^(D-1) w_j tensor w_j, M_0=0.

For any pair vector y, finite Bessel inequality (view y
as a sequence having exclusively the rotated imaginary
coordinates, then project onto e_0,...,e_(D-1)) gives
sum_(j<D) <y,w_j>²<=||y||². Hence the exact rank update

    0<=M_D<=I,
    M_(D+1)=M_D+w_D tensor w_D.                          (2)

This is unconditional at every time and discarded
prefix. In the P_t-orthonormal polynomial basis write
V_D x=sum_(j<D) x_j w_j. The signed trace Gram is
I_D-2 V_D^*V_D, with M_D=V_D V_D^*. By equality of
nonzero eigenvalues of V_D^*V_D and V_D V_D^* (apply
V_D or V_D^* to eigenvectors for nonzero eigenvalues):

    n_-(K_(L,D)) = number of eigenvalues of M_D >1/2,
    n_0(K_(L,D)) = multiplicity of eigenvalue 1/2,
    K_(L,D) PSD iff ||M_D||<=1/2,
    K_(L,D) PD iff ||M_D||<1/2.                          (3)

Use operator norm zero on the empty pair space.
This is the exact discrete comparison, without a
continuous Gamma reference. It neither assumes nor
asserts smallness of M_D in arbitrary rank.

## SHDC-2. Complete recognition saturation and exact correction memory

By SHRP-1's iterated damping and polynomial-closure
proof, evaluations of z^L times polynomials are dense
in the actual conjugacy-compatible weighted square
sequence space, for every fixed t,L. Rotation at
each nonreal pair is an isometry in this estimate.
In particular any pure imaginary pair-coordinate
vector y, with all real coordinates zero, can be
approximated arbitrarily closely in P_t norm.
Its orthogonal projection onto the polynomial tower
through degree L+D-1 is the closest vector in that
finite space and has squared norm
sum_(j<D) <y,w_j>². Distance tends to zero by density,
and thus

    <y,M_D y> -> ||y||²  for every y,
    M_D -> I strongly on the pair space.                (4)

For the strong assertion use 0<=M_D<=I and
||(I-M_D)y||²<=<y,(I-M_D)y>. This proof uses only
the weighted source completion already established
in SHRP; no Hilbert-space physical primitive.

If there are J_* distinct nonreal pairs (possibly
infinite), monotone summation over the coordinate
basis in (4) gives the exact trace budget

    sum_(j>=0) ||w_j||² = lim_D Tr M_D = J_*.             (5)

If J_* is finite, convergence is also in operator
norm on that finite coordinate space. For any finite
selection of pairs, the compression of M_D to their
span converges to its identity; hence when a pair
exists, at some finite D its threshold 1/2 must be
crossed. This also recovers the full negative-index
theorem of SHRP: every finite selection eventually
has all eigenvalues above threshold, whereas
n_-(K)<=J_* at every rank. Crucially the *complete*
rotated imaginary-coordinate strength saturates at
one, NOT at zero, for an existing pair. This is an
intrinsic correction-memory law. It does not prove
the actual pair space is empty.

## SHDC-3. Determinant gate and exact intrinsic curvature factor

Write P_(L,D) for the positive discrete Gram of
P_t on z^L,...,z^(L+D-1). Define
Delta_(L,D)=det P_(L,D)>0 (Delta_(L,0)=1).
Finite congruence in the orthonormal basis and
Sylvester's determinant identity give

    det K_(L,D) = Delta_(L,D) d_D,
    d_D=det(I_D-2 V_D^*V_D)=det_fin(I-2M_D).              (6)

Here det_fin means restrict to the finite-dimensional
span of w_0,...,w_(D-1), with identity on its
orthogonal complement; the extra unit eigenvalues
do not alter determinants. If I-2 M_D invertible,
the ordinary matrix determinant lemma on the span
also including w_D gives

    d_(D+1)/d_D = 1-2 r_D,
    r_D=<w_D,(I-2 M_D)^(-1) w_D>.                        (7)

If K_(L,D) positive definite, the inverse is positive;
then r_D>=0 and the exact next Schur pivot equals

    det K_(L,D+1)/det K_(L,D)
       = (Delta_(L,D+1)/Delta_(L,D)) (1-2 r_D).

Therefore next strict positivity iff r_D<1/2,
singular at equality, one new negative direction
if r_D>1/2 with prior rank positive. This is not an
ad hoc cutoff or a decimal residue test.

For the derivative tower L=0, where D_(n-1),D_n>0
with the requisite prior banks positive, the
SHRP differential Jacobi identity gives the exact
intrinsic curvature factorization

    (log D_n(t))''
      = [Delta_(0,n+1) Delta_(0,n-1)/Delta_(0,n)^2]
           [(1-2 r_n)/(1-2 r_(n-1))].                   (8)

All quantities are evaluated at the same t. The
reference factor is strictly positive but r_n still
has to be controlled. Equation (8) means that no
uniform physical curvature sign follows just from
rank stabilization: loss at the threshold remains
possible. The reference P_t depends on the genuine
folded locations including the unknown ones, so this
reformulation is exact but NOT an independently
computable prime-only formula for r_n. The actual
arithmetic tests below instead bound the Q_t form
directly and thereby imply the relative threshold
for the declared ranks.

A small certificate checks the two-pair finite deck
with two real marks and two distinct nonreal pairs
of multiplicity 2, exact t=0 weights, and separately
rational rotation phases of unit norm as algebraic
controls. It verifies the rank-at-most-one PSD
increments, contractions, determinant and local
gate factorization, and full pair saturation M_6=I_2
with signed inertia (4,2,0). The rotated rational
phases are proxies, not evaluated actual zero phases.

## SHDC-4. Sharper actual logarithmic Gamma mass estimate

Keep SHLC's scaled form B_t(p)=4sqrt(pi t) Q_t(p(t .)),
its auxiliary W weight x^(-1/2)exp(-x)dx/sqrt(pi),
and real Gamma density A(y). Use a sharper positive
lower envelope for the same g(v):

    1/(1-exp(-v)) >= 1/v+1/2.

Indeed coth(v/2)>=2/v from tanh x<=x (derivative
at most one and tanh 0=0). Hence
g(v)>=exp(-v/4)(1/v+1/2).
The two elementary integrals of (1-cos(vy/2))
against exp(-v/4)/v and exp(-v/4)/2 are respectively

    (1/2)log(1+4y²),  2[1-1/(1+4y²)].

The first follows by differentiating in y and
integrating the exponential sine integral from y=0;
the second is the exponential cosine integral.
Write c_g=psi(1/4)-log(pi). For y>0, set
u=4y²/(1+4y²) in (0,1). Thus

    A(y)-log y >= c_g+log 2-(1/2)log u+2u
               >= c_g+2log 2+1/2,                     (9)

since -log(u)/2+2u is minimized at u=1/4.
A fresh outward rational digamma check proves
c_g>-43/8, log2>693/1000, log(4/3)>28/100.
This sharper density comparison uses the actual
Gamma factor and is not a presumed real divisor.

For SHLC's monic Laguerre family L_j, a_j=(1/2)_rising(j),
improve the coefficient bound to
(a_j/j!)²<=1/(2j+1). Induct by
((2j-1)/(2j))²<= (2j-1)/(2j+1) for j>=1.
Then sum_(j<D) a_j/j!<=sqrt(2D), by integrating convex
(2x)^(-1/2) over intervals [j,j+1] and bounding its
value at the midpoint. For |x|<=1/(9D),
|L_j(x)|<=a_j exp(2j|x|) and exp(4/9)<exp(1/2)<5/3
(the latter follows by bounding the exponential
series tail after order two by a geometric series).
Cauchy in the orthogonal basis gives

    |p(x)|² <=(5/3)sqrt(2D)||p||_W², deg p<D.

Normalize ||p||_W=1. On [0,r] with r<=1/(9D), the
probability p²dW has mass <=3sqrt(D r), since
(10/3)sqrt(2/pi)<3. Integrating the negative log
tail from log(9D) now costs <=2, as in SHLC-1.
Therefore E log X>=-log(9D)-2, and (9) yields

    Gamma form >= [
       (1/2)log(1/(Dt))+c_g+log(4/3)-1/2 ]||p||_W².    (10)

This is a quantitative logarithmic lower bound
from exact elementary Gamma integrals and a
polynomial-space estimate, independent of degree
enumeration. The SHLC upper bound
[(1/2)log(D/t)+23]||p||_W² is unchanged.

## SHDC-5. Expanded arbitrary-rank curvature cone

Use SHLC-2's Hermite translation estimate for the
*whole* Gaussian prime quadratic form. For
D t<=2^-17 the same sufficient inequality
256 D t<(log 2)² holds, as does log2/(8t)>128.
Its absolute relative norm is therefore at most
2 sum_(n>=2)n^-127<1/1024 using Lambda(n)<=n.
No individual zero location enters the argument.
The nonnegative pole term from SHLC is at most
128 sqrt(Dt)||p||_W² <=(1/2)||p||_W² in this cone.
Combine (10) and these estimates to get

    alpha(t,D)||p||_W² <= B_t(p) <= beta(t,D)||p||_W²,
    alpha=(1/2)log(1/(Dt))-28/5,
    beta=(1/2)log(D/t)+24,
                    Dt <= 2^-17, deg p<D.              (11)

Indeed -43/8+28/100-1/2-1/1024>-28/5,
and alpha>17*(693/1000)/2-28/5=581/2000>1/4.
All constants are rationally checked against
actual Gamma and prime source quantities.

This enlarges the preceding 2^-52 rank–time cone by
a factor 2^35. From SHLC's monic Schur-pivot
comparison, now with the strengthened alpha/beta,
for every n>=1 and (n+1)t<=2^-17 we get

    (alpha/beta) n(n-1/2)
      <= t²(log D_n(t))''
      <= (beta/alpha) n(n-1/2),                        (12)

using D=n+1 in the constants. The previous fixed-rank
limit remains intact. In particular at any fixed
time t in this range not only is the actual Q_t
positive to floor(2^-17/t), the intrinsic threshold
||M_D||<1/2 follows for the declared ranks L=0 by (3),
and for discarded derivative prefix L by restriction
whenever (L+D)t<=2^-17. Neither this bound nor the
cone comparison is asserted for arbitrary fixed-time
rank. SHLC's discrete/continuous comparison obstruction
under hypothetical RH remains in force.

## SHDC-6. Analytically force 2^28 separated actual marks

Take D=2^28=268435456, t*=2^-45, B=10^24,
sep=2^-40, m=2(D-1). Thus D t*=2^-17 and B<T²-1/4.
Every actual mark c<=B is real. Suppose there are
fewer than D pairwise sep-separated such marks.
Greedy maximal cover supplies J<=D-1 representatives.
Let p_0 be monic degree D-1 with these scaled roots
t*c_j and enough zero roots to complete the degree
(if none exist use all zero roots). Normalize p=p_0/
||p_0||_W; monic norm >=1 by Laguerre extremality.
The SHLC-4 weighted derivative inequality

    |p'(x)|exp(-x/2)<=8(m+1)^(5/4)   (x>=0)

holds for this normalization regardless of coefficients.
Every low mark has scaled distance <=t* sep to a root.
Integrating along the short segment and comparing
weights (exp(t* sep/2)<2) gives
|p(t*c)|exp(-t*c/2)<=16 t* sep (m+1)^(5/4).
The total multiplicity in c<=B is <=S(1+B), so the
normalized low-square form in (11) is bounded above by

    4 sqrt(pi t*) S(1+B) *256 (t* sep)^2 (m+1)^3
           <= 1/256,

using 4sqrt(pi t*)<2^-19, S(1+B)<2^86,
m+1<2^29. On the omitted tail c>B, since roots of
p_0 lie in [0,t*B] and ||p_0||_W>=1,
|p(t*mu)|<=(3t*c)^(D-1). The normalized absolute tail
is at most

    4sqrt(pi t*) S sup_(c>=B)
       (1+c)(3t*c)^(2D-2) exp(-t*c).

The sup is at B because t*B>2D-1. Using 3t*B<2^37,
1+B<2^81 and 4sqrt(pi t*)S<2^8, the log power bound
is <89+37(2D-2). The exact rational gap

    t*B - [89+37(2D-2)] > 8*10^9

gives an absolute tail bound <1/(8*10^9+1). Their
sum is <1/4, contradicting the lower bound
B_(t*)(p)>=alpha(t*,D)>1/4 from (11).
Therefore **at least 268435456 distinct real actual
marks in (0,B] exist, with mutual c-separation
at least 2^-40.** Their positions are not computed;
this is a separated bounded-prefix existence proof,
not a new zero height, new simplicity claim, or
evaluation of the off-real count. The proof uses
no huge polynomial representation in the verifier;
the polynomial is quantified in the written
covering contradiction.

## SHDC-7. Global finite rank 2^28 and a matching obstruction

For t>=t*, interpolate at those D separated real
witnesses and apply SHRP's relative tail inequality.
For nonzero real polynomial f of degree <D, its actual
real-sector Q_real is strictly positive, and

    |Q_nonreal|/Q_real <= D S (2/sep)^(2(D-1)) *
            sup_(c>=C) (1+c)^(2D-1) exp(-t*c/2).        (13)

This is an intrinsic comparison to the actual real
discrete sector, not uniform domination by W. It
follows from Lagrange interpolation, Cauchy, and
|mu-c_j|<=2(1+c), using C>2B. The sup is at C
since t*(1+C)>2(2D-1). Now 1+C<2^82, 2/sep=2^41,
log 2<7/10. The exact exponent gap is

    t*C/2 - (7/10)[41*2(D-1)+82(2D-1)] >10^10.

Hence the relative nonreal contribution is less
than D*32 exp(-10^10) <=2 D*32/10^20 <1/2.
Combining with (11) for t<=t*, the actual K_(0,D)(t)
is strictly positive at every positive t.
Inherit SHUP's two-step Wronskian proof to conclude
strict total positivity of the heat-sum kernel
through order D=268435456 for any increasing
positive node arrays, no restriction on scales
or shape. Inherit the exact Toda identity to obtain
strict logarithmic determinant curvature through
n=D-1=268435455 for every positive t, and (3) to
obtain ||M_D(t,L=0)||<1/2. Restrict to smaller
discarded-prefix banks whenever L+dimension<=D.
This is an analytic rank bound, NOT a computed
268-million-dimensional determinant or confidence
statistic. Incomplete finite ranks cannot measure
distance from RH.

Explicit synthetic counterclass at the full stated
finite rank: take D real marks 1,...,D and one
conjugate pair C_s±i d_s, C_s=T²+1,
d_s=2^(-10^20), unit multiplicities. The exponent is
symbolic, not materialized in code. Geometry is
admissible since gamma²>=C_s>T² and
delta²=d_s²/(4gamma²)<1/4. Here S<32 from
harmonic grouping, and (13) holds for t>=t* even
using the weaker actual prefix constants. For
0<=t<=t*, initially set d_s=0, use the labeled
finite Vandermonde determinant expansion; each
leading D_j, j<=D, has contribution at least
exp(-D²t*)=exp(-2048)>2^-4096 from one real subset.
Vary displacement to d_s. Every Vandermonde
factor <=R=2C_s+2<2^86 with derivative <=2,
exponential derivative <=2t<=2, number of subsets
<=2^(D+2), and at most D(D-1) factors per term.
The displacement derivative is bounded by

    2^(D+2)(2D(D-1)+2)R^(D(D-1))
      < 2^[D+2+58+86D(D-1)].

The integer exponent plus 4096 is strictly below
10^20, so the perturbation is less than 2^-4096.
Hence all leading positive determinants remain
positive uniformly through rank D, even though the
synthetic pair exists and its completed M_D tower
crosses the threshold at higher rank. This deck
does not satisfy the actual prime–Gamma identity.
It proves the logical limitation of the broad
finite-rank conclusion, not anything about actual
unknown zeros.

## SHDC-8. Exact gate, evidence and scope

The intrinsic comparison replaces continuous
Gamma domination for the *exact* rank-update
identity and exposes the residual r_D in (7).
All-degree positivity at any fixed positive
time would force J_*=0 by (2)–(5). Conversely RH
gives empty pair space and every finite rank
strictly positive. This is a new exact reformulation
of the existing RH-equivalent index gate and
correction-memory conservation, not a derivation
of arbitrary-rank sign from actual arithmetic.
The finite all-time and growing-rank cone estimates
are genuine strengthened actual form bounds, but
they still cannot eliminate the residual at a
single fixed time. There is no proof that the
remaining pair budget is zero.

verify.py checks fresh actual source norm and
Gamma/log constants; hard-edge and contour
inequalities; exact rational witness and tail
constants, using only ordinary-size numbers;
two-pair rank-one saturation and determinant
gate controls; symbolic high-rank negative control.
Analytic proofs carry the unlimited cone and finite
268435456-dimensional conclusion. Normal and
optimized replay receipts are byte-identical.
No unknown zero locations, new height, replay of
old certificates, giant matrices, or new
foundational assumptions. **RH OPEN.**
