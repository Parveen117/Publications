# Śūnya Relational Exactness (SREX-1–8): moving frames, uncertainty and individual reflection

31 December 2026 IST. Stacked additive continuation of
[PR #433](https://github.com/Monty-Dabas/Publications/pull/433),
pinned head `048ff93e18834a7f1ead0f1b5413383e9c2a6311`.
No new foundational assumptions. RH and signed radial source closure remain OPEN.

**Result.** Individual reflection-fixedness is exactly invariant under a
faithful moving observer, including a time-varying affine frame and
its covariant higher-order changes. Motion alone introduces no mathematical
uncertainty. Noninvertible/effective noisy readout and stochastic reflection
recognition have different exact uncertainty laws. The functional source
reflection is a set/mark covariance (anti-linear on its analytic functional),
not individual fixedness. A sign-coherent actual reflection defect
is isolated. Any prescribed FINITE rational collection of anchor
and Lambda moment readings admits indistinguishable synthetic
real-only and nonreal-pair marked banks, even with positive integer
multiplicities and nonreal heights above the inherited threshold.
This is a countercontrol to inferring individual invariance from finite
generic readouts, not an ambiguity of the exact actual prime source.
The missing actual reflection defect is not proved zero.

## 0. Frozen model and typed distinctions

Use [SEG](../shunya-emergent-geometry/THEOREM.md),
[SUCG](../shunya-uniform-capacity-gap/THEOREM.md),
[SCC](../shunya-complementary-capacity/THEOREM.md),
[SIDA](../shunya-infinite-depth-absorption/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md) and
[SIMA](../shunya-intrinsic-attainment/THEOREM.md) unchanged.
The real coordinate `v=(delta,gamma)` of a marked nontrivial zero
rho=1/2+delta+i gamma has reflection R v=(-delta,gamma).
The functional symmetry pairs (gamma,delta,nu) with
(gamma,-delta,nu), not necessarily the same individual atom.
Use the folded source mu=(gamma-i delta)^2, anchor a,
u=a/(a+mu), w=nu u/(a q(a)), c_j=sum w u^j,
where q is the actual prime–Gamma logarithmic derivative.
Distinct atom labels and positive integer multiplicities nu
are retained. At fixed admitted narrow injective power n,

    y=u^n, w_n=nu y/(a q(a)),
    m_k=sum w_n y^k=c_(n-1+n k),
    pi=Re w_n>0, theta=Im w_n/pi.

The positive ledger pi and signed/complex w_n are different types.
SEG's reflection lift on observables is
L_s=P_++s P_-=(1+s)I/2+(1-s)X/2 with 0<=s<=1,
X f(mu)=f(conj(mu)); s=e^(-2t) for finite lift parameter t.
This s is not the Riemann complex variable, observer dimension,
Lambda power, physical time or a measurement error. The parameterized
stochastic observation model below is mathematically specified;
no physical relativity or quantum measurement law is assumed.

## SREX-1. Exact moving-observer reflection relation

In a finite real affine observer chart G_t invertible and b_t arbitrary,
write F_t(v)=G_t v+b_t. The transported reflection must be

    R_t=F_t R F_t^(-1).

The transported relational defect of a mark is

    d_t=F_t(v)-R_t F_t(v)=G_t(v-Rv)=2 delta G_t e_1.     (1)

In particular d_t=0 iff delta=0, even if F_t(v) is not stationary.
The metric H_t=G_t^(-T) G_t^(-1) gives the exact invariant

    d_t^T H_t d_t=||v-Rv||²=4 delta².                   (2)

Proof: direct substitution, no physical metric or observer property
beyond the defined invertible chart is imposed. More generally for
a bijective rechart F the fixed-point relation F(v)=F R(v) is
equivalent to v=Rv, and a transported metric preserves its distance
by defining d_F(x,y)=d(F^(-1)x,F^(-1)y). Coordinate change is not
projection, nor deletion of a signed record.

On a differentiable observer path, let Gamma_t=dot G_t G_t^(-1)
and D_t=d/dt-Gamma_t. For a fixed mark v, D_t d_t=0; if the source
mark itself moves as v(t), then

    D_t d_t=G_t(I-R) dot v(t),
    D_t^k d_t=G_t(I-R) v^(k)(t)                           (3)

whenever those derivatives exist, by induction using D_t(G_t z)=
G_t dot z. This makes "change as object" exact at the relational
level: the covariant derivative distinguishes frame motion
from changing the mark. A nonzero constant relational defect
has all positive-order covariant derivatives zero. Therefore
even exact knowledge of ALL derivative orders >=1 does not
determine the zeroth-order reflection defect without a retained
initial mark, boundary condition or independent arithmetic equation.
No assumption of an absolute stationary observer is required.

## SREX-2. Deterministic recognition error versus exact lift

For a real reflection-odd mark h, SEG's lift gives L_s h=s h.
When 0<s<=1, exact recognition of the value and s gives exact h.
When s=0 the first-order signed record loses all information about h;
the even record L_s h²=h² still records its squared magnitude.
Thus the fixed/paired predicate can remain exact if that even
record is actually retained. A deterministic inverse
condition number on the odd scalar is 1/s, not a physical
uncertainty relation.

If the reported value is z=sh+e, with |e|<=eta, then

    h in [(z-eta)/s,(z+eta)/s].                          (4)

The midpoint is the minimax recovery for an unrestricted real h,
with worst-case error eta/s: the two endpoints are both admissible.
A nonzero defect is certified if |z|>eta. Exact zero cannot be
certified by a noisy signed reading whose uncertainty interval
also contains nonzero marks, without other restrictions on h.
With a known bounded domain, intersect (4) with that domain;
the unrestricted minimax statement is not a bound on physical
measurements or a lower bound for every restricted prior.
For arbitrary invertible G_t exactness is (1)–(2); the error
amplification here is specifically the chosen lift L_s.

## SREX-3. Stochastic recognition uncertainty (not quantum uncertainty)

For the separate stochastic readout model K_s=L_s on one nonreal
conjugate pair, assume the equal priors supplied by either symmetric
positive ledger pi or lambda in SEG, conditional on that pair.
The rows of the transition matrix are

    ((1+s)/2,(1-s)/2) and ((1-s)/2,(1+s)/2).

Their total variation distance is exactly s. The optimal
single-readout probability of identifying the initial individual
mark is (1+s)/2, error (1-s)/2. Proof: Bayes rule gives the
same probabilities for the posterior because the two priors
are equal and the columns sum to one. Equivalently, the
best decision chooses the larger probability in each column.
At s=0 the sign cannot be determined by this readout; at
s=1 it is exact. A real fixed atom has a one-point orbit
and no sign-identification problem.

For any real odd scalar h, on this pair the conditional mean
of the initial mark given the observed mark is s h(observed).
The conditional variance is (1-s²)h(observed)².
For an arbitrary estimator g of the output, the exact
conditional mean-square decomposition is

    E[(h(initial)-g(output))² | output]
       =(1-s²)h(output)² + (s h(output)-g(output))².      (5)

This is a sharp recognition error law, attained by g=s h.
For any stationary reflection-symmetric finite positive measure pi,
integrate, with normalization stated separately if desired.
The total unnormalized risk is (1-s²) sum pi h² at the optimum;
the observed energy is s² sum pi h². Their sum is the original
energy. Such a stochastic measurement does not map a nonzero
pair to a real atom: all transitions stay in its orbit. In
particular h² and the fixed/paired predicate are read without
sign uncertainty when the output is an exactly identified orbit.
This is ordinary statistical recognition, not derivation of
Heisenberg uncertainty, a noncommuting physical measurement,
or an excuse to infer RH from small observation error.

## SREX-4. Actual arithmetic uncertainty budget

In the actual admitted layer take h=theta=Im w_n/Re w_n=
tan(n arg u). Let

    U_(a,n)=sum_mu pi_mu theta_mu².

This is the actual unnormalized phase energy (nonnegative,
summable). It is zero iff each actual atom is real in the
narrow injective layer, equivalently RH. By (5) the exact
optimal unnormalized stochastic risk is (1-s²) U_(a,n).
For n=1, sum pi=c_0=1, so it is a probability-normalized
risk automatically; in other layers sum pi=c_(n-1)>0,
which would have to divide the unnormalized risk. We make
no claim of a small normalized risk from an unnormalized bound.

Use inherited verified height T=3*10^12; all hypothetical
nonreal atoms have gamma>T. Let q_low be the archived lower
endpoint for either original anchor. From SUCI and SIMA,

    |arg u|<1/gamma, |u|<=a/gamma², |theta_(n=1)|<1/gamma.

The last follows directly from
theta=2 gamma delta/(a+gamma²-delta²).
For admitted n, cos(n arg u)>=7/8, and
|tan(n arg u)|<=(8/7)n/gamma. Also
pi_n<=|w_n|<=nu a^(n-1)/(q(a) gamma^(2n)).
With B_4=4 T^(-3)[30/3+1/3²] from SEG-7's count bound,

    0<=U_(a,1) <= B_4/q_low,
    0<=U_(a,n) <= (64/49) n² (a/T²)^(n-1) B_4/q_low.    (6)

Indeed sum nu gamma^(-(2n+2))<=
T^(-2(n-1)) sum nu gamma^-4. For both actual anchors the
exact rational certificate shows the n>=2 multiplier in (6)
is <1 (check n=2 and decreasing successive ratios), so
the same upper bound holds for EVERY fixed-anchor admitted
n; no moving anchor or normalized risk claim. This uniformly
controls unnormalized phase uncertainty across the admitted
power observations, not the original individual defect exactly.
It does not constrain the unbounded recognition dimension
of SIDA and SUCG. No numerical estimation of off-line marks
or new ordinate verification was made.

## SREX-5. Set reflection versus single-atom invariance of the analytic source

Write X f(mu)=f(conj(mu)) as the LINEAR reflection on observations.
The complex source functional is L(f)=sum w_n f(mu). Since weights
are conjugated on reflection, the ANTI-linear covariance is

    C f(mu)=conj(f(conj(mu))),   L(C f)=conj(L(f)).

In particular actual real-coefficient polynomial readings in y
are fixed by C and all m_k are real. This is exactly compatible
with a nontrivial reflected pair. It does NOT say w_n X=w_n,
nor does it establish individual invariance of every mark.
This distinction reconciles functional reflection symmetry with
SEG's two-anchor real Markov rigidity. Applying actual set
symmetry while conjugating the weights is not a real stochastic
transport holding those complex weights stationary.

There is an exact sign-coherent one-observable test. For f=y,

    L(Xy)-L(y)
       = (1/(a q(a))) sum_mu nu_mu (|y_mu|²-y_mu²)
       = 2 V_(a,n) >=0,
    V_(a,n)=(1/(a q(a))) sum_mu nu_mu (Im y_mu)².         (7)

Proof: w_n=nu y/(a q); cancel the imaginary terms in pair
summation. By narrow nonreal preservation, equality iff RH.
L(y)=c_(2n-1) is an actual analytic prime moment, whereas
L(Xy) is a mixed nonholomorphic magnitude moment. SUCI/SCC
and SEG do not identify these two. SEG-7 supplies its
actual finite bound 2 V_(a,n). This is the exact individual
reflection obstruction at the source level, not a new
independent proof of its vanishing.

SEG-1's stable pair record (x,V_pair)=(Re y,(Im y)²)
separates distinct unordered conjugate pairs at fixed admitted
layer and recognizes whether the pair is a singleton; the
remaining sign mark distinguishes its two members. All-order
aggregate source moments determine the full marked atom bank
by the SUCI meromorphic pole formula and nonzero residues.
There is therefore no theorem of intrinsic ambiguity of the
exact infinite actual prime–Gamma record. The question is
its analytic proof of individual realness, not whether a
moving observer is logically capable of exact equality.

## SREX-6. Exact finite-readout non-identifiability with integer marked weights

The following theorem concerns SYNTHETIC marked source banks within
the displayed rational atom/multiplicity algebra, not possible
alternatives for the full actual arithmetic source. It stress-tests
finite readout claims.

Fix a positive rational base anchor a>=3249/4, any finite list
of positive rational anchors b>=3249/4, and any finite selections
of nonnegative integer moment indices (including sparse Lambda
indices at those anchors). One can construct two finite reflected
banks of atoms: A0 has only real line marks gamma>0, A1 has real
marks plus one nonreal conjugate pair with gamma>T and rational
0<|delta|<1/2; both have positive INTEGER multiplicities.
At every listed anchor their synthetic q and every selected
normalized c_j match exactly. The total multiplicity can also
be matched. The two banks have different individual reflection
predicates. No bound on their total multiplicity, no actual
zero-count law, no actual q values, and no equality of all
moments are asserted.

Proof. In the base u-coordinate define finitely many rational
functions with rational coefficients:

    f_0(u)=1,
    f_(b,k)(u)=phi_(a,b)(u)^k / b, k=1 or k=j+1,

including k=1 at each queried anchor (q normalization).
Here phi is the actual algebraic anchor map of SUCI-2 (defined
for any synthetic marks). For any bank with multiplicities nu,
the weighted sums of f_(b,1) give its q(b), those of
f_(b,j+1) give q(b)c_j(b). Include f_0 to match total count.

Choose a synthetic marked conjugate pair z,conj(z) in base
u from mu=(gamma-i delta)^2 with rational gamma>T,
0<delta<1/2 rational. Then z is Gaussian rational and
the values of all f at the two points are finite; choose
gamma sufficiently large to meet any prescribed FINITE
narrow sector power constraints (arg u_b<1/gamma).
The vector f(z)+f(conj(z)) has rational components.

Let S be the rational linear span of f(x) for synthetic real
line points x=a/(a+gamma_j²) with distinct rational gamma_j>T.
It has finite dimension <=number of chosen functions.
Select a finite basis with nodes x_1,...,x_d. Any rational
row functional annihilating S gives a rational function
combination of the f's vanishing on infinitely many real
nodes; hence it is the zero rational function and vanishes
at z and conj(z). It follows by finite rational linear
algebra that the rational vector f(z)+f(conj(z)) lies in S:

    sum_j r_j f(x_j)=f(z)+f(conj(z)), r_j rational.

Choose a positive common integer denominator D so D r_j
are integers. Choose positive integer N_j with N_j+D r_j>0.
Use in A0 the real multiplicities N_j+D r_j.
Use in A1 the real multiplicities N_j and the pair z,conj(z)
with multiplicity D each. All selected sums are identically
equal by construction; since Re y at the queried normalization
anchors is positive (in particular Re u_b>0), q(b)>0 and
division gives the selected normalized moments exactly.
The constant component makes totals equal. Only A0 has
individual invariance everywhere, while A1 has nonreal pair.
This proves the finite generic readout obstruction with positive
integer, not merely arbitrary signed or complex, multiplicities.

Why this does not settle RH: the relation was solved with
synthetic banks, not imposed on the actual primes. It does
not show that the actual given arithmetic germ has multiple
extensions consistent with all its analytic laws. It does
show that a proof based ONLY on the formal marked-source
shape, reflection symmetry, finitely many rational readouts
and their algebraic consistency cannot universally distinguish
realness among such banks. An additional independently proved
actual arithmetic inequality or exact infinite record is needed.
Infinite unique recovery in SUCI excludes these counterbanks
once all actual moments are required.

## SREX-7. Individual-zero reflection and exactness boundary

The original zero rho satisfies R(rho)=1-conj(rho)=rho iff
delta=0. In a faithful moving frame this remains exactly
the relation (1). Higher-order covariant changes alone can
be zero while (1) is nonzero; the constant relation mark
must be retained. Exact stochastic orbit information can
recognize the singleton condition, despite uncertainty of
a sign on a paired orbit. Aggregate source realness requires
all singleton orbits, equivalently V_(a,n)=0 in (7).
The anti-linear actual source covariance ensures reflection
closure of the bank, while SEG's source rigidity applies
to REAL stochastic motion with fixed complex weights.
Neither entails V=0.

We looked for individual-zero invariance via moving observer,
higher-order recognition change, information loss and source
symmetry. These notions each have a now explicit exact law,
but none yields the missing actual zero of the mixed-moment
defect. Exactness of the relational predicate is established;
truth of that predicate for every actual atom is not.
No claim that dynamics makes mathematical proof impossible,
and no claim of physical uncertainty or relativistic dynamics.

## SREX-8. Replay and research boundary

The verifier replays SEG/SUCG/SCC/SIDA/SIMA,
checks actual phase risk bounds at both archived anchors,
and tests exact affine covariance, inverse sensitivity,
two-point statistical loss, conjugation covariance versus
linear reflection, and finite multi-anchor integer marked
counterbanks. The finite matching theorem holds for arbitrary
finite rational readout lists by the analytic algebra proof;
the listed exact fixtures are not actual Riemann zeros.
No fresh prime moment evaluation, new verified heights,
physical assumptions or RH proof. Preserve all frozen
results; individual reflection closure remains open at
the exact mixed-moment obstruction (7).
