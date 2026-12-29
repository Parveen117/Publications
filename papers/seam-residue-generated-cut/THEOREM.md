# SRC — Seam residue, self-generated recognition and the arrow barrier

25 December 2026. Finite relational mathematics. No physical clock,
auxiliary chronological memory, random event variable or external selector
is supplied to the construction. The initial relation and current cut,
and the meaning of adequate recognition, are explicit mathematical inputs.
This is not a derivation of physical event occurrence from an empty ontology.

## 0. The decision in brief

There are two different questions.

1. Does a present mismatch determine a new distinction without choosing an
   address, direction, threshold, individual outcome or scheduled probe?
   **Yes, conditionally:** in the finite relational algebra below, the full
   typed seam determines a unique least next cut, by a universal
   factorization property. All currently necessary distinctions are
   generated together. It can be iterated from the relation and current
   cut alone, and partial repair has a unique terminal completion.
2. Does the resulting successor law generate irreversible history?
   **Yes as an intrinsic order on recognition-cut states:** every active
   step strictly refines the cut, there are no active cycles, and the
   total successor is non-injective whenever anything changes.
   **Not as an assumption-free physical arrow:** the required fidelity
   condition and actual performance of the next cut must not be confused.
   Reciprocal complete transport cannot acquire this successor as an
   autonomous finite quotient. An unlimited reversible implementation
   would require unbounded hidden capacity even on a single active orbit.

The new bridge is between the *typed seam*, nonlinear (pointwise-algebra)
recognition closure and irreversible *recognition* history. Equitable
partition refinement/color refinement, linear observability and elementary
finite reversibility have established classical counterparts. No historical
priority is claimed. The exact negative controls are essential to the result.

## 1. Inputs and a native seam, not a preselected next operation

Let V be a nonempty finite set of n **relation roles**. No physical objects,
position, distance, metric of spacetime or chronological duration is assigned
to these labels. Use the finite real or rational matching carrier of functions
V -> R (or Q); its positive matching inner product is the unweighted sum
over roles. Let A be one declared persistent linear relation response,
with coefficient A(v,u). The main reciprocal sector has A=A^T. Proofs of
SRC-1 through SRC-4 allow arbitrary real A. A is a relation used for
comparison, not a claimed elementary physical evolution; in the signed
square example it is the sum of the two existing transport actions.

A cut pi is an unordered partition of V. Equivalently its recognition
algebra W_pi consists of all functions constant on every cell B of pi.
It is closed under sums, scalar products and pointwise multiplication,
and contains the constant function 1. Cell indicators 1_B form a basis.
The cut P_pi is the orthogonal projection onto W_pi, averaging a function
within each cell; Q_pi=I-P_pi. No numerical ordering of cell labels is
physical. Write pi <= rho when rho refines pi (W_pi is contained in W_rho).

The complementary seam from the current recognized coordinates is exactly

    R_pi = Q_pi A P_pi.                                      (1)

This is the RRC/RSC complementary corner Q U P with the same current
projector on both ends and the declared comparison response A. Unlike
an elementary transport, A need not be a permutation or isometry.
For each B in pi and v in V define the **relational profile**

    s_pi(v,B) = (A 1_B)(v) = sum_(u in B) A(v,u).
    r_pi(v,B) = (R_pi 1_B)(v)
              = s_pi(v,B) - mean_(x in cell_pi(v)) s_pi(x,B). (2)

This is not a single scalar norm: the response to each existing distinction
is typed by that distinction and by its current role. No residual sign,
threshold or privileged role is selected from outside. On a fixed old cell,
two r profiles agree iff their s profiles agree.

**Recognition contract (F).** An adequate one-step refinement must make
every original recognized reading and every present relational response
A f, f in W_pi, exactly readable. Require the *least* such refinement
(no unsupported distinctions). This is a static factorization condition:
old and new readouts must be obtained from the same new cut. It follows
neither from the equality R_pi != 0 alone nor from reciprocal transport
alone. It is the present model's explicit interpretation of recognition
completion/retention, not a postulate that a physical clock advances.
No separate archive of earlier cuts, step counter or selector variable
is part of the current state (A,pi).

