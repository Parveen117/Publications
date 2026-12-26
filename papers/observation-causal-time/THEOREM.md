# OCT — Observation, causal precedence and time from recognition residue

26 December 2026. Finite relational mathematics, following SRC-1–7
([frozen draft](https://github.com/Parveen117/Publications/tree/36465ba4b2eae09441ee04cf5b747c682bbf23fd/papers/seam-residue-generated-cut)).
No primitive elapsed time, clock phase, random event variable, auxiliary history
tape or selected chronological sequence is in the input. The distinction
between **logical occurrence in a complete recognition**, **physical event
occurrence**, **causal necessity of a recognition proof** and **physical
duration** is essential. Only the first and third, and a dimensionless
recognition-event clock, are derived below.

## 1. Native input and the observational question

Let V be a nonempty finite role carrier, A a real relational response
array on V, and pi0 the initial cut (a partition of V); all rational
certificates are exact. No positivity, symmetry or invertibility of A
is needed in the proof. SRC supplies the least adequate retained cut F(pi):
inside each old cell C, distinguish v,w when their entire intercell
response profiles differ,

    b_pi(v,D) = sum_{u in D} A(v,u),  D in pi,
    r_pi(v,D) = b_pi(v,D) - mean_{z in C} b_pi(z,D).

Thus F preserves old distinctions and adds exactly the distinctions
necessary to recognize A W_pi, where W_pi is the algebra of functions
constant on each cell. Differences of r and b within C are identical.
Write pi <= rho if rho refines pi.

For clarity, the inherited properties used are immediate: pi<=F(pi).
If pi<=rho, each pi cell is a union of rho cells, so equality of rho
responses implies equality of pi responses by summation. Consequently
F(pi)<=F(rho). In the finite partition lattice the iteration from
pi0 reaches the least fixed cut pi_* above pi0: every fixed cut above
pi0 bounds each iterate by monotonicity. Iteration here is an algebraic
construction of a least fixed point, not an assumption of physical
time. A strict step increases rank, so at most |V|-|pi0| such steps
are required.

The substantive input is SRC's fidelity/no-loss contract. We do not
derive it from the symbol zero, from a reversible seam, or from a
unitary quantum law. The proposed *atomic recognition event* is a
new unordered-pair distinction, **not** a measured quantum outcome,
detector click or one physical cut execution. This finer assertion
calculus will expose causal necessity which a rank-only history misses.

## 2. OCT-1 — A first distinction without a preselected observer role

Take the canonical one-cell partition pi0={V}; no role is marked.
Then r_pi0(v,V)=(A1)_v-mean(A1). The first adequate cut is precisely
the equality partition of the row-sum response A1. It is strict if
and only if A1 is nonconstant.

Proof: there is just one response coordinate. Equality of that
coordinate is unchanged by subtracting its common mean. If all
row sums agree, F(pi0)=pi0 and every later adequate closure starting
from pi0 is the same. If they differ, F(pi0) is uniquely forced by
fidelity, without choosing one role, direction or branch. A simultaneous
relabeling of A and its role carrier permutes the output cells by
the same relabeling. In particular a transitive automorphism group
forces constant row sums, hence no generated distinction from this
origin.

This answers a precise version of observer genesis: recognition
has a relational root whenever the raw response is internally
nonuniform. It does not show that nature must enact a measurement,
that all nontransitive graphs break the blindness, or that a symmetric
vacuum must generate its own perturbation. The one-cell origin is
canonical under all role permutations but is still a chosen domain
for this theorem. A nonzero residue on some *other* partition is
not sufficient to initiate an unmarked origin.

## 3. OCT-2 — The static rule of observation and its exact closure

Write D(pi) for the unordered pairs {v,w} in distinct cells of pi.
Then pi<=rho iff D(pi) is a subset of D(rho). Define
D0=D(pi0), E=D(pi_*) minus D0. The members of E are the possible new
assertions of this completion. For an event e in E form the family

    H_e = min_under_inclusion {
        D(rho) \ D0 : pi0 <= rho <= pi_*,
        e not in D(rho), e in D(F(rho))
    }.                                                 (OCT.1)

The slash denotes set difference. H_e is an antichain of minimal
witness prerequisite sets, not a fitted or externally chosen
causal graph. It is nonempty because e first appears in the finite
closure. Neither e itself nor a pair outside E occurs in a support.
These are antecedents admitted by actual cut states; a subset S of
E may record partial proven assertions without being the entirety
of the distinctions of any partition. Such partial S is a logical
proof state, not an intermediate physical observation cut.

Define Ready(S) = {e in E minus S : some H in H_e satisfies H subset S}.
An admissible strict proof has successive additions S -> S union {e}
for e in Ready(S), starting at the empty set. Equivalently, no
ordered schedule is needed to define the rule: it is the family of
static implications H => e, together with the initial facts D0.

**Exact correspondence at genuine cut states.** Let
S=D(rho) minus D0 for pi0<=rho<=pi_*. Then

    S union Ready(S) = D(F(rho)) minus D0.              (OCT.2)

If e is ready, its minimal support is the distinction set of a
witness cut sigma<=rho, with e in D(F(sigma)); by monotonicity
e is in D(F(rho)). Conversely if e is newly in D(F(rho)), rho
itself contributes a support in (OCT.1) containing a minimal one.
This proves equality, including when Ready is empty.

The least set L closed under all implications is E: repeatedly
adjoining all ready assertions yields the SRC cut sequence by OCT.2
and therefore E. Equivalently, every closed set S subset E contains
every full parallel closure by induction from the empty set, and
hence equals E. No particular temporal order is presupposed in this
least-model statement. Every finite strict proof is extendible to
E: if it stops at S != E, S is not implication-closed and has a ready
assertion. Each strict addition increases |S|, so all maximal strict
proofs complete in exactly |E| atomic assertions. No separate fairness
scheduler is needed for maximal strict finite proofs.

**Occurrence result and limitation.** In a complete (implication-closed)
recognition model each e in E is logically mandatory, not merely an
available operation. This is a static universal property. Logical
inclusion is not physical activation. If the only transition law is
"if an update is made, it must be adequate", holding forever and
committing to a strict completion both satisfy it, and differ on
occurrence whenever E is nonempty. Even imposing closure globally
can specify a timeless completed solution rather than a happening
that produced it. A physical law of realization (or an independently
justified reason for interpreting logical events as physical
occurrences) remains a separate hypothesis. We do not hide it in
the use of the words complete, observation or event.

## 4. OCT-3 — Counterfactual causal order, without a chosen chronology

For e in E, compute B_e as the least saturation under the same rules
but with e forbidden as a conclusion. All other rules keep their full
antecedents, so a support involving e cannot fire. For distinct e,f put

    e precedes f  iff  f not in B_e.                     (OCT.3)

Then e precedes f if and only if **every** complete strict atomic proof
recognizes e before f. Indeed, if a proof puts f before e, its prefix
is a valid blocked proof, whose assertions are included in B_e. In the
other direction, if f in B_e, a finite blocked proof reaches B_e
(and hence f), and can then be extended by OCT-2 to E. This proves
the equivalence. Thus (OCT.3) is a strict partial order: irreflexivity
is built in, and transitivity and absence of cycles follow from the
intersection of all complete strict proof orders. It is invariant
under permutations of roles, and requires no chosen representative
of those orders.

If e,f are separately ready at S, either may be added first. Both
remain enabled after adding the other (positive antecedents), and
the two additions end at the same S union {e,f}. This is *proof-event*
commutation, not commutation of arbitrary quantum instruments.
Incomparable events need not be simultaneously enabled; the full
causal rule is a directed family of alternative sufficient
prerequisite sets. The necessary order by itself can omit
disjunctive requirements (OCT-6 gives an exact native-cell counterexample).

## 5. OCT-4 — Logical depth, intrinsic count, sharp event-position intervals

Define d(e) as the first parallel closure layer containing e. With
empty-support maximum 0, it obeys

    d(e) = 1 + min_{H in H_e} max_{f in H} d(f).         (OCT.4)

For an event in layer k, some support is contained in the previous
layer's cumulative closure, and no support is contained in an earlier
one. This proves the equality including roots. Equivalently d is the
minimal height of a finite well-founded proof tree (height 1 for an
empty-support root); recursively choosing an attaining support uses
strictly smaller depths, and every tree of height h proves its root
by layer h. The well-founded definition disallows circular self-proof.
By OCT.2 d is exactly the new distinction's first SRC refinement
layer. If e precedes f, d(e)<d(f): a complete proof can list events
in nondecreasing depth, and permute events at equal depth arbitrarily
because their chosen supports come from previous layers. If d(e)
were >=d(f) some such proof would put f before e. The minimum number
of nonempty parallel batches, when only events ready before a batch
may be added, is max d (zero for E empty). The parallel construction
attains it; every other batch proof is included in the corresponding
parallel closure by induction.

Let R be the family of reachable prefix sets, defined by the proof
rule. It has the empty set and is accessible (delete the last
assertion in a proof of a nonempty set). It is closed under unions:
given reachable S,T, run a proof of T after S, skipping already-present
assertions. Each needed support is still present by monotonicity.
The resulting proof from S to S union T has exactly |T minus S|
edges. In particular S subset T are connected by a directed proof
of |T|-|S| edges, and every such proof has that length.

Consequently the state readout

    N(S)=|S|,  DeltaN(S,T)=|T|-|S|  for S subset T       (OCT.5)

is additive on admissible paths, finite, exact and independent of
the particular atomic proof history between those endpoints. It
needs no separate chronological tape, only the current retained
assertions. It is the unique origin-zero scalar with increment one
on every atomic proof edge: evaluate along any proof from the empty
set. Distances in the undirected proof graph are |S symmetric-
difference T|: each edge changes one assertion (lower bound), and
the two paths via S union T attain it. The metric is on recognition
assertions, not spacetime. This accessible union-closed family is a
finite antimatroid in the usual set-system terminology; the
argument here does not require a theorem about antimatroids.

For a particular e, define the possible sequential positions over
complete strict atomic proofs. They form exactly the integer interval

    lower(e) = 1 + min {|S| : S in R, e in Ready(S)},
    upper(e) = 1 + |B_e|.                               (OCT.6)

For the lower endpoint the minimum is over a nonempty finite set
and any eligible prefix extends to a complete proof after adding e.
For the upper endpoint every prefix before e is contained in B_e.
Conversely e is ready at B_e: otherwise B_e would be closed even
without the blocking, impossible by OCT-2 since e not in B_e.
Any proof to B_e followed by e attains the upper endpoint.

To see that all intermediate positions are achievable, connect
any two complete proofs by adjacent swaps. To match a target
proof's next event, move it left in the current proof until it
follows the common prefix. It was already ready after that prefix,
and remains ready after any additional assertions. At each adjacent
swap the other event remains enabled by monotonicity, and the
prefix after the two events is unchanged. Repeat to match the
entire target proof. The position of e changes by at most one per
swap, proving the interval assertion. No distribution on orders or
probabilities of positions is implied.

OCT.4 and OCT.5 are distinct clocks: depth measures minimum
dependency layers, count measures atomic proof progress. Both are
dimensionless and use the fixed assertion granularity. Replacing
atomic assertions with whole-cell repairs, splitting a proof into
different informational units, or observing only coarse cuts can
alter these counts. Strict logical progression excludes reversals
of the recognition record under fidelity, not reversibility of
the underlying physical relation.

## 6. OCT-5 — The physical-duration identifiability barrier

Causal order restricts comparisons, not elapsed physical duration.
For any strict order-preserving real clock t on a finite event poset,
g(t) for strictly increasing g is another with the same comparisons.
Even an origin and an endpoint do not fix intermediate durations:
on a chain a precedes b precedes c, take t(a)=0, t(c)=1 and
t(b)=1/3 or 2/3. Both obey strict order and additive duration by
differences, but have different internal interval ratios.

The same problem holds even when the whole proof-state graph and
its exact event count are given. For any strictly increasing
real function g on the attainable counts, assign duration to a
directed edge S->T by g(N(T))-g(N(S)); it is positive and sum along
a path is g(N(end))-g(N(start)), independent of route. For |E|>=2,
g(k)=k/|E| and g(k)=(k/|E|)^2 have identical total normalized
duration, yet different one-edge durations. No unit-rate premise
is implied by SRC or OCT. If all atomic events are **declared**
to have equal duration tau, then every path duration is
tau times DeltaN, and choosing the unit fixes the remaining scale;
equal physical duration is an additional empirical/dynamical
normalization, not a consequence of finiteness, additivity,
covariance or causal order.

Thus we obtain a well-defined notion of elapsed recognition count
and strict logical order without input time, but not seconds, a
physical frequency, continuous proper time, relativistic light
cones, a metric signature, or the quantum measurement rule. The
earlier R40/R41 native clock can supply a candidate periodic readout
only after its physical interaction/clock calibration is justified;
OCT itself needs no periodic tick record. All physical correspondence
gates remain open.

## 7. OCT-6 — Exact witnesses, including an unmarked relational root

### Five-role tree: disjunctive causation is more than a partial order

On roles 0,1,2,3,4 take unit reciprocal edges
04,14,23,34 and no others, no loops. Start from the one-cell cut.
Row sums are (1,1,1,2,3), so first cut is
{012|3|4}. The next cut is {01|2|3|4}, which is terminal.
The nine new pair assertions have depths 1 (seven events)
and 2 (02 and 12). For either depth-two event the exact min
prerequisites are

    H3 = {03,13,23,34},
    H4 = {04,14,24,34}.

Proof: inside the original triple the row profiles of roles 0 and
1 are identical; 2 differs from 0 and 1 by the response to role
3 versus role 4. A not-yet-separated pair 02 (or 12) can be exposed
in a refinement of the one-cell origin below the terminal cut only
if 3 and 4 are separated, as their contributions otherwise cancel.
To keep 0 and 2 together, the least cuts separating 3 and 4 put
one of these singled roles in its own cell and all other roles in
the other cell (the terminal cell 01 cannot be split). These two
cuts give precisely H3 and H4; any other eligible cut refines one
of the two. For either depth-two event only 34 is individually
mandatory. All seven roots have empty support. The set {34,02}
respects the necessary precedence poset but cannot be a reachable
prefix because neither H3 nor H4 is complete. Thus a poset alone
is strictly weaker than the causal prerequisite hypergraph.

The depth-two event 02 has earliest sequential position 5 (four
prerequisites) and latest 9 (all other eight assertions can precede
it, including 12). Event 34 has latest position 7 because blocking
it precludes both 02 and 12. The exact certificate counts 38,304
complete atomic proof orders; no order is selected. The count
clock has total nine, while minimum parallel depth is two. This
is a concrete, source-generated distinction between recognition
count and dependency depth, not a pair of physical times.

### EMK negative-square orientation lift

SRC-6 identifies the reciprocal negative-square lift with an
eight-cycle. The first unmarked cut has no residue: every row sum
is two, so OCT-1 returns no event. The nontrivial orientation
holonomy alone does not overcome this blindness. With SRC's
single distinguished anchor the three strict layers have cut ranks
2,3,4,5 (including the initial rank), and generate respectively
10,6,2 new pair assertions, total 18. The certificate constructs
all minimal antecedents from the actual lifted adjacency and
computes 92 mandatory ordered pairs. The count is independent of
orientation naming. This anchor is inherited input, not a
self-selected physical observer; the unmarked control is essential.

## 8. OCT-7 — A logical recognition cone from the response relation

The abstract causal order above is for assertions. There is also a
local **propagation bound** relative to the support of A. Let B be
the union of initially marked cells, so that V minus B is one
unmarked cell, with equal row sums c on V minus B (row sums inside
B need not agree). Define d_B(v) as the least length of a directed
path v->...->b in the support relation A(v,u)!=0, b in B; d_B=0 on
B and infinity if no path exists. The direction is response
dependency (v reads u), not an assumed physical direction of motion.

After k full parallel refinements all vertices with d_B(v)>k
are still in a common cut cell. In particular for such v,w no
distinction between them can have logical depth <=k.

**Proof.** At k=0 the claim is the unmarked cell contract. Suppose
all vertices outside the radius-k dependency ball belong to one
cell T. For v with d_B(v)>k+1, no response edge from v can enter
the radius-k ball: it would provide a path to B of length <=k+1.
Every cell other than T lies in that ball, so all its response
coordinates are zero. The response to T is the entire row sum c.
All such v have the same old cell T and same response profile,
so cannot split at the next cut. Induct. This also proves no
finite differentiation of two unreachable vertices.

**Sharp cone with nonnegative response.** If A is nonnegative,
every finite distance shell separates from all farther roles
exactly at its distance: at layer k>=1 any v at distance k has a
positive edge to some u at distance k-1. By induction those
distance-(k-1) cells are distinct from every farther role (at
k=1 they are initially marked cells). The response of v to the
cell of u is positive; that of any w with distance >k is zero
because the whole cell lies in that shell. Before layer k,
v and w are in the common outside-radius-(k-1) cell. They therefore
separate exactly at layer k. The argument also shows every
distance-k cell at layer k is contained in that shell: nearer
shells were already separated and retention never reunites them.
This is a finite dependency cone at unit *logical depth* only.
It uses no preassigned physical time or spatial metric, but does
use the support relation, marked set and equal unmarked response
sums. It is not a relativistic light cone or a prediction of c.

The sign restriction in the sharp part matters: for four roles
let B={0,1} be one marked cell, tail {2,3}, and the only nonzero
responses A(2,0)=1, A(2,1)=-1. All row sums vanish. Role 2 is
one dependency edge from B and role 3 is unreachable, yet their
response to B is zero in both cases and the initial cut is fixed.
The cone upper bound on information propagation remains valid,
but distance alone does not guarantee recognition. Signed
cancellation can conceal a potential route.

This connects the earlier negative-square lift witness to a
general local causal obstruction. The lift with positive
adjacency realizes the sharp cone; neither its topological
distance nor the derived recognition depth is physical proper
time. See the independent fresh cone certificate.

## 9. Scope and next gate

* Closed in the declared finite model: canonical root criterion,
  static compulsory logical recognition, exact SRC-to-proof
  translation, compulsory causal precedence, disjunctive causal
  dependencies, interval-valued logical event positions, route-
  independent recognition count, proof-state metric and a finite
  dependency cone.
* Open: actual physical event activation, symmetry breaking from
  a fully unmarked constant-response system, derivation of
  retention/adequacy from underlying physics, quantum single-outcome
  selection, physical rate/units and continuum spacetime.
* No primitive elapsed time, auxiliary chronology or external
  event selector has been added. The input relation, initial
  cut, retained adequacy and atomic assertion convention are
  substantive choices. A complete logical event model is a
  constraint, not proof of a physical realization.

The next gate is to derive a *physical* activation/retention
contract from independently admitted native interaction and
compare two genuinely different internal clocks against the same
response, without stipulating unit-duration recognition steps.
See [SOURCE_AUDIT.md](SOURCE_AUDIT.md) and [CERTIFICATE.md](CERTIFICATE.md).
