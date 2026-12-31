# JCR-1–8 — Joint native-cut recognition: exact conjugate-source recovery and the complementary phase residue

30 December 2026. Recognition Kernel Framework, Publications.

## Research decision and result

The latest recognition chain (SCE, RCG, IRH, ORDC) distinguishes
lossless *marked* change, new recognition directions, nonterminal
absolute-response dynamics, and source/observer coupling. Its most
substantive remaining issue is information faithfulness: IRH's
single absolute response no longer carries the full signed source.
Before extending the ontology or proposing a material law, this paper
tests whether the lost source information is recoverable by the
**existing** native comparison operations.

Two distinct positive native cut labels, used jointly, determine a
source mode up to its conjugate exactly. The joint absolute-word
readings recover the conjugate-orbit distribution and therefore the
original signed source forms on conjugacy-preserving observers (with
the retained absolute normalization). They also select the even
recognition subspace and its orthogonal phase complement. A finite
bidegree-(2,2) polynomial of two absolute responses is exactly the
squared complementary phase residue. For the actual source its
expectation vanishes iff RH, but the expectation has NOT been proved
zero. A rigorous inherited high-mode bound explains why a small
numerical value cannot settle this question.

## Frozen antecedents and domains

- [SII-T1–3](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/layered-shunya/prime-gamma-flux/INTRINSIC_REFINEMENT.md):
  actual canonical nodes, conjugate pairs, positive absolute-energy
  form, native cut C_eta, exact chart transport, shear; T4–7 supply the
  inherited count and tail estimates used below.
