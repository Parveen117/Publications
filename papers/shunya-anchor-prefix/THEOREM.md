# SAAP-1–9 — Śūnya anchor-flow and arithmetic prefix recovery

31 December 2026 IST · Author: Monty.

Follow-up to [SAAI-1–7, PR #451](https://github.com/Monty-Dabas/Publications/pull/451)
at 26de2267b4815fa7d7adf0a0b3da5d7634db48fc; theorem blob
2bc7a3fb3a42b78a8b4a2a1e070edc833848d7f4, interval-code blob
7cdc037d67f0ba0847a42172b3a874b9352c3566. Actual source,
folding, cut, rank, arithmetic normalization, and inherited
verified height use the pinned antecedents of SAAI/SRCA.
No frozen text or certificate is modified. **RH OPEN.**

Two independent routes are examined. Anchor flow gives an
exact determinant differential identity and a first-boundary
condition for any induction of signed positivity. Radial
prefix recovery gives a different contradiction route: a
fixed-size shifted arithmetic pencil converges, under explicit
radial separation, to the exact signed form and multiplication
operator on the corresponding finite actual source prefix.
A nonreal pair in such a prefix MUST produce a finite negative
direction at sufficiently large shift. Finally, the actual
prime–Gamma source precludes any exact eventually homogeneous
finite constant-coefficient recurrence of its moment sequence.
A separate unconditional asymptotic theorem shows eventual
strict positivity for every fixed shifted/powered degree bank
as the positive anchor grows, with an explicit arcsine moment
limit. No uniform anchor across all degrees, induction
inequality, or contradiction excluding the actual nonreal
pairs is obtained.

## 0. Actual source

Use SAAI's marks u=a/(a+mu), with Re u>0, 0<|u|<1,
positive finite integer multiplicities nu and sum nu |u|<infinity.
The normalized entire source P_a(z)=X(a(1-z))/X(a) has
h_k(a)=-k[z^k]log P_a(z)=sum nu u^k, absolutely for k≥1.
The anchor s0=1/2+sqrt(a)>29 remains in the valid
Euler/Gamma source half-plane. For a real logarithmic
anchor variable t=log a, dot denotes d/dt. This anchor
transport is not an extra law of evolution; it is differentiation
of the original exact coordinate map. The original
off-real count, V and Abel detector Z are unchanged in meaning.

## SAAP-1. Exact anchor flow and bordering identity

Direct differentiation gives

    dot u = u(1-u),
    dot h_k = k(h_k-h_(k+1)).                             (1)

On any compact positive anchor interval, |u(a)| is comparable
to |u| at one anchor by the rational map and bounded
denominators (Re mu>0), so the derivative series is locally
normally convergent. Thus the differentiated identity is
unconditional on the actual source, including unknown marks.

Use SAAI's D-by-D signed matrix H=K_(L,D) with entries
h_(2L+i+j), 0≤i,j<D and L≥1; set B_ij=h_(2L+i+j+1).
Write Delta=det H, and M=det of the row-shifted matrix
obtained by replacing only the last row of H by the last
row of B. Then

    dot Delta = D(2L+D-1) Delta -2(L+D-1) M.              (2)

Proof: let J=diag(L,L+1,...,L+D-1). Entrywise (1) gives
dot H=JH+HJ-JB-BJ. Differentiate the determinant by
multilinearity, first by rows, then columns, splitting those
four terms. The JH and HJ terms give 2 tr J times Delta.
Replacing row i<D-1 by row i of B duplicates row i+1 of H,
so all these determinants vanish; only i=D-1 survives.
The symmetric column replacement gives the same M. This
argument works also at singular H.

Where H is invertible, let tau=tr(H^-1 B). Differentiating
det(H+epsilon B) at epsilon=0 by rows shows M=Delta tau by
the same duplicate-row identity. Consequently

    dot log |Delta| = D(2L+D-1)-2(L+D-1) tau.              (3)

The formula applies to the signed bank, not only where
H is positive. For m>1 the Lambda matrix uses h_(m(2L+i+j)).
Its anchor derivative involves h_(m(2L+i+j)+1), not
h_(m(2L+i+j+1)). One cannot use (2) for that powered bank
by pretending the anchor vector field for u^m is the same.

## SAAP-2. Boundary obstruction and a conditional continuation

If H is positive definite and both B and H-B are positive
definite, the multiplication pencil is similar to the real
symmetric H^(-1/2) B H^(-1/2) with eigenvalues in (0,1).
Use of positive square roots here is just finite matrix
congruence, not a Hilbert-space foundational replacement.
It follows that 0<tau<D and on such an anchor interval

    -D(D-1) < dot log Delta < D(2L+D-1).                  (4)

The non-strict version holds with semidefinite localizers.
For any actual open interval where |tau| has an integrable
bound up to a finite endpoint, integration of (3) preserves
nonzero determinant there if initially nonzero. In particular
if positivity initially holds and remains nonsingular,
continuous eigenvalues cannot change inertia. This is a
precise conditional differential continuation, not a proof
of a bound on tau along every anchor or at all D.

At a determinant zero (2) says
dot Delta=-2(L+D-1) M; there is no general multiplicative
flow proportional to Delta. If Delta is nonnegative on a
neighborhood of an interior zero, then dot Delta=0 and M=0.
More explicitly, if the leading (D-1)-bank A is positive,
let f(z)=z^(L+D-1)-sum_{i=0}^{D-2}c_i z^(L+i) be the monic
vector orthogonal to the lower exponents in the actual
signed form, solving Ac=v. Its norm is the Schur complement
s=h_(2L+2D-2)-v^T A^-1 v and Delta=det A times s.
Replace the last row as in M and use elimination of the
lower columns: M=det A times the actual signed pairing
between f and z^(L+D). Thus at a singular nonnegative
interior boundary M=0 forces that mixed pairing to vanish.
It does NOT prove positivity of the next norm. This
identifies the exact term an induction or contradiction
argument must control.

A zero-crossing control is possible within the same loose
folded geometric class (not actual xi data). Take a single
conjugate pair u=r exp(±i alpha), alpha=pi/(4L) at an anchor,
with L an arbitrarily large integer and r sufficiently small
but fixed positive. Choose r so the associated folded
c>T² at alpha=0, and then L large so d²<c and c>T² persist,
giving |delta|<1/2 and gamma>T. At this anchor h_(2L)=0,
h_(2L+1)=-2r^(2L+1) sin alpha<0, and (1) gives
dot h_(2L)>0. The real analytic function h_(2L) crosses
zero as the positive anchor is varied slightly; both sides
remain geometrically admissible. This rules out a generic
positivity-preserving anchor law from the folding geometry
alone. The executable's smaller exact rational algebraic
crossing at L=1 is an enlarged-angle demonstration, not
a replacement actual divisor. The large-L argument above
makes the boundary counterexample compatible with the
narrow high-height geometry.

## SAAP-3. Fixed-degree radial prefix inertia

Let F be the complete finite set of distinct source marks
with |u|≥r_*, for any r_*>0 which is no larger than the
minimum chosen prefix modulus and strictly exceeds the
largest omitted modulus r'. The prefix must include all
tied-modulus marks. It is conjugacy closed. If the tail is
empty take r'=0; otherwise existence of a strict gap for any
complete finite radial prefix follows from summability.
Let d=b+2c be its number of distinct nodes (b real, c
conjugate pairs). Consider the actual full-source banks
H_L=K_(L,d), B_L with one shift, as L tends through integers
to infinity. No unknown marks are assumed evaluated.

For a vector y in real evaluation coordinates, use one
coordinate per real node and real/imaginary parts per pair.
Interpolate a real polynomial q_(y,L) of degree <d on F so
that p_(y,L)(z)=z^L q_(y,L)(z) takes the assigned values y
there. The real linear map y to coefficients of q is an
invertible C_L by nonzero distinct nodes. It is explicitly

    p_(y,L)(z)=z^L sum_(j in F) ell_j(z) v_j(y)/u_j^L,

where ell_j are cardinal Lagrange polynomials and conjugacy
ensures real coefficients. On F the norm is exactly

    J_F = direct sum of [nu_j] for real j,
          diag(2nu_j,-2nu_j) for each conjugate pair.       (5)

Let T_F be multiplication by u in the same evaluation
coordinates: scalar u_j on the real nodes, and
[[Re u,-Im u],[Im u,Re u]] for each pair. The one-shift
bilinear matrix restricted to F is J_F T_F, real symmetric.
The full matrices in evaluation coordinates are therefore

    C_L^T H_L C_L = J_F + E_L,
    C_L^T B_L C_L = J_F T_F + F_L.                         (6)

For a concrete uniform bound, let C be the sum of absolute
values of the coefficients of all ell_j. Then on |z|≤1
the absolute value of p_(y,L)(z) is bounded by
C (|z|/r_*)^L ||y||_2. The bilinear tail for arbitrary y,w
is bounded by C² ||y||||w|| sum_tail nu (|u|/r_*)^(2L).
Put S_tail=sum_tail nu |u|² (finite), and

    epsilon_L = C² S_tail/r_*² (r'/r_*)^(2L-2).
    ||E_L||_2 ≤ epsilon_L,
    ||F_L||_2 ≤ r' epsilon_L.                             (7)

For an empty tail simply use error zero. These are bounds
for the full actual moments, not truncated inputs.
The strict ratio r'/r_*<1 ensures exponential decay in
the shift L for any fixed prefix. If epsilon_L<min diagonal
absolute entry of J_F, the positive and negative coordinate
subspaces of J_F retain strict signs after adding E_L.
Their dimensions sum to d; hence there is no kernel and
the exact inertia is

    inertia H_L = (b+c,c,0)                               (8)

for every sufficiently large L. No angular separation lower
bound is assumed; the interpolation constant can of course
be large for close nodes. The degree d is fixed by the
prefix, unlike SAAI-2's result for fixed shift and increasing
degree. An off-real pair anywhere in the actual divisor
lies in a complete finite radial prefix and thus forces
negative inertia at some fixed degree as L grows.

The statement uses d distinct nodes, not counted multiplicity,
and presupposes a chosen complete prefix in the argument.
The actual d, gap and interpolation norm are not recovered
numerically here. In particular, it does not provide a
uniform effective shift across all unknown prefixes.

## SAAP-4. Actual moment pencil recovers the prefix dynamics

Under the same norm condition in (7), the multiplication
pencil H_L^-1 B_L is similar via C_L to
(J_F+E_L)^-1(J_F T_F+F_L). Its difference from T_F has norm

    ≤ (r'+||T_F||) epsilon_L/(j_min-epsilon_L),
    j_min=min diagonal absolute entry of J_F,             (9)

by inverse norm bound (geometric series, or singular-value
triangle inequality). The normal block-diagonal T_F has
||T_F||<1 and spectrum the actual distinct prefix marks.
For any complex lambda farther from that spectrum than the
right side of (9), the inverse of lambda I-T_F exists with
norm equal to reciprocal distance (unitarily diagonalize
each real rotation block over C). A Neumann series excludes
lambda from the perturbed spectrum. Characteristic
polynomials converge coefficientwise as L tends to infinity
in the similar representation; isolating the distinct
nodes in disjoint disks gives one eigenvalue each eventually
by continuity of roots, or by the argument principle on
their boundaries. Thus actual derivative pencils recover
the full signed conjugacy pattern of a known-size radially
separated prefix in the limit, with explicit conditional
error bounds. An individual finite pencil eigenvalue is not
automatically an actual zero; the error and prefix contract
are required. Negative inertia of the ACTUAL full H_L is
already a rigorous RH counter-witness by SAAI.

There is an exact asymptotic radial product as well. Define
rho_F=prod_(all distinct u in F)|u|. Real interpolation
C_L is C_0 composed with multiplication by u_j^-L on real
slots and the two-dimensional complex multiplication
u_j^-L on pair slots. Hence
det C_L=det C_0 rho_F^(-L). By (6),

    Delta_(L,d)=(det C_0)^(-2) rho_F^(2L) det(J_F+E_L),
    lim_(L→infinity) Delta_(L+1,d)/Delta_(L,d)=rho_F²,
    eventual sign Delta_(L,d)=(-1)^c.                       (9a)

Also tr(H_L^-1 B_L) tends to tr T_F, the sum of the distinct
prefix nodes, real by conjugation. These are actual moment
determinant and trace limits, not independent assumed node
data. At successive complete prefix sizes they recover radial
products, but a positive determinant alone can hide an even
number of negative directions; the inertia in (8) remains
the decisive test.

The same construction applies to each Lambda layer u^m
with collided multiplicities combined and the powered
prefix's distinct size used. Moduli retain ordering, and
two consecutive layers remove real-axis aliases of each
original mark as in SAAI. This gives an alternate exact
contradiction target: show all sufficiently deep shifts of
every fixed-sized actual bank have no negative direction.
That assertion would exclude every nonreal prefix by (8).
It is not proved from prime arithmetic here.

## SAAP-5. A finite homogeneous recurrence is impossible on full source

On a finite marked prefix the sequence h^F_k=sum_F nu u^k
obeys the exact constant-coefficient recurrence whose
characteristic polynomial is prod_(u in F)(w-u); apply
the polynomial to each geometric sequence, with multiplicity
having no effect on the degree. The full source includes
an infinite residual; setting that tail to zero is not
equivalent to the correction-memory identity.

First the actual divisor has infinitely many distinct nodes.
This can be seen from its normalization, without using
unknown zeros or a new zero-count result. For s>1 the
actual prime–Gamma expression is

    A=a q(a) = (s-1/2)/2 [
      1/s+1/(s-1)-log(pi)/2+psi(s/2)/2
      -sum_p log(p)/(p^s-1)].

The elementary digamma bound psi(x)≥log x-1/x follows
from the harmonic-sum integral comparison used in SRCA.
For s>2 the prime sum is at most
2 sum_(n≥2) n^(1-s) ≤2(2^(1-s)+2^(2-s)/(s-2)).
Hence A tends to infinity with s. If the folded divisor
were finite, A=sum nu Re u≤sum nu, independent of anchor,
contradiction. Local zeros have finite multiplicities, so
there must be infinitely many distinct nodes at each anchor.

Suppose at any fixed anchor a nonzero polynomial P(w)=
sum_(j=0)^d c_j w^j gave an eventual exact recurrence
sum_j c_j h_(k+j)=0 for all integers k≥k0≥1. Form

    G(z)=sum_mu nu u^k0 P(u)/(1-u z).

The sum is locally normally convergent away from its
locally finite set of poles: P is bounded on |u|≤1,
sum nu |u|<infinity, and for a bounded z disk all but
finitely many |u| are small. It vanishes near zero by the
assumed recurrence and the absolutely convergent geometric
series. Analytic uniqueness on the connected complement
of the discrete poles gives zero identically there. At
z=1/u for each DISTINCT node the possible simple pole has
residue -nu u^(k0-1) P(u); all other terms are analytic
near it. Hence P(u)=0 for every distinct node. A nonzero
finite polynomial cannot have infinitely many roots.
Contradiction. In particular

    no eventual finite homogeneous constant-coefficient
    linear recurrence holds for the actual full h_k.        (10)

This does not exclude variable-coefficient, nonlinear,
inequality-based or infinite recurrences. It rules out
one tempting exact finite-state induction shortcut, not
induction in general. Likewise correction preserving
finite-window rank does not collapse the infinitely many
radial modes into a finite recurrence.

## SAAP-6. Actual large-anchor positivity in EVERY fixed degree

This is unconditional and distinct from the finite computational
certificates. Let w=s-1/2=sqrt(a)→infinity. For fixed n≥1,

    h_n(a) / h_1(a) → b_n=binom(2n-2,n-1)/4^(n-1).        (11)

Proof directly from legitimate prime–Gamma derivatives,
without locating any zero. Let g_k(s)=[v^k]log xi(s+v).
By the actual arithmetic formula and the elementary digamma
enclosure log x-1/x≤psi(x)≤log x (from integral comparison),
g_1(s)=(1/2)log w+O(1) as s→infinity. For each fixed k≥2
the Gamma coefficient formula in SAAI is bounded by

    (1/(k 2^k)) [(s/2)^(-k)+(s/2)^(1-k)/(k-1)].

The two log coefficients are O_k(s^-k). The prime sum
bound in SAAI, now including all n≥2, is O_k(2^(k-s))
as s→infinity (bound by the first term plus the integral on
[2,infinity), with s>k+1). The -s log pi/2 term contributes
nothing for k≥2. Consequently g_k(s)=O_k(w^(1-k)).
Compose v=w(sqrt(1-z)-1) as in SAAI. For each fixed n,
only k≤n contribute to the coefficient and all k≥2
terms are O_n(w). Therefore

    h_n= -(w log w/2) n[z^n]sqrt(1-z)+O_n(w),
    A=h_1=(w log w)/4+O(w).

Dividing proves (11), by the binomial recurrence. The
positive limit b_n has the elementary representation

    b_n = int_0^1 x^(n-1) dx/[pi sqrt(x(1-x))].

Substitute x=sin²(theta), then integrate the even sine
powers by parts to obtain the same central binomial
coefficients. This inference goes from the actual arithmetic
to a positive limit, not an assumed positive measure for the
actual finite-a moments.

For ANY fixed positive integers m,L,D, the matrices of
SAAP-7 divided by A converge entrywise to the Gram matrices
of monomials x^(mi) with base weight
x^(2mL-1) dx/[pi sqrt(x(1-x))], and with additional
weights x^m and 1-x^m for the two localizers, respectively.
These three limiting real matrices are strictly positive
definite: every nonzero real polynomial in x^m has at
most finitely many zeros in (0,1), and all three weights
are strictly positive there. For fixed finite D, strict
positive definiteness persists under sufficiently small
entrywise perturbations. Thus

    for every fixed (m,L,D) there exists a_0(m,L,D)
    such that H, B, H-B are strictly positive
    for all real a>a_0(m,L,D).                            (12)

For ordinary m=1, (1) and b_(k+1)/b_k=(2k-1)/(2k) also give
dot H/A → one half the same limiting Gram matrix. Since
the limiting Gram is nonsingular, determinant logarithmic
derivative tends to D/2 by the trace differentiation formula.
Combining with (3) gives the exact trace limit

    tau_(L,D) → [D(2L+D-1)-D/2]/[2(L+D-1)].                (13)

The same derivative limit D/2 holds at fixed powered banks
by differentiating h_(mk) with the true next-index h_(mk+1).
We do not apply (3) to powered banks.

This supplies unconditional positive anchor starting points
in arbitrarily high BUT FIXED finite degree. It does not
permit choosing one common a_0 independently of m,L,D, nor
transporting positivity down to a common finite anchor.
The estimates are for each fixed index; the limiting
smallest eigenvalue can shrink as dimension increases.
The quantifiers cannot be exchanged:
forall D exists a_0(D) is not exists a_0 forall D.
If (hypothetically) an actual off-real pair existed, (8)
could still give negative directions at every fixed anchor
once degree/shift is allowed to increase. This is precisely
why the genuine large-anchor positivity theorem is not RH.

## SAAP-7. Fresh actual arithmetic and two localizers

Use the SAAI outward Taylor interval routines at their pinned
code hash, import functions without executing its old
certificate or changing its proof. At fresh anchors
s=43,47 the verifier calculates h_1,...,h_27 by legitimate
prime–Gamma Taylor composition. Two independent cutoff
settings use prime-power M=128,256 and Gamma recurrence
shifts 192,320, with all outward bounds and overlap tests
from SAAI. Those are fresh computations, not old deck replay. Both anchors
certify every requested bank (m,L,D)=(1,1,12), (1,4,9),
(1,7,6), (2,1,6), (2,3,4), (3,1,4).

We test the full signed matrix H, the localizer B, and H-B
(analytic squares weighted by u and by 1-u), using outward
rational Schur complements. In each finite bank positivity
of all three is certified only through the degree for which
all positive lower pivots and trace bounds are strict.
For ordinary m=1 banks the exact trace is calculated by
applying the same interval elementary congruence to H and B,
so H becomes diagonal with pivots p_i and tau=sum_i
transformed B_ii/p_i. The computation supplies intervals
for (3), checks (4), and records the exact degree certified
at each anchor and each shift. Powered banks certify two
localizers and the corresponding pencil trace but do NOT
use the ordinary anchor differential identity. All endpoints
are rational; decimal displays are only summaries.

These localizers have a useful interpretation on a positive
real source but are not assumed positive in arbitrary degree.
A single-anchor or finite-degree certificate does not control
the anchor interval globally, the trace pole obstruction,
or even the very first untested degree. We calculate no
unknown actual prefix sizes, eigenvalues, signed inertia
beyond tested matrices, or high-zero winding. No missing
degree is extrapolated.

## SAAP-8. Exact negative controls and two routes compared

The executable uses exact rational finite synthetic banks
to verify the anchor determinant identity by independent
row differentiation and mixed determinant computation,
including a simple determinant crossing where M does not
vanish. It also builds the Lagrange change of basis for
a real mark and a conjugate pair, with a strictly smaller
radial tail. Direct rational congruence equals (5) and
J_F T_F on the prefix; after adding the tail it verifies
entrywise-to-matrix norm versions of (7), stable signed
inertia and pencil error (9), and a finite prefix recurrence
which fails on the full synthetic source. These enlarged-angle
controls are not alternative actual xi functions; SAAP-2
separately proves an admissible narrow-angle crossing.

The exact limiting Gram and localizer banks and trace limit
(13) are verified independently by rational central-binomial
coefficients. These finite checks support the formula; the
written asymptotic argument proves it for every fixed degree.

No exact positivity induction is obtained from (2): the mixed
determinant is not forced to have a stabilizing sign.
No contradiction from (8) is obtained without the actual
all-degree deep-shift positivity assertion. Both failures are
specific algebraic/analytic missing statements; neither is
an impossibility theorem for RH or a reason to change its
definition. Equation (10) excludes only a specific shortcut.

## SAAP-9. Evidence and status

[Verifier](verify.py) and [certificate](CERTIFICATE.json)
provide actual prime–Gamma intervals and exact rational
synthetic controls. The written arguments establish the
general identities. All prior definitions, evidence and
proofs are retained; no foundational hypothesis, physical
law, new height certification, or unsupported RH closure.
The current remaining obstruction is control of either the
mixed pivot/trace uniformly in unbounded degree and anchor,
or the equally exact radial-prefix negative inertia detector
for every finite prefix from actual prime arithmetic. The
actual unconditional result (12) puts the remaining issue
in a sharp quantifier form: no uniform anchor in all degrees
and Lambda shifts has been proved.

**RH OPEN.**
