# SH-1 — Signed seam history: exact recognition cost beyond one loop

25 December 2026. Mathematical development on an admitted reciprocal signed
cut graph. No metric, elapsed time, probability law, physical memory device,
or spacetime is primitive in this result.

## 1. Lineage and the question

[EMK Cut Topology](../../EMK_CUT_TOPOLOGY.md) and
[RST-1 / EMK-TOP-1](../recognition-seam-topology/README.md) already distinguish
sheet rotation from gluing, and prove that one sheet bit repairs a specified
orientation target. [R32.1–3](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd31/02-relational-response/NATIVE_RETAINED_LOOP_GAP_R32.md)
already proves the reciprocal minus-identity loop, area parity, and the
specified 1/64 versus 9/64 source-response control. [R17.8–9](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd31/02-relational-response/CUT_HISTORY_MEMORY_R17.md)
separates evaluated operators from literal histories.
[CHD-1](../native-cut-generated-history/THEOREM.md) treats coherent cut records,
not the reduced graph-word target studied here. The same-day internal
orientation audit (Note 15) recovered the one-square signed transport from
mixed binary effects and separated parity, integer winding, literal strings
and smooth geometric curvature.

The present extension concerns **many independent loops**, and distinguishes
three recognition targets: orientation, abelian winding, and the entire
reduced path. It proves a sharp finite-horizon auxiliary-alphabet bound,
constructively attainable with fixed reversible generator operations, without
an externally supplied word-length readout. It does not claim the
standard signed-graph, free-group or covering-space constructions as new.
The contribution is the explicit recognition cost and reversible bounded
completion for this declared EMK history target.

## 2. The cut-square witness and its limits (prior construction)

For binary inputs a,b,c,d let

    C = ab - ac - bd + c + d - cd.

Its mixed finite differences are m_AB=+1, m_AC=m_BD=m_CD=-1,
m_AD=m_BC=0, independent of the other inputs. With the nonzero differences as
reciprocal orientation links, the square A-B-D-C-A has product -1.
The two A-to-D routes have signs -1 and +1, so their signed difference has
absolute value 2. This is finite loop holonomy (or a cell mismatch if the
square is declared a cell), not a smooth curvature tensor. Reversing an edge
undoes the orientation change; traversing the negative loop twice restores it.
A smooth response family, pairing and suitable metric/connection need their
own hypotheses. In particular a flat local connection need not have trivial
global holonomy. The square by itself does not establish spacetime curvature,
a physical arrow, or a propagation law.

## 3. SH-1.1 — Exact orientation completion on a finite graph

Let G=(V,E) be a finite connected undirected graph (parallel edges and loop
edges may be distinguished by labels). Each oriented edge e has a reverse
e^-1 and a sign s(e)=s(e^-1) in {+1,-1}. A path is composed by concatenation
when endpoints match. Immediate e e^-1 cancellation defines reduced paths;
no faces or extra path identifications are imposed. A change of local
orientation frame g:V->{+1,-1} changes the edge sign to
g(v)s(e)g(u) on e:u->v. Along a path the intermediate factors cancel.

For a fixed initial vertex and orientation, the transport state is
(v,q), q the product of the signs on the path. If any closed path has
negative sign, both signs at every endpoint are reachable. Two histories
with the same (v,q) have exactly the same endpoint and sign for every
common admissible continuation; two with opposite q at the same v are
distinguished by the empty continuation. Thus exactly two classes per
endpoint are necessary and sufficient for all future orientation-sensitive
readings. If all loop signs are positive, only one is reachable per endpoint
from the fixed preparation; a spanning-tree frame makes every edge +1.
These statements follow by appending a negative loop at the base (conjugate
it by an access path if needed), and multiplying the continued signs.
Equivalently the two-sheet lift is connected iff a negative loop exists.
Every lifted edge has a lifted reverse. Any real score nondecreasing on
every allowed move is equal on both directions, hence constant on each
connected component. Nontrivial holonomy cannot force a monotone history
score. No stochastic sampling or time orientation is specified here.