## 2. SRC-1 — Unique operation generated from the full residue

Define F_A(pi) by the equivalence relation

    v ~_next w iff v ~_pi w and
                   r_pi(v,B)=r_pi(w,B) for every B in pi.     (3)

**Theorem.** F_A(pi) is the unique least refinement satisfying contract
(F). It is obtained directly from R_pi, and F_A(pi)=pi iff R_pi=0.
All new distinctions are generated by their own response profiles; a
coordinate ordering, cost tie-break or external branch choice is
unnecessary.

**Proof.** Equality of the old cell and profile is an equivalence relation.
The resulting partition refines pi. Every A f for f in W_pi is a linear
combination of s_pi(.,B); these are each constant on every new cell.
Conversely, if rho refines pi and A W_pi is contained in W_rho, all those
profiles agree whenever two roles have the same rho cell. They therefore
have the same F_A(pi) cell. Thus F_A(pi)<=rho. This proves both existence
and uniqueness in the refinement order, and the two conditions are
equivalent to preserving the old readout while absorbing the whole seam:
P_pi <= P_rho and (I-P_rho) R_pi=0. Here P<=P' means inclusion of their
ranges, not entrywise ordering. The residual is zero precisely when each
s profile is constant on old cells, which is precisely when (3) gives no
finer cut. QED.

**Explicit newly generated cut operator.** If C(v) is the equivalence
class from (3), then

    (P_next f)(v) = (1/|C(v)|) sum_(w in C(v)) f(w).           (4)

This projector is fully determined by the current relation and current
cut. Within its admitted contract it is a generated *operation*, not
merely a scalar prediction of the next result. It does not assume a
catalogue of candidate successor cuts. It does not generate A itself,
and it does not assert that a physical apparatus performs P_next.

**Nonlinear closure form.** Write alg(S) for the smallest unital linear
space closed under pointwise multiplication that contains S. Then

    W_F = alg(W_pi + A W_pi) = alg(W_pi + Ran R_pi).           (5)

Indeed the algebra on the right consists of functions constant on the
new cells. In the reverse direction, to recover each new cell C, choose
for every other new cell D a function h in W_pi + A W_pi distinguishing
C and D (exists by their profiles). The product of the normalized
factors (h-h(D))/(h(C)-h(D)), one for each D, is 1 on C and 0 on every
other cell. The choice in this proof does not select a physical branch;
the resulting indicator and cut are independent of it. This explicitly
distinguishes nonlinear cut synthesis from MR-04's linear row closure.
The pointwise algebra is a declared mathematical target; its operational
availability is an extra physical contract.

**Covariance.** Under any relabeling of roles sigma, A is conjugated by the
permutation and pi is transported. Equation (2) transposes the old cell
index in the same way; hence F_(sigma A sigma^-1)(sigma pi)=sigma F_A(pi).
No arbitrary order of the numerical storage indices enters (3).

## 3. SRC-2 — Closure, no arbitrary scheduler, and the intrinsic order

Define the successor on current cuts by pi -> F_A(pi); write pi_0=pi,
pi_(j+1)=F_A(pi_j) only for the purpose of counting compositions. The
index j is not a physical clock and is never read by the law.

**Theorem.** F_A is inflationary and monotone in the refinement order.
Starting from pi_0, its strict iterations stop within n-|pi_0| rounds at
the unique least refinement pi_* of pi_0 for which R_pi*=0. At that cut,
A W_pi* is contained in W_pi*. Equivalently W_pi* is the smallest unital
pointwise algebra containing W_pi0 and closed under the persistent
response A. It contains every function generated from the initial
readouts by arbitrary finite compositions of sums, products, scalar
multiples and A, and it contains nothing outside that generated algebra.

