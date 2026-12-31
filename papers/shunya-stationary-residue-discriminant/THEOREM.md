# SSRD-1–5 — Śūnya stationary residue discriminant

1 January 2027 IST · Author: Monty.

Direct continuation of [SCWC, PR #480](https://github.com/Monty-Dabas/Publications/pull/480)
at head `773119bb94ad0f33da832efb353964e3e91e2807`.
Pinned theorem, verifier and certificate blobs:
`acd54e3d2609584bc2fabcc936997906a71cae46`,
`fe79aa15fd9d353bd9367e0a0ec4b3a8ade50964`,
`cf34c0151272406689cf17faf8331612c7b41cab`.
Frozen dynamic complementary cut blob
`3cedf966451918128152d254ccd5cbe645aa4b7f` unchanged.
No new assumptions, imported zero height or replacement divisor.

**Results.** We obtain a direct stationary residue discriminant
without spatial averaging. Each conjugate residue has the exact
identity u²-pv=d²w²+2bp², where p,u,v are its signed value,
scaled slope and scaled curvature. For the ACTUAL local
prime–Gamma source, we eliminate the stationary first derivative
from the signed group curvature identity, deriving a necessary
adverse-slope variance versus displacement-mass inequality
with explicit absolute remote jet errors. This excludes entire
opposing-adverse-phase configurations if their discriminant is
too large, even with negative cosines present. An independent
dominant-pair phase-lock bound excludes shallow negative minima
under precise relative dominance margins. A universal local
finite-jet annihilation barrier explains why curvature alone
cannot eliminate all possible interior residue pairs. Fresh
direct interval evaluation of the original prime–Gamma contour
certifies a strictly positive actual stationary minimum near
m=533.73457 at b=256. Neither that finite certificate nor the
conditional exclusions settle arbitrary negative minima.
Global fixed-fine sign and RH remain OPEN.

## 0. Source and stationary equations

Use the identical actual folded source and completed derivative
from SCWC, SICR and SANM:

    J(s)=xi'(s)/xi(s)
        =1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    X_b(y)=sqrt(4pi b) K_b(y)
          =sum_mu nu exp[-(y-mu)^2/(4b)],
    mu=(gamma-i delta)^2=c+id, gamma>0, delta=beta-1/2,
    c>=0, |delta|<1/2, d²<=c+1/4, sum_mu nu/(1+c)<32.

The series and all derivatives converge locally normally
(by Gaussian decay and the actual summability bound).
For a real location m define a=c-m and

    S_j=sum_mu nu (a+id)^j exp[-(a+id)^2/(4b)].

By exact differentiation,

    S0=X_b(m), S1=2b X_b'(m),
    S2-2b S0=4b² X_b''(m).

Thus any negative stationary minimum at the original fixed b
necessarily satisfies S0<0, S1=0, S2-2b S0>=0.
Nothing in these conditions equates a shallow or degenerate
minimum to a strict, nondegenerate minimum.

## SSRD-1. Exact conjugate-residue discriminant

For one conjugate pair take d>0, a=c-m,
theta=ad/(2b), and w=2 nu exp[(d²-a²)/(4b)].
For a real mark set d=0, theta=0, w=nu exp[-a²/(4b)].
The contributions to S0, S1, S2-2bS0 are exactly

    p=w cos theta,
    u=w (a cos theta+d sin theta),
    v=w [(a²-d²-2b)cos theta+2ad sin theta].

Direct expansion cancels the mixed sine-cosine terms and gives

    u²-pv = d²w²+2bp².                                  (1)

This identity includes p=0 and negative p. For every real ell,

    (u-ell p)²-p(v-2ell u+ell² p) = d²w²+2bp².          (2)

These are identities for each ACTUAL Gaussian residue pair
before any bound or averaging; no independence of the phases
is assumed. In particular, if p!=0 and s=u/p, then

    v/p = s² - 2b - d²/cos² theta.

Equivalently on each lobe of a single real-valued pair,
where its value is not zero,

    (log|pair|)'' = -(2b+d²/cos² theta)/(4b²) <0.

Each nonreal pair alone has a unique strictly negative
minimum within every adverse-cosine lobe: the logarithm of
its magnitude tends to -infinity at both finite endpoints
and is strictly concave inside. More particularly an isolated
negative stationary pair with u=0 has p<0 and
v=(d²w²+2bp²)/|p|>0. Its curvature sign is consistent with
a minimum, not a contradiction. For the whole actual kernel
we must derive quantitative interactions between residues.

## SSRD-2. Actual local arithmetic core and full remote jet

Take m=R², log R>=2^15, 0<b<=m/(256 log m). By the
exact reflected Poisson filter in SCWC-4,

    P_(5/4)(R)-(127/128)P_(3/2)(R)>=log R/512,
    # {rho: |gamma-R|<2} >= log R/2048.

All of these actual core marks satisfy |a|<=B=9R/2.
Let W0=exp[-B²/(4b)]. Define local marks by |a|<=8R.
All further p,u,v,w in SSRD-3–4 are normalized by the SAME
positive W0, held fixed at the point of the jet. Identity
(1) is unchanged because both sides are quadratic. This
normalization does not differentiate W0. There is at least
one local mark with normalized w>=1, but its p need not
be positive. The actual local count is <=40 log R from
SCWC-4, so all sums over local residues are finite.

For every remote mark x=|a|>8R, SCWC-4's exponent gap holds
even with no compact test (T=0):

    a²-d²-B²>=m+c.

Consequently the normalized remote jets r0,r1,r2 satisfy
|r_j|<=T_j with the following explicit bounds. Put
q=4b, Q0=m+1 and E=32 exp[-m/(4b)]:

    T0=E(1+q),
    T1=E[Q0+(Q0+2)q+2(2q)^2],
    T2=E[Q0²+2b+(Q0²+2b+4Q0)q
                 +(4Q0+4)(2q)^2+4(3q)^3].             (3)

Indeed |a+id|<=m+2c+1=Q0+2c, so the three absolute
polynomial factors are 1, Q0+2c, (Q0+2c)^2+2b.
Multiply them by 1+c and maximize each monomial
c^j exp[-c/q] by the upper bound (jq)^j (j=0 gives 1).
Then apply sum nu/(1+c)<32. In this sector T0<=32/m^63;
for every fixed b all three tend to zero exponentially,
up to polynomial factors. There is no premise on the
displacements of the remote or local zeros.

At any arbitrary negative stationary minimum in this
explicit sector the local signed jets therefore obey

    sum p+r0<0, sum u+r1=0, sum v+r2>=0,                (4)

with (3). The remainder is not set to zero.

## SSRD-3. Signed stationary variance–displacement inequality

This result handles negative-cosine configurations, rather than
the all-nonnegative-cosine branch studied in SDPI-3.

Partition the ACTUAL local marks into positive value p>0,
negative value p<0, and unresolved Z. Every p=0 mark goes
in Z, and one may place any troublesome near-quadrature marks
in Z as well; the signed Z jets are retained exactly.
Let Z0,Z1,Z2 be the sums of p,u,v in Z. In the other two
groups set s_i=u_i/p_i, n_i=|p_i|, and define

    P=sum_plus n_i, N=sum_minus n_i,
    U_plus =sum_plus n_i s_i, U_minus=sum_minus n_i s_i,
    V_plus =sum_plus n_i(s_i-U_plus/P)^2,
    V_minus=sum_minus n_i(s_i-U_minus/N)^2,
    D_plus =sum_plus d_i² w_i²/n_i,
    D_minus=sum_minus d_i² w_i²/n_i.

An empty positive group has P=U_plus=V_plus=D_plus=0
with U_plus²/P interpreted as 0. Use the discriminant
(1), rather than approximate phase statistics. For the
local jet exactly,

    sum p=P-N+Z0,
    sum u=U_plus-U_minus+Z1,
    sum v=V_plus+U_plus²/P-D_plus-2bP
           -V_minus-U_minus²/N+D_minus+2bN+Z2.         (5)

The last formula applies for N>0 (with the empty-positive
convention). If N=0 instead, the value condition in (4)
already rules out P+Z0>=T0; otherwise this test provides
no exclusion. There is no division by a zero cosine.

At a negative minimum (4) implies

    P-N+Z0<T0,
    |U_minus-(U_plus+Z1)|<=T1.

In particular U_minus²/N is bounded BELOW by
(|U_plus+Z1|-T1)_+²/N. Substituting that lower bound
in the curvature condition gives the stationary residue
discriminant inequality

    D_stat :=
        V_minus - V_plus
        + (|U_plus+Z1|-T1)_+²/N - U_plus²/P
        + D_plus - D_minus
        - 2b(N-P) - Z2
        <= T2.                                       (6)

This is a direct signed curvature exclusion, not
a bound on spatially averaged K: whenever the
ACTUAL local residues give D_stat>T2, no negative
stationary minimum can occur at m. It is robust to
near-zero cosines by allowing them in Z and retaining
their bounded jets rather than dividing by their values.
The absolute values in (3) make the stationary
elimination valid for any signs of the true remote terms.

**Adverse slope separation.** Direct expansion gives

    V_minus=(1/N) sum_(i<j, minus) n_i n_j (s_i-s_j)^2.

Therefore each competing pair's nonnegative contribution
n_i n_j(s_i-s_j)^2/N must be at most

    V_plus + U_plus²/P
       - (|U_plus+Z1|-T1)_+²/N - D_plus + D_minus
       + 2b(N-P) + Z2 + T2.                           (7)

A violation for ANY two actual adverse residues gives
a contradiction. This excludes large opposed derivative
orientations even when BOTH cosine phases are negative,
unless sufficient displacement curvature or other
signed residues compensate them.

There is also a displacement-mass form of the gate.
If all retained adverse terms obey |cos theta|>=alpha>0,
then D_minus<=alpha^(-1) sum_minus w_i d_i². Rearranging
(6) gives the necessary actual arithmetic moment bound

    sum_minus w_i d_i² >= alpha max(0,
       V_minus-V_plus+(|U_plus+Z1|-T1)_+²/N-U_plus²/P
       +D_plus-2b(N-P)-Z2-T2).                         (8)

The left side is the actual folded displacement mass
sum w_i 4 gamma_i² delta_i² in these adverse pairs.
No lower bound on all the actual cosines is assumed:
choose any alpha, put the smaller phases in Z, and
use their actual jets on the right. Bounds (6)–(8)
separate the required signed curvature compensation
from a positive or negative value alone. An upper bound
on this displacement mass from arithmetic, sufficient
to contradict (8) universally, has not been obtained.

One can already insert the arithmetic SDAC-1 edge estimate.
For the local ordinates |gamma-R|<=9 and log R>=2^15,
its zero-free bound gives

    |d|=2 gamma |delta|
       <= (R+9)(1-1/(25 log(2R))) = D_edge.

Indeed gamma<=R+9<2R and log gamma>=16, so
|delta|<=1/2-1/(50 log gamma). Thus the left side of
(8) is at most D_edge² sum_minus w_i, unconditionally.
Any actual local variance gate (8) requiring MORE
displacement mass than this is contradictory, without
requiring numerical knowledge of the omitted phases.
This inserts a direct arithmetic upper limit into the
stationary test, although it can still be too large.

For an elementary synthetic control only, take two
conjugate pairs with a=+/-2pi, d=b=1. Their equal
amplitudes w have cosine -1, opposite slopes +/-2pi w,
and each curvature w(3-4pi²)<0. They cancel first
derivatives and contribute negative value, but cannot
alone form a negative minimum. This illustrates the
adverse variance obstruction. It is NOT an assertion of
actual zeros at these synthetic marks.

## SSRD-4. Dominant-pair phase lock and non-shallow gate

We next treat a configuration with only ONE influential
adverse pair, for which V_minus alone cannot force a
contradiction. Choose any actual local nonreal pair
j with parameters a,d,w in the normalization of SSRD-2,
d>0. For the other local pairs/real marks k write
r_k=sqrt(a_k²+d_k²). Let

    E0=T0+sum_(k!=j) w_k,
    E1=T1+sum_(k!=j) w_k r_k,
    E2=T2+sum_(k!=j) w_k (r_k²+2b).

These are absolute budgets for all the other actual jets;
the last bound uses
|(a_k+id_k)^2-2b|<=r_k²+2b.
No phase assumption is made for the other marks.

At any negative stationary minimum, |u_j|<=E1.
Write r=sqrt(a²+d²), epsilon=E1/w. When epsilon<d
one has the strictly positive explicit number

    q_*=(d sqrt(r²-epsilon²)-|a| epsilon)/r².            (9)

Indeed d²(r²-epsilon²)>a² epsilon² since epsilon<d.
For t=u_j/w with |t|<=epsilon, resolve the unit
phase vector in the orthogonal directions (a,d) and
(-d,a). Its cosine is

    cos theta=(a t +/- d sqrt(r²-t²))/r².

Hence |p_j|>=w q_*. If the radius/weight test further
gives E0<w q_*, the positive phase branch is impossible:
it would make the total actual value positive despite
the entire other-source budget. The negative branch
is forced, with

    cos theta <= -q_*,
    -X_b(m)/W0 >= w q_*-E0 >0.                        (10)

This is an exact **non-shallow gate** for a minimum
dominated in value and first derivative by one
interior pair. Stationarity alone phase-locks the
dominant residue away from quadrature. In particular
an arbitrary small depth is impossible as long as
the explicit positive relative margin w q_*-E0
is maintained. If a putative shallow negative minimum
falls below that margin, at least one of the measurable
dominance/phase tests must fail.

Now (1) and p_j<0 give

    v_j=(d²w²-u_j²)/|p_j|+2b|p_j|
        >= w(d²-epsilon²+2b q_*).

Together with the remaining actual curvature budget,

    4b² X_b''(m)/W0
        >= w(d²-epsilon²+2b q_*)-E2.                  (11)

If the right side is positive, a negative minimum
under those dominance tests cannot be flat or have
arbitrarily small curvature relative to this bound.
If independently the actual curvature is below the
right side, the candidate is excluded. This explains
why a large isolated adverse pair can genuinely
have positive curvature; (11) does not say the
curvature should be negative. For example, under
exact stationarity of just that pair, epsilon=0,
q_*=d/r, and v_j>0. Arbitrary competing/interfering
pairs can invalidate the dominance tests, and no
actual arithmetic uniform lower bound for their
margin is claimed. The upper budgets and all
normalizations are relative to the actual core W0.

**Concrete shallow-minimum exclusion.** If d>=|a|,
epsilon<=d/4 and E0<=w/4, then
d/r>=1/sqrt(2), |a|/r<=1/sqrt(2), epsilon/r<=1/4,
and consequently

    q_* >= (sqrt(15)-1)/(4 sqrt(2)) >1/2.

The strict last comparison follows from
15>(1+2sqrt(2))² (equivalently 6>4sqrt(2)).
Thus (10) gives depth >w/4. The ACTUAL arithmetic
core guarantees sum_local w_i>=1 and therefore
w+E0>=1; E0<=w/4 implies w>=4/5. We obtain the
unconditional **configuration exclusion**:

    negative stationary minimum + d>=|a| + E1<=wd/4
        + E0<=w/4
        ==> -X_b(m)/W0 >1/5.                         (12)

In particular any putative negative stationary minimum
of normalized depth <=1/5 must, for EVERY displacement-
dominant actual pair (d>=|a|), violate at least one of
the relative value/slope budgets. If additionally
E2<=w(d²/2+b/2), (11) yields
4b² X_b''(m)/W0>w(7d²/16+b/2)>0.
These are explicit incompatibilities with shallow or
flat minima derived from the actual core count,
not a uniform lower bound on the depth of all negative
minima. A mixed configuration without such a
dominant pair is not excluded.

## SSRD-5. Finite-jet method barrier and fresh contour certificate

**Sharp method barrier.** SCWC used positive shifted
operators to annihilate chosen complex residues.
Could their support shrink to zero by using a
universal finite-order local differential operator
that has nonnegative sign at every negative minimum?

Write F(s)=exp(s²/(4b))X_b(m+s), so the derivatives
(2b d/ds)^j F(0)=S_j. A real quadratic symbol
Q(z)=A z²+C1 z+C0 acts by

    Q(2b d/ds) F(0)
        =4A b² X_b''(m)+2b C1 X_b'(m)+(2bA+C0)X_b(m).

Nonnegativity for EVERY differentiable negative stationary
minimum (with second derivative) based only on local
calculus is equivalent to A>=0 and 2bA+C0<=0,
with no restriction on C1. Necessity follows by taking
independently chosen negative value and nonnegative
curvature; sufficiency follows from the stationary
signs. A nonzero real quadratic that annihilates a
conjugate pair with d!=0 in F must be a nonzero
multiple of (z-a-id)(z-a+id). If its leading
coefficient A>0, its constant is A(a²+d²)>0,
violating the sign condition. If A<0 the curvature
condition already fails. Degree at most one cannot
annihilate two distinct nonreal roots.

Higher finite degrees do not cure a UNIVERSAL
calculus-only sign argument: in any finite jet of
a smooth nondegenerate negative minimum, once its
negative value, zero first derivative and strictly
positive curvature have been fixed, every higher
derivative can be assigned arbitrarily by a local
polynomial; taking a sufficiently small neighborhood
preserves the local minimum. The highest coefficient
of a nonzero polynomial symbol of degree >2
therefore permits either sign, since multiplication
by exp(s²/(4b)) is invertible and triangular on
jets. A universal sign argument must reduce to
the quadratic case above. Thus no nonzero finite
constant-coefficient polynomial differential
operator universally positive at negative minima
can annihilate a nonreal residue pair.

This is a no-go for a METHOD, not for RH: an operator
could exploit additional constraints of the actual
arithmetic jet. Neither individual-pair discriminants
nor generic finite-jet minimum calculus suffice.
The next necessary step is an actual arithmetic
constraint on interfering signed curvature masses,
or an arithmetic exclusion of the dominant adverse
phase-lock branch, rather than further universal
minimum tests.

**Fresh actual stationary-minimum certificate.**
The pinned SANM-5 disk/trapezoid proof is reused
with NEW parameters m0=534, r=4, b=256, sigma=3/4,
analytic strip halfwidth 1/8, contour grid x in [17,29],
strip tail split X=40, disk |s|<=2 and y=m0+r s.
The certificate uses a degree-64 Taylor polynomial
of the analytic scaled function from the original
joint signed prime–Gamma contour, with proved
infinite trapezoidal, omitted-grid and Taylor
errors. The SANM normalization at m0 and
Cauchy estimates give uniform value/first/second
derivative jet intervals for real |s|<=1. Every
one of 128 subintervals proves strictly positive
value and curvature; endpoint derivatives bracket
a unique stationary root. Two independently
truncated grids (step 1/40 with N=M_shift=96,
and step 1/48 with N=M_shift=112; EM order 24)
give overlapping strict intervals. Conservative
outward decimal summaries of their intersection:

    stationary y  in [533.7345733, 533.7345739],
    K_b(y)        in [9.2420e-6, 9.3877e-6],
    K_b''(y)      in [2.7911e-7, 2.8351e-7].

All exact rational endpoints are in the receipt.
The verifier computes every polynomial coefficient
and every cell jet; the compact receipt stores the
exact root and minimum boxes, cell extrema and
SHA-256 of the computed coefficient/cell arrays.
Run verify.py --full for the complete arrays.
No numerical zero coordinates or previous result
receipt is used for these integrals. These finite
certificates show an ACTUAL positive stationary
minimum, not a statement about all minima.

The separate exact rational controls check (1),
(2), (5), pairwise slope variance, dominance phase
and remote geometry, including negative and
zero cosine projections. Synthetic controls
are explicitly not actual zero coordinates.
All 5,574 exact checks pass in Python 3.12.16, normal and
optimized receipts are byte-identical. Remote CI is not claimed.
The continuous theorems are established analytically;
finite certificates verify the arithmetic and algebra,
not the unknown global sign. RH remains open.