## 4. SH-1.2 — Winding does not complete reduced history

Fix a base vertex and spanning tree T. Put b=|E|-|V|+1. The b oriented
non-tree edges define based fundamental loops a_1,...,a_b by going out
and back along T. Gauge the tree signs to +1, using the unique tree path.
Write epsilon_i for the sign of a_i. The gauge-invariant loop sign is

    chi(w) = product epsilon_i over the letters of w,
    chi(a_i^-1) = epsilon_i.

For clarity the history target is the reduced based loop, represented by
its freely reduced word in these b generators and their inverses. The
tree identifies no extra loop: in a given based path discard tree edges,
record the oriented non-tree letters and freely cancel inverse neighbors.
Conversely insert unique tree paths between successive non-tree edges and
at the two ends. Cancelling inverse neighbors in the original path agrees
with cancellation of the letters; stretches entirely in the tree reduce to
the unique tree route. These operations are inverses on reduced based
paths. Thus b is the cycle rank, and the loop group is free on these
generators. Word length below means generator length in this chosen basis,
not edge count, physical time, or a basis-independent cost.

Let k_i be the signed exponent total of a_i in w. Then

    chi(w) = product epsilon_i^(k_i mod 2).

Hence orientation factors through integer winding (the abelianization).
For b=1, k_1 identifies the whole reduced word. For b>=2, even complete
winding plus orientation plus generator length can be blind: the
commutator a_1 a_2 a_1^-1 a_2^-1 and its inverse are distinct reduced words
of length 4, each with all k_i=0 and chi=+1. Appending any shared continued
word preserves equality of their winding and sign, because those are
homomorphisms. This is order blindness after removal of all immediate
backtracks, not merely forgetting literal backtracking. Therefore a
winding register alone cannot restore all reduced histories in the
multi-loop graph. No claim is made for graphs whose faces impose further
relations among words.

## 5. SH-1.3 — Sharp recognition alphabet from signed reduced-word counts

Assume b>=1, and m of the b generator signs are negative, in the chosen
basis. Let d=2b, c=2(b-2m). For each n>=0 let T_n be the number of freely
reduced words of length n, and D_n their signed count (sum of chi).
Then

    T_0 = 1; T_n = d(d-1)^(n-1)  (n>=1),
    D_0 = 1; D_1 = c; D_2 = c^2-d,
    D_n = c D_(n-1) - (d-1)D_(n-2)  (n>=3).

Proof: after the first letter there are d-1 choices, proving T. For D,
append any letter, then subtract the forbidden inverse of the last.
The sum of all letter signs is c. A word followed by the inverse of its
last letter has the sign of the word with that last letter removed.
At n=2 there are d possible one-letter prefixes of the empty word;
at n>=3 each reduced prefix of length n-2 has d-1 allowed next letters.
This proves the signed recurrence without a real-root approximation.

Consequently the two sign-class sizes are (T_n+D_n)/2 and (T_n-D_n)/2.
If the length n and orientation are already read, the exact minimal
additional alphabet size for recovering *every* reduced word is

    M_n = (T_n + |D_n|)/2.

If no length is read but a horizon N is declared, define

    A_N = sum_(n=0)^N T_n,   S_N = sum_(n=0)^N D_n,
    B_N = (A_N + |S_N|)/2.

Then B_N is the sharp minimum number of auxiliary labels per sign,
uniform over both signs, for exact recovery of every reduced word of
length <=N. For either problem the largest fiber gives the lower bound
by pigeonhole; independently enumerate each sign fiber to attain it.
A fixed-length binary supplement requires ceil(log2(B_N)) bits, interpreted
as the least integer j with 2^j>=B_N (no logarithm is needed by the
certificate). There is no finite such alphabet for unlimited reduced
length, since A_N grows without bound. If b>=2 then B_N>=A_N/2 grows
exponentially in N. A known sign can save at most one bit relative to a
sign-blind worst-case catalogue; it cannot restore the missing sequence.