**Proof.** Inflationarity is (3). If pi<=rho, equality of the finer
rho-profiles implies equality of the sums of those profiles on all coarse
pi cells, and equality in the same rho cell implies equality in the same
pi cell. Thus F_A(pi)<=F_A(rho). Each strict refinement adds at least one
cell. The number of cells is at most n, so a fixed point is reached within
the stated strict bound. For any fixed rho>=pi_0, monotonicity inductively
gives pi_j<=rho; hence the reached fixed point is least. From (5),
each generated algebra is contained in every A-invariant unital
pointwise algebra extending W_pi0. The stabilized algebra is itself
such an algebra and is generated by precisely those operations.
This proves all statements. QED.

The cell count is an integer-valued internal rank and strictly grows
on every active arrow, derived from the factorization property rather
than supplied as a time variable. It is not generally a reconstruction
of the number of changes, their ordering, duration, or physical entropy.
The bound is sharp already for a reciprocal weighted path of n>=2 roles,
with an initial endpoint-versus-rest cut and one self-loop of weight 1
at each endpoint (a loop contributes 1 to the diagonal). Every row
sums to 2. At each round the first role of the previously unresolved
tail has a neighbor in the previously separated singleton, while the
other roles of the tail have none and have total weight 2 within the
tail. Induction separates one new singleton at each round until only
singletons remain. There are n-2 strict rounds. These self-weights
are declared witness data, not a primitive physical law.

### SRC-2b — Local repair without a chosen global route

Instead of performing all new distinctions simultaneously, permit any
strict local repair satisfying

    pi < rho <= F_A(pi).                                    (6)

This is precisely a partial refinement not introducing a distinction
unsupported by the current profiles. No rule chooses among admissible
rho. Every maximal such chain terminates at the same pi_*, with at
most n-|pi_0| strict events.

**Proof.** Every step increases the cell count. If a terminal cut is
not fixed, F_A(pi) itself is an admitted next repair, contradiction.
Inductively each intermediate rho<=pi_* because of monotonicity and the
fixedness of pi_*. Every reached fixed point >=pi_0 is >=pi_* by
leastness. Therefore the reached fixed point equals pi_*. QED.

This is endpoint confluence, NOT unique literal history or simultaneous
physical realization. On the four-role path 0--1--2--3 with initial cells
{0,1},{2,3}, both cells split. One can repair the first cell then the
second or vice versa; the full simultaneous cut also completes in one
step. The end cut is the same, but the histories and counts differ. No
fairness assumption is needed for a *maximal strict finite* chain; its
performance and maximality as a physical process are not implied.

## 4. SRC-3 — Actual non-injectivity on recognition cuts

For fixed A the entire state space is the finite set of partitions, and
F_A acts as a total deterministic map on it (fixed cuts map to themselves).
Suppose there is any nonzero seam for a cut pi_0.

**Theorem.** (i) The active relation pi -> F_A(pi), for pi!=F_A(pi),
has no directed cycles; no active reverse arrow is admitted by (F).
(ii) F_A is non-injective on its declared state space. More precisely,
the last strict predecessor p of its reached fixed cut z satisfies

    p != z,      F_A(p)=F_A(z)=z.                            (7)

(iii) There is no inverse function recovering every preceding cut from
its current image under the law alone.

**Proof.** A strict refinement strictly increases the number of cells,
so no sequence of such moves can return to the starting cut. Every
active finite orbit reaches a fixed point by SRC-2. Its last strict
predecessor and that fixed point have equal image, proving (7); a
universal left inverse would have to send the same input to two distinct
values. QED.

This is a genuine non-injective mathematical dynamics on the *declared
cut state*, not just a smooth holonomy or mask applied to an invertible
matrix. No auxiliary history tape is used. In contrast, when an actual
event is guaranteed to have occurred, an observer may exclude fixed
no-ops; the specific collision (7) alone then does not prove ambiguity
among active predecessors. A stronger exact active-only witness exists:
for the path 0--1--2--3, take p={{0},{1},{2,3}}, q={{0,1},{2},{3}}.
Both are nonfixed and both generate the discrete partition in one step.
Thus even knowing that a strict update happened cannot recover its
preceding cut for this relation. This does not prove every active
transition is many-to-one.

