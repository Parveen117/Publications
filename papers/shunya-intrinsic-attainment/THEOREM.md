# Śūnya intrinsic minimum attainment (SIMA-1–7)

31 December 2026 IST. Additive continuation of
[#425](https://github.com/Monty-Dabas/Publications/pull/425),
exact remote head 11fefaedd5ac0e5b9eb39cc75d86d8528d3a28f2,
tree b20f50e16f02e5647a046d196658cd236c715c27.
RH, the signed radial residue closure and continuum Yang–Mills remain open.
No new foundational assumptions.

**Results and boundary.** The actual fixed-anchor compact Hankel operator
is injective even if RH is false. Its lowest Rayleigh value is attained
on the unit sphere exactly if RH is false; under RH the zero infimum
is not attained there. This distinguishes an intrinsic minimum from
its attainment. Using 164 disjoint critical-line height windows already
guaranteed by earlier theorems, a real Hardy-kernel projection absorbs
the projected part of the entire hypothetical off-line negative form.
The same damped negative trace in SIMP-3 is bounded by 10^(-4243)
at the s=29 anchor. This is a coordinate-specific upper bound, not
a new verified height, lower bound on a nonzero defect, or equality.
The SCME radial budget is not thereby reduced. On the physical side we
obtain exact fractional-energy retention and regularized finite-resolvent
variational tests, plus sharp counterexamples to unregularized or
moving-scale minimization. The actual source has no new fixed-energy
survival floor. Classical Hilbert-space and spectral methods are used;
no general priority assertion is made.

## 0. Frozen model and analytic inputs

Use [SIMP](../shunya-intrinsic-minimum/THEOREM.md) (1)–(9),
[CCI](../../RH_CONJUGATE_CANCELLATION_INDEX.md), and
[SCME](../shunya-complementary-minimum/THEOREM.md) without changing
their source models. For one fixed positive anchor
a=(s_source-1/2)^2, let

    u_mu=a/(a+mu),     mu=(gamma-i delta)^2,
    w_mu=nu_mu/[q(a)(a+mu)],  c_j=sum_mu w_mu u_mu^j.

Use the actual xi source, conjugate pairs, |u|<1, sum |w|<=2,
q(a)>0, positive real weights for line zeros and gamma>0.
T=3*10^12 is the inherited Platt–Trudgian verified height,
not a new numerical verification. N(t)<=t log t for t>=T
is the earlier count bound. Theorem C1 of
[RH_QUADRATIC_PHASE_WINDOW](../../RH_QUADRATIC_PHASE_WINDOW.md)
proves, using the published zero-counting estimate there,
one actual zero in (X,X+100] for every X>=1000.
When X+100<=T the verified-height theorem places every such zero
on the critical line. No simplicity assumption: each selected
distinct source point has multiplicity nu>=1.

Use archived actual q intervals at s_source=29
([SASP deck](../shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json))
and at s_source=31
([SIMP deck](../shunya-intrinsic-minimum/ACTUAL_MOMENTS_S31.json)).
These are retained outward prime–Gamma interval records, not newly
computed moments or recovered ordinate locations.

For YM use the actual bounded phase w_a and physical H_a in SIMP-5,
from [YM80](../yang-mills-certified-benchmark/YM80_BOUNDED_PHASE_ENERGY_CERTIFICATES.md);
for the separate strong-coupling control use
[YM78](../yang-mills-certified-benchmark/YM78_STATIONARY_DERIVATIVE_AND_ENERGY_SURVIVAL.md)
and [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md).
No arithmetic and physical operator identification is asserted.

## SIMA-1. Exact minimum-attainment dichotomy of the actual source

Fix 0<r<1 (our certificates take r=1/2). Write x_mu=r u_mu,
v(z)=(1,z,z²,...). For parity p=0,1 take the compact
self-adjoint trace-class operator of SIMP-1

    H_p[i,j]=r^(i+j)c_(p+i+j),   i,j>=0.

In the coefficient Hilbert space let F(z)=sum f_j z^j (analytic
on the unit disk). We claim ker H_p={0} unconditionally.
Indeed H_p f=0 implies

    sum_mu w_mu u_mu^p F(x_mu) x_mu^i=0  for every i>=0.

These are absolutely convergent since |F(x)|<=||f||/sqrt(1-r²)
on |x|<=r. The generating function of these zero readings
extends meromorphically as

    G(z)=sum_mu w_mu u_mu^p F(x_mu)/(1-z x_mu).

On compact sets away from poles the series converges normally:
all but finitely many x_mu tend to 0 and weights are summable.
The pole set is discrete; analytic uniqueness makes G identically
zero. The residue at each distinct nonzero x_mu (pole 1/x_mu)
forces F(x_mu)=0, as its weight is nonzero. There are infinitely
many distinct x_mu accumulating at 0, so F is identically zero.
This proves injectivity, including for the complexification.

Set lambda_p=inf_(||f||=1) <f,H_p f>. The unit vector sequence
e_j converges weakly to zero, so compactness gives lambda_p<=0.
By SIMP-1 and CCI:

* If RH is true, H_p>=0, lambda_p=0, and no unit vector attains
  it: equality of the quadratic form would force H_p f=0.
* If RH is false, a finite polynomial has negative reading,
  lambda_p<0, and the compact self-adjoint spectral theorem
  supplies a unit eigenvector at lambda_p.

The closed unit ball always attains its minimum (by compactness
in the weak topology and compactness of H_p); under RH only the
zero vector attains it. Under not-RH nonzero minimizers are
lowest-eigenvalue unit vectors. An arithmetic normalized balanced
seed is not asserted to be a kernel vector of H_p. In particular
one cannot infer RH by postulating existence of a normalized
zero-energy arithmetic minimizer; that statement would be false
for this representation under RH. No eigenvalue sign is decided
by this dichotomy.

## SIMA-2. Known line directions and exact real-kernel projection

Now p=0. Decompose H_0=P-M as in SIMP-3 from CCI. For each
nonreal pair with w=alpha+i beta, alpha>0,

    M_pair=2 alpha(1+(beta/alpha)^2)
                      Im v(x_mu) Im v(x_mu)^T.

P,M are positive trace-class; the actual line atoms contribute
positive rank-one terms w v(x) v(x)^T to P. Select any finite
set of distinct actual line nodes x_j in (0,r), with weights
w_j>0, and P_J=sum_j w_j v(x_j)v(x_j)^T<=P.
Let Q project onto span{v(x_j)}, R=I-Q. Define

    B(z)=prod_j (z-x_j)/(1-x_j z),
    L_j(z)=prod_(k!=j) (z-x_k)/(x_j-x_k)
                       * prod_k (1-x_k x_j)/(1-x_k z).    (10)

In the power-series representation, the span of these real
evaluation kernels consists exactly of rational functions with
denominator prod(1-x_j z) and numerator of degree <m (partial
fractions; nodes distinct and nonzero). The L_j are the unique
cardinal interpolation basis of this span. Hence, extending real
operators complex linearly,

    Q v(z)=sum_j L_j(z) v(x_j).                          (11)

Also R is the range projection of multiplication by B, an
isometry T_B. A self-contained proof: for the unilateral shift
S on ell², (S-x I)(I-x S)^(-1) is isometric, since the numerator
and denominator have identical A* A by S*S=I. Its range is
the kernel of evaluation at x (its orthogonal complement is
ker(S*-x I)=span v(x)). Successive factorization at the distinct
real nodes gives the product range equal to the functions
vanishing at every node, exactly ran R. Real coefficients give
T_B^*v(z)=B(z)v(z) by bilinear evaluation (no conjugation of z).
Thus

    R v(z)=T_B [B(z)v(z)],  R Im v(z)=T_B Im[B(z)v(z)].    (12)

This is a finite positive-direction extraction from the actual
source operator, not an assumption that H_0 itself is positive.

## SIMA-3. Certified absorption and negative-trace residual

All hypothetical nonreal x_mu have modulus <=rho=r a/T².
Suppose certified real node bounds l_j<=x_j<=h_j are disjoint,
rho<1, and weight lower bounds W_j<=w_j. Write d_jk for their
strictly positive interval separation. Set

    A_j=prod_k (1-h_k rho)^(-1)
                          *prod_(k!=j) (h_k+rho)/d_jk,
    C_j=A_j [sum_(k!=j) 1/(h_k+rho)
                         +sum_k h_k/(1-h_k rho)],
    b_j=(h_j+rho)/(1-h_j rho),
    g_j=1/(1-h_j rho)^2,
    K=(sum_j g_j prod_(k!=j)b_k)/(1-rho)
                                 +prod_j b_j/(1-rho)^2.

These are explicit positive finite quantities. By differentiating
the products (10), and bounding each factor separately, |L_j'(z)|
<=C_j for |z|<=rho. No division by z-x_k is required in this
estimate: remove one product factor and bound all remaining
factors. For z nonreal, integrate from Re z to z on the vertical
segment in the disk. Since L_j(Re z) is real,
|Im L_j(z)|<=C_j |Im z|. Similarly |B(z)|<=prod b_j,
|B'(z)|<=sum g_j prod_(k!=j)b_k. The elementary l1 norm bounds
||v(z)||_2<=1/(1-rho), ||v'(z)||_2<=1/(1-rho)^2 give
|| (B v)'(z)||_2<=K, hence by (12)
||R Im v(z)||<=K |Im z|.

Define D as the following bound on the complete paired source:

    sum_pairs 2 alpha(1+(beta/alpha)^2) |Im x_mu|² <= D,
    D=(1+1/(2T²)) r² a²/q_low *
                         (8/T^7)(30/7+1/49).             (13)

Here q_low is the actual lower outward endpoint for q(a).
Indeed |Im u_mu|<=a/gamma³, |w_mu|<=nu/(q(a) gamma²)
and |w|/alpha<=1+1/(2T²), exactly as in SIMP-3;
sum gamma^-8 is bounded by partial summation there, log T<30.
D has no assumed positive lower bound.

Use (11) and weighted Cauchy–Schwarz. For each real f,
|<f,Q Im v(z)>|² <= |Im z|² (sum C_j²/W_j)<f,P_J f>.
Sum over the actual nonreal pairs to get

    Q M Q <= D S_J P_J,   S_J=sum_j C_j²/W_j,
    Tr(R M R) <= D K².                                  (14)

Since M>=0, by squared-norm triangle inequality
M<=2 Q M Q+2 R M R. Therefore if alpha_J=2D S_J<1,

    H_0=P-M >= (1-alpha_J) P_J - 2 R M R,
    M_0(a,r)=Tr(H_0)_- <= 2 D K².                         (15)

For the last assertion use the exact negative trace variational
formula in SIMP-2; positive terms cannot increase negative trace.
In addition every unit f of nonpositive arithmetic Rayleigh value
satisfies

    sum_j w_j |F(x_j)|² <= 2 D K²/(1-alpha_J).            (16)

This bounds the visibility of any hypothetical attained negative
minimizer in the selected genuine line directions. It does not
assert their span is the entire carrier, or that the residual
trace vanishes.

## SIMA-4. Actual 164-window certificate, no new zero locations

Set X_0=1000 and X_(j+1)=ceil(8 X_j/7), retaining only
X_j+100<=T. The 164 resulting windows are disjoint. For each,
the earlier C1 guarantees at least one distinct actual zero of
positive height; the inherited verified-height theorem places it
on the critical line. Select one per window; any multiplicity
only helps the positive weight. We need not solve for its height.
For a fixed anchor the following exact rational enclosures apply
uniformly to every such selection:

    l_j=r a/(a+(X_j+100)^2),  h_j=r a/(a+X_j²),
    W_j=1/[q_high (a+(X_j+100)^2)].

For the two fixed actual anchors use their frozen prime–Gamma
q intervals. An exact rational certificate evaluates (13)–(15),
rounding intermediate upper bounds upward on a 10^(-90) grid
where documented, and uses an exact product for the residual
bound. No floating-point comparison enters the certificate.

At s_source=29, alpha_J<1/5, and

    0<= M_0(3249/4,1/2) < 10^(-4243).                    (17)

At s_source=31, the same-window test gives alpha_J<1/5 and
M_0(3721/4,1/2)<10^(-4224). At s=29, (16) gives a strict
weighted visibility bound 10^(-4242) for every nonpositive
unit Rayleigh witness. Equation
(17) is on exactly the same fixed-anchor damped negative trace as
SIMP-3 for s=29. It is obtained by exploiting actual *presence*
of already guaranteed positive line directions; the new estimate
does not increase verified height, and the spherical or
unweighted radial defect is not bounded by (17). Even under
not-RH every inequality would apply to this actual compact
operator. A strictly positive negative eigenvalue magnitude can
be smaller than every displayed decimal bound.

The nonzero minimum under not-RH would by (16) be almost
invisible at the selected line directions. There is no assertion
that invisibility at finitely many nodes implies invisibility
throughout the disk. A finite product B is nonzero at any
hypothetical nonreal node; its small derivative bound cannot
make the residue identically zero. To apply arbitrary additional
positive directions while preserving absorption would require
new uniform control. Even that would have to be proved at
one fixed anchor, with the same actual source.

## SIMA-5. Fractional physical energy retention (actual weak phase)

For the actual fixed nonzero bounded phase of SIMP-5 write
nu_a for its physical spectral measure and eta_a=E nu_a.
Thus nu_a(X)<=1, q_a=eta_a(X)=m_1(w_a)=e_a u_a,
beta<=u_a<=1, e_a->e_*>0 with e_a bounded.
Use a separate physical variable R_a=12000c/a and the sharper
YM80 (18) inequality

    m_2(w_a)<= e_a² u_a+e_a R_a sqrt(u_a).

For any fixed 0<theta<1 let

    F_theta(a)=int E^theta d nu_a(E)
              =<w_a,H_phys^theta w_a> (form sense).

For any d>0 and M>0 the low and high tails are bounded by
d^theta and (sup e_a) M^(theta-1), respectively: use the
norm bound below d and the energy bound above M. Thus along
the actual trajectory, liminf F_theta>0 for even one fixed
theta in (0,1) iff positive liminf eta_a([d,M]) for some fixed
0<d<M<infinity. Proof: choose d small and M large to subtract
both tails, use E^(theta-1)<=d^(theta-1) on the band to
convert the remaining fractional moment to energy. Conversely
E^(theta-1)>=M^(theta-1) on that band.
All such fixed fractional powers are therefore equivalent
survival gates, not simply nonzero first energy. This is a
stable positive-order observation that excludes both endpoints.

Jensen under the normalized eta_a, using convexity of
E^(theta-1) and the actual second moment, gives

    F_theta >= q_a (m_2/q_a)^(theta-1)
             >= beta e_a/(e_a+R_a/sqrt(beta))^(1-theta).  (18)

In particular the actual square-root fractional moment has
a certified cutoff-dependent positive floor of order sqrt(a).
The certificate verifies its squared rational lower estimate
with 29/50 >=sqrt(beta) as in YM80. More explicitly
R_a/sqrt(beta) <= (29/50) R_a/beta.

For fixed theta the right side tends to zero, so it cannot
supply a continuum fixed-band lower bound. Allowing theta
to move toward 1 would not solve this defect: for unit energy
measure at E=n (nu_n mass 1/n), F_theta=n^(theta-1)->0
for each fixed theta<1, while theta_n=1-1/log n yields
F_theta_n=e^(-1). This is a spectral control, not a claim
about an actual weak-coupling vacuum.

## SIMA-6. Stable minimum-attainment test via finite resolvent matrices

On the compactified energy space use x=(1+tE)^(-1), t>0
fixed, x=0 at E=infinity, x=1 at E=0. For the physical energy
measure eta_a let m_j=int x^j d eta_a. For finite N>=1
and fixed epsilon>0, minimize

    J_(N,eps)(a)=min_(c in R^N)
       [int (1-sum_(j=1)^N c_j x^j)^2 d eta_a
                                             +eps ||c||²].

With b=(m_1,...,m_N), G=(m_(i+j))_(1<=i,j<=N),
G>=0, the unique finite minimizer and exact improvement are

    c*=(G+eps I)^(-1)b,
    A_(N,eps)=m_0-J_(N,eps)=b^T(G+eps I)^(-1)b.          (19)

This is ordinary completion of a strictly positive quadratic;
m_j are positive resolvent readings on H_phys and H_phys^1/2 w_a
with no assumed continuum limit. Fixed epsilon bounds
||c*||<=||b||/eps and makes the minimum and maximizer continuous
in the compactified moments, including singular G. Thus
(19) passes through every weak compactified subsequence.

For N=1, A=m_1²/(m_2+eps), and more generally for finite N,
m_j<=m_1<=m_0<=sup e_a. Consequently

    m_1²/(m_0+eps) <= A_(N,eps) <= N m_1²/eps.           (20)

The lower estimate tests only c_1, and the upper follows
G+eps I>=eps I. For the actual bounded phase, SIMP-5 excluded
the soft atom; quantitative tails also follow from
eta_a([0,d])<=d and int_(E>M) x d eta_a<=e/(1+tM).
A uniform positive liminf of m_1 (or A for fixed N,eps)
is therefore equivalent to a fixed finite-band positive
liminf energy mass. Jensen provides an actual regulator
moment bound m_1>=q_a²/(q_a+t m_2), but the denominator
still grows at the available rate 1/a. No new uniform lower
bound is furnished. The fixed resolvent degree and
regularization cannot be silently changed with cutoff.

For any limiting eta, letting degree tend to infinity *after*
taking the physical limit and then eps tend to zero recovers
the interior mass. More precisely:

    sup_(N>=1,eps>0) A_(N,eps)(eta)
                            = eta({x>0}).

All admissible polynomials 1-sum c_j x^j equal 1 at x=0,
so the residual is at least eta({0}), giving the upper bound.
The polynomials (1-x)^N give residual tending to eta({0})
by dominated convergence. For each fixed N let eps decrease
to zero to remove its finite coefficient penalty. This proves
the joint supremum identity, equivalently the monotone limit
N->infinity, eps->0 in either order. Since eta({E=0})=0
for the actual bounded-phase subsequential limits, the
right side is precisely the retained positive finite energy
rather than the zero-energy vacuum. At any finite cutoff
there is no x=0 atom. Reversing the cutoff order may falsely
report full retention.

## SIMA-7. Negative controls and actual escape boundary

The unit-energy spectral fixture eta_n=delta_(E=n)
has x_n=(1+tn)^(-1). For N=1 with eps=0 the exact
unregularized minimizer c=1/x_n attains zero residual, so
A=1 at each cutoff despite all energy escaping to infinity.
With any fixed eps>0, A=x_n²/(x_n²+eps)->0, as required.
This proves that unregularized arithmetic minimization at
each cutoff is not a uniform physical minimum-attainment
certificate. A genuine fixed-regularization witness is
needed, not increasingly singular observer coefficients.

For the separate **actual** strong-coupling YM78 smear of
SIMP-7 with 0<theta_a<=1/100, its positive energy measure
escapes completely to infinity because of the true
YM93 physical spectral floor 32c/(25a). Thus x<=
1/[1+32tc/(25a)] on the support, and (20) gives an explicit
O(a²) upper bound on its fixed-N, fixed-eps improvement
(without needing its unfiltered norm). This is a genuine
actual control, not the desired weak-coupling trajectory.
Its norm need not satisfy the bounded-phase norm bound,
so we use only its positive bounded energy and the actual
spectral floor here.

Finally, finite source controls retain the real directions
but add a conjugate off-real pair, so finite positive-direction
absorption can converge to tiny yet nonzero negative
Rayleigh mass. The exact Python certificate checks the
projection formula and inequalities on rational model nodes,
the 164 actual-window rational enclosures, fractional
moment and variational identities, and the strong-window
scaling. It is not a new zero search or physical simulation.

**Remaining gates.** RH requires proof that the actual
negative trace equals zero, not merely the bound (17);
the original signed radial q/ell remain open. Yang–Mills
requires a positive uniform fixed-theta fractional moment
or fixed-resolvent improvement (19) on the actual weak
trajectory, then a complete physical field core and a
positive lower spectral edge. Preservation and attainment
are now separated precisely rather than assumed.
