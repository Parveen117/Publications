# Safe adaptive measurement for a target on an uncertain preparation

**Exploratory research note — 7 December 2026.** Status: written finite
derivation and explicit separating examples. No numerical certificate,
independent proof review, physical instrument or empirical result is claimed.
This note develops the multi-candidate question left open after U15 in
[ADMISSIBLE_CONTINUATION.md](ADMISSIBLE_CONTINUATION.md). It is not part of the
v0.4 manuscript or a publication edition.

## In ordinary language

Imagine three sealed boxes that look identical. A test might distinguish
boxes 1 and 2 but have no justified result for box 3. While box 3 is still
possible, that test is not safe to run. A first safe test may exclude box 3; only
then can the second test be used. The rule below finds such a branching plan,
or explains why the declared tests cannot guarantee an answer. It also warns
when a test makes two different original answers permanently look identical.

## The operational question

An initial readout may leave several possible preparations. We want to learn a
*declared target* about the original preparation, while each available probe
may change the current state. A probe is allowed at a step only if it is
defined for **every** candidate still consistent with the readings. We cannot
use an unperformed probe's availability as a free observation.

Let `X` be a nonempty finite presented state set, `c:X -> A` an exact readout,
and `(T_i:E_i -> X)_{i in I}` a finite family of partial deterministic probe
transitions. Their domains, transitions and readouts are supplied model data,
not physical laws derived from the word "cut". Fix an initial candidate set
`H subset X` within one observed `c`-fibre, and a target `g:H -> V`. Examples
of targets are an initial preparation label or a predeclared property of it.
An adaptive policy chooses the next probe from the previous probe labels and
actual readouts. It must terminate with the correct `g(h)` for every `h in H`.

Track the surviving *origin and current state together*:

`B = {(h,s_h): h is still possible and s_h is its current state}`.

Initially `B_0={(h,h):h in H}`. All members of a reachable `B` share the
currently observed value of `c(s_h)`. One origin has at most one current state
because the declared transitions are deterministic. An action `i` is safe at
`B` exactly when every `s_h` belongs to `E_i`. After it is applied and the
new readout `a` is observed, the nonempty successor is

`B[i,a] = {(h,T_i(s_h)) : (h,s_h) in B, c(T_i(s_h))=a}`.

Keeping `h` is essential when an intervention merges two current states:
the target is about the original preparation. We do not silently reset the
system or replace `g(h)` with a property of the post-probe state.

## AM-1 — Exact safe adaptive planning rule

Call `B` terminal when `g(h)` is the same for all `(h,s_h)` in `B`. Let `R`
be the finite set of beliefs reachable from `B_0` using safe actions and
observed branches. Define layers over `R` by

`W_0 = {B in R : B is terminal}`,

`W_(k+1) = W_k union {B in R : some action i is safe at B and every nonempty B[i,a] belongs to W_k}`.

**Result.** `B` belongs to `W_k` if and only if a safe adaptive policy can
report the correct target within at most `k` further probes for every origin
in `B`. Thus `B_0` admits a guaranteed finite protocol exactly when it
belongs to the stabilized set `W_*`. The first layer containing `B` is its
minimum worst-case probe count. Record an action witnessing each newly won
belief and branch on the next *actual* readout to obtain a protocol tree.

**Proof.** At depth zero, the same observed history is compatible with every
member of `B`, so a correct answer without another probe exists exactly when
their targets agree. For the induction step, the first action of a safe policy
must be enabled at every current candidate. Each possible observed output
leaves precisely `B[i,a]`, and the continuation on that branch must succeed
within `k` steps. Conversely, an action satisfying the displayed condition
followed by each branch's `k`-step policy is a safe `(k+1)`-step policy.
This proves the statement by induction. There are finitely many beliefs:
each origin is absent or paired with one of `|X|` current states, giving at
most `(|X|+1)^|H|` possibilities. The increasing layers therefore stabilize
after at most `|R|` strict rounds. A policy guaranteed to terminate for every
origin has finitely many origin paths and hence a finite maximum depth, so
nonmembership in `W_*` rules out every such policy. □

For a winning nonterminal belief, the minimum depth can equivalently be read
from its layer or from