No claim is made that the complete physical state is a partition.
The mathematical state itself stores distinctions; "no memory" here
means no extra record of the sequence of cuts, not a prohibition on
the existence of present relations. Irreversibility is derived within
the static factorization contract, whose preservation of old readings
is an explicit input. A different target permitting mergers would not
satisfy that contract and can permit reversals. We have not derived
that nature uses this asymmetric recognition contract.

## 5. SRC-4 — The reversible implementation barrier and sharp hidden cost

Let S be the finite set of admitted cuts (all partitions, or a forward
invariant family containing one strict orbit). Let F=F_A on S.

**Global finite barrier.** There is no bijection T on a finite complete
state carrier X with a surjective observation q:X->S satisfying
q(Tx)=F(q(x)) for *all* x, whenever F is non-injective.

**Proof.** For any s choose x with q(x)=s. T has an inverse, so
s=q(T(T^-1 x))=F(q(T^-1 x)); F is surjective. A surjection of a
finite set onto itself is injective, contradicting SRC-3. QED.

The conclusion holds even without requiring that q itself be injective,
so simply hiding a finite memory in a reciprocal complete model does
not turn it into this globally autonomous irreversible quotient. This
does not apply to incomplete/restricted projection laws or infinite
carriers; see the finite horizon result below.

**Single preparation barrier.** Even if compatibility is required only
along one specified complete orbit, no finite permutation can reproduce
indefinitely the nonfixed-to-fixed orbit of an active cut. A finite
permutation's orbit is periodic from its starting point, hence so is
any projection of that orbit. A strict F-orbit is non-periodic from
its starting cut. QED. This rules out a finite closed reversible
implementation even when one restricts the initial preparations.

**Sharp finite-horizon transient cost.** Let s be an initially active
cut and let d>=1 denote its first fixed-point depth. Fix a composition
horizon H>=d. On a full carrier with reversible bijection T suppose
we only require q(T^j x_0)=F^j(s) for 0<=j<=H. Then the fiber over
the terminal cut z must contain at least

    H-d+1                                                   (8)

distinct full states. This bound is sharp for that orbit, and the entire
complete carrier needs at least H+1 distinct states in the orbit.

**Proof.** If full states at 0<=i<j<=H were equal, invertibility would
give T^(j-i)x_0=x_0. Projecting both sides yields F^(j-i)(s)=s,
impossible after a strict initial change. All H+1 full states are
therefore different, and exactly H-d+1 of their readings are z. To
attain these bounds, make a permutation cycle on H+1 distinct marked
states, map its j-th state to F^j(s), and start at state zero. It
reproduces exactly the requested finite prefix. Its next move is
outside the imposed horizon; this is why a finite register cannot
reproduce the nonperiodic sequence forever. QED.

Equation (8) is a lower bound on hidden distinguishable states,
not thermodynamic entropy or physical memory size. It is a
new obstruction beyond the purely reciprocal SH-1 signed-graph result:
if an irreversible recognition rule is implemented by complete reversible
transport, the cost of the hidden record cannot saturate at the
terminal cut for unlimited compositions. No finite auxiliary register
is hidden in the mathematical F_A rule itself.

## 6. SRC-5 — Boundaries of residue-only generation and individual events

### Full present residue suffices only for one new cut

For fixed pi, (3) determines the next cut from the full R_pi alone.
But it does not follow that R_pi determines the residue at the next
cut. This is a strict underdetermination, even for simple connected
undirected graphs with 0/1 adjacency and the same labeled roles.

Use roles 0,...,4, pi_0={{0,1,2,3,4}} and the two edge sets

    A: 01,03,04,12,14,23
    B: 02,03,04,12,13,14.

Both have the same degree vector (3,3,2,2,2), total degree 12.
Thus P_pi0, the entire operator Q_pi0 A P_pi0, and its B analogue
coincide: A 1 = B 1 and P_pi0 has rank one. Equation (3) gives the same
next cut {{0,1},{2,3,4}}. In A the next current profiles split the
degree-two roles into {2,3},{4}. In B (complete bipartite K_2,3) that
two-cell cut is already stable. This is a different number of final
cells, not just a relabeling. Both graphs are connected and reciprocal.
Direct computation gives the populations of the new profiles, so there
is no universal law predicting the second cut from only the original
P and R. The persistent relation A, or a proven sufficient current
representation of it, is necessary to continue this version of the
generation. No chronological history is required, but source relation
information may not be declared nonexistent.