The counts are exact finite combinatorial census sizes, not physical
probabilities, entropy production, or a statement that nature samples
all words equally. For b=0 there is only the empty reduced based loop;
one label suffices.

## 6. SH-1.4 — Sharp reversible completion without a counter

The B_N bound is attainable even when each generator acts by a fixed
permutation on the same finite combined carrier

    E_N = {+1,-1} x {0,...,B_N-1}.

Its inverse operation is the inverse permutation. No length counter is
read or supplied to the update. Start at the encoding of the empty word.
For each generator a_i let the partial operation send the encoding of w
to the encoding of red(w a_i), whenever both words lie in the ball
|w|<=N. Choose any injective encoding within each sign fiber as in SH-1.3.
Right multiplication followed by free reduction is injective, with inverse
right multiplication by a_i^-1. The partial map sends each sign sigma
into sign sigma*epsilon_i. The two full fibers have equal size B_N,
so each fiberwise partial injection extends to a bijection by matching
unused inputs and outputs. Define the inverse generator to be the inverse
of this completed permutation. It agrees with every inverse partial
operation within the ball. Complete each generator separately. Induction
on the path of reduced words proves exact decoding for any sequence of
commands whose every reduced prefix stays in the ball, including repeated
cancellations and generator/inverse returns. The final encoded state alone
gives the reduced word; there is no extra length readout. In particular
every word of length <=N is reached correctly by its own reduced prefixes.
Beyond the ball the completion is unspecified as a faithful history
representation; a larger horizon needs more labels.

This is an exact *representation* of bounded reduced history, not a
derivation of a naturally present memory register. It differs from literal
string recording, where a backtrack is a new event and an append command
need not undo a previously appended letter. No autonomous irreversible
dynamics follows from an observer's inability to recover the word.

## 7. Concrete controls

For one negative loop (b=m=1), M_n=2 for n>=1, and B_N=N+1.
All reduced words are powers of one generator; the sign loses the direction
and even turns. For two loops, one negative (b=2,m=1), D_1=0, D_2=-4,
D_3=0, D_4=12. Thus at length four T_4=108 and M_4=60; from lengths
zero through four A_4=161, S_4=9, B_4=85: seven supplementary binary
digits suffice and six do not. Winding alone still fails on the commutator
pair. All-positive signs are a negative control: D_n=T_n and B_N=A_N;
orientation provides no information.

## 8. Evidence and scope ledger

- Existing: minus-square transport, seam-orientation repair, parity return,
  operator/history blindness, and the distinction of native versus metric
  curvature. R32 and RST/EMK-TOP remain untouched.
- New scoped extension: SH-1.1–4 as a connected signed-graph synthesis,
  the signed reduced-word recurrence and sharp two-fiber recognition cost
  with fixed permutation realization. Standard elementary graph/free-group
  facts and counting are explicitly credited; no literature-priority claim.
- Assumptions: reciprocal unit signs, admitted graph with no filled-face
  relations, fixed initial orientation, chosen spanning-tree generator
  catalogue, declared finite horizon for bounded completion. No object
  dynamics, time parameter or stochastic path selection is assumed.
- Not inferred: a physical arrow, universal memory growth, metric curvature,
  gravitational dynamics, physical clock, or a measured physical effect.
  Additional nonreciprocal or genuinely new retained channels may change
  the problem; identifying such a channel from cut dynamics alone remains open.

The independent exact-integer Python verifier illustrates the written proofs:
it enumerates reduced words, compares their counts with the recurrence,
constructs and tests the bounded permutations and their inverses, and checks
the negative square and commutator controls. These finite tests are not a
substitute for the all-rank proof and are not experimental validation.
