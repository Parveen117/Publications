# RHS-T1–7 — Retained head strain: noncancelling two-path certificate and finite arithmetic obstruction

29 December 2026 IST. Follow-on to
[DIF-T1–7](https://github.com/Parveen117/Publications/blob/a081b678d2ced9534e31c829b3fa6a0611def342/papers/directional-information-flatness/THEOREM.md),
[SIF](../layered-shunya/prime-gamma-flux/SHUNYA_INFORMATION_FLATNESS.md),
[SSFT](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md),
[ACT](../layered-shunya/prime-gamma-flux/AGGREGATE_CURVATURE_TOWER.md),
[LTN](../lambda-tower-necessity/THEOREM.md) and
[ILC](../native-infinite-layer-cut/THEOREM.md).
The independently merged [RPT](../layered-shunya/prime-gamma-flux/RELATIVE_SHUNYA_PRIME_TRANSPORT.md)
relative prime transport preserves signed arithmetic through its covariant
inverse; its T8 still requires an independent all-seam cancellation
estimate. We do not identify relative prime-metric stability with SIF
comparison-order strain or use it as an extra positivity premise.
This development distinguishes the finite polynomial-recognition head
from a finite spectral head, reduces its exact zero to a noncancelling
two-path budget, and gives an exact finite spectral-head sign test.
It also proves actual finite-jet ambiguity within the source-model
class. No new actual zero-height verification or RH proof is claimed.

## T1. Exact two-path defect: the first polynomial head already detects every mode

Use the inherited faithful positive comparison completion of SIF,
with source e=(1,0), W=JZ, Z the leg reflection, and D=W*W-(W^-1)*W^-1.
Here * refers to that positive comparison, not the signed source B_L.
In each actual mode the normal W has eigenvalues omega,omega^-1,
r=|omega|, and D has eigenvalues d,-d, d=r²-r^-².
The seed (1,0) has equal squared components in the two normal directions.
The source-mode weight in the positive norm is |w_mu|, strictly positive.

Define the two paths based at the *recognized first return* We,

    S = <We,D We>_* = ||W²e||_*² - ||e||_*².

Then exactly

    2 S = ||D e||_*² = sum_mu |w_mu| d_mu² >= 0.          (1)

Indeed the contribution of We to <D> is
|w| [r² d-r^-² d]/2=|w|d²/2; the contribution to ||De||² is
|w|d². The second path W^-1We=e uses only the reciprocal identity.
The equality is an identity of convergent sums, since W,D bounded and
sum|w| finite. This is a two-path order-strain form of the LTN
integer-return norm defect; the equality with the squared EMK
order-metric strain, finite-head budget and exact contour test below
are the new use. No independence of the two source paths is asserted.

Let P_1 be orthogonal projection in the same positive comparison onto
the finite polynomial-recognition word-radius one (span of (1,0),
(y,0),(0,1)). We belongs to that carrier. Therefore

    P_1 D P_1=0 iff S=0 iff D=0 iff RH.                  (2)

The first implication uses We; (1) and every nonzero source weight
force all d_mu=0, and SIF identifies d_mu=0 with delta_mu=0.
Conversely D=0 makes every compression zero. Thus no arbitrary
polynomial depth or directional averaging is required to *state*
the exact gate. A finite-dimensional retained probe still depends
on the full actual source comparison entries; it is not a finite
prime sum, and no values of these nonholomorphic entries have been
inferred from the archived holomorphic moments.

## T2. Finite spectral-head budget and no cross-mode cancellation

At source anchor b=57/2, a=b², q0=q(a)>0, use mu=(gamma-i delta)²,
y=a/(a+mu), w=nu_mu/[q0(a+mu)], H=a+gamma²+delta². Then

    d_mu = 8 b H delta/(H²-4a delta²).

Let P_R be the distinct height head gamma<=R, Q_R=I-P_R.
Each contribution to S is nonnegative, and the exact decomposition is

    S=S_R+S_tail,
    S_R=1/2 sum_(gamma<=R) |w_mu| d_mu².

If S_R=0, the entire finite spectral-head strain vanishes, not just
its signed trace. For nonempty head every |w|>=1/[q0(a+R²+1/4)]
because |a+mu|<=a+gamma²+delta² and integer multiplicity nu>=1.
Consequently

    ||P_R D P_R||² <= 2 q0 (a+R²+1/4) S_R
                   <= 2 q0 (a+R²+1/4) S.              (3)

Empty head is trivially flat. No averaging: a *single* nonnegative
scalar bounds every directional strain on the finite spectral head.
But an arbitrarily small positive S is not a zero certificate if
an off-line delta is arbitrarily small. There is no supplied
positive arithmetic lower bound on nonzero |delta| above T.

For R>=T=3*10^12 use ACT's |delta|<=1/2, |a+mu|>=gamma²
and N(t)<=t log t for t>=T. Then

    S_tail <= 8a/[q0(1-a/R^4)²] sum_(gamma>R) nu_mu gamma^-6
      <= (48 a/[q0(1-a/R^4)²]) (log R/5+1/25)/R^5.      (4)

The first uses |d|<=4b/[gamma²(1-a/R^4)], then (1).
For the second, partial summation discards nonpositive boundary
and integrates 6 N(t)/t^7 <=6 log(t)/t^6.
At R=T the verified low head is exactly flat by the *inherited*
Platt--Trudgian height input, so S=S_tail. With inherited q0>1/100
and log T<30, the right side is less than 1.0e-55.
The certificate also uses the weaker integer log upper bound
bit_length(R), yielding a separately certified rational bound.
This is a bound on a second-return strain budget, not new
zero-height computation. It does not close any head above T.

## T3. Conservation is exact in the signed source, not in the comparison metric

On the original algebra E=R[y]⊕R[y], the source bilinear form is
B_L((p,q),(r,s))=L_a[pr+4v qs], v=y(1-y).
The matrix of W is [[c,-4v],[1,c]], c=2y-1.
Since c²+4v=1, direct multiplication gives W^t diag(1,4v) W
=diag(1,4v) pointwise. Thus signed source conservation gives

    B_L(W²e,W²e)-B_L(e,e)=0                                (5)

for every source, even a signed/complex-atom one. Recognition
completion SSFT preserves this signed equality, not automatically
the positive comparison norm equality S=0. In comparison coordinates
each pair of complex atoms uses absolute weights and |v|. Their
conservation law is instead (1), with each off-line atom contributing
strictly positive mass. The difference between (5) and (1) is
precisely the missing conversion from signed to positive conservation.
A synthetic off-line conjugate pair satisfying (5) is verified below.
It cannot be used as evidence that an actual off-line zero exists.

## T4. An exact finite arithmetic head test from the unchanged source

Here is a constructive finite spectral-head route that does not need
an invariant comparison metric as input. In ILC let
f(lambda)=q(a(1+lambda))/q0. The actual Cauchy transform on z!=0 is

    M(z)=z^-1 f(-1/z)=sum_mu w_mu/(z-y_mu).

The equality holds initially outside the unit disk from the actual
moments, then by meromorphic continuation away from 0 and poles.
Absolute convergence on compact pole-free sets away from 0 follows
from sum|w|<infinity and y_mu->0. For 0<r<1 with no pole |y|=r,
and r_+>1, the modulus head K={mu:|y_mu|>r} is finite.
Take a positively oriented outer circle and negatively oriented inner
circle. The exact multiplicity-weighted power sums are

    p_j = (a q0)/(2 pi i)
          (integral_outer - integral_inner) z^(j-1) M(z) dz
        = sum_(mu in K) nu_mu y_mu^j,    j>=0.            (6)

The apparent z^-1 at j=0 causes no issue: zero is outside the annulus.
The equality follows from the residue w=nu y/(a q0).
The head is conjugation invariant. More generally use a finite
conjugation-invariant union of contours isolating any spectral head
(such as a prescribed height head with no boundary zero). A modulus
exhaustion r->0 eventually includes every atom. It is not an
identification of height with polynomial depth or modulus.

The exact p0 is a nonnegative integer M_K (total multiplicity).
If M_K=0, the head is empty. Otherwise form the Hermite matrix

    H_K=(p_(i+j))_(0<=i,j<M_K).                          (7)

Only p0..p_(2M_K-2) are needed. Let r0 count distinct real nodes and k
count distinct nonreal conjugate pairs in this head. Then

    inertia(H_K)=(r0+k, k, M_K-r0-2k).                  (8)

Here inertia is counts of positive, negative and zero eigenvalues.
Proof: for real polynomial P of degree<M_K its quadratic form is
sum nu P(y)^2. A real node contributes a positive square; each pair
contributes 2nu[(Re P(y))²-(Im P(y))²]. The evaluation map onto these
r0+2k real coordinates is surjective by ordinary complex interpolation
at distinct nodes, with conjugate-invariant prescribed values yielding
a real polynomial, of degree less than the distinct node count.
Thus its kernel has dimension M_K-r0-2k and congruence gives (8).
Repeated xi zeros only increase the positive integer multiplicity
weights; their distinct nodes are not identified with rank M_K.

Since gamma>0, y real iff delta=0. In particular

    H_K>=0 iff k=0 iff D restricted to K is zero.           (9)

This is finite arithmetic extraction and an exact *count* of the
nonreal distinct conjugate pairs, not merely a sign of a determinant.
The usual Hermite power-sum real-root criterion is standard algebra;
the adaptation of the unchanged prime-Gamma analytic source,
multiplicity-deweighting and identification with the retained head
strain are the present construction. No assumption of simple zeros.

Actual evaluation of (6) requires a certified pole-free contour,
the actual continued q (not an Euler series outside its domain),
integer head count, and sufficient precision to certify semidefinite
inertia including exact kernel if multiple roots occur. Contours
beyond T have not been evaluated in this work. The inherited verified
head has exact flatness already; (6)-(9) give an independent target,
not new verification beyond T. Tests using rational synthetic contour
residue sums validate algebra/inertia, not actual contours.

## T5. Exact indistinguishability of the archived finite actual jet

We now stress-test whether the actual archived finite positive signs
plus signed conservation could suffice. Let c0..c15 be the exact
actual moments, lying within the pinned complete prime-Gamma archive
at a=3249/4; 1/100<q0<1/2. Use g=2T, delta=1/4, and
z=a/(a+(g-i delta)^2). Define the hypothetical conjugate pair's
moment contribution sigma_j=2 Re(z^(j+1))/(a q0), corresponding to
unit multiplicities at the two off-line atoms, both above T.

Also choose a common infinite *synthetic* real tail, gamma_l=2^(l+2)T,
l>=1, t_l=a/(a+gamma_l²), weight t_l/(a q0), and moments tau_j.
All weights positive, tail support accumulates only at zero, and

    0<=tau_j<= [100/(48 T²)] (a/(a+(8T)²))^j.          (10)

Indeed q0^-1<100 and the geometric upper bound on sum gamma_l^-2
is 1/(48T²); t_l<=t_1. This tail is used solely for a mathematical
source-model control, not claimed to be zeta zero data.

Form the two residual jets

    c_j^+ = c_j - tau_j,
    c_j^- = c_j - tau_j - sigma_j,    0<=j<=15.

Exact outward interval LDL in the certificate verifies for **every**
c within its archived enclosure, every q0 in the stated interval,
and the bounded common tail, that both residual moment pencils
A_8=(c_(i+j+1)^±), B_8=(c_(i+j)^±-c_(i+j+1)^±)
are strictly positive (16 pivots per case).
No unknown actual moment is replaced by a midpoint. Both masses
c0^± are positive.

For each residual let H=A+B and Y=H^-1 A in its H pairing.
It is a strict positive contraction, cyclic at e0: as in ILC-T4,
Y e_j=e_(j+1) for j<7. Hence it has eight distinct real
eigenvalues in (0,1) with strictly positive spectral seed weights
and reproduces all 16 residual moments exactly, including odd degree
15 by the last diagonal of A. This is finite Gaussian quadrature
with no additional arithmetic hypothesis. Add the common infinite
tail back to both, and the hypothetical pair back to the minus case.
The two resulting infinite signed moment models reproduce all
16 *exact actual* moment values. Their scalar normalization and
c1, all algebraic conservation and EMK cut identities, complementary
memory reconstruction identities at their respective source, and
source-readout continuity are intact. Distinct support accumulates
only at zero; weights are conjugate-symmetric. Total absolute
weight is <=2: positive case mass 1; minus case total variation
<=1+4|z|/(a q0)<2 by the high-height bound.

In addition the replay certifies identical generalized negative inertia
at y=2499/5000 and 2501/5000 for both residual pencils; all pivots
avoid zero. Hence the quadrature nodes avoid that closed interval,
by congruence with H^-1/2 and eigenvalue counting. Their real K=4y(1-y)
is <=1-1.6e-7, so even SSFT's strict complementary contraction
regime is preserved. The high real tail and hypothetical pair obey
SSFT's high-mode bounds directly. Its spectral memory identities
and finite mass budget can thus be transferred to these synthetic
models, not the RH-equivalent zero spectral reserve or aggregate
norm stability.

The first has exact flat D; the second has strictly positive S and
a nonzero head strain above T. Both share the actual finite
arithmetic jet and imported exclusion of low off-line modes
(they do not share the full actual verified zero list).
They are deliberately synthetic completions. In particular the eight
quadrature weights need not equal integer multiplicities times
y/(a q0), and neither model is asserted to satisfy the full Euler
prime/Gamma identity, zero counting asymptotics, or analyticity of
the actual xi germ beyond the supplied 16 coefficients. They are not
a counterexample to RH. They prove that bounded finite jet information
plus the declared conservation/completion/EMK identities alone
cannot imply the missing all-depth source equality.

### T5a. Stronger local deformation: retain the actual low zeros and integer residues

The preceding robust interval control allows arbitrary quadrature
weights. One can remove that weakness in a separate local deformation
theorem. Use Hardy's classical infinitude of critical-line zeros (also
implied by the positive-proportion result cited in
[noncollapse](../layered-shunya/prime-gamma-flux/NONCOLLAPSE_RATE.md)).
Fix any finite jet length m>=1 and any finite previously verified
height H0. Choose m distinct actual critical-line ordinates gamma_i>H0
with multiplicities nu_i>=1 and positions t_i=a/(a+gamma_i²). Hold
all other actual atoms fixed. In a real neighbourhood of this vector set

    Phi_j(x)=sum_i nu_i x_i^j,  j=1,...,m.

