# SHCP-1–7 — Śūnya coherent prime phase equidistribution and the exact scale gap

31 December 2026 IST · Author: Monty.

Continuation of [SHDO, PR #462](https://github.com/Monty-Dabas/Publications/pull/462),
head cba04d895fff1a9899842be532e9bde4afa71901,
theorem blob fe5692f9d44d029672dfb5cd5594d578953bd1fd,
verifier blob 9677b136d0106b31f12a77cef102806634c86d2b.
Use the already frozen actual prime–Gamma identity and
folded source. The additional classical input is explicitly
the PUBLISHED unconditional Mossinghoff–Trudgian–Yang
zero-free theorem (2024, Research in Number Theory 10:11,
DOI 10.1007/s40993-023-00498-y,
https://link.springer.com/article/10.1007/s40993-023-00498-y).
It is not a new foundational assumption, and is not proved
again here. No new claim of novelty in the external
literature, identification with a native EMK tensor,
assumption of phase independence, or change of dynamic cut.
**RH OPEN.**

## 0. Actual Gaussian phases, not auxiliary prime-index phases

Fix t>0, let y>0 grow, put z=t+iy and

    a=t/[4(t²+y²)],  b=y/[4(t²+y²)],  u_p=log p,
    m_p(a)=(log p)/sqrt(p) exp(-a u_p²),
    M(a)=sum_p m_p(a).

SHPC/SHOC give the elementary actual prime magnitude estimates

    M(a)>=exp(1/(16a))/8 for all sufficiently small a>0,
    log M(a)=1/(16a)+O(log(1/a)).                            (1)

Indeed SHPC's lower bound for the full absolute von
Mangoldt mass is exp(1/(16a))/4; SHOC's square and higher
power bounds remove only O(a^(-1/2)+1) on the real heat
time 1/(4a). The upper bound in SHPC also applies to M.

Define the probability measure on the phase circle of the
actual Gaussian prime coefficients by

    nu_y = (1/M(a)) sum_p m_p(a) delta_(b u_p² mod 2pi),
    h_m(y)=integral exp(i m theta) dnu_y(theta), m in Z.

Thus h_0=1 and h_-m=conjugate(h_m). The phase here is the
original Gaussian log-square phase, not the auxiliary
integer-index phase theta in SHAR/SHDO.
Its first coefficient is EXACTLY P_1(t+iy)/M(a), where
P_1 is the genuine unrotated true-prime sum of SHOC.

## SHCP-1. Exact phase-harmonic heat transport

For m>=1 define z_m=1/[4(a-i m b)]=t_m+i Y_m. Direct
rational algebra gives

    t_m=t(t²+y²)/(t²+m²y²),
    Y_m=m y(t²+y²)/(t²+m²y²),
    Y_m/t_m=m y/t,
    0<t/m²<=t_m<=t, |z_m|<=|z|,
    Y_m²/(4t_m)=1/(16a)-t_m/4.                             (2)

Since Re(1/(4z_m))=a and -Im(1/(4z_m))=m b, we get

    M(a) h_m(y)=P_1(z_m)                                   (3)

without modifying primes or their magnitudes. Every Fourier
harmonic therefore has the same actual Gaussian magnitude
distribution and a different coherent heat phase. In
particular this is not a bound obtained by erasing phases.
All identities follow also for the whole prime series by
absolute normal convergence on the right half-plane.

## SHCP-2. Uniform coherent phase bound from an unconditional zero-free theorem

Write genuine folded marks mu=c+id=(gamma-i delta)^2
as in SHPC, where gamma>0, |delta|<1/2,
c=gamma²-delta²>0, |d|=2 gamma |delta|,
and sum nu/(1+c)=S<32. The frozen Gaussian trace is
H(z)=sum_mu nu exp(-z mu).

The cited Mossinghoff–Trudgian–Yang theorem excludes
zeta zeros with real part at least
1-1/[55.241 (log gamma)^(2/3) (log log gamma)^(1/3)]
for gamma>=3. Reflect through the critical line to
bound |delta|. We use the slightly weaker constant 56.
For sufficiently large R set

    eta(R)=1/[56 (log R)^(2/3) (log log R)^(1/3)].

The theorem, the monotonicity of the denominator for gamma>=3,
and conjugate/reflection symmetry imply

    |d| <= (1-2eta(R)) gamma       for gamma<=R.             (4)

For the finite prefix gamma<3 this also holds for all
sufficiently large R: there are finitely many marks by
S<infinity and integer multiplicities, each |delta|<1/2,
and eta(R) tends to zero. If using the inherited verified
height these marks are real, but the asymptotic argument
does not require or reverify that height. We choose R
large enough that eta<=1/2.

For the m-th phase harmonic take
R=max(R0,4 Y_m/t_m) for a fixed R0 large enough for (4).
If gamma<=R, complete the square:

    -t_m c+Y_m d <= t_m/4
                   +(1-2eta(R))² Y_m²/(4t_m).

There is no cancellation estimate on the individual
spectral terms here; the new input is the precise
location of the genuine zeta zeros. Their contribution
in absolute sum is bounded by S(1+R²) times this
exponential, since c<=R². For gamma>R>=4Y_m/t_m,
the strip bound |d|<gamma implies

    -t_m c+Y_m d <= t_m/4-3t_m c/4.

Using S and (1+c)exp(-3t_m c/4)<=1+4/(3t_m) yields

    |H(z_m)| <= S exp(t_m/4) *
      [(1+R²) exp((1-2eta(R))² Y_m²/(4t_m))
         + 1+4/(3t_m)].                                    (5)

The frozen identity 4 sqrt(pi z) H=c_g+I+2R_minus-2E,
where |R_minus|<=2, |I|<=257/(16|z|), E=P-C,
and SHOC's square/higher-power estimates show for Re z>0

    P_1(z)=C(z)-sqrt(pi z)/2+F(z),
    |F(z)-E(z)|<=5|z|/Re z+20,
    C(z)=2 sqrt(pi z) exp(z/4)-R_minus(z).

Insert z_m and (5). Equations (2) imply that for fixed t,
y>=1, m>=1, every nonexponential factor here is bounded
by C_t(1+m+y)^6: R<=C_t(1+my), 1/t_m<=m²/t,
|z_m|<=|z|, |z_m|/t_m=sqrt(1+(my/t)^2),
1/|z_m|=4 sqrt(a²+m²b²)<=4(a+mb).
The constant can include fixed R0 and c_g.
Since (1-2eta)²<=1-2eta for 0<=eta<=1/2,
equations (1)–(3) give the simultaneous bound

    |h_m(y)| <= C_t(1+m+y)^6 exp[-eta(R)(t²+y²)/(2t)]
                              (y sufficiently large).      (6)

C_t and the sufficient y do not depend on m. This is an
actual coherent-prime estimate, using the classical
unconditional zero-free theorem plus the pinned
exact heat identity. It is not a claim to prove the
zero-free theorem by the recognition framework.

For example at m=1, R=O_t(1+y), (6) gives

    log |h_1(y)| <= -c_t y²/
         [(log y)^(2/3)(log log y)^(1/3)]                    (7)

for a positive constant c_t and sufficiently large y,
with log 0=-infinity. The polynomial prefactor is
absorbed by decreasing the constant.
In particular the genuine coherent prime sum is smaller
than its positive magnitude by a subquadratic but
superlinear exponential factor. This is stronger than
a constant relative cancellation, not the subexponential
absolute bound required by RH.

## SHCP-3. Simultaneous suppression through exponentially many harmonics

Set, for y>e,

    L(y)=y^(6/5)/(log y)^(1/5),
    epsilon_t = 1/[4000(1+t)],
    N(y)=floor(exp(epsilon_t L(y))).

For all 1<=m<=N(y), when y is sufficiently large,
log R<=2 epsilon_t L(y) and log log R<=2 log y
because R<=C_t(1+my). Therefore

    eta(R) >= 1/[112 epsilon_t^(2/3)
                         L(y)^(2/3)(log y)^(1/3)],
    eta(R) y²/(2t) >= L(y)/(224 t epsilon_t^(2/3)).

The last equality in scaling uses
y²/[L^(2/3)(log y)^(1/3)]=L.
The choice of epsilon_t satisfies
4000 t epsilon_t^(5/3)<=1, so the last lower bound
is at least (4000/224) epsilon_t L.
The logarithm of the polynomial prefactor in (6) is
at most 8 epsilon_t L uniformly for m<=N for all
sufficiently large y. Consequently

    max_(1<=m<=N(y)) |h_m(y)| <= exp(-4 epsilon_t L(y)).    (8)

This is an unconditional full-trajectory estimate,
with sufficiently large y depending on t and the fixed
source constants, not an effective numerical cutoff
computed here. No unknown zeros were fit in obtaining it.

## SHCP-4. Actual Gaussian phase equidistribution for every arc

Let lambda be normalized uniform measure on the circle
and let

    Disc(y)=sup_(arcs I)|nu_y(I)-lambda(I)|.

We derive an elementary Fourier-to-arc bound rather than
assuming independent phases or using weak convergence to
infer pointwise cancellation.

For integer N>=2 the Fejer kernel with normalized angular
integration is

    K_N(theta)=(1/N)|sum_(j=0)^(N-1)e^(ij theta)|²
      =sum_(|m|<N)(1-|m|/N)e^(im theta).

It is nonnegative with integral 1. For angular distance
x=|theta| in [delta,pi], use sin(x/2)>=x/pi and the
geometric series to get K_N(theta)<=pi²/(N x²).
Hence its normalized tail outside distance delta is
<=pi/(N delta). The convolution nu_y*K_N has density
with respect to lambda which differs uniformly from 1
by at most 2 sum_(m=1)^(N-1)|h_m(y)|.
For an arc I enlarge both endpoints by delta to I_delta,
capping at the full circle. Each point in I contributes
at least 1-pi/(N delta) to the convolution measure
of the enlarged arc. Thus

    (1-pi/(N delta)) nu_y(I)
       <= (nu_y*K_N)(I_delta)
       <= lambda(I)+delta/pi+2N max_(1<=m<N)|h_m|.

Apply the same upper estimate to the complementary arc
for a lower bound. Endpoint inclusion does not change the
argument, since the convolving kernel has a continuous
density. Take delta=N^(-1/2), N sufficiently large that
the tail is <=1/2. We obtain with an absolute constant C

    Disc(y) <= C [N^(-1/2)+N max_(1<=m<N)|h_m|].

Using (8) with N=N(y) proves the actual phase
equidistribution theorem

    Disc(y)=O_t(exp[-epsilon_t L(y)/2]).                    (9)

This is uniform over arcs including y-dependent arcs,
so the coherent Gaussian phase distribution becomes
uniform at exponentially fine angular resolution.
It is a relative probability measure statement, not a
bound on P_1 in absolute scale.

A concrete information corollary: divide the full phase
circle into J equal half-open bins, with
2<=J<=exp(epsilon_t L(y)/4), and let p_j=nu_y(bin j).
For each bin |p_j-1/J|<=Disc(y), so
0<=J p_j<=1+J Disc(y). With natural-log entropy and
0 log 0=0,

    0 <= log J + sum_j p_j log p_j
         = sum_j p_j log(J p_j)
         <= log(1+J Disc(y)) <= J Disc(y)
         = O_t(exp[-epsilon_t L(y)/4]).                     (10)

The lower inequality follows from convexity of x log x.
Thus this particular coarse information approaches its
maximum with an explicit error even at a growing number
of phase bins. This does NOT give exact maximum
information or identify a dynamical thermodynamic capacity.

## SHCP-5. Exact remaining coherent scale gap

The normalized first mode is connected to the original
unrotated sum by (3). From (1),

    log M(a)=y²/(4t)+O_t(log(2+y)).
    log |P_1(t+iy)|=log M(a)+log |h_1(y)|.

With the convention log 0=-infinity, the frozen
vertical-growth theorem therefore says exactly

    RH iff limsup_(y->infinity)
                    [log |h_1(y)|+y²/(4t)]/y <=0.           (11)

Equivalently for every epsilon>0 the first mode must
satisfy |h_1(y)|<=exp(-y²/(4t)+epsilon y) eventually.
Polynomial factors can be absorbed into epsilon y
using (1). If the mode vanishes on some values of y,
the extended log convention causes no issue; zero of
the nonnegative growth still requires the upper limit.

An unconditional absolute upper bound following from
(7) is

    log^+|P_1(t+iy)| <= y²/(4t) -
          c'_t y²/[(log y)^(2/3)(log log y)^(1/3)]

for a possibly smaller positive c'_t and sufficiently
large y (the right side is positive). However the
required bound is o(y) for this nonnegative log.
Thus (7)–(10) do not bridge (11). The size of the
positive absolute mass is the decisive scale. A naive
transfer from almost-uniform phase or almost-maximum
entropy to exact RH would miss this scale.

## SHCP-6. Controls and finite exact arithmetic

Scale control: for sufficiently large y consider the
abstract positive probability density w.r.t. lambda

    f_y(theta)=1+2 r(y) cos(theta),
    r(y)=exp[-A y²/((log y)^(2/3)(log log y)^(1/3))]

with A>0 chosen sufficiently large for the first-mode
upper estimate in (7). It is nonnegative once r<=1/2,
has mean 1, only nonzero nonconstant harmonics at
m=+/-1 with coefficient r, and arc discrepancy <=2r.
It therefore obeys estimates of the forms (7)–(10);
the simultaneous bound (8) also holds since the
exponent in r dominates L. But multiplying the first
mode by exp(y²/(4t)) gives positive quadratic-exponential
growth with rate 1/(4t), not zero. This control is NOT
an actual prime source, not a counterexample to RH, and
not claimed to satisfy (5) as a folded heat trace.
It isolates the invalid implication from phase
equidistribution or near-maximal information alone.

The verifier uses SHDO/SHAR/SHPC/SAAI pinned outward
rational intervals and actual small rational z samples.
It checks the exact heat-harmonic rational map, direct
preserved-magnitude phase sums versus evaluation at z_m
through independent cutoffs with analytic tails, finite
Fejer densities via both trigonometric forms of the
kernel, rational coefficient bounds and completing-square
identities, and exact rational scale controls.
No large-y numerical extrapolation or proof of the
external zero-free region is attempted.

## SHCP-7. Assessment and next mathematical gate

The phase-preserving attempt genuinely improves the
unconditional result: a direct quantitative bound on
the coherent prime harmonics, simultaneous control over
exponentially many modes, uniform arc equidistribution,
and near-maximum binned information. These are derived
consequences of the frozen arithmetic heat identity and
a published unconditional analytic number theory theorem.
They do not imply RH; the exact required first-harmonic
scale (11) remains open. In particular neither
increasing the number of harmonics under (8), nor
using (10) as an axiom of exact information maximization,
would justify closing the residual. A further mechanism
must control the actual first harmonic at the absolute
rather than relative scale. No changed frozen evidence,
no new verified zero height or foundational law.

Python 3.12.16 normal and optimized replays agree byte for byte: 822
explicit checks (764 arithmetic/control and 58 pinned log-unit interval
domain checks). Remote CI not run; the cited external theorem is not
reproved or numerically certified by these checks.
