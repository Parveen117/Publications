# GPIC-1 — Generative physics from invariant change: elementary modes and phase-selected interaction algebra

30 December 2026. Independent mathematical direction from the TVSP/USFC
representation route. Publications base fe7fd904a964be308641d2752cb1bcdb9eb5469c.

## 0. Target and exact boundary

Start with the admitted positive finite response fibre and SGC's intrinsic
change generator. Do not assume any physical force, spacetime metric,
physical clock, gauge group or numerical coupling. Derive elementary
change modes, and determine what closed symmetry algebra is generated
when specified elementary operations can be composed. The primary
question is which information selects the algebra of possible continuations,
not whether known equations can be reprinted in a common compass.

This packet is an all-finite-dimension written mathematical development on
the stated domain. Its conclusions are not an all-infinite-depth result or
a complete theory of nature. Singular value decomposition, commutator
algebra, frame transport, graph phase rephasing and finite-dimensional
Lie algebra are established mathematical tools. We reuse the native
calculus, not a new foundational arithmetic or operator engine.

### Source contract

- [SGC](../layered-shunya/GENERATOR_CLOSURE.md), especially SGC-1:
  dimensionless affine seam, self-adjoint involutive cut, relative
  anti-dagger generator, stationarity and its exponential integration.
- [RCD](../relational-cut-dynamics/THEOREM.md), T1–T6:
  complementary-memory-weighted cut interactions, exact collective
  generator and energy balances, and non-identifiability of weights.
- [U27–U29](../uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md):
  inherited cut grading, admissible anti-dagger steps, interactions
  and observer completion.
- [CRC-1](../native-cut-record-completeness/THEOREM.md):
  target-dependent future-operation recognition and source information.
- [H201](../native-interaction-sector-selector-gap/THEOREM.md):
  physical cut traces and marked spin do not by themselves select
  Einstein-vacuum versus electrovac development.
- [NT](../native-thermodynamic-curvature/THEOREM.md):
  native quarter-turn, response connection, and descent vs compression.

The real/complex coefficient representation is part of the admitted
acquired response fibre; we do not take a physical Hilbert space or
quantum Born law as primitive. The complex case uses the inherited
completed cut-scalar arithmetic represented over C. Every dagger,
matrix, spectral, and Lie-algebra formula below is in a positive
orthonormal comparison frame. Under frame changes the cut, generators
and their relations are transported together.

## GPIC-T1. Elementary invariant change is a complementary two-mode rotation

Let J=J†, J²=I on a finite positive fibre V. The ranks of the plus and
minus eigenspaces are p,q. Let G=(D_s J)J, with D_s G=0 for the
declared SGC stationary action. At an anchor s=0 choose the
parallel positive frame in which J0=diag(I_p,-I_q). The derivative
of J²=I yields G†=-G and J0 G J0=-G. Thus, necessarily,

    G = [[0,-A†],[A,0]],    A: V_+ -> V_-.

The admissible stable frame transformations of the anchored cut
have block form U_+ direct_sum U_- (orthogonal in the real case,
unitary in the complex one), and carry A to U_- A U_+†.
Singular value decomposition gives orthonormal vectors u_k in
V_+, v_k in V_- and rates sigma_k>0 for k=1,...,r=rank A such that

    A u_k = sigma_k v_k,     A† v_k = sigma_k u_k.

On span(u_k,v_k), J0=diag(1,-1) and
G=sigma_k R, R=[[0,-1],[1,0]], exactly the native quarter-turn.
All unmatched directions lie in ker G and retain their assigned
cut sign. Therefore

    G ~ direct_sum_(k=1)^r sigma_k R  direct_sum  0_(p+q-2r).
    rank G=2r,  spec(G)={+i sigma_k,-i sigma_k}_k plus zeros.

The data p,q and the multiset of positive sigma_k classify the
anchored pair (J0,G) up to the specified positive frame equivalence.
They are invariant along the stationary seam in its common parallel
frame. Conversely any such multiset with r<=min(p,q) and any
positive ranks can be realized by choosing that rectangular A.
This is a complete elementary-mode classification on this domain;
zero modes of this G need not be inert under other admitted
generators.

Proof: G has zero same-sign blocks by anticommutation, and the
cross blocks are negative adjoints by G†=-G. Apply the singular
value decomposition of A (diagonalize A†A, map each positive
eigenvector by A/sigma, complete orthonormal kernel bases).
In the resulting basis the displayed blocks follow, with unchanged
anchor signs. Squaring G gives diag(-A†A,-AA†), so the positive
singular values and ranks are invariants of every cut-preserving
frame change. The construction proves sufficiency. Along the
stationary seam use SGC's G constant and

    J(s)=exp(sG) J0 = exp(sG/2) J0 exp(-sG/2).

