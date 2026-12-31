# SHUP-1–9 — Śūnya heat uniform positivity

31 December 2026 IST · Author: Monty.

Follow-up to [SHBU-1–8, PR #453](https://github.com/Monty-Dabas/Publications/pull/453)
at 9a9521a214f294c0f66e726445c061176c71885d, theorem blob
def4fdd97abf5ee65b7be5e2efd1f5026bc3eef7; SAAI interval
code blob 7cdc037d67f0ba0847a42172b3a874b9352c3566.
All frozen cut, divisor, recognition and heat definitions are
unchanged. Use the inherited rigorous finite height T=3*10^12
of Platt and Trudgian ([published theorem](https://doi.org/10.1112/blms.12460)),
not full RH. The height is not reverified here. **RH OPEN.**

**Results.** Fresh bounded arithmetic moments force at least
five distinct real folded marks, pairwise separated by one,
in a declared bounded prefix without locating them. Using
that witness, the inherited height, and a finite absolute
source norm, the actual heat trace has strict alternating
derivatives of every integer order k=0,...,46,874,999,999
uniformly for ALL positive times. This is an analytic
inequality, not billions of numerical derivative evaluations.

More strongly, all leading derivative Hankel determinants
through dimension five are strictly positive for EVERY
positive time. The small-time proof uses the actual Gaussian
prime–Gamma formula, derivative estimates and an explicit
rational positive reference matrix. The large-time proof
uses real-prefix Vandermonde lower bounds against the
possible nonreal tail. An elementary two-step Wronskian
argument then gives strict total positivity of the actual
heat kernel H(x+y) through order five, for arbitrary ordered
positive x and y points, in particular all symmetric heat
banks of dimension at most five at every scale/shape.
No uniform-in-dimension claim follows. Exact synthetic
controls satisfy both finite-order statements but have a
nonreal pair, illustrating why the remaining all-degree
RH gate is still open.

## 0. Actual folded source and conventions

Inherit mu=c+id=(gamma-i delta)^2, gamma>0, |delta|<1/2,
c=gamma²-delta²>0; d=-2 gamma delta, |d|<gamma,
|mu|=gamma²+delta²<c+1/2, conjugacy, integer positive
multiplicity nu. T=3*10^12 implies if d!=0 then gamma>T.
All sums over distinct marks are weighted by multiplicity.
Set a=(s-1/2)^2, u=a/(a+mu), h_k=sum nu u^k, A=h_1.
As inherited from SRCA and SHBU,

    U=sum nu |u| ≤ A/c_T,
    S=sum nu/(1+c) ≤ (1+1/(2a)) A/c_T,
    c_T=1-1/(2T²).

The positive-real-time actual heat trace is
H(t)=sum nu exp(-t mu), with local differentiation
to all finite orders as justified in SHBU.
Write F_k(t)=(-1)^k H^(k)(t), real by conjugacy.
All arithmetic source values used below are the legitimate
prime–Gamma log derivative or its finite Taylor coefficients,
with conservative outward intervals.

## SHUP-1. Five separated real witnesses from actual arithmetic

Choose B=10^12, well below T²-1/4 (folded units of c).
At fresh anchor s=49 (and independently s=51) compute
h_1 through h_10 by the pinned SAAI outward Taylor routine,
two prime-power cutoffs and Gamma shifts. The certificate
establishes U<32 and S<32 at these anchors.

For the bounded source with 0<c≤B, every actual mark is
real by the inherited height. Its moments h_k^B are
unknown individually but enclosed from the full arithmetic:

    |h_k-h_k^B| ≤ U [a/(a+B)]^(k-1), k≥2.

Indeed every omitted mark c>B has |u|≤a/(a+c)<a/(a+B),
and use sum nu |u|=U. Enclose the actual 5×5 low-prefix
monomial Gram, exponents 1,...,5, by these intervals.
The executable certifies every positive Schur pivot.
The last pivot p_5 has strictly positive lower bound
larger than U/a²; the certificate uses the upper bound
on U in this comparison. This is a statement about
actual bounded source moments, not a guessed zero deck.

Suppose that no five marks in that bounded source are
pairwise c-separated by at least one. Choose a maximal
unit-separated set of J≤4 representatives by greedily
adding marks until none more can be added. The finite
bounded prefix is nonempty because its Gram is positive;
maximality implies every low mark is within distance <1
of a representative (or is itself a representative).
For corresponding positive real u_j in (0,1), take the
monic degree-five polynomial

    p(u) = u^(5-J) prod_(j=1)^J (u-u_j).

It has no constant term. Each low u lies within 1/a of
some u_j because u(c)=a/(a+c) has |u'(c)|≤1/a for c>0.
All other |u-u_j|<1 and u^(5-J)≤u. Thus

    sum_low nu p(u)^2 ≤ U/a².

But among monic degree-five polynomials with no constant
term the minimum squared norm on the low real bank is
exactly the fifth Schur pivot p_5 (complete the square
in the leading positive 4×4 Gram). This contradicts
the certified p_5>U/a². Therefore five distinct real
marks exist in (0,B], pairwise c-separated by at least
one. In particular one of them has c_0≥1. No exact
position, multiplicity beyond ≥1, or number of other
low or high marks is inferred.

## SHUP-2. Uniform alternating derivatives through a huge finite order

Let K=T/64-1=46,874,999,999 (T is divisible by 64).
For 0≤k≤K and every t>0, write the actual derivative

    F_k(t)=sum nu |mu|^k exp(-tc) cos(k arg(mu)-t d).

The real marks contribute nonnegative terms; the witness
c_0 in [1,B] contributes at least exp(-Bt). We bound only
potentially negative terms of the nonreal marks. For
gamma>T, |arg(mu)|≤|d|/c≤2/gamma. Hence k|arg(mu)|<1/32.
If the cosine is negative then
|k arg(mu)-td|≥pi/2>3/2. Since |d|<gamma, this implies
t gamma>1. Also c-B≥15 gamma²/16, because
gamma²/16≥T²/16>B+1/4. Thus for such a term

    |mu|^k exp(-tc)/exp(-Bt)
       ≤ (2 gamma²)^k exp(-15 gamma/16).

To sum, multiply and divide by 1+c≤2 gamma². Consequently
the negative part divided by exp(-Bt) is bounded by

    S sup_(gamma≥T) (2 gamma²)^(k+1) exp(-15 gamma/16).

The logarithmic derivative of the expression in the
supremum is 2(k+1)/gamma-15/16<0, since k+1≤T/64.
Fresh rational log enclosure gives log(2T²)<59. At T
its logarithm is thus at most
(59/64-15/16)T=-T/64. Hence

    F_k(t) ≥ [1-S exp(-T/64)] exp(-Bt)
             > (1/2) exp(-Bt),                          (1)

simultaneously for all real t>0 and integer 0≤k≤K.
The last strict inequality is elementary (S<32 and
exp(T/64)≥1+T/64). No high-order derivatives are
evaluated individually. This is positivity for
46,875,000,000 alternating derivative orders including
order zero, conditional only on the proved finite
height and exact actual arithmetic; finite in order,
not complete monotonicity of all orders.

For forward difference Delta_h f(t)=f(t+h)-f(t), h>0,
iteration of the fundamental theorem of calculus gives

    (-1)^r Delta_h^r F_j(t)
       = integral_[0,h]^r F_(j+r)(t+sum v_i) dv >0

whenever j+r≤K (for r=0 use (1)). Thus the same result
holds for all dyadic or arbitrary positive step
finite-difference tests through that total order,
with no restriction on t or step length.

Alternating derivative or difference signs alone are
not asserted to imply any higher Gram positivity; the
following separate argument establishes a finite
dimension uniform matrix theorem.

## SHUP-3. Exact small-time derivative Gram reduction

Use the actual Gaussian trace identity of SHBU,

    H(t)=G(t)/(4 sqrt(pi t)),
    G(t)=E(t)+psi(1/4)-log(pi)+I(t)-2P(t),
    E(t)=4 sqrt(pi t) exp(t/4),
    I(t)=integral_0^infinity g(y)(1-e^(-v))dy,
    g(y)=e^(-y/4)/(1-e^(-y)),  v=y²/(16t),
    P(t)=sum_n Lambda(n) n^(-1/2) exp(-log(n)²/(4t)).

Fix t0=2^(-64), so the first interval is 0<t≤t0.
For all y>0, the elementary bounds from
1-e^-y≥y/(1+y), 1-e^-y≤y, and e^(-y/4)≥1-y/4 give
1/y-1/4≤g(y)≤1/y+1; if the lower bound becomes
negative it is trivial. In particular |g(y)-1/y|≤1.
For 0<t≤t0 use y from 4 sqrt(t) to 1:

    I(t) ≥ log(1/(4 sqrt(t)))-1/4-1
          ≥30 log(2)-5/4 ≥55/4.

For the penalty term integrate e^(-v)/y over that
range, substitute y/(4 sqrt(t)), and bound the
resulting integral from 1 to infinity by one.
Actual rational psi and log(pi) enclosures give
psi(1/4)-log(pi)>-7. For n≥2 let u_n=log(n)²/(4t);
then u_n/2≥128 log n since log n≥1/2 and t≤t0.
Using Lambda(n)≤n,

    sum_n Lambda(n)n^(-1/2)e^(-u_n/2)
       ≤ sum_(n≥2) n^-127 ≤ 2^-127+2^-126/126 <2^-100.

In particular P(t)≤2^-100, and E≥0. Thus G(t)>6.

For any fixed derivative j≥1 define the exact
polynomial R_j(v) by

    t^j (d/dt)^j (1-e^-v)=e^-v R_j(v),
    R_1(v)=-v,
    R_(j+1)(v)=(v-j) R_j(v)-v R_j'(v).

The recurrence follows from t dv/dt=-v. It gives no
constant term. For R_j(v)=sum r_jl v^l, substitute
v=y²/(16t), dy/y=dv/(2v) to get the principal part

    integral (1/y)e^-v R_j(v) dy
        = (1/2) sum_(l≥1) r_jl (l-1)!.

For j=1,...,8 this equals exactly
(-1)^j (j-1)!/2 (the verifier checks the polynomial
identity by exact rational recurrence; equivalently
differentiate the logarithmic integral). The part
g(y)-1/y has absolute contribution at most

    2 sqrt(t) sum_l |r_jl| Gamma(l+1/2)
      ≤4 sqrt(t) sum_l |r_jl| l!.

Here Gamma(l+1/2)≤sqrt(pi) l!<2l!, using its elementary
half-integer recurrence. For the prime term, the same
polynomial with opposite sign and u_n in place of v
gives

    |t^j P^(j)| ≤ 2^-100 sum_l |r_jl| 2^l l!,

because u^l e^-u≤2^l l! e^-u/2. These differentiations
are legitimate on compact positive time intervals:
near y=0 the integral derivatives contain at least
a factor v, and the Gaussian and prime tails dominate
the fixed derivative polynomials.

For E(t), the Leibniz rule with E<2^-28 and t≤1 gives

    |t^j E^(j)| ≤ 2^-28 sum_(l=0)^j binom(j,l)
                 |(1/2)_falling(j-l)| (1/4)^l.

The certificate sets a single rational remainder bound
rho_j equal to the sum of these three upper bounds
(with sqrt(t)≤2^-32, twice the prime bound).
It follows uniformly for 0<t≤t0 and 1≤j≤8 that

    |t^j G^(j) - (-1)^j (j-1)!/2| ≤ rho_j.               (2)

No asymptotic O-symbol is used to discard an error
in this positivity calculation.

## SHUP-4. Strict positive derivative Hankel through dimension five, small time

Let a_k=(1/2)_rising(k), a'_k=derivative of
(alpha)_rising(k) at alpha=1/2, with a_0=1, a'_0=0.
Leibniz applied to H=G/(4 sqrt(pi t)) gives

    4 sqrt(pi) t^(k+1/2) F_k(t)
      = a_k G(t) + (1/2) a'_k + error_k,
    |error_k| ≤ sum_(j=1)^k binom(k,j) a_(k-j) rho_j,

for k=0,...,8. For the log term one uses
sum_(j=1)^k binom(k,j) a_(k-j)(j-1)!=a'_k, either
from the rising-factorial Vandermonde identity
differentiated at a zero second parameter or by
the rational recurrence, checked explicitly.

Let M=[a_(i+j)], M'=[a'_(i+j)], 0≤i,j<5.
M is strictly positive definite since a_k is the
k-th moment of x^(-1/2)e^-x dx/sqrt(pi) on x>0.
The verifier proves by exact rational inertia that

    6M+(1/2)M' -(1/20) Identity_5 is positive definite.

Because G(t)>6, the reference G(t)M+M'/2 therefore has
smallest eigenvalue greater than 1/20.
The computed entrywise remainder bounds in (2) yield
operator norm ≤5 max_(0≤k≤8)|error_k|<1/20. Consequently

    [4 sqrt(pi) t^(i+j+1/2) F_(i+j)(t)]_(i,j=0)^4

is strictly positive definite for all 0<t≤t0. It
is congruent, up to a positive scalar, to the
derivative Hankel [H^(i+j)(t)] by a diagonal matrix
of signed powers (-t)^i. Hence every leading
derivative Hankel through dimension five is
strictly positive on the entire small-time regime.
Only an exact rational reference and rigorously
bounded perturbation were used; no numerical
eigenvalue sign is extrapolated in time.

## SHUP-5. Strict positive derivative Hankel through dimension five, large time

Let m=1,...,5. Absolute summability of the differentiated
heat traces implies the Cauchy–Binet determinant formula

    D_m(t)=det[H^(i+j)(t)]_(i,j=0)^(m-1)
      = sum_(distinct unordered subsets F, |F|=m)
          (prod_(mu in F) nu exp(-t mu))
          prod_(mu,lambda in F, mu before lambda) (mu-lambda)^2.

The signs from the derivative factors (-1)^i cancel
in the determinant by congruence. For a finite deck
this is ordinary Cauchy–Binet with transpose, not adjoint;
pass to the whole source by absolute convergence
(polynomial growth times exp(-tc), and (1) from SHBU).
The determinant is real by conjugacy.

The all-real subset terms are nonnegative. SHUP-1
provides m distinct real marks c≤B, pairwise separated
by ≥1; that single subset yields at least exp(-mBt).
Every remaining subset has at least one nonreal mark,
so y=sum_F c≥C=T²/2. For t≥t0 and m≤5,
y-mB≥y/2 (C>2mB) and
|mu-lambda|≤c_mu+c_lambda+1≤1+y.
After dividing by exp(-mBt) and inserting each
(1+c) from S, the total absolute nonreal contribution
is bounded by

    S^m sup_(y≥C) (1+y)^(m²) exp(-t0 y/2).

Here the exponent m² is m(m-1) from the squared
Vandermonde plus m from the S weights. Bounding
unordered subsets by all ordered tuples is safe;
the absolute weights sum to at most S^m. The
supremum is at C since t0(1+C)>2*5². The verifier
checks 1+C<2^85, so log(1+C)<85, and t0 C/2>100000.
Therefore the bound is less than

    32^5 exp(25*85-100000)
       < 32^5 exp(-10000) ≤ 6*32^5/10000³ < 1/2.

Consequently for every m=1,...,5 and every t≥t0,

    D_m(t) > (1/2) exp(-m B t).                           (3)

Together with SHUP-4, Sylvester's criterion proves
strict derivative Hankel positivity through
dimension five uniformly for ALL positive t.
SHUP-2 also establishes scalar signs of far
higher order, but it is not used as a surrogate
for these determinant inequalities.

## SHUP-6. Uniform arbitrary-shape heat-kernel positivity

We give the standard elementary Wronskian-to-collocation
argument rather than infer arbitrary-node positivity
from a few equally spaced grids.

Lemma: if real functions f_1,...,f_m on an interval
are sufficiently differentiable and all their leading
Wronskians W(f_1,...,f_j) are strictly positive
for 1≤j≤m, then det[f_k(x_i)]_(i,k=1)^j>0 for every
j≤m and every strictly increasing x_1,...,x_j.
Proof by induction. f_1>0. Factor f_1(x_i) from row i,
write g_k=f_k/f_1 (g_1=1), subtract each successive
row's predecessor starting at the bottom and expand
the first column. The resulting (j-1)-determinant
has entries integral_(x_i)^(x_(i+1)) g'_(k+1)(v) dv.
By multilinearity integrate the determinant of the
g' functions at ordered points over the product of
these intervals. The leading Wronskians of the g'
functions are positive by
W(f_1,...,f_j)=f_1^j W(g'_2,...,g'_j), obtained by
elementary derivative row operations. Induction
therefore makes the integrand positive in the
interiors. This proves the lemma.

For fixed x>0, apply the lemma to f_j(y)=H^(j-1)(x+y).
Its leading Wronskians are exactly D_j(x+y)>0
through j=5 as proved above. Hence determinants of
the derivatives collocated at any ordered positive
y_1,...,y_j are strictly positive. For a fixed ordered
y-set consider g_j(x)=H(x+y_j); its leading
Wronskians are the transposes of those collocation
determinants and are therefore positive for all x>0.
Apply the lemma a second time. We have proved

    det[H(x_i+y_j)]_(i,j=1)^m >0
    for 1≤m≤5 and all
    0<x_1<...<x_m, 0<y_1<...<y_m.                      (4)

This is strict total positivity through order five
of the actual heat-sum kernel. In particular any
symmetric heat Gram [H(t_i+t_j)] for at most five
distinct positive nodes is positive definite; for
repeated nodes it is positive semidefinite by
combining duplicate coordinates. Every dyadic shift,
step, and shape through that dimension is covered,
not merely selected numerical test grids. No common
positive eigenvalue margin across all such shapes
is claimed (nodes can coalesce or times diverge).
The Wronskian argument is classical; the new scoped
content is the actual arithmetic global sign input
proved in SHUP-1 to SHUP-5.

## SHUP-7. Why even these uniform finite results do not close RH

A rigorous artificial counterclass has the same
qualitative geometry, real low witnesses, and small
absolute source norm, but is not actual xi.
Take five real marks 1,2,3,4,5 and a conjugate pair
C_s±i d_s with C_s=T²+1 and d_s=2^-2048, all of
multiplicity one. The folded strip is admissible:
gamma²≥C_s>T², delta²=d_s²/(4 gamma²)<1/4.
S<32. Thus the proof of (1) applies, using the
real witness and the same constants.

The large-time proof of (3) also applies directly.
For 0<t≤t0, initially set d_s=0 treating the two
identical high real marks as labels in the same
finite Cauchy–Binet expansion. The all-real
determinant of order m≤5 is at least exp(-m B t)
> exp(-1)>1/4. Vary the high imaginary displacement
from zero to d_s. In each labeled subset (at most
2^7 subsets), the squared Vandermonde has at most
m(m-1)≤20 linear factors of absolute value ≤
R=2 C_s+2<2^86, each with derivative in displacement
of absolute value at most 2. The derivative of the
exponential term has absolute value at most 2t≤2
(the real parts are fixed positive). The derivative
of the whole determinant in the displacement is
therefore bounded by 2^7 (40+2) R^20 <2^1733.
Changing the displacement by d_s changes the
determinant by less than 2^-315<1/4. Thus every
leading determinant through order five remains
strictly positive, and the same Wronskian lemma
gives all-shape dimension-five heat positivity.
This establishes an explicit all-time finite-order
negative control for the possible inference to
all orders.

Nevertheless the pair is nonreal. At dyadic step
eta=1 the exponential-coordinate nodes
exp(-mu) have five distinct positive real values
and a distinct nonreal conjugate pair (0<d_s<pi).
For the full degree-seven evaluation bank, the
interpolation inertia formula of SAAI gives
six positive and one negative direction exactly.
Thus scalar sign positivity to K and all-time
kernel positivity through dimension five do not
force RH in this geometric class. A finite rational
seven-node exponential-coordinate proxy independently
checks the same (6,1,0) inertia in the executable.
The proxy is not a numerical evaluation of the
tiny synthetic imaginary displacement or actual zeros.

This does not exclude a further actual arithmetic
induction to arbitrary degree. It shows that neither
a fixed derivative-order cutoff (even tens of billions)
nor a fixed all-time positive kernel order can itself
be treated as the infinite-recognition closure.

## SHUP-8. Exact arithmetic and analytic certificates

The executable imports pinned SAAI interval functions,
without replaying its previous certificate, and checks:
fresh h_1,...,h_10 at s=49 and s=51 with separate
128/256 prime-power cutoffs and Gamma shifts; U,S
upper bounds; bounded-prefix tail intervals; exact
outward Schur pivots and the five-real-mark covering
contradiction; rational log and phase threshold
inequalities; actual digamma and Gaussian-prime
bounds; exact polynomial derivative recurrences and
rational small-time Gram margin/error; large-time
negative determinant bound; and synthetic negative
controls. The written proofs establish the all-time
inferences. The executable does not loop through the
huge derivative range, evaluate unknown zero positions,
or certify a new height. The exact interval endpoint
data, not decimal displays, determine the inequalities.

## SHUP-9. Precise remaining RH gate

The all-degree all-scale dyadic heat positivity
condition of SHBU remains equivalent to RH. Equations
(1), (3), (4) certify enormous finite scalar order and
genuinely uniform time/shape positivity through a
fixed kernel dimension, but no extrapolation to
unbounded degree. Higher-degree Gram margins, real
prefix witness ranks and nonreal determinant-tail
control are the specific missing pieces. The
synthetic negative control forbids treating these
finite conclusions as an actual off-real count.
No new foundational assumptions, no physical law
or energy claim, and no alteration of RH.

**RH OPEN.**