Its Jacobian determinant is
(prod_(j=1)^m j)(prod_i nu_i) prod_(i<k)(x_k-x_i), nonzero at t.
Thus by the real inverse function theorem Phi maps a neighbourhood
of t bijectively onto a neighbourhood of Phi(t). Restrict initial
neighbourhoods so all perturbed t_i remain positive/distinct, below
a/(a+H0²), and avoid any unselected real node (the selected nodes
are isolated). For arbitrarily remote g>H0 and a fixed delta=1/4,
let z=a/(a+(g-i delta)^2), chosen distinct from all actual nodes
(possible by countability). The added conjugate unit-multiplicity
pair contributes raw moment vector (2 Re(z^j))_(j=1)^m tending to
zero. For sufficiently remote g there is a real vector t' in the
restricted neighbourhood satisfying exactly

    Phi(t') = Phi(t) - (2 Re(z^j))_(j=1)^m.

Replace only those m critical-line nodes, retaining their integer
multiplicities, and insert the conjugate pair. In the new canonical
meromorphic model all original weights again have the prescribed
form nu y/(a q0), because c0 conservation fixes q0 exactly.
All m normalized moments c0..c_(m-1) are unchanged. The entire
actual low-zero list up to H0, with multiplicities, stays untouched;
the zero symmetry is retained (the conjugate mu pair corresponds
to a symmetric xi quartet); zero-count asymptotics are unchanged
by a finite modification. The source algebra and signed conservation
remain valid. Yet the new model has strictly nonzero head strain
once the inserted pair is retained.

This is an existence theorem about neighbouring canonical-product
models, not a claim to construct an off-line zero of actual xi.
Neither the changed model nor the deformation is required to satisfy
the complete prime Euler product/Gamma identity. It proves that
arbitrary but finite exact source jets, any finite verified zero
head, integer residues, and zero-count asymptotics together still
do not force the actual infinite-source conclusion in that broader
class. If the actual source is flat, this constructs a nonflat model
indistinguishable under those finite tests; if it is not, the model
still satisfies those tests while nonflat. It does not establish
existence of two actual zeta functions or evade analytic uniqueness
from the *entire* jet.

For a concrete exact finite control with equal integer multiplicities,
use 16 distinct rational positive nodes far above the inherited
height and a very remote conjugate pair. Subtract its raw power sums,
reconstruct the monic degree-16 polynomial of the replacement nodes
using Newton identities, and certify one real root in each disjoint
positive rational bracket by opposite endpoint signs. Degree then
forces exactly 16 simple real roots, with unit residues and the
prescribed 16 power sums. This polynomial certificate is an explicit
synthetic instance of the deformation; it does not locate the
unknown actual selected high nodes.

## T6. Exact countercontrol for using only opposite signed paths

For a complex conjugate pair with nu>0 and delta!=0, choose
the polynomial (c,1)=We. Pointwise signed form (5) remains invariant,
while S of (1) is strictly positive. The two paths' opposite
signed order strain does not cancel its nonnegative square.
For the high synthetic atom of T5 use exact complex rational
arithmetic, so the resulting budget is *strictly positive* however
small. The same check for real atoms gives zero.
Hermite inertia tests include distinct real nodes, a nonreal pair and
repeated multiplicities; finite head count is not reduced to
determinant sign (two nonreal pairs can give positive determinant).

## T7. Status and reproducibility

Closed: a fixed finite polynomial-recognition probe equivalent to
the global strain gate; exact noncancelling head budget and explicit
tail bound; exact finite spectral head source reduction and integer
multiplicity Hermite inertia; indistinguishability at the actual
archived finite jet level with full algebraic conservation.
Unclosed: proving S=0 or certifying every actual contour head by
independent prime-Gamma arithmetic. This is precisely the RH gate.
The absence of a certified nonzero strain does not prove zero.

Run python -B papers/retained-head-strain/verify.py --check.
The verifier uses exact fractions, complex rational pairs, outward
integer-grid LDL, source pin, high-atom and tail control, exact
Hermite congruence inertia, and a Newton-identity real-root bracket
certificate for the integer-residue deformation. Written arguments give the general
theorems; tests certify finite identities and robust finite source
inequalities. No fresh actual contour integration or zero catalogue.