Even the first cut is not determined by a scalar residue magnitude:
on 4 roles with one undifferentiated old cell, graphs with only edge
01 or only edge 02 have equal residual norm (related by a role
permutation) but give different labeled next cuts. A complete typed
residue is essential; the scalar size cannot reconstruct its alignment.

### Retention is a substantive information contract, not a consequence of residue

Define an alternative current-residue-only partition G_A(pi): two roles
are equivalent exactly when r_pi(v,B)=r_pi(w,B) for every old cell B,
without requiring them to have the same old cell. This is also an
equivariant, deterministic operation from the full typed residue, with
no selector, archive or clock. But it deliberately abandons recovery
of the old recognition.

On the three-role graph with the only edge 01, let p={{0,1,2}}.
The degree profile (1,1,0) minus its mean separates
q={{0,1},{2}}, so G_A(p)=q. At q every profile is constant within
its old cell; R_q=0. Therefore the globally equal zero profiles
give G_A(q)=p. The two cuts form an exact period-two orbit under G_A.
In contrast F_A(p)=q and F_A(q)=q. Both rules use the same present
reciprocal relation and full seam, without an external clock, but only
F_A satisfies the static old-and-new factorization contract.

This is a concrete negative control against deriving an arrow from
the existence of the residue alone. The premise that existing
recognized distinctions must remain recoverable is doing indispensable
work. At a generated cut we do not need a separate record of earlier
cuts; replacing the currently stored relation by a compressed response
is another operation. In particular compressing A to
P_next A P_next would force the next-cut complementary corner to be
zero immediately, even when the persistent A would expose more
distinctions. That alternative cannot be silently identified with
the persistent-relation law.

### The first possible distinction and a balanced symmetry obstruction

A nonconstant degree profile generates a nontrivial first cut from a
one-cell partition. But on a regular graph the initial R=0 and the
same rule remains at the one-cell cut; no spontaneous first distinction
is forced. The initial relation/carrier and a richer admitted response
or seed might change this. This result does not describe absolute
nothingness before a mathematical relation has been declared.

Nor does a unique next partition pick one of its outcomes. Consider
the line 2--0--1--3, with current cells {0,1},{2},{3}. The graph
symmetry exchanging 0 with 1 and 2 with 3 preserves the entire
unlabeled relational state. Equation (3) splits the central cell
canonically into {0},{1}; the symmetry swaps those two children.
Any deterministic equivariant selector of a single child must
return a fixed child at this invariant input. Neither is fixed.
Thus the complete next cut is unique and symmetry respecting, while
a selected single outcome is impossible under the same symmetry.
This is the OMP-T3/RD5 symmetry obstruction applied to an explicitly
generated cut, not a new generic symmetry principle. A chance law
does not follow; refining both alternatives is not an observed
single outcome.

### Occurrence versus readiness

All the above statements define and classify the next *adequate*
recognition operation. With (F), holding at a nonzero residue is
inadequate as a repair; it remains possible not to carry out a repair.
A static relation may have the same nonzero residue indefinitely.
The map which holds and the map which applies F_A obey the same
underlying graph reciprocity and every implication of the form
"if a minimal adequate repair is performed, it equals F_A."
They disagree on occurrence. Also, requiring global adequacy as a
static condition selects pi_* directly and does not force the
intermediate history, as SRC-2b shows.

Therefore no static algebraic identity establishes actual physical
commitment. This is RD5.5's hold-versus-commit boundary, strengthened
here by demonstrating a fully determined new cut for which it still
applies. A physically derived instability/transition law ruling out
hold, or a different well-defined event target, remains necessary.
No fixed-step clock, scheduler, memory tape or new physical law is
introduced to conceal this gap.

## 7. SRC-6 — EMK negative-square orientation-lift witness

