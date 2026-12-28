# FSO-T1–8 — From relative Śūnya to fixed-origin metric: exact recovery and curvature compensation

29 December 2026 (IST). Continuation of RPT PR #378, exact head
e33b188891c766aafd901d6cfce96d2d955b0cb2. Uses SIF #377 and SSFT #376
at pinned heads, not assumed merged. Target: convert moving-reference
metric stability into fixed-origin stability without replacing the
actual Riemann source. We obtain an exact two-prime absolute-metric
decoder, quantitative recovery and gauge limits, an unconditionally
bounded EMK-compensated fixed-origin residual, and polynomial packet
cost for recovering the full actual spectral readout including the
unweighted comparison-seed energy. The uncompensated all-scale metric
bound remains RH-equivalent and is NOT proved. No physical relativity
or new zero verification is claimed.

## 0. Source and comparison channel

Use [RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md), [SIF](SHUNYA_INFORMATION_FLATNESS.md),
[ACT](AGGREGATE_CURVATURE_TOWER.md), [SCRE](SHUNYA_CURVATURE_RECOVERY.md),
[SSFT](https://github.com/Parveen117/Publications/blob/45d95a59c7c594148b75a7ea1dbeb29c72f65015/papers/layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md),
and LTN
[976a53a5d23860e5cf68c344a6bf6556dc493ebe](https://github.com/Parveen117/Publications/blob/976a53a5d23860e5cf68c344a6bf6556dc493ebe/papers/lambda-tower-necessity/THEOREM.md).
At a=3249/4, b=57/2, actual mu=(gamma-i delta)^2,
delta=Re rho-1/2, y=a/(a+mu), v=y(1-y), w=nu/[q(a)(a+mu)].
Use actual source signed pairing B_L and the retained comparison
completion of SIF/RPT. Sum |w|<=2, sum w=1 and q(a)>1/100;
T=3*10^12 is the imported verification height, delta=0 below T,
|delta|<1/2 above T. ACT imports N(X)<=X log X for X>=T with
positive-height multiplicity. Put

    h_mu=log|omega_mu|,
    z_mu=2h_mu/log 2,
    H=K_log+K_log^dagger,
    d=||H||=sup |z_mu|<10^-23.

Here K_log is RPT's bounded calibrated log generator; H has fiber
eigenvalues ±z_mu. The U(log x) metric pullback is x^H. The two
eigenvectors have equal squared seed overlaps at each mode, so
for even bounded scalar f, <e,f(H)e>_*=sum |w| f(z_mu).
The comparison metric is positive, B_L is separately retained
and continuous; neither positivity of the signed source nor
physical metric flatness is assumed. LTN/SIF/RPT give d=0 iff RH.

Use k_mu=|Kc_mu|, r_mu=|Gc_mu|, Kc=4v, Gc=1-Kc.
SSFT-T1/T2 give Kc+Gc=1, 0<k,r<1, 1-r>=k/2 and
k/(1-r)<=2, r/(1-k)<=2. SCRE gives k<=kappa=1-10^-7.
ACT gives the actual comparison seed defect

    Delta_* = sum |w|(cosh(2h_mu)-1)
             <1200 a(6+1/25)/T^5 <2.5e-56.

Actual archive SHA-256
efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d,
L_a[v] in (0.115,0.116). These facts are pinned, not a fresh
computation of zero locations. All estimates below are dimensionless.

For arithmetic X>=2 let psi(X)=sum_{n<=X} Lambda_vM(n) using true
prime-power weights and m_X(z)=sum Lambda_vM(n)(X/n)^z/psi(X).
RPT gives m_X(±H) positive, uniformly bounded and invertible and
m_X(z)->(1-z)^-1 uniformly for |z|<=d with every fixed logarithmic
order of convergence. In particular m_X(±H) differ from I by at
most 96d/(1-d), not proved zero. Its fixed-origin symmetric
prime metric is A_X^abs=sum Lambda_vM(n) cosh(H log n)/psi(X).

## FSO-T1. Exact absolute metric reconstruction from one two-prime relative window

At X=3 only prime powers 2 and 3 are included. Let

    alpha=log(3/2)>0, p=log 2/(log 2+log 3), q=1-p.
    M=e^(alpha H), Q_3^+=m_3(H), Q_3^-=m_3(-H).

The actual positive weights (not ordinal labels) give the exact
operator relations

    Q_3^+=q I+p M, Q_3^-=q I+p M^-1,
    M=(Q_3^+-q I)/p.                              (1)

Thus for every real t the fixed-origin metric pullback is reconstructed
on the SAME comparison carrier by

    e^(tH) = [(Q_3^+-q I)/p]^(t/alpha).           (2)

All powers are of a strictly positive selfadjoint operator, using
continuous spectral calculus, including negative t. This is an
exact operator-data decoder, not the logarithm of a scalar
average. The source-faithfulness hypothesis is the bounded
carrier of SIF, not merely one finite projected reading.

The symmetric pair-readout from independent draws of actual n,m
among {2,3} is

    P_3=Q_3^+ Q_3^-,
    D=P_3-I=2pq(cosh(alpha H)-I) >=0.             (3)

It determines all even information metrics exactly. For integer
N>=0,

    cosh(N alpha H)=T_N(I+D/(2pq)),               (4)

by the Chebyshev recurrence. For arbitrary real t, replace T_N
with the scalar continuous function u -> cosh((t/alpha) arcosh u)
on u>=1. Symmetric information does not determine the sign or
eigenspace orientation of H; the oriented (1) supplies that
missing distinction. These are source-preserving reconstructions:
neither p nor q nor the absolute reference is altered.

In particular exact relative equality Q_3^+=I, or D=0, forces
M=I and H=0, hence a globally invariant metric without
annihilating the native F of SIF. We have NOT shown either equality
for the actual Riemann source. A finite prime cutoff still
requires an operator on the whole original infinite source.
No finite row certificate proves the required equality.

## FSO-T2. Actual quantitative stability radius and decoder sensitivity

With the actual two-prime constants (log enclosures in replay),

    1/3<p<1/2,  2/5<alpha<1/2,  pq alpha²>1/30.

Since cosh u-1>=u²/2, and cosh u-1<=u² for |u|<=1
(by the power series), the exact operator norm in (3) obeys

    d²/30 <= ||D|| <= d²/8 < 1.25e-47.            (5)

The latter uses pq<=1/4 and the inherited d<10^-23.
Consequently relative stability bounds d quantitatively but
does not force it to vanish.

There is a noncircular absolute-reconstruction error budget.
Let a selfadjoint input Qhat satisfy ||Qhat-Q_3^+||<=epsilon<=1/12.
Mhat=(Qhat-qI)/p differs from M by at most 3 epsilon and is
positive: min M=e^(-alpha d)>1/2, min Mhat>1/4.
The standard resolvent integral for the logarithm gives

    ||log Mhat-log M|| <= 4 ||Mhat-M|| <=12 epsilon.

Indeed the resolvent difference is bounded by
||Mhat-M||/(s+1/4)^2, integrable over s>=0. For real t and
n=|t|/alpha, Duhamel's exponential identity (valid also for
noncommuting selfadjoint perturbations) then gives

    ||Mhat^(t/alpha)-e^(tH)|| /
                  ||e^(tH)|| <= 12 n epsilon exp(12 n epsilon). (6)

Use ||e^(tH)||=e^(d|t|), the spectral symmetry, and the
logarithmic error bound in the Duhamel integral. An input
precision O(1/n) therefore suffices for a prescribed *relative*
operator error. This is a polynomial condition estimate in
the logarithmic depth for relative recovery, not an absolute
norm bound. For absolute error the factor e^(d|t|) remains.
Sharp obstruction in kind: for d>0 replace M by
M exp(u sign(H)) with u>0 (a matched commuting positive
perturbation respecting inversion by Z). Its norm perturbation
is e^(alpha d)(e^u-1), and at t>=0 its absolute output norm
difference is exactly e^(dt)(e^(ut/alpha)-1), by spectral
symmetry and supremum d. This verifies that a uniform
polynomial absolute conditioning bound cannot follow merely
from the small positive moving-input error if d>0.

## FSO-T3. Two moving prime windows: exact fixed-origin drift and no-go for a bounded gauge

For two independent actual prime-power draws n<=X and m<=Y
with their separately normalized von Mangoldt weights define

    P_(X,Y)=E[U(log(n/m))^dagger U(log(n/m))].

The expectation is a finite positive operator sum. The group
law on the common carrier gives the exact product

    P_(X,Y)=(X/Y)^H m_X(-H) m_Y(H).               (7)

On the diagonal P_(X,X)>=I (Cauchy–Schwarz in the positive
arithmetic weights), with
||P_(X,X)-I|| <= (1+96d²/(1-d²))²-1 from
m_X(z)m_X(-z)<=a_X(z)^2, a_X from RPT. This is a uniform
two-draw moving-window metric bound, regardless of RH.

Let X_j=2^j, j>=1, and compare adjacent moving windows by

    B_j=P_(X_(j+1),X_j) P_(X_j,X_j)^-1
       =2^H m_(X_(j+1))(-H) m_(X_j)(-H)^-1.       (8)

All positive commuting operators are evaluated on H. The
RPT PNT limit m_X(-H)->(I+H)^-1 and its all-fixed-log error
imply B_j->2^H and, for each fixed A>1,

    ||log B_j-H log 2||=O_A(j^-A).

For example apply the same log-resolvent estimate as T2 on
the common bounded-below interval for both m operators.
The exact logarithmic step law and accumulated drift are

    log B_j=H log2 + log m_(X_(j+1))(-H)-log m_(X_j)(-H),
    product_(j=1)^N B_j=2^(NH) m_(X_(N+1))(-H) m_2(-H)^-1.  (9)

Thus all moving-window calibration drift is telescoping,
absolutely summable after subtraction of the native step,
and uniformly invertible; it cannot eliminate the fixed-origin
factor 2^(NH). The limit of N^-1 log ||product B_j|| equals
d log2 by the uniform bounds on both calibration factors
and spectral norm of 2^(NH). The actual PNT does more than
approximate single windows: it selects the exact unresolved
step, with summable calibration errors. It never sets H=0.

A general conditioning obstruction: let S_N be invertible
bounded linear changes of comparison carrier with
log^+||S_N||, log^+||S_N^-1||=o(N). (A polynomial bound in
N suffices.) For fixed bounded invertible S_0 the transports
S_N 2^(NH) S_0^-1 have the same norm growth exponent d log2:
upper bound by submultiplicativity, lower bound by applying
it to S_N^-1 (transport) S_0. If some gauge makes both it
and its inverse uniformly bounded, then its condition
number kappa(S_N) is at least

    2^(2Nd)/(kappa(S_0) kappa(transport)),

since kappa(2^(NH))=2^(2Nd). The constant-one example
S_N=2^(-NH), S_0=I hides all growth at exactly exponential
conditioning cost when d>0. This rules out declaring a
uniformly conditioned complete reanchoring to have removed
an actual nonzero strain. SSFT's polynomial finite-row
decoder is not assumed to be such an all-state carrier
gauge.

## FSO-T4. New modewise EMK domination and compensated fixed-origin residual

We derive a stronger quantitative link to native curvature
than the earlier aggregate growth identities. On a high mode,
put m=|mu|=gamma²+delta²>=T². From LTN's actual eigenvalues,

    x=|tanh h_mu|=2b|delta|/(a+m) <= b/(a+m),
    k=|4v|=4a m/|a+mu|² >= 4a m/(a+m)².

Consequently x/k <=(1+a/T²)/(4b).
Use artanh(x)<=x/(1-x²), x<=b/T² and the exact constants
at the anchor. This gives

    |h_mu| <= [(1+a/T²)/(4b(1-(b/T²)²))] k < k/100,
    |z_mu| < 3 k/100.                            (10)

Low verified modes have h=0, so the non-strict bound for
z holds on all actual support. This is a modewise comparison
of the real absolute amplification exponent with the native
squared EMK factor, not a positivity assumption about complex
Kc. SSFT also gives r<=1-k/2<=exp(-k/2). Thus for t>=0,

    r^J exp(t |z_mu|) <= exp[-k(J/2-3t/100)] <=1
                            when J>=J0=ceil(t/16). (11)

Because 1/32>3/100, the choice J0 works at every mode.
For x>=1 set t=log x; the residual R(x)=diag(Gc^J0)
exp(tH) on the scaled comparison carrier has norm at most
one. The same holds for exp(-tH) and cosh(tH) in place of
exp(tH). Gc is central in the two-channel representation,
so commutes with H; its possibly complex phases are retained.
In particular we have an unconditional bounded FIXED-ORIGIN
*curvature-compensated residual* on the actual source, at no
more than one extra EMK insertion per 16 units of log scale
(up to ceiling). The uncompensated e^(tH) is NOT this residual.
The withheld complement carries genuine source data.

## FSO-T5. Exact full source memory and polynomial absolute readout recovery

SSFT's pointwise split applies not only to lambda=w v but
to either full unweighted mass a_mu=w_mu (signed actual
source) or a_mu=|w_mu| (separate comparison measure):

    a_mu = a_mu F_mu^J + sum_(j<J) a_mu (1-F_mu) F_mu^j.  (12)

Use F=Kc on verified low modes and F=Gc on high modes,
a deterministic split by the imported height T. These are
the two SSFT orientations on the same actual support.
By SSFT's per-mode ratios, the entire unweighted release
has absolute spectral mass <=2 sum|w|<=4. This follows by
summing each geometric series and holds for both types of
mass separately. In particular it extends the curvature-
weighted packet statement to the ORIGINAL unweighted
readout, without dividing a finite row by v. This is a
mode-tagged spectral memory, not an aggregate row of
polynomial word coefficients; all phases and weights are
preserved. The |w| comparison weights are not substituted
into B_L. Multiplying (12) by any bounded spectral test
g_mu and summing gives its exact reconstruction.

For fixed origin x=e^t>=1 consider any specified bounded
spectral test g_mu with |g_mu|<=exp(t |z_mu|), including
cosh(t z_mu) for the comparison-seed absolute metric.
For low modes z=0, so using |F|<=kappa the residual for J
is bounded by 2 kappa^J. For high modes using J=J0+N,
(11) bounds the absolute weighted residual by
sum_(gamma>T) |w| r^N. We now bound this tail for the FULL
unweighted comparison measure, which is not the curvature
weighted tail estimate of SSFT.

For L>=T, split T<gamma<=L from gamma>L. On the first part,
|mu|>=a and |mu|<=2gamma² give k>=a/|mu|>=a/(2L²).
Hence r^N<=exp(-a N/(4L²)). For the second part, actual
|a+mu|>=gamma² and q(a)>1/100 imply |w|<=100 nu/gamma².
The imported N(u)<=u log u, partial summation (dropping
the nonpositive lower endpoint) and log L+1<=2 sqrt L give

    sum_(gamma>L)|w| <= 200 (log L+1)/L <=400/sqrt L.

Therefore the total absolute residual from (12) obeys

    |sum a_mu F_mu^J g_mu|
      <= 2 kappa^J + 2 exp(-a N/(4L²)) + 400/sqrt L,
    J>=J0+N, L>=T.                              (13)

Given 0<eps<=1 choose

    L=max(T, ceil((1600/eps)^2)),
    N=ceil(32 L²/(a eps)),
    J=max(J0+N, ceil(8/[(1-kappa)eps])).

Since e^u>=u and (1-s)^J<=1/(1+Js) for 0<s<1,
each of the three terms in (13) is <=eps/4, so the
absolute error is <eps. The packet count is polynomial
in log x and 1/eps (the coarse L choice gives order
eps^-5, with large inherited constants), with no RH
assumption and no attenuation substitute for the full
source. For an x<=X prime-weighted average take t=log X
as the common budget; the same estimate applies.

This is a genuine fixed-origin scalar absolute-error
recovery theorem for both signed source readouts and the
original comparison-seed metric energy, using exact
complementary data access with preserved mode labels.
It is not a polynomial bit-complexity claim for generating
the infinitely supported packet data. It does not bound
their unattenuated total absolute metric energy, and it
does not claim uniform-in-vector operator-norm convergence:
for high gamma, r->1, so on the full comparison carrier
the reverse residual operator norm need not vanish at
a fixed finite packet count. This is why the tail proof
uses the true actual spectral weight bound. Full memory
plus residual gives exact recovery, not exact metric
flatness.

## FSO-T6. Independent source-weighted absolute finite-scale stability

We also establish an absolute, uncompensated comparison-
SEED bound (not a new operator exponent). For real u and
g>=0, applying the twice-integrated second derivative of
cosh gives

    cosh(g u)-1 <= g² cosh(g u) (cosh(u)-1).

Indeed the left equals (g u)² ∫_0^1(1-s)cosh(g u s) ds
and cosh(u)-1>=u²/2. Use u=2h_mu, g=t/log2, t=log x>=0,
and d=sup |z_mu|. Sum with actual |w| to get

    0<= <e,(cosh(tH)-I)e>_*
          <= (9/4)t² exp(dt) Delta_*.            (14)

For any cutoff X>=2, the same upper bound with t=log X
applies to the uncompensated actual prime-weighted seed
reserve <e,(A_X^abs-I)e>_*, by positivity of the weights
and monotonicity in t. Relative normalization by ||e||_*²
only decreases the bound since sum |w|>=1.
As a finite-horizon example, for X<=exp(10^23),
d log X<1 and exp(1)<11/4, so the absolute comparison
seed reserve is <1.55e-9. This bound uses ACT's source-weighted
energy, not an assertion that all modes are flat. It
does not extend as a uniform bound to X->infinity.

## FSO-T7. Why compensation and exact recoverability still do not close absolute stability

The complete memory of T5 plus its compensated residual
equals the original readout. At every fixed x it can be
made arbitrarily accurate with polynomial packet count,
but a decoder's absolute-error cost does not furnish a
bound on the quantity decoded. In fact if h_mu!=0 at any
actual mode (nonzero weight), its unattenuated symmetric
metric energy |w_mu| cosh(t z_mu) grows without bound as
t->infinity. All comparison-seed summands are nonnegative,
so no cancellation between different actual spectral modes
can remove that growth. Even a single nonzero off-axis
mode would prevent a uniform bound after all memory is
retained. Likewise, RPT-T6 proves for d>0 that the
uncompensated averaged absolute operator metric grows
as X^d/[2(1+d)]. These exact obstructions cannot be
removed by a vanishing residual, a bounded relative
metric, or a polynomial inverse on a finite row.

Explicit separating synthetic control: use the SAME reciprocal
EMK fiber equations at b=57/2, gamma=T+1, delta=1/4 and its
conjugate, with positive comparison weight one (NOT an actual
zero or a new verified mode). The rational eigenvalue
squared modulus differs from one, k and r satisfy the
high-mode SSFT bounds, and (10)–(11) hold by the very same
arithmetic. Use the TRUE arithmetic weights log 2 and log 3
in the finite window: its relative metric is bounded and
can be decoded by (1), the compensated fixed-origin
residual is bounded by one and full memory recovers the
uncompensated growth. This is a model counter-control to
an inference from the algebra, moving stability and
recoverability alone. It does not obey the actual full
zeta source-binding conditions and is not a counterexample
to RH.

## FSO-T8. Exact remaining arithmetic gate (no RH proof)

We attempted to convert moving reference stability to
absolute stability by decoding oriented relative observations,
transporting prime windows and retaining all complementary
information. T1 gives exact fixed-origin reconstruction,
T3 isolates the cumulative drift, T4 gives all-scale
compensated stability, T5 unconditional polynomial absolute
readout recovery and T6 a nontrivial uncompensated finite
horizon. The unresolved arithmetic step is to show that
the actual oriented two-prime metric Q_3^+ equals I on the
full original source (equivalently D=0 or H=0), or to bound
the uncompensated actual arithmetic residual from RPT/SSC
uniformly across scales. The known exact source bounds are
strictly positive upper bounds and permit H≠0; they cannot
be converted to equality by the memory decoder.

No new zero-height verification, RH proof, physical time
or universal physical metric claim. This development is
not a numerical computation of spectral locations. Written
proofs establish the general and infinite identities;
finite replay checks the source pins, actual two-prime log
weights with rational intervals, algebraic transport and
Chebyshev decoder, modewise rational EMK/high-tail constants,
synthetic memory and conditioning controls. Classical
functional calculus, log resolvent, Duhamel, Chebyshev,
partial summation and PNT retain existing attributions.

Replay: python -B verify_fixed_origin_shunya_metric.py --check.