Differentiation gives J'=GJ and preserves J²=I and self-adjointness.
The two forms agree because J0 anticommutes with G.
In each elementary plane J has cos(s sigma), sin(s sigma)
components. For every integer k>=1,

    tr((-G²)^k)=2 sum_(ell=1)^r sigma_ell^(2k).

These are change-spectrum readouts, not a mass or energy law.
An affine change of seam scale rescales all sigma together, so
a physical clock would require an independent calibration. A
choice of source action and admitted initial data remains essential.

## GPIC-T2. How to compose stationary changes without leaving SGC

A naive product of fixed odd generators in a single laboratory
frame is not automatically an admissible stationary cut path:
oddness must be checked relative to the currently represented cut.
Use the retained comparison-frame record U instead. At the anchor
choose any admitted anti-dagger X with J0 X J0=-X. An elementary
segment is

    U(s)=U0 exp(sX),
    J(s)=U(s) J0 U(s)†.

Its relative generator is exactly G=2 U(s) X U(s)†=2 U0 X U0†,
constant during that segment. Indeed J'=U[X,J0]U† and J0 X J0=-X.
Therefore every segment is an SGC stationary change with the
factor of two fixed by the relative-reflection convention.
Concatenating such segments in the retained frame gives ordered
words in these anchor-relative transformations. Each segment
individually satisfies SGC. Changing which X is used at the seam
between segments is a declared reversible protocol; a global
stationary smoothing or an actual physical interaction that selects
the new X is not inferred from it.

For two anti-dagger odd X,Y the ordered loop word satisfies

    exp(eps X) exp(eps Y) exp(-eps X) exp(-eps Y)
       = I+eps²[X,Y]+O(eps³).

Expansion of the converging finite-dimensional exponential
series proves the formula. Since conjugation by J0 is an algebra
automorphism and both X,Y are odd, [X,Y] is even. It commutes
with J0. Therefore the resulting change in the anchor cut begins
at order eps³ or higher, while the retained frame already changes
at order eps² whenever the commutator is nonzero. This is the
mechanism of interaction-induced hidden return: two elementary
changes can create a generator of a type not present in either
elementary direction.

The norm-preserving anti-dagger property survives brackets,
so the real Lie algebra generated by the input directions
classifies the infinitesimal closure of the reversible words.
For clarity, the group claim is about the norm-closed generated
subgroup: the usual product and commutator limits produce
exp(t(X+Y)) and exp(t[X,Y]) from reversible pulses. This is not
a claim that every Lie word is an original stationary generator
relative to every cut, or that physical sources can execute
arbitrarily short independent pulses. A retained frame ledger
is required for this composition model.

## GPIC-T3. Conditional interaction algebra selected by the loop phase

Choose a finite anchored complex normalized fibre with a retained
orthonormal basis adapted to J0. This is an explicit subfamily,
not a deduction that the basis or interactions are universally
selected by Śūnya. Represent a rank-one elementary paired
direction on opposite-sign basis lines i,j by

    X_ij(z)=z E_ij - conjugate(z) E_ji,     z!=0.

This is an anti-dagger traceless odd generator. Reorienting the
edge changes its description X_ji(conjugate(z))=-X_ij(z);
the sign is irrelevant to the real span and a reversible pulse
allows either sign. An admitted family consists of independently
selectable such directions. Its undirected **carrier graph**
has those basis lines as vertices, one edge for each selected
direction; parallel edges of distinct phase are permitted.
This graph concerns one anchored cut's eigenlines, not RCD's
graph of interacting entire cuts. Edges are opposite-sign, so
the graph is bipartite. It contains no prescribed physical
spatial adjacency. Nonzero magnitudes are immaterial to real
Lie-span classification because scalar multiples are available;
they remain essential for physically calibrated rates.

Let C be one connected component, n=|C|. Relative edge phases
are defined up to real sign by z/|z| (in the orientation i->j);
on the reverse orientation use conjugate phase, again modulo
sign. A directed closed cycle has the product of these phases
well-defined modulo +/-1, including two edges on the same pair.
A basis rephase D=diag(d_i), |d_i|=1, sends
X_ij(z) to X_ij(d_i z conjugate(d_j)); every loop product is
invariant under this operation. Call a component **real-phase
balanced** if all those products belong to {+1,-1}; this is
weaker than requiring all loops have phase +1.

**Theorem.** The real Lie algebra of the admitted directions,
up to an anchored diagonal unitary frame change, is precisely

    n=1:                 0 (no edges);
    n>=2, balanced:      so(n);
    n>=2, unbalanced:    su(n).

The full graph gives the direct sum of these component algebras.
In particular a central u(1) identity phase is not generated by
these traceless directions; so(2) is a one-dimensional rotation
algebra (abstractly isomorphic to u(1)), not a derivation of
physical electromagnetic charge. The result classifies this
elementary-direction model, not all possible rank-one or
nonorthogonal families.