Use the earlier negative square A--B--D--C--A, with reciprocal signs
+,-,-,- (SH-G and R32). On the two-sheet orientation lift, a crossing
(v,q)->(w,s(v,w)q) is a permutation on each reciprocal edge matching.
The horizontal and vertical signed transports generate the degree-two
lifted cycle of eight states. Use the sum of their unsigned lifted
adjacencies as the persistent comparison relation M. Sign switching at
vertices is simply a permutation of the lifted roles; transport the
initial cut with it, so the entire refinement sequence is gauge
covariant by SRC-1. No gauge-dependent signed row sum is silently used.

If the cut initially distinguishes only A+ from the remaining seven
roles, the successive cut ranks are

    2 -> 3 -> 4 -> 5 (then stable).

The terminal cells are the distance classes from the marked starting
role on the eight-cycle, of sizes 1,2,2,2,1. At each round the residual
from the previous exposed layer marks its previously unresolved
neighbors. A radius class still contains both directions; the
reflection fixing A+ exchanges them, so completion cannot choose a
clockwise direction. The negative loop's return at A- is the opposite
distance-four singleton; this is a relation on the lift, not a metric
of physical space. The residual is zero on the unmarked one-cell
lift because every degree is two. All crossings themselves are
reversible; irreversible refinement is the new recognition operation,
not a change in the original transport law.

For fixed all-positive square signs, the lift instead has two disjoint
four-cycles. The same anchor produces terminal sizes 1,2,1,4 and ranks
2 -> 3 -> 4. Thus the generated cut can discriminate the native
negative and flat controls under the same readout rule, yet neither
sign alone selects physical time or a realized branch.

## 8. SRC-7 — Why this is more than linear memory completion

The exact linear MR-04 closure for one response A and initial observation
space W_pi0 is span of A^j W_pi0, all j>=0 (use A^T on rows; for
symmetric A the column expression agrees). SRC closes instead under
pointwise products as well; this may require strictly more distinctions.

For a concrete reciprocal weighted comparison on four roles take
u=(1,1,1,1)^T, t=(0,1,2,3)^T and A=u t^T + t u^T. Self-weights are
admitted in this algebraic witness. Starting from W_pi0=span(u),
A u=6u+4t; A t=14u+6t. Hence the full linear closure has dimension 2.
But the entries of A u are 6,10,14,18, all distinct. Equation (3)
immediately gives the four-singleton cut, whose algebra has dimension
4. No added action label is queried: distinguishing profiles plus
pointwise closure changes the recognition target. The calculation
does not claim a physical measurement automatically exposes a
polynomial function of unobserved data.

In general the final cell indicators are independent, so the
coarsest exact algebra needs rank |pi_*| scalar channels in the
declared linear matching representation. A smaller linear carrier may
be enough for a narrower future-response target; the algebraic
closure must not be passed off as universal minimum memory.

## 9. Conclusions and evidence boundary

- **Gate 1, generated next recognition cut:** closed under contract (F)
  on finite relational profiles, with explicit operation (4), exact
  zero-residue condition, covariance, nonlinear closure and endpoint
  confluence. No arbitrary choice of a single repair site is made.
- **Gate 2, irreversible recognition history:** closed in the
  explicitly defined cut-state dynamics. Strict order, noninjectivity
  (including an active-only witness), nonperiodicity, and a sharp
  obstruction/cost for complete finite reversible realization follow.
- **Both gates in the stronger physical sense remain open.** The
  source relation, current cut, matching carrier, adequacy target and
  decision to implement a repair are distinct inputs. Pure residue
  does not determine its future; symmetry may block a single outcome;
  no unconditional commitment/physical time law follows. Closure
  cannot be equated to thermodynamic dissipation or a physical arrow.
- Exact Python controls below independently verify finite examples
  and exhaustive finite cases; general proofs are written above.
  No archived replay, prior counts, experimental evidence, quantum
  measurement solution, or literature priority is claimed.

See [SOURCE_AUDIT](SOURCE_AUDIT.md) for the existing observer, physics
and recognition mathematics and their precise relation to these gates.
