# SLCD-1–6 — Śūnya location-uniform relative coefficient dominance

31 December 2026 IST · Author: Monty.

Direct continuation of [SNIE, PR #473](https://github.com/Monty-Dabas/Publications/pull/473)
at head `859ef9a6b94a5fd98e9f519f4b66e72f6e449362`, with pinned theorem,
verifier and certificate blobs `a866575170fb13caac1e378a8b6c1459bb9d4f2b`,
`438ce949fd86fc5db9ac60baf14f5ba962fe1a17`,
`6d7dff77a8e725e79bb92918dad9708c1b65701e`.
All prior proofs, the actual signed prime–Gamma source and frozen dynamic
complementary cut (blob `3cedf966451918128152d254ccd5cbe645aa4b7f`)
remain unchanged. No new assumptions or verified zero height.

**New results.** The actual signed fine arithmetic, multiplied by the
positive scale-transfer Gaussian, has an explicit Fourier exponential
tail and an effective frequency cutoff O_b(sqrt(m)). A relative L1
argument then proves actual Taylor-coefficient dominance on a
POLYNOMIAL-radius interval in every sufficiently large tilted location
window at EACH fixed b>0, independent of inherited verified height.
This is stronger than the exponentially small existence radii in SRSP.
It proves relative stability of any nonzero weighted sign, and
quantifies the relative depth of narrow negative islands in the same
weighted coordinate. It does NOT exclude every negative point.
New finite direct complex-disk arithmetic certificates bound the TRUE
Taylor coefficients (not only a real-axis polynomial approximation).
The finite scale transfer has an explicit certified polynomial radius,
without claiming to have located the positive center. **RH OPEN.**

## 0. Source and notation

Use the exact original joint contour and folded source of SRSP-0,
SNIE-0, with b>0 and D>0, B=b+D:

    K_b(y)=K(0,b;y), G_b(z)=exp[-z²/(4b)]/sqrt(4pi b),
    K(t,b;xi)=exp(-t xi+bt²)K_b(xi-2bt),
    K_b(y)=(p_b/2) integral_(R+i sigma)
                     exp[-(y-z²)²/(4b)] J(1/2-iz) dz,
    p_b=1/(pi sqrt(4pi b)), sigma>1/2,
    J(s)=1/s+1/(s-1)-log(pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    K_b(y)=sum_mu nu_mu G_b(y-mu), mu=c+id,
    c>0, d²<=c+1/4, sum_mu nu_mu/(1+c)<32.

The final equality holds by the inherited source proof, and extends
entirely by locally uniform Gaussian convergence. It does not assert
reality of the marks. Define the actual signed weighted function

    H(y)=G_D(m-y)K_b(y), M=integral_R |H(y)|dy.              (1)

H is real on the real line, by the conjugate-symmetric source; M is
its L1 norm, not the signed integral. SRSP-1 gives

    integral_R H(y)dy=K_B(m).                               (2)

The positive multiplicative weight changes no real sign or zero of K_b.
No claim about positivity of the source is used in the following bounds.

## SLCD-1. Exact Gaussian modulus and weighted Fourier tail

For real v and m>=0, bound a complex line integral of the ACTUAL
H by using the inherited strip and summability. For a mark c+id,

    |G_D(m-y-iv) G_b(y+iv-c-id)|
         = G_D(m-y) G_b(y-c)
              exp[v²/(4D)+(v-d)²/(4b)].                    (3)

Integrate over real y. Exact real Gaussian convolution gives
G_B(m-c), and (v-d)²<=2v²+2d²<=2v²+2c+1/2. Thus for |v|<=eta,
eta>0, absolute summation and integration give

    integral_R |H(y+iv)|dy <= A_eta,
    A_eta = (32/sqrt(4pi B))(1+m+B/b+sqrt(2B)) exp(E_eta),
    E_eta = (m+1/4)/(2b)+B/(4b²)+eta²/(4D)+eta²/(2b).      (4)

Indeed the remaining exponential in c completes EXACTLY as

    (c+1/4)/(2b)-(m-c)²/(4B)
      = (m+1/4)/(2b)+B/(4b²)-(c-m-B/b)²/(4B).

With center m+B/b>=0 the factor 1+c is at most
1+m+B/b+|c-m-B/b|. Its Gaussian-weighted supremum is bounded
by 1+m+B/b+sqrt(2B), because
max_(x>=0) x exp(-x²/(4B))=sqrt(2B) exp(-1/2).
Apply the actual source bound sum nu/(1+c)<32. This proves (4),
including absolute convergence of the integrated series.

For completeness, on a compact strip |v|<=eta a direct bound for
K_b(y+iv) follows similarly from

    2c+1/2-(c-y)²=2y+3/2-(c-y-1)².

Consequently |K_b(y+iv)| is bounded by a constant times
exp[y/(2b)] times a polynomial in |y|, uniformly for v on that
strip. Multiplication by G_D(m-y-iv) gives Gaussian decay as
Re y tends to either infinity, uniformly on the compact strip.
This justifies shifting the Fourier integral; the vertical edges
of the contour rectangle vanish. In the convention

    Hhat(omega)=integral_R H(y) exp(-i omega y)dy,

shift to Im y=-eta for omega>=0, to Im y=+eta for omega<=0.
Equation (4) and the real-axis L1 bound give the joint estimate

    |Hhat(omega)| <= min(M, A_eta exp(-eta |omega|)).        (5)

This is a Fourier bound on the actual signed arithmetic, not a
replacement positive spectral model or a bound on an unsigned
prime sum. In particular Hhat is integrable. Fourier inversion
on the real line, and extension by holomorphy to |Im y|<eta,
give the Taylor representation and permit termwise differentiation:

    H(y+z)=1/(2pi) integral_R Hhat(omega)
                                  exp(i omega y)exp(i omega z)domega.

Absolute convergence on every closed substrip proves the extension.
For coefficients h_k(y)=H^(k)(y)/k! and real rho in (0,eta),

    sum_(k>=1) |h_k(y)| rho^k
      <= 1/(2pi) integral_R |Hhat(omega)|
                                      (exp(rho |omega|)-1)domega.   (6)

This bound is uniform in real y. The equality (2) retains the
ORIGINAL prime–Gamma cancellation before any unsigned estimate.

## SLCD-2. Location-uniform relative coefficient bound at fixed fine b

Fix b>0, alpha in (0,4) and epsilon>0. For sufficiently large m set

    B=m/(alpha log log m), D=B-b,
    eta=sqrt(m), Omega=4sqrt(m)/b,
    u=m+D/(2b), E=(m+1/2)/(4b)+D/(16b²),
    w=(1+epsilon)sqrt(4DE), W=[u-w,u+w].

By analytical SLUC-2 and SNIE-2 (not finite verified height),

    K_B(m)>ell(m)=log(m)/(64sqrt(m)),
    integral_(R outside W) |H(y)|dy < ell(m)/4             (7)

for all sufficiently large m. The latter follows from SNIE-1 with
theta=epsilon/(1+epsilon), whose tail decays as exp(-epsilon E).
The threshold depends on b,alpha,epsilon; no numerical uniform
threshold as b tends to zero is claimed.

In (4) we have log(A_eta)=m/b+o_b(m), since B/m->0,
eta²/(4D)=O_alpha(log log m), and the prefactor grows polynomially.
Therefore for all sufficiently large m,

    A_eta<=exp(2m/b), M>=K_B(m)>ell(m), eta Omega=4m/b.     (8)

For any 0<rho<=min(1/Omega,eta/4), split (6) at Omega.
The low-frequency integral, including both signs and the 1/(2pi)
factor, is at most M rho Omega²/pi, since exp(x)-1<=2x on [0,1].
For the high-frequency piece use exp(x)-1<=x exp(x) for x>=0:

    <= (rho A_eta/pi) exp[-(eta-rho)Omega]
              [Omega/(eta-rho)+1/(eta-rho)²]
    <= (rho/pi) exp(-m/b)[2Omega/eta+4/eta²]
    <= rho M Omega²                                           (9)

for all sufficiently large m, uniformly over rho in that range.
The last inequality follows from M>ell and the exponential decay,
not from an estimate of the unknown sign at y. Hence the TRUE
Taylor coefficients satisfy for EVERY real y

    sum_(k>=1) |h_k(y)| rho^k <= 2rho M Omega².              (10)

In particular at any point where H(y)!=0, choose

    rho_y=min(1/Omega,eta/4, |H(y)|/(8M Omega²)).

The nonconstant absolute sum at rho_y is at most |H(y)|/4.
This is a relative preservation of whichever sign is present,
including when its magnitude vanishes with location. It does not
assume, or deduce, that the sign is positive at every point.
With no lower bound on |H(y)|/M at every y, this sufficient radius
cannot be bounded below uniformly by a nonzero constant.

## SLCD-3. Actual positive coefficient dominance in every large window

There is a stronger conclusion at SOME point in every large W,
without estimating small pointwise values. Since integral H>0,
its positive mass over the whole line is (M+K_B(m))/2 >=M/2.
The tail bound (7) removes at most ell/4<=M/4 from that mass.
Consequently

    integral_W max(H(y),0)dy >= M/4.

Continuity on the compact window of length 2w gives an actual
point y0 in W with

    H(y0)>=M/(8w)>0.                                        (11)

Set the explicit radius

    r=1/(64 w Omega²)=b²/(1024 w m).

For large m this lies within the domain of (10). From (10),(11),

    sum_(k>=1)|h_k(y0)|r^k <= M/(32w)<=H(y0)/4.             (12)

Thus the actual weighted kernel has strict *relative coefficient
dominance*, with a normalized nonconstant sum at most 1/4.
There is no separate absolute-margin tolerance in this inequality.
To return to the original K and the SNIE normalization, use

    K_b(y0+z)/K_b(y0)
      = [H(y0+z)/H(y0)]
           exp[(y0-m)z/(2D)+z²/(4D)],
    F(z)=exp(z²/(4b)) K_b(y0+z)/K_b(y0).                    (13)

The latter is exactly the SNIE normalization with anchor y0,
normalized to constant coefficient 1. For real analytic Taylor
series the sum of absolute coefficients weighted by r^k is a
submultiplicative norm (absolute convergence or Cauchy product).
The positive exponential factor in (13) has norm at most exp(T),
where

    T=|y0-m|r/(2D)+r²/(4D)+r²/(4b)
      <= (D/(2b)+w)r/(2D)+r²/(4D)+r²/(4b).

At fixed b, w~(1+epsilon)m/sqrt(alpha b log log m),
so T tends to zero. For sufficiently large m it is <=1/6,
whence exp(T)<=1/(1-T)<=6/5. By (12), the norm in (13) is
at most (5/4)(6/5)=3/2. Its constant coefficient is exactly 1.
The same bound holds without the normalization exp(z²/(4b)).
Writing K_b(y0+z)=sum_(k>=0) a_k z^k, we obtain

    a_0=K_b(y0)>0,
    sum_(k>=1)|a_k|r^k <= a_0/2,
    K_b(y)>=a_0/2>0 for |y-y0|<=r.                          (14)

This is an unconditional **location-uniform-in-window-existence**
coefficient-dominance theorem at fixed arbitrarily fine b, with
polynomial rather than exponentially small radius:

    r ~ b^(5/2) sqrt(alpha log log m)/(1024(1+epsilon)m²).
                                                                  (15)

All sufficiently large tilted windows have a center satisfying
(14); centers go to infinity since u/m->1,w/m->0. For any fixed
b>0 this gives positive intervals of length at least a constant
times sqrt(log log m)/m². The requirement b>0 is not relaxed
into a new definition of exact zero. The result remains existence
IN EACH WINDOW, not positivity of every center. We do not use
any inherited finite zero-height information to prove (14).

### What can actually be excluded about narrow negative islands?

For j=1,2, Fourier inversion and (5),(8) give

    sup_y |H^(j)(y)| <= M Omega^(j+1)/(pi(j+1))
          + (A_eta/pi) exp(-eta Omega) R_j,
    R_1=Omega/eta+1/eta²,
    R_2=Omega²/eta+2Omega/eta²+2/eta³.

The high-frequency term is <= M Omega^(j+1)/2 eventually because
A_eta exp(-eta Omega)<=exp(-2m/b) and M>ell. Since pi>1,
for both j we get sup |H^(j)|<=M Omega^(j+1).

Let I=(l,h) be any bounded open negative component of K_b, so
H<0 throughout I and H(l)=H(h)=0 by continuity. (In particular
consider components in W.) Let y* minimize H on [l,h], with
negative depth s0=-H(y*)>0. Then H'(y*)=0 and the nearer endpoint
has distance <=L/2, L=h-l. The first derivative bound and
Taylor's formula with bounded second derivative give respectively

    s0 <= M Omega² L/2,
    s0 <= M Omega³ L²/8.

Relative to the actual positive height H(y0) in (11),

    s0/H(y0) <= min(4w Omega² L, w Omega³ L²).              (16)

Thus narrow islands in W with L=o((w Omega³)^(-1/2)) have
vanishing relative weighted depth, even without assuming RH.
Equivalently an island of relative weighted depth at least a
positive number kappa must have L>=sqrt(kappa/(w Omega³))
and L>=kappa/(4w Omega²). These are quantitative restrictions
on the tiny-island alternative, not pointwise global elimination:
a vanishing relative depth is consistent with a strictly negative
value. The weight here is explicitly (1); (16) is not an
unweighted ratio assertion for K at arbitrary distant points.

## SLCD-4. Explicit finite analytic transfer and matched certificate

The analytic existence proof can be instantiated without evaluating
any fine point. The frozen SLUC direct witness at m=16384,B=1024
has normalized lower endpoint >1/8; because its normalization
is 2pi sqrt(m), it gives K_B(m)>ell=1/8192 (pi<4).
Use b=1,D=1023, eta=128, Omega=512, w=8192 and u=m+D/2.
Here SNIE-1 with theta=1/2 gives

    exponent E-w²/(8D)<-4000, tail prefactor <2^20,

so the tail outside W is less than 2^-3980<ell/4. Direct rational
bounds in (4) give A_eta<=exp(2m) (prefactor <2^19 and
E_eta+19<2m). The same inequalities justify the low-frequency
coefficient estimate at r=1/(64w Omega²)=2^-37. In place of
(9), the high-frequency contribution at this radius is at most
2 exp(-m)/eta<ell/(64w), using rho<=eta/4 and eta Omega=4m.
Together the scaled coefficient sum is <=M/(32w), as in (12).
The explicit T bound in (13) is <=1/6. Accordingly there exists
an actual y0 in

    [8703.5,25087.5]

at b=1 with (14) holding on the full real radius

    r=1/137438953472 = 2^-37.

Also H(y0)>=ell/(8w), and G_D<=1, so K_1(y)>=2^-30 on that
whole interval. The true center is NOT numerically located or
asserted to be a particular zero coordinate. No previous receipt
is replayed, and the explicit transfer is not the proof of the
unbounded theorem. The verifier checks all these finite inequalities
as exact rational comparisons (including a conservative derivative
tail budget). This example is based on a frozen actual arithmetic
margin, not on a synthetic zero deck.

## SLCD-5. Direct complex-disk arithmetic: actual Taylor coefficients

SNIE-4 proves positivity from a polynomial with a uniform REAL
interval error. To obtain enclosures for the TRUE Taylor coefficients,
extend the same normalized contour computation to a COMPLEX disk.
Keep its notation y=m+r*s, anchor a0, sigma>1/2 and

    F(s)=exp[(y-a0)²/(4b)] K_b(y),
    lambda(z)=r(z²-a0)/(2b),
    C0=m sigma²/b+2sigma⁴/b+(m-a0)²/(4b).

The algebraic identity SNIE-3(8) holds for complex s also. The
scaled full-line integrand is V(x) exp(s lambda(x+i sigma)), with
V as in SNIE. This time one must NOT take a real part of an
analytic function at complex s. Instead use the sum of paired
positive and negative x nodes:

    [V(x) exp(s lambda(x+i sigma))
       + conjugate(V(x)) exp(s conjugate(lambda(x+i sigma)))]/2.

The paired Taylor coefficients are exactly the real parts of
V(x) lambda^k/k!, since the full line reflects by conjugacy.
The paired expression is analytic in s and agrees with the real
part expression for real s. Thus retain the same real polynomial
coefficients but prove the error on |s|<=R with R=2.

**Uniform complex contour error.** Assume m-Rr>=a0>=0. Write
Y=Re y and V_y=Im y with Y in [m-Rr,m+Rr], |V_y|<=Rr.
On the contour z=x+it the exact difference of real parts between
complex y and real Y in the normalized Gaussian exponent is

    Re[-(y-z²)²/(4b)+(y-a0)²/(4b)]
      -[-Re((Y-z²)²)/(4b)+(Y-a0)²/(4b)] = -V_y x t/b.

The imaginary-square terms cancel exactly. In the strip
sigma-d<=t<=sigma+d the additional modulus is at most
exp(kap |x|), kap=Rr(sigma+d)/b. Let C_max be the maximum
shifted exponent (as SNIE) over Y endpoints and strip edges,
extra=(m+Rr-a0)²/(4b)-C0, M_lo=m-Rr+3sigma²,
M_hi=m+Rr+3sigma², C_hi=C_(m+Rr)(sigma).
For strip cutoff X²>=2 max(Y+3t²), X>=1 and k=X³/(16b)>kap,
SNIE's boundary L1 argument now gives

    A=2 exp(C_max+extra){ exp(kap X)(D0 X+X²)
                        +(D0+2X)/(k-kap)+2/(k-kap)² },

where D0=Dbound(sigma-d-1/2), and the half-scaled trapezoid
error is <=A q/(1-q), q=exp(-2pi d/h). Outside X the linear
exp factor is absorbed by k-kap>0. Inside X use exp(kap X).
The lower omitted-grid error is bounded by

    (L+h)(D0+2L) exp[C_hi+extra+kap L-(M_lo-L²)²/(4b)],

after requiring L²<M_lo<=M_hi<U² with aligned grid.
For the upper omitted-grid bound use

    q2=exp[-h (U(U²-M_hi)/b-kap)]<1,
    h exp[C_hi+extra+kap U-(U²-M_hi)²/(4b)] *
            [(D0+2U)q2/(1-q2)+2h q2/(1-q2)²].

The proof is the same geometric bound on both tails as SNIE,
with the extra linear factor at each node explicitly accounted for.
For every kept complex-s node the Taylor bound (SNIE-3(11))
uses ell=R(|Re lambda|+|Im lambda|) instead of |lambda|_1.
Require ell<n+2, multiply the tail by |Re V|+|Im V| and sum
with weight h. The three analytic errors and node truncation
error give a uniform disk error e in the scaled integral, before
restoring the common positive factor p_b exp(C0).

**Avoid fixed precision floor for analytical error budgets.** In
the initial complex-disk trial at h=1/1536, the conservative
quadrature error was too large and no sign certificate was obtained.
Refining the grid while rounding the exponentially small trapezoid
bound at fixed 224 bits would encounter an artificial floor. We
therefore refine the grid AND keep analytical error budgets as
rationals. For negative rational x, one
may keep the following exact rational upper bound without any
fixed dyadic rounding:

    exp(x) <= 2^(-floor((-x)/(7/10))).                        (17)

Indeed exp(7/10)>2 by the first five positive Taylor terms, so
for n=floor((-x)/(7/10)), -x>=7n/10. Take the tighter of this
bound and the pinned outward exp enclosure. This is used solely
for the analytic discretization and omitted-grid error budgets,
not as a replacement for arithmetic node weights. It eliminates
the artificial precision floor in those analytic errors, without
altering the source or increasing assumed knowledge about zeros.

**Cauchy coefficient surplus.** Let P(s)=sum_(k=0)^n q_k s^k be
the exact finite scaled grid polynomial, each coefficient in an
outward interval. If W(s)=F(s)/(p_b exp(C0)), then

    |W(s)-P(s)|<=e for EVERY complex |s|<=2.

Cauchy's integral formula gives a true Taylor coefficient error
<=e/2^k for every k>=0 (q_k=0 for k>n). Therefore if

    L0=lower(q_0)-e>0,
    S=sum_(k=1)^n max(|lower(q_k)|,|upper(q_k)|)+e,

then the TRUE constant coefficient is >=L0 and the sum of ALL
absolute nonconstant Taylor coefficients is <=S. If S/L0<1,
then there is true strict coefficient dominance on |s|<=1;
if S/L0<1/2, the positive real margin is at least L0-S.
No truncation of the unknown Taylor tail is asserted to be zero.
Restoring the common positive factor proves the identical relative
bound for F. This is stronger than a mere positive function
interval or positivity of a truncated polynomial's coefficients.

**New actual fine-scale contract.** Choose b=1/2, m=204, r=1/4,
a0=200, sigma=17/32, d=1/64, L=27/2, U=31/2, X=22,
R=2, polynomial degree n=192 and EM order p=24. The two
independent arithmetic configurations (with different grid
spacing and EM shifts/cutoffs) give these outward summaries:

| Grid h | EM cutoff N | Digamma shift | Scaled disk error upper | TRUE Taylor sum / constant upper | F([-1,1]) enclosed in |
|---|---:|---:|---:|---:|---|
| 1/1792 | 144 | 128 | 9.843e-62 | 0.05378289 | [0.15971615,0.17787267] |
| 1/1920 | 152 | 136 | 4.497e-67 | 0.05378286 | [0.15971616,0.17787266] |

The ratio in each row bounds the sum over ALL true nonconstant
Taylor coefficients at the unit radius, including those beyond
the truncated degree. It is below 0.05379, not just below 1/2.
Actual normalized constant lower bounds before restoring the
positive factor are about 3.1808383e-54 and 3.1808384e-54,
respectively. The certificate stores exact rational endpoints and
errors; the two full normalized range enclosures overlap. Both
configurations alone prove strict positivity on the entire
interval [203.75,204.25] at b=1/2, with

    K_(1/2)(y)>0.15971 exp[-(y-200)²/2] for every y in that interval.

This is a finer direct arithmetic continuum than SNIE's b=1,
though in a different finite location window. No spectral sum,
zero coordinate, or verified finite height is used for these
numerical contracts. The initial inconclusive configuration at
h=1/1536 with a rounded analytical error is not claimed as a sign
certificate. Normal exact verification has 29,979 checks.

## SLCD-6. Remaining obstruction, and logical scope

The new polynomial-radius conclusion (14) and weighted depth
bound (16) apply uniformly to upper locations at each fixed b.
They are obtained from the actual joint arithmetic and Gaussian
scale transfer, without assuming positivity of the fine source.
However, they do not imply that the selected windows (or the
positive coefficient-dominance intervals within them) exhaust
all locations. And a relative depth tending to zero does not
exclude a strictly negative sign.

For a scope control use the prior synthetic deck from SNIE-5
(real multiplicity 3 at c=n^4+T²+1, conjugate marks c+/-in,
T=3*10^12,n>=2). Its normalized real Gaussian-removed function
at b=1 has the factor

    3+2 exp(n²/4) cos(n(y-c)/2).

At y=c, the true centered Taylor coefficients have relative
nonconstant absolute sum <1/19 for radius r0=1/(10n): the
constant is 3+2exp(n²/4) and the nonconstant absolute sum is
2exp(n²/4)(cosh(1/20)-1), bounded by exp(1/20)-1<=1/19.
Nevertheless at y=c+6/n the factor is negative, as already
proved in SNIE-5 (cos3<-3/4, e>2). This synthetic deck is NOT the
actual arithmetic source. It proves that observing genuine local
Taylor dominance, even with a precise relative margin, does not
by itself yield neighboring global sign. The relative Fourier
cutoff and positive weighted mass are not a backward positivity
principle for heat flow.

The target of eliminating every narrow negative island at
unbounded locations remains unresolved: we need a lower bound
on the actual signed coefficient surplus at ARBITRARY location,
not just centers chosen using positive mass. No new foundation,
zero definition modification, zero-height extension or RH proof
is claimed. **RH OPEN.**