**Proof, part A: rephasing and tree commutators.** In a connected
component choose a spanning tree. Starting at any root choose
each child's phase to make its connecting tree edge real
positive. This is an anchored diagonal frame change. Every
additional edge then has phase equal modulo sign to the phase
of the associated fundamental cycle. Thus all edges are real
in this frame iff all cycles are real modulo sign: necessity
also follows from gauge invariance. Real positive factors may
be divided out in the mathematical Lie span.

For distinct i,j,k direct multiplication of matrix units gives

    [X_ij(z), X_jk(w)]=X_ik(zw).

Along tree paths this generates X_ij(1)=E_ij-E_ji for every
distinct pair (orientation signs only change real multiples).
These matrices span the entire real skew-symmetric algebra
so(n). If all edge coefficients are real the generated algebra
cannot leave so(n), proving the balanced branch.

**Proof, part B: one nonreal cycle.** If some edge z=a+ib is
nonreal in the tree frame, b!=0. Because X_ij(1) is already
generated, subtract a X_ij(1) and divide by b to obtain
Y_ij=X_ij(i)=i(E_ij+E_ji). Then

    [X_ij(1),Y_ij]=2i(E_ii-E_jj).

For n>=3, commute Y_ij with real X_ki(1) on an adjacent
distinct vertex k to obtain Y_kj. Similarly
[Y_kj,X_jell(1)]=Y_kell for distinct k,j,ell.
All Y pairs follow: first get every pair containing j, then
all other pairs. For n=2 the initial Y is already the only such
pair. Cheaper signs may differ with orientation; real span is
unchanged. Taking brackets [X_ab(1),Y_ab] yields all imaginary
traceless diagonal matrices. The real X's, imaginary symmetric
Y's and imaginary traceless diagonals are a real basis of
su(n); and every original generator was already in su(n).
The unbalanced branch is proved.

Generators on different graph components are supported on
disjoint coordinate blocks, so commute and cannot produce
cross-component blocks. This proves direct sum. The finite
norm-closed generated subgroups are, in these rephased frames,
SO(n) or SU(n) respectively: finite-dimensional exponential
product/commutator limits put the exponentials of the generated
Lie algebra in the closure; the connected indicated group is
generated by these exponentials (and all input transformations
already lie in it). No claim about exact finite pulse synthesis
or bounds on the pulse cost is made.

## GPIC-T4. Exact classification of complementary return channels

Within a connected component write its anchor sign ranks p,q
(p+q=n). The anchor conjugation theta(X)=J0 X J0 is a Lie
algebra involution. The generated algebra is theta-stable:
each input is odd and the parity of a bracket is the product
of its operands. In the tree-phase frame the exact even/odd
subspaces are:

    balanced so(n):
      even = so(p) direct_sum so(q)
      odd  = [[0,-A^T],[A,0]],  A real q-by-p;
      real dimensions: p(p-1)/2+q(q-1)/2, and pq.

    unbalanced su(n):
      even = {diag(B,C): B†=-B, C†=-C, tr B+tr C=0}
      odd  = [[0,-A†],[A,0]],  A complex q-by-p;
      real dimensions: p²+q²-1, and 2pq.

This follows directly from the identified full algebras and
commutation/anticommutation with diag(I_p,-I_q).
For a nontrivial connected component p,q>=1; the isolated vertex
has the zero algebra and is treated separately. Odd generators
change the anchored cut to first order; even generators leave
the anchored cut exactly unchanged under conjugation. The
dimension of the cut orbit at the anchor is exactly the odd
dimension, because the derivative of the action is X↦[X,J0],
its kernel is the even subalgebra and the derivative is injective
on odd X. The even dimension counts continuous frame directions
the anchor cut reading fails to distinguish. This is not a count
of extra observable particles.

**Even return is not necessarily redundant.** Take a generated
even anti-dagger B that fails to commute with an admitted odd
X. The frames U=I and U'=exp(t B) produce the same anchor cut
for every t, because B commutes with J0, but the first derivative
after the same right-frame elementary pulse is

    [X,J0]  versus  U'[X,J0]U'†.

Their t derivative at zero is 2[B,X]J0!=0. Consequently for
some arbitrarily small nonzero t the continuations differ,
and CRC-1 says the cut-only reading is not autonomous for this
declared future-pulse protocol. If future probes identify those
frames as equivalent, a different target can quotient them;
there is no claim that gauge redundancy is observable absent
a reference operation. Thus the ordered reference/phase ledger,
not simply the value J0, selects the operational memory.

A concrete exact instance is the unbalanced n=2 pair:
X=X_12(1), Y=X_12(i), B=i diag(1,-1), within su(2).
At t=pi/4, exp(tB) conjugates X to Y. The anchor J0=diag(1,-1)
is unchanged, but the next pulse gives distinct derivatives.
This is a mathematically realized complementary return channel,
not an inference of a physical SU(2) force.