- [SCE](https://github.com/Monty-Dabas/Publications/blob/51ee7f2a8872bec6b13e78c0d500b3acd4a878bf/papers/layered-shunya/shunya-change-equivalence/THEOREM.md):
  lossless marked cut/change equivalence and source-typed finite
  reconstruction, with the necessary marking and positivity boundaries.
- [RCG](https://github.com/Monty-Dabas/Publications/blob/c31690bfd6c0146d32cff7bf632650b46e8c865e/papers/cut-recognition-generated-change/THEOREM.md),
  [IRH](https://github.com/Monty-Dabas/Publications/blob/c1a8d74b2dda2d0abc29b5c9c14f9ba5c3889f02/papers/intrinsic-recognition-horizon/THEOREM.md),
  [ORDC](https://github.com/Monty-Dabas/Publications/blob/17877236b07b47fd804a5aeec708a2018e5b27ad/papers/observer-response-distinction/THEOREM.md):
  immutable PR heads, orthogonal innovation, positive absolute
  recognition tower and observer/source response residue. Their linear
  least-adequacy algebra is used explicitly, not SRC's nonlinear
  finite-partition algebra.
- [CPL](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/RH_CUT_PHASE_LEDGER.md),
  [CSS](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/RH_CURVATURE_SQUARE_SYMMETRY.md):
  earlier complete phase-ledger inversion and two-anchor curvature
  reality tests. They motivate this question but use different signed
  or phase-retaining data; their conclusions are not claimed anew.

Fix the SII actual canonical mode mu=(gamma-i delta)^2,
delta=beta-1/2, with Re mu>0 and conjugate multiplicities nu.
Use anchor a>0, node u_a=a/(a+mu), and the SII weights

    w_mu=q(a)|k_a|=nu a |mu|/|a+mu|^3 >0,
    b_mu=q(a) k_a=nu a mu/(a+mu)^3,
    W_a=sum w_mu=E_a(1),  0<W_a<infinity.

Thus w_mu=w_conj(mu), b_conj(mu)=conj(b_mu). No signed positivity
assumption is made. All functions below live in the same positive
absolute-energy pairing and use identical source-mode alignment.
The new observation protocol uses two already available positive
native labels and their joint words. This is a choice of what to
read, not a claim that a physical apparatus has made the readings.
The results do not give a universal ontology or a material law.

## JCR-1. Two absolute cuts recover the conjugate orbit

For eta>0 let C_eta(mu)=(eta-mu)/(eta+mu), as in SII. Then
|C_eta|<1 on Re mu>0. Choose two distinct labels eta_1,eta_2>0,
write z=C_eta1(mu), x=|z|², y=|C_eta2(mu)|², and

    t=(eta_2-eta_1)/(eta_2+eta_1) in (-1,1) minus {0}.
    C_eta2(mu)=(z+t)/(1+t z).

The second equality is exact substitution of
mu=eta_1(1-z)/(1+z); its denominator is nonzero.
Writing u=Re z and expanding the two absolute squares yields

    y=(x+2t u+t²)/(1+2t u+t² x),
    L_t=y(1+t² x)-x-t²,
    u=L_t/[2t(1-y)],
    v²=(Im z)²=x-u².

Thus (x,y) recovers precisely z up to conjugation, and recovers
mu=eta_1(1-z)/(1+z) up to conjugation. The denominator 1-y is
strictly positive. The signed orientation of Im z is not identified
without a retained orientation tag; the unordered conjugate orbit
is identified. This remains true at x=0 or y=0.

A single absolute cut is not sufficient universally. For eta_1=1,
take z=-1/2 and z=(-24+7i)/50. Both have x=1/4, the first is real,
the second nonreal, and both lie inside the unit disk. Their inverse
mu values have positive real part (indeed mu_1=3, mu_2=(75-28i)/29).
All repeated absolute readings x^n coincide, but their second-cut
readings differ for eta_2=2. These are algebraic witnesses, not
candidate actual xi zeros; no assertion that the first absolute
label fails to distinguish actual modes is needed. Two labels are
sufficient and one is not a universal guarantee.

## JCR-2. Joint positive operator and a finite phase-seam polynomial

Let M_i multiply by C_eta_i on the existing absolute-energy space,
X_i=M_i* M_i. They are commuting bounded self-adjoint contractions.
The normalized absolute joint readings are

    m_ij=E_a(C_eta1^i C_eta2^j)/W_a
        =<1,X_1^i X_2^j 1> = sum w_mu x_mu^i y_mu^j/W_a.

This is an existing native word evaluated in the absolute pairing,
not a signed-source word positivity postulate. For any label pair,

    D_t(x,y)=4t² (1-y)² x - L_t²
            =4t² (1-y)² (Im z)² >=0.

The equality follows by JCR-1. D_t is a polynomial of bidegree
at most (2,2), and vanishes on an admitted mode iff Im mu=0,
since Im z= -2 eta_1 Im mu/|eta_1+mu|².

For eta_1=1 and eta_2=2 (t=1/3), put D=81 D_t. Then

    L=9y+xy-9x-1,
    D=36 x(1-y)²-L²
     =256 xy-(1-9x-9y+xy)²
     =36(1-y)² (Im C_1)².

Its expansion gives a finite nine-moment recognition identity:

    Theta = <1,D(X_1,X_2)1>
          = -m_22+18m_21+18m_12-81m_20-81m_02
            +92m_11+18m_10+18m_01-m_00.                 (1)

All moments in (1) are defined as actual absolute joint words
with i,j<=2; m_00=1. By pointwise positivity Theta>=0.
Since each w_mu is strictly positive,

    Theta=0 iff Im mu=0 for every actual mode iff RH.    (2)

This is an exact new finite-mixed-observable *criterion*, not
a proof that Theta=0. In particular the nine joint absolute
moments have not been evaluated exactly or shown to satisfy
the equality in (1). D is not nonnegative on the entire square
[0,1]^2; its positivity is on the paired source image.
The joint source alignment and actual mode structure are essential.
The square identity can also be read as a two-channel Gram
constraint, not as a physical field equation.

## JCR-3. Recognition generates an orthogonal phase complement

Let H be the positive complex weighted node Hilbert space, with
normalized weights w_mu/W_a. Let S f(mu)=f(conj(mu)).
Equal conjugate weights make S a self-adjoint unitary involution.
On the real subspace of conjugacy-preserving functions
f(conj(mu))=conj(f(mu)), its +1 sector H_even is real-valued,
constant on each conjugate orbit; its -1 sector H_odd is pure
imaginary and odd under conjugation. The real pairing is the
restriction of the complex pairing. The two sectors are orthogonal
because S preserves the pairing and has opposite eigenvalues
(or directly because conjugate contributions cancel).

Let P be the projection onto the closed span of real polynomials in
X_1,X_2 applied to seed 1. By JCR-1, the coordinate pair (x,y)
separates distinct conjugate orbits. This span is precisely H_even:
for any orbit with coordinates (x0,y0), the polynomials

    [1-((x-x0)²+(y-y0)²)/2]^n,     n=1,2,...

equal 1 on that orbit, lie between 0 and 1 on the square, and tend
to zero on every other orbit. Dominated convergence in the finite
absolute weight gives the orbit indicator in the closed span.
Finite-support orbit functions are dense in H_even. Conversely
all these polynomials are real and even, proving the claim.
Thus P=(I+S)/2 on this real space; it was recovered from the
joint observation algebra rather than postulated as the observer map.

Now apply the actual complex native cut M_1 to the recognized
even sector. With z=u+iv,

    P M_1 P f = u f,
    E=(I-P) M_1 P,     E f = i v f          (f even).

The source-selected seam is exactly the complementary imaginary
phase. On the real conjugacy-preserving space E maps into H_odd.
Its adjoint range need not be identified with a self-adjoint
commutator of M_1 (M_1 need not be self-adjoint). However the
least closed linear recognition extension that retains H_even
and absorbs M_1 H_even is H_even plus closure Ran E.
On any nonreal orbit v!=0; finite-support odd functions can be
written i v times a finite-support even function. Thus
closure Ran E=H_odd, and the least extension is the complete
real conjugacy-preserving mode space. This proves the precise
RCG-type complementary projection in this joint all-order observer.
It is an orthogonal decomposition within the inherited positive
pairing, not a derivation of a positive metric from literal zero.

The decomposition is quantitatively verifiable from the finite
mixed readings. At labels 1 and 2,

    6(1-X_2) P M_1 1 = L(X_1,X_2)1,
    Theta=36 ||(I-P) M_1 (I-X_2)1||².

The real and imaginary contributions are orthogonal as just proved.
This is exactly the observable in (1). Since 1-y>0 and all weights
are positive, that one weighted seed detects the entire nonzero
phase sector in the sense Theta=0 iff H_odd={0}. It does not recover
an orientation sign for an individual mode. The global RCG graph
formula on bounded projections represents this complementary
extension by A=R diag(I-P,I-P), with the RCG auxiliary orientation.
No finite-rank or finite-length implementation of this full
observer is inferred; IRH excludes finite complete recognition.

## JCR-4. In what sense the signed source is recovered

Let rho be the probability measure on [0,1]^2 obtained by pushing
the normalized absolute weights through (x,y). All the mixed
moments m_ij determine rho uniquely. For instance continuous functions
on the square are uniformly approximated by their two-variable
Bernstein polynomials (the binomial sampling formula and uniform
continuity prove this by separating small coordinate deviations
from their Chebyshev tails). Equal polynomial moments therefore
give equal continuous readings and equal finite measures.
For the actual countable source, the orbit-indicator construction
in JCR-3 also directly recovers each atom's mass in the all-order
limit. This is an all-order result, not a finite moment decoder.

JCR-1 identifies each atom with a unique conjugate orbit; write
mu for one representative. Let

    chi_a(mu)= b_mu / w_mu
             = [mu/(a+mu)^3] / |mu/(a+mu)^3|.

For any bounded conjugacy-preserving observers F(mu),G(mu),
their signed form satisfies the exact identity

    B_a(F,G)/W_a =
       integral Re[chi_a(mu) F(mu) G(mu)] d rho(x,y).

Indeed on each nonreal orbit the two equal absolute weights
multiply conjugate signed integrands; their sum is the orbit
weight times the real part. A real orbit gives the same formula.
On an unmarked individual branch the sign of the imaginary
part is still not recovered; the pair sum is. The absolute
scale W_a, inherited anchor a and actual equal conjugate weights
are necessary typed data. Retaining W_a even determines each
orbit's total multiplicity because
w_mu=nu a|mu|/|a+mu|³ (divide by 2 for a nonreal conjugate pair
to recover each partner's multiplicity). The canonical source
product/log-derivative can then be recovered using the original
canonical-pair convention. No new source is fitted.

This theorem does not prove that any finite observer has complete
source access. It says that the information discarded by a
single absolute response is recovered, up to inherent conjugation,
by the entire joint moment distribution, and that this is adequate
for the original conjugate-summed signed forms. Positivity of
the absolute measure is not signed-form positivity.

## JCR-5. Why separate absolute channels are not joint recognition

All separate marginal moments of x and y do not determine rho.
For example consider the four paired coordinates from
x in {1/4,13/50}, y in {1/20,3/50}. At all four D>0.
JCR-1's inverse gives z in the disk: compute u from its rational
formula and v²=x-u²>0, so |z|²=x<1; substitution returns the
declared y. Each corresponds to an admitted abstract right-half-plane
mode with a conjugate partner of equal weight if desired.

Give weight 1/2 to the two diagonal grid pairs, or weight 1/2
to the two anti-diagonal pairs. The marginals, hence ALL separate
powers of either cut, are exactly identical. The mixed moment
m_11 differs by
(x_2-x_1)(y_2-y_1)/2 !=0, and the expectations of D also differ
(as checked in the exact certificate). Therefore repeated readings
of each cut separately cannot replace paired cross information.
These are synthetic probability distributions on the algebraic
mode domain, not alternate actual xi source spectra or multiplicity
assignments. They identify why genuinely relational joint
observation is indispensable for this decoder.

All-order joint sufficiency does not imply finite uniqueness:
IRH-7 already shows the finite moment horizon for its one-channel
class. The finite polynomial diagnostic (1) measures one specific
phase-coherence question, not all source data. A known full source
formula or other independent evidence can supply additional
information beyond the observed bank.

## JCR-6. Exact source and chart covariance, and nonuniform inverse

Both labels are intrinsic to the SII mu-coordinate; their appearances
at different anchors transform together by SII's fractional charts.
The SII half-density transport U satisfies U M_i=M_i U and preserves
the absolute and signed forms. Since it is an isometry for E_a,E_A,
it intertwines the squared absolute operators and their joint
polynomials. Thus all the joint moments and the weighted residue
norm are identical after transporting the **seed and observer
together**, including its inherited normalization.
Resetting a raw constant seed at each anchor need not preserve the
weighted mode distribution; it is a different observation protocol.

The mode inverse from (x,y) has denominator 1-y (and mu inversion
has denominator 1+z). On any region y<=1-epsilon with epsilon>0
the rational formula for Re z is continuous and Lipschitz with
constants depending on epsilon and the fixed labels. Square-root
recovery of |Im z| is continuous but has no uniform Lipschitz
bound near a real mode. As |mu| tends to infinity, (x,y) tends
to (1,1) for every direction within the actual right-half-plane
mode cone. Thus the inverse is not uniformly conditioned in
unbounded source coordinates, and finite-precision readings cannot
universally certify absence of a small phase. These are exact
limitations, not numerical implementation defects.

## JCR-7. Actual high-mode witness bound and the open equality

Fix a=(121/2)^2, eta_1=1, eta_2=2, and the inherited SII threshold
T=3*10^12. Every actual mode of height gamma<=T is real in
mu and contributes exactly zero to D. For higher modes SII has
Re mu>=0.99 gamma², |Im mu|<=gamma,
w_mu<=nu a/gamma^4. The identities for the native cuts imply

    1-y = 8 Re mu/|2+mu|² <= 8/Re mu < 9/gamma²,
    |Im C_1| = 2|Im mu|/|1+mu|²
                 <= 2 gamma/(0.99 gamma²)^2 < 3/gamma³,

and so D<=26244/gamma^10. These estimates make no assumption that
the unverified high modes are on the line.

Using the inherited SII bound N(Y)<=Y log Y (with multiplicities
in the same canonical positive-height convention), dyadic shells
give, for T>=2, r=2^-13,

    sum_(gamma>T) nu/gamma^14
      <= 2 log(T)/T^13 * sum_(j>=0)(j+2) r^j
      = 2 log(T)/T^13 * (2-r)/(1-r)^2
      < 5 log(T)/T^13.

Since log T<30 (e^3>20 by its finite Taylor lower sum, so
e^30>20^10>T), we obtain the unnormalized exact bound

    0 <= W_a Theta < 131220 a log(T)/T^13
                           < 131220 a *30/T^13 < 10^-152.

The last inequalities are rationally replayed. This is an
upper bound on the weighted sum that is zero iff RH, not a
measurement or a proof of vanishing. It explains how an extremely
small nonnegative phase residue can be entirely compatible with
both zero and a nonzero unverified high-source defect. A lower
bound separated from zero would require additional certified
off-line information; an exact zero proof would require a
source identity stronger than the inequality above.
No actual new zero locations, signed moment values, or high-tail
approximations were generated.

## JCR-8. Consequence for the recognition programme

This result supplies the missing type distinction between
unbounded absolute innovation and signed source faithfulness.
The joint comparison algebra fixes the recognition subspace;
the actual native source supplies the complementary phase seam;
the two-label geometry and the original conjugate-pair symmetry
make the signed pair sums recoverable. It does not derive
existence, material geometry, biological perception, or physical
laws from an unspecified cut.

Next priority is not another ontology naming exercise but
identifiability and empirical adapters: determine which independent
joint response channels and calibration evidence are measurable in
a candidate physical model, and which source phase freedoms remain
unobservable. For the Riemann source the remaining exact equality
is (2); recovering phase information and proving its cancellation
are different tasks.

All proofs above are analytic. The accompanying standard-library
exact verifier tests the two-cut rational inverse, polynomial
coefficient identity, one-cut and marginal counterexamples,
synthetic weighted conjugate projections and graph-support
relations, and the inherited actual high-mode rational bound.
It does not evaluate the nine actual joint moments or claim RH.
Normal and optimized runs are frozen against the same JSON.

    python3.12 -B papers/joint-cut-recognition/verify.py --check

[Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json).