`D(B) = 1 + min_(i safe at B) max_(a:B[i,a] nonempty) D(B[i,a])`,

using only actions whose branches are winning. For a losing belief set
`D(B)=infinity`. This counts probe applications, not duration, energy or
entropy. It permits no free domain query.

**Tool use.** Given a finite calibrated model, the rule returns either a
next safe probe with a complete branch plan, or `UNRESOLVED` under the declared
catalogue. It chooses a target-relevant experiment; it does not demand that
the entire hidden state be reconstructed when a coarser target suffices.

## AM-2 — Pairwise tests do not guarantee a safe global plan

Let the initial candidates be `p0,p1,p2` with common readout zero, and let
`u` have readout one. Three probes have these exact domains and transitions:

| Probe | Domain | Transitions |
| --- | --- | --- |
| `A01` | `{p0,p1}` | `p0 -> p0`, `p1 -> u` |
| `A12` | `{p1,p2}` | `p1 -> p1`, `p2 -> u` |
| `A02` | `{p0,p2}` | `p0 -> p0`, `p2 -> u` |

Set `g(pj)=j`. Each pair has a one-probe safe distinction. Yet none of the
three probes is defined on *all* three candidates, so `B_0` is outside
`W_*`. Picking a pairwise witness would apply an undefined intervention to
the third possible preparation. This is a concrete multi-candidate obstruction
to treating U15's pair search as a global measurement protocol.

Adaptivity can also make a safe plan possible when no single fixed probe word
works for every initial candidate. Take initial `p0,p1,p2` with readout zero;
new states `v,w` also read zero and `u` reads one. Let `A` be defined only
on the three initial states and send `p0 -> u`, `p1 -> v`, `p2 -> w`. Let `B`
be defined only on `{v,w}` and send `v -> v`, `w -> u`. First apply `A`.
Readout one identifies `p0` and stops. Readout zero leaves `{p1,p2}`,
where `B` is safe and distinguishes them. The worst-case depth is two.
The fixed word `A,B` is undefined on `p0`, while `A` alone does not separate
`p1` and `p2`. The branch rule licenses `B` only after the readout removes
`p0` from the belief.

## AM-3 — An irreversible-merger alarm and an abstention certificate

If a reachable belief contains `(h,s)` and `(h',s)` with `g(h) != g(h')`,
no safe future policy can recover the target. Both origins now have the same
current state and observed history. Every deterministic future probe gives
the same successor and readout for them, by induction; an adaptive policy
therefore takes the same branch and cannot produce two correct target labels.

For example, two initially indistinguishable states `p,q` have different
targets. A safe probe `M` maps both to a common state `r`, with readout zero.
A different safe probe `D` maps `p` to a zero-readout state and `q` to a
one-readout state. `D` identifies the target in one step; `M` irreversibly
loses it. A planner must reject `M` even if `M` is perfectly admissible.

More generally, the complement `R \ W_*` is an exact finite-model abstention
certificate: each belief in it has a mixed target, and for every safe action
there is at least one nonempty successor still in the complement. Otherwise
that belief would enter the next winning layer. An adversarially possible
readout branch can therefore keep a guaranteed protocol from terminating.
This is a scoped worst-case statement, not a prediction that a particular
laboratory run will always choose that branch.

## AM-4 — Conditional quantum instrument merger

There is a direct, **conditional** quantum counterpart to AM-3. Let two
candidate preparations `rho_0,rho_1` have different declared target labels.
For a discrete outcome or positive-probability event `y` of a supplied
quantum instrument `I_y`, suppose both
probabilities `p_j=Tr I_y(rho_j)` are positive and their normalized
post-outcome states coincide:

`I_y(rho_0)/p_0 = I_y(rho_1)/p_1`.

After observing `y`, both original targets remain possible. Any subsequent
experiment performed on **this same output system** with the same controls
has the same conditional outcome statistics for the two candidates, including
an adaptive sequence of further instruments. Thus this branch cannot
guarantee exact recovery of the original target from that system alone.

**Proof.** The two conditional density operators are equal. Each next
instrument applies the same maps to equal states, giving equal conditional
outcome probabilities and equal normalized states on every common nonzero
branch. Induction applies to a protocol chosen from the observed history.
The first outcome `y` cannot eliminate either candidate because both `p_j`
are positive. □