## GPIC-T5. Same elementary change spectrum, different generated laws

Consider n=4 and J0=diag(1,-1,1,-1). Use the four carrier edges
12,23,34,14 (a bipartite four-cycle). All magnitudes are one.

    family A: X_12(1), X_23(1), X_34(1), X_14(1)
    family B: X_12(1), X_23(1), X_34(1), X_14(i).

For each individual elementary operation in either family the
nonzero eigenvalues of X are +i,-i, the remaining two are zero;
its SGC relative generator 2X has rates 2 and the two
unmatched directions. All individual cut ranks, magnitudes and
change-spectrum trace invariants match. The graph and cut signs
also match. Yet family A generates so(4), real dimension 6;
family B generates su(4), real dimension 15, because one cycle
is nonreal.

The difference is not hidden in a numerical tolerance. The
path 1->2->3 generates X_13(1), whereas the 1->4->3 path
in family B gives X_13(i) up to a real sign. Their bracket
is nonzero imaginary diagonal; in family A these two paths
produce only the same real direction up to sign. Thus a
relative phase in the composition of elementary changes can
select the generated symmetry algebra while every individual
change spectrum is unchanged. Native spectral blindness and
source-faithful ordered memory have an exact structural
manifestation in this model.

Further examples follow without fitting a force name:

| Declared minimal carrier | Balanced phase closure | Unbalanced phase closure |
|---|---|---|
| Two lines with multiple phase-selectable directions | so(2), dim 1 | su(2), dim 3 |
| Three connected lines (unbalance needs parallel channels in a bipartite graph of this size) | so(3), dim 3 | su(3), dim 8 |
| Four lines with a bipartite four-cycle | so(4), dim 6 | su(4), dim 15 |
| Connected n-line carrier with suitable cycles | so(n), n(n-1)/2 | su(n), n²-1 |

For a simple tree there is no phase obstruction and only the
balanced branch occurs. Unbalance requires at least a closed
loop of distinct independently selectable edges (including a
parallel-edge 2-cycle). n is not asserted to be selected by
the mathematics; neither are loop phases universally selected.
Finite rates rescale the allowed pulse durations, even though
nonzero real factors do not change the Lie algebra.

## GPIC-T6. What the result means for generative physics

The order of inference has changed. The former TVSP and paired
field representations start with physical variables and their
admitted evolution. This packet instead classifies elementary
change, its composition and the exact symmetry algebra selected
by a phase distinction within a specified retained-source family.
Group names arise as generated algebra types, not because they
were taken as candidate forces to be fitted. The split into
odd and even channels comes from the anchor cut and the closure.

There are sharp limitations. No specific graph, relative phase,
rank p,q, coefficient field, collection of independent pulses,
or scale is derived from the uncut ground alone. The symmetry
algebra is a global finite-frame transform algebra, not a local
gauge field on a derived spacetime and not a particle multiplet.
Its su(2) and su(3) cases do not establish electroweak or strong
interactions, their representations, gauge couplings or chirality.
The trace of G² is not established as physical mass; SGC itself
has no physical clock. RCD's declared response weights and
hidden-response dynamics show why pulse control, conservation
and physical selection require distinct source information.
H201's physical inverse-data obstruction is not closed by this
finite graph classification.

The strongest next research target is to derive, or falsify,
a source selection rule for the carrier graph and cycle phase
from an actual interaction law using RCD and native curvature,
rather than assigning phases because a preferred group results.
A proposal must determine the independent directions and
phase comparisons before computing the generated group, and
then match force-specific observables with calibration and
constraints. If the source selects a balanced phase class,
the theorem closes that branch; if it enforces nonreal loop
phase, it selects the alternative algebra within its domain.
If it selects neither, the nonselection is retained rather than
declaring unification.

## Review ledger

Closed on the declared finite positive anchored domain:
elementary complementary mode classification; stationary
segment composition with correctly transported reference;
commutator return parity; exact real-vs-complex phase-cycle
Lie algebra classification for the specified independent
rank-one directions; even/odd hidden record dimensions;
an equal-spectrum/different-closure witness.

Additional inputs declared explicitly: finite positive acquired
fibre, comparison frame and stationary action (SGC);
a complex orthonormal adapted basis, independently selectable
reversible elementary directions on a bipartite carrier graph
and their phase data (T2–T5). The classification does not
derive these from scalar zero, nor identify the generated
algebra with a physical local force.

Open: actual source selection of mode multiplicity, graph,
phase and dynamics; physical gauge principle, space, time
and scale; empirical tests; extension to arbitrary nonorthogonal
directions and infinite-depth domains. No RH claim, Yang–Mills
mass-gap claim, new positivity claim or force unification claim.
No numerical computation or certificate replay has been
performed for this written draft.
