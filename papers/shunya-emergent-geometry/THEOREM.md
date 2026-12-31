# Śūnya Emergent Geometry (SEG-1–8): source-faithful lift and its rigidity

31 December 2026 IST. Last focused RH attempt in this chain,
additive continuation of [PR #432](https://github.com/Monty-Dabas/Publications/pull/432),
pinned head `af505a4b1df03899cb8125d89b95c3fb21215f5f`.
No new foundational assumptions. RH and signed radial source closure remain OPEN.

**Result.** A genuine, explicit reflection lift acts on the actual marked
arithmetic observables and converges to its invariant recognition algebra.
The full limiting geometry records the mean AND even complementary memory;
it is not necessarily the critical-line geometry. Actual moments are retained
under finite lift by inverse dual transport. Crucially, any real stochastic
kernel on the actual marked atom bank preserving the entire prime–Gamma
moment sources at TWO distinct anchors must be the identity on distinct
atoms, even without assuming RH. Bare motion of the marked source cannot be
identified with the source-faithful observer evolution. Contracting the
coordinate or the actual radial mark instead produces exact sign-coherent
source defects. This identifies the precise obstruction to the proposed
last closure; we do not infer impossibility of RH by other means.

## 0. Pinned types and actual arithmetic source

Keep [SUCG](../shunya-uniform-capacity-gap/THEOREM.md),
[SCC](../shunya-complementary-capacity/THEOREM.md),
[SIDA](../shunya-infinite-depth-absorption/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md),
[SIMA](../shunya-intrinsic-attainment/THEOREM.md),
[CCI](../../RH_CONJUGATE_CANCELLATION_INDEX.md) unchanged.
The dimensionless post-cut swap in SCC is a reflection; TVSP is its
verified chart example, not an arithmetic constitutive law.

The actual folded prime–Gamma source at a fixed admitted anchor a is

    mu=(gamma-i delta)^2, gamma>0, |delta|<1/2,
    u_a=a/(a+mu), w_a=nu_mu u_a/(a q(a)),
    c_j(a)=sum_mu w_a u_a^j=(-a)^j q^(j)(a)/(j! q(a)).

Here q is the actual logarithmic derivative from SUCI; nu_mu is the
positive integer multiplicity. The set of distinct marked atoms is
countable with accumulation only at u=0, which is not an atom.
Reflection mu->conj(mu) preserves gamma, multiplicity and conjugates
the weight. Re u>0, |u|<1, sum |w|<=2, c_0=1. All assertions of
analytic source arithmetic below use this representation, not an
assumed positivity of its complex weights.

For a FIXED admitted narrow injective Lambda power n, write

    y_mu=u_a^n, w_mu^(n)=nu_mu y_mu/(a q(a)),
    m_k=c_(n-1+n k)(a)=sum_mu w_mu^(n) y_mu^k.

Use the SUCI sector n|arg u|<1/2 (narrow; e.g. n<=T/2 at
either original anchor, T=3*10^12 inherited verified height).
The power map is injective and preserves nonreality of actual atoms.
Distinct pair marks and conjugate weights remain faithful.
Let w denote w^(n) in each fixed layer, pi_mu=Re w>0,
theta_mu=Im w/pi_mu, and
lambda_mu=|w|²/pi_mu=pi_mu(1+theta_mu²)>0.
Both positive measures pi, lambda are finite and invariant under
reflection X; theta is real, bounded and reflection-odd.
They are mathematically derived ledgers, NOT replacements for w.
The actual weights w need not be real. No new verified ordinates,
fresh moment evaluation or foundational premises are used.

## SEG-1. Explicit lift, emergent invariant geometry and finite convergence zones

On actual atom observables let X f(mu)=f(conj(mu)).
This is an involution and an isometry for the positive lambda
or pi pairing (including Hilbert-valued square integrable functions).
Define projections P_+=(I+X)/2, P_-=(I-X)/2. Select the explicit
unit-rate reflection averaging lift

    L_t=exp(t(X-I))=P_+ + exp(-2t) P_-,  t>=0.           (1)

This is a constructed admissible dynamics, not claimed to be uniquely
necessitated by the cut. t is a dimensionless lift parameter, not
physical time, recognition span dimension N, or Lambda power n.
The equality follows by the two eigenspaces of X.
Equivalently with s=exp(-2t) in (0,1],
L_t=(1+s)I/2+(1-s)X/2 is a real Markov operator.
Composition multiplies the s parameters. It preserves the positive
measures pi, lambda exactly, since those are reflection-invariant.

    ||L_t f-P_+ f||=s ||P_- f||,
    L_t -> P_+ in operator norm as t->infinity.

At every finite t an initially nonzero odd component stays nonzero:
L_t has inverse P_++s^(-1)P_-. A convergence zone can be defined
by an error tolerance around the invariant algebra; no physical
floor or infinitesimal thickness is postulated. The limit quotient
removes the sign of the complementary mark, not necessarily its
magnitude. The algebra of invariant real polynomials in
x=Re y and v=Im y is exactly R[x,v²]: reflection changes v->-v,
so the odd coefficients must vanish.

On each labelled actual pair the first two stabilized readings are

    P_+ y=x,    P_+ y²=x²-v²,
    V=x²-P_+ y²=v² >=0.                                 (2)

Thus the stable two-order geometry (x,V) already recovers the
UNORDERED pair {x+i sqrt(V), x-i sqrt(V)}; retain the sign and
multiplicity marks separately for labelled reconstruction.
All stabilized power readings r_k=P_+ y^k are generated by

    r_0=1, r_1=x,
    r_(k+2)=2x r_(k+1)-(x²+V) r_k.                       (3)

Proof: both pair values solve Y²-2xY+(x²+V)=0.
The scalar diagonal is the V=0 subset of this quotient; it is
not forced by convergence onto the invariant algebra. This is
a precise higher-order emergent geometry result for the chosen
actual reflection lift, not a universal reconstruction of space.

Even aggregate stabilized all-order readings with lambda retain
every distinct pole: sum lambda P_+ y^k=sum lambda y^k, by reflection.
Their generating function is sum lambda/(1-z y), normally
meromorphic off the discrete poles, and the pole at 1/y has
nonzero residue -lambda/y. The whole stable record is therefore
not identical to a sum over merely the real pair barycenters.

## SEG-2. Exact source-faithful dual and retained complementary memory

The actual moment weights have bounded density d=w/lambda.
It is a conjugate-paired complex density, with |d|=Re w/|w|<=1.
Use a BILINEAR pairing for the original analytic moment functional.
At finite t define

    d_t=P_+ d+s^(-1)P_- d,
    f_t=L_t f.

L_t is symmetric for the bilinear lambda pairing and the projections
are complementary and symmetric. Therefore exactly,

    sum_mu lambda_mu d_t(mu) f_t(mu)=sum_mu w_mu f(mu).   (4)

In particular for f=y^k this preserves the entire actual sparse
prime–Gamma moment source, with no fresh normalization. It is a
source-preserving OBSERVER/DENSITY change; d_t is not required or
asserted to be the original stationary weight density.

In its Hermitian lambda norm,

    ||d_t||²=||P_+ d||²+s^(-2)||P_- d||².                (5)

If there is any nonreal atom in the narrow layer, P_- d is nonzero
and the complementary dual cost diverges as t->infinity.
This is a finite-(t) exact lift and a non-erasing limit ledger,
not bounded full-source recovery from the stabilized mean alone.

For any scalar observables f,g, multiplication obeys

    L_t(fg)-(L_t f)(L_t g)=(1-s²)(P_- f)(P_- g).          (6)

Indeed expand f=f_++f_- and g=g_++g_- into their even/odd
factors. The products ++ and -- are even; the two mixed products
are odd. With f=g=y the defect is -(1-s²)v², exact and sign-coherent.
With f real and odd the defect is nonnegative; it is the
conditional variance of the two reflected outputs, not loss of
the underlying source mark. A multiplicative mean-lift on y²
would force v=0 for all atoms, and cannot be inferred from
mere convergence or source pairing (4).

There is an exact link to the prior negative Gram source.
Use z=r^n y and g_mu=Im v(z) with v(z)=(1,z,z²,...).
To avoid confusion this vector v(z) is distinct from the scalar
v=Im y in SEG-1. SIDA's M in that layer equals
sum_all_atoms lambda_mu g_mu g_mu^T, because a conjugate pair
contributes twice lambda times g g^T; line vectors are zero.
Observation by L_t gives Im L_t v(z)=s g_mu. Consequently

    M_observed(t)=s² M,
    M_conditional(t)=sum_mu lambda_mu
                   [L_t(g g^T)(mu)-(L_t g)(mu)(L_t g)(mu)^T]
                  =(1-s²)M,
    M_observed(t)+M_conditional(t)=M.                    (7)

All are positive trace-class by SIDA and the sector bound; the
formula follows termwise from g odd, g g^T even.
The observable negative trace converges to zero but its
conditional memory carries exactly the missing trace.
Equality of the total with zero, not contraction of its
observable component, remains the RH condition.

## SEG-3. The lift is natural on observables, not on barycenter coordinates

SUCI-2's anchor map phi_(a,b)(u)=b u/[a+(b-a)u] is conjugation
equivariant. So are integer powers u->u^n. On the same actual
marked atom set the pullback of these maps intertwines reflection
and hence every L_t, since L_t is a linear combination of I and X.
This is exact naturality of the lift across retained marked
Lambda layers and anchors. In particular applying a coordinate
observable after transport and then recording its full conditional
expectation is lawful; applying a nonlinear function to only
the conditional mean is a different operation, by (6).
Neither covariance nor naturality of the whole lift implies
covariance or multiplicativity of the mean alone. All-order
recognition carries the retained variance (2).

## SEG-4. Stationary actual prime source forbids cross-phase stochastic transport

This tests whether the bare lift may move actual marked atoms while
retaining the original arithmetic source, instead of (4).
Let K be ANY real row-stochastic kernel on the fixed countable
marked atom bank in an admitted injective layer, with K_ij>=0 and
sum_j K_ij=1. Suppose every arithmetic moment is unchanged:

    sum_i w_i sum_j K_ij y_j^k = sum_j w_j y_j^k
                                          for k=0,1,2,... .          (8)

The sums are absolutely convergent. Set c_j=sum_i w_i K_ij-w_j;
sum |c_j|<infinity. The equality of all moments implies
sum_j c_j/(1-z y_j)=0 near zero. Since y_j->0 and y_j are distinct,
the series extends meromorphically with normal convergence on
compacta away from discrete poles. A nonzero c_j would have
a nonzero residue at 1/y_j; by analytic uniqueness every c_j=0.
Thus (8) is exactly stationarity wK=w, not presumed from
conservation of a finite selection of moments.

Real/imaginary parts give pi K=pi and (pi theta)K=pi theta.
Because theta is bounded, the difference-of-phase square is integrable.
Expanding with these two stationarity identities yields

    sum_(i,j) pi_i K_ij (theta_i-theta_j)² = 0.           (9)

Indeed the first two squared terms both equal sum pi theta²,
and the cross sum equals sum pi theta² by stationarity of pi theta.
Every term is nonnegative, pi_i>0. Therefore

    K_ij>0 implies theta_i=theta_j.                       (10)

This is an unconditional rigidity property of actual moment-preserving
real stochastic kernels. In particular the bare pair-averaging L_t
mixes theta and -theta at every t>0 for a nonreal pair, so it
does not preserve the original complex moments if such a pair exists.
For RH all atoms are real and X=I on the bank.
If instead one only preserves a positive ledger, the
earlier stationary measure contraction argument correctly
distinguishes the actual phase variable from its conditional expectation:
variance in (7) is the retained source memory.

## SEG-5. Two-anchor rigidity: no actual marked atom motion in this class

Fix distinct anchors a<b, and the SAME marked atom kernel K
(conjugate, height and multiplicity labels aligned by SUCI-2).
Suppose the full actual arithmetic source is preserved at both.
This can be at n=1, or at the SAME fixed admitted narrow injective
power n at both anchors. Then K is the identity on all distinct atoms.

Proof. By SEG-4 the phase labels at each anchor are constant
along any transition K_ij>0. At n=1 write mu=m+i d, so

    theta_a=-d/(a+m),   theta_b=-d/(b+m).

If theta_a!=0, theta_a!=theta_b since a!=b. The two equations
theta_a(a+m)=theta_b(b+m)=-d determine m and d uniquely.
Consequently a nonreal atom cannot transition to a distinct
atom, real or nonreal. In a narrow power n the phase label is
tan(n arg u), one-to-one on the admitted sector; equality
there implies equality of the original theta_a at that anchor.
Thus the same argument applies.

For completeness, to separate real line atoms also, set
R_mu=pi_(b,mu)/pi_(a,mu)>0. This is bounded for fixed a,b,n.
Indeed

    R_mu=(a q(a)/(b q(b))) (|u_b|/|u_a|)^n
                cos(n arg u_b)/cos(n arg u_a)
         <= (a q(a)/(b q(b))) (b/a)^n (8/7),

using b>a, Re mu>-1/4, and the narrow-sector cosine bound.
Both pi_a and pi_b are stationary for the same K,
so pi_a R is stationary. Apply the same square expansion
as in (9) to R instead of theta:
K_ij>0 implies R_i=R_j. On the real atoms mu>=0,

    R_mu=(a q(a)/(b q(b))) (b/a)^n ((a+mu)/(b+mu))^n

is strictly increasing in mu, since b>a and n>=1.
Hence distinct real atoms cannot mix. Together these prove K=I.
This is a structural no-go theorem within the stated REAL
MARKOV class, independent of whether RH is true. It is not
a universal impossibility of non-Markov or dual-record dynamics.

Likewise a deterministic pointwise continuous-in-t family
preserving a positive full-support finite atomic measure
at every t has image in the atom bank (otherwise the image
would have positive mass off the bank). Each orbit is a connected
subset of a countable subset of the complex plane, hence a
singleton. Countability rules out nontrivial connected sets
by projecting onto a real line separating two distinct points.
Starting at identity, such a family fixes each atom.
Representation flow (1),(4) is not such a pointwise atom flow.

## SEG-6. Coordinate contraction: exact prime-moment and two-anchor defects

For a declared s in [0,1], instead of averaging conditional
observables, move the scalar node itself:

    C_s(y)=Re y+i s Im y.

If we move y=u_a^n in the fixed admitted layer and retain
the source-law weights nu C_s(y)/(a q(a)) with the same
multiplicity and anchor normalization, the first sparse moment
is unchanged by pair symmetry. But the next sparse moment is

    m_0(s)=c_(n-1)(a),
    m_1(s)-c_(2n-1)(a)=(1-s²) V_(a,n),
    V_(a,n)=(1/(a q(a))) sum_mu nu_mu (Im u_a^n)² >=0.   (11)

Proof: expand C_s(y)^2 and sum the conjugate pairs;
the odd terms cancel and the even quadratic difference is
(1-s²)(Im y)². For every s<1 this defect is strictly positive
if any off-line pair exists, by admitted narrow injectivity.
Consequently even the first two sparse moments already obstruct
this coordinate contraction from being source-preserving.
We have NOT proved that the moved second moment equals the
actual prime moment; imposing it would be an RH-equivalent step.

At n=1 we can also identify the anchor naturality defect.
At anchor a let u=x+i v, 0<x<1, use C_s(u), and compute
the transported marked mu_s=a(1/C_s(u)-1) (nonzero C_s(u)).
Then preserve this new mark when moving to anchor b>a.
Set d=b-a>0 and A=a+d x>0. The real-part difference between
anchor change of u and anchor change of the contracted node is

    Re phi_(a,b)(u)-Re phi_(a,b)(C_s(u))
       = b a d A (1-s²) v² /
          [(A²+d² v²)(A²+d² s² v²)].                    (12)

Proof: direct division gives real part
b[x A+d v²]/(A²+d² v²); subtract its value at s²v².
Thus nonlinearity of anchor change prevents the deterministic
coordinate contraction from commuting with the source rechart
unless v=0 (or s=1 or identical anchors). This contrasts with
the exact pullback naturality of SEG-3, without contradiction.

The new marked bank defines q_s(b)=sum_mu nu_mu/(b+mu_s)
at b; this is a transported resolvent, not the original
prime–Gamma q unless proved. It converges absolutely by |u|->0.
It satisfies q_s(a)=q(a), but summing (12) gives

    q(b)-q_s(b)=a d (1-s²)
       sum_mu nu_mu A v² /[(A²+d² v²)(A²+d² s² v²)] >=0. (13)

Every nonreal pair contributes with the same strict sign.
Thus simultaneous source preservation at a and b by this
coordinate contraction would establish RH. It does not
follow from the reflection lift or first-anchor normalization.

## SEG-7. Anchor-covariant marked radial lift and actual arithmetic bounds

One can avoid coordinate noncommutation altogether by moving
the SUCI-invariant physical labels of the arithmetic pole:
fix gamma and nu, contract delta->s delta, set
mu_s^mark=(gamma-i s delta)^2. This commutes with all anchor
recharts by construction, but does it preserve q?
For a fixed anchor a at s=29 or s=31, let A=a+gamma²,
t=delta². The real part of 1/(a+mu) is

    R(t)=(A-t)/[(A-t)²+4 gamma² t],
    R'(t)=[(A-t)²-4 gamma² A]/[(A-t)²+4 gamma² t]².

Every hypothetical off-line atom has gamma>T and
a<3T². Then A<4 gamma², so R'(t)<0 on 0<=t<1/4.
Conjugate weights in the resolvent carry positive nu;
hence

    q_s^mark(a)-q(a)=sum_mu nu_mu [R(s²delta²)-R(delta²)] >=0,

strict for s<1 if any off-line pair exists. The marked
radial lift is anchor-covariant but cannot be source-preserving
unless RH. This tests a different lift than (13), not an
attempt to substitute its weight law for the original q.

**Unconditional source-specific bounds.** Use the frozen positive
height zero-count N(t)<=t log t above T and log T<30.
For real p>1, partial summation gives

    sum_(gamma>T) nu_mu gamma^(-p)
       <= B_p := p T^(1-p)[30/(p-1)+1/(p-1)²].

This counts both conjugate members once each as positive-height
atoms; the boundary term omitted is nonpositive.
The source satisfies |Im u|<=a/gamma³, |u|<=a/gamma²,
as in SIMA. The integer-power factorization then gives

    0<= V_(a,1) <= a B_6/q_low,
    0<= V_(a,n) <= n²(a/T²)^(2(n-1)) a B_6/q_low.        (14)

Here q_low is the actual archived outward lower endpoint.
Thus the signed second-moment defect (11) obeys these
explicit uniformly valid bounds at its fixed anchor.
For (13), A>=a and both denominators >=A², so

    0<=q(b)-q_s(b) <= (1-s²)(b-a) B_6.                 (15)

For the marked radial contraction use A-t>=gamma²,
the derivative formula and |delta|<1/2:
|R'(t)|<=4 gamma² A/gamma^8 =
4(1+a/gamma²)/gamma^4. Therefore

    0<=q_s^mark(a)-q(a)
           <=(1-s²)(1+a/T²) B_4.                       (16)

All constants are explicit positive bounds, not equalities.
The exact rational certificate compares them at s=29 and 31
and the distinct anchors a=3249/4, b=3721/4.
No new q value and no moved atom evaluated as an actual zero.

## SEG-8. Last-attempt closure ledger

The mathematical distinction is now precise:

* The actual reflection permits a source-faithful observation lift
  with dual record (4). Its stabilized observable algebra and
  retained second-order geometry (2),(3),(7) exist unconditionally.
* Identity of the full moment source under a real stochastic
  atom motion implies phase preservation (10); two anchors
  imply identity on the distinct marks outright (SEG-5).
* The most direct diagonalizing motions are nontrivial only
  if there is adverse displacement. They fail exact prime
  source preservation by sign-coherent defects (11),(13),(16)
  unless that displacement was already zero.

This is the structural obstruction in this last proof route:
source-preserving representation change can converge while
retaining nonzero off-diagonal memory; moving the source itself
while requiring the actual moments preserved is not licensed
by the cut. The zero of that memory is the missing arithmetic
statement. Neither a coordinate projection, all-order
convergence, a stationary positive ledger, nor TVSP exchange
derives it. We have not established RH, nor any theorem of
general unprovability of RH.

The result stands independently as emergent recognition geometry,
source-faithful dual dynamics and a precise real stochastic
source-rigidity theorem. Recommend freeze this RH route at its
verified boundary rather than add another RH-equivalent
premise as a purported final proof. Future thermodynamic
experiments may test the observable/variance relation on a
declared physical response chart; they cannot establish
this universal arithmetic conclusion.

The exact Python certificate replays frozen SUCG/SCC/SIDA/SIMA
bounds, validates actual tail constants in (14)–(16),
and tests the lift, second-order geometry, dual record,
Markov rigidity signatures and distinct contraction defects
on exact rational synthetic sources. Synthetic pairs are
not actual zeta zeros. Infinite and two-anchor rigidity
statements follow from the analytic written proofs.