Different values of `p_0,p_1` give statistical evidence about the origin,
but one occurrence of `y` does not certify which origin occurred. An
unmeasured environment retaining the origin, additional copies, or a
different preparation contract can change the task. This is standard
instrument reasoning, not a new quantum collapse law; see Ozawa's primary
[instrument account](https://arxiv.org/abs/quant-ph/0107090).

## AM-5 — The existing Gaussian pointer is informative, not exact in one shot

In this repository's [RPM-1 relational pointer model](../native-relational-pointer-measurement/THEOREM.md),
the normalized Gaussian pointer has width `sigma>0`. Its outcome density for
any normalized physical state is

`p_psi(x) = integral |phi_sigma(x-kappa lambda)|^2 dmu_psi(lambda)`.

Because the Gaussian is strictly positive at every finite argument and
`mu_psi` is a probability measure, `p_psi(x)>0` for every real `x`. Any two
such single-pointer outcome laws have the same null sets. In particular,
no disjoint outcome regions can identify two preparations with zero error
from **one** pointer value. The same conclusion holds for any fixed finite
number of independent repetitions of this Gaussian pointer protocol on
fresh, identically prepared copies: both product densities remain strictly
positive everywhere. This is an exact overlap statement, not a claim that
their distributions are equal. RPM-1's nonzero mean contrast and statistical
discrimination bound remain valid.

**Proof.** The integral of a strictly positive measurable function against
a probability measure is strictly positive. Positivity of each density
implies mutual absolute continuity with Lebesgue measure, and finite
products preserve it. A zero-error decision region would need probability
one under one candidate and zero under the other, contradicting mutual
absolute continuity. □

This is a useful **stopping test**: a zero-error finite decision tree from
AM-1 cannot simply be assigned to RPM-1's noisy Gaussian readout. A
statistical extension must state an acceptable error probability, sample
budget and disturbance model. No new physical prediction follows from this
overlap proof alone.

## How to use this in a physical measurement study

1. Declare candidate preparations, the target to be learned, and actual
   instrument readouts. Include state disturbance in every probe transition.
2. Calibrate the domain and output model independently. If availability
   itself is measured, model that interaction as an explicit permitted probe.
3. Compute the winning layers *before* collecting the target run. Execute
   only a probe safe for all remaining candidates, then update the belief
   from the raw readout. Retain origin tags and the full transcript.
4. Treat `UNRESOLVED` or a merger alarm as a request for a justified new
   instrument or preparation, not as a numerical value for the target.

The finite exact planner does not include noise, stochastic dynamics,
unknown model coverage, quantum back-action outside the supplied transitions,
Born frequencies or a spacetime/energy cost. AM-4 and AM-5 expose two
standard quantum-instrument boundaries without making the finite planner a
physical quantum model. A real quantum or optical adapter needs a calibrated
instrument, explicit error target and held-out discrimination test. These
results should not be described as a universal solution of the measurement
problem.

## Lineage and status of novelty

Adaptive distinguishing experiments and partial finite-state machines are
established research subjects. In particular, Yenigun, Evtushenko, Kushik
and Lopez (2018), [*The effect of partiality and adaptivity on the complexity
of FSM state identification problems*](https://doi.org/10.15514/ISPRAS-2018-30(1)-1),
and the primary accepted paper [*Incomplete adaptive distinguishing sequences
for non-deterministic FSMs*](https://eprints.whiterose.ac.uk/id/eprint/200869/1/Adaptive_Distinguishing_Set_of_NFSMs_accepted.pdf)
already study adaptive experiments with partial domains. The fixed-point
method is not claimed as a globally new automata algorithm. The result added
**within this programme** is an explicit target-relative, origin-preserving
and no-free-availability contract that extends U15 from pairs to a whole
candidate set, with examples of safe branching, global failure and
irreversible target merger. AM-4 uses standard instrument state-update
reasoning, and AM-5 is a consequence of RPM-1's Gaussian density. Their
physical usefulness and any broader novelty remain open to source comparison
and experiment.
