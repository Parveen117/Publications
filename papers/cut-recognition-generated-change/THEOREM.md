# RCG-1–7 — Cut recognition generates signed relative change

30 December 2026. Recognition Kernel Framework, Publications.

## Result and inherited domain

A retained, adequate recognition of the *current typed residual* generates a
unique least new recognition cut. The innovation of this operation is itself a
projection. There is a lossless fixed-rank graph representation of that
innovation on the ordered two-leg carrier: its signed Cayley change is just
the oriented quarter-turn restricted to the newly recognized subspace.
Successive retained innovations have exactly orthogonal supports, so the
complete recognition change is additive in these coordinates, independently
of the allowed repair history reaching the same endpoint.

This bridges two previously distinct mathematical types. It does NOT identify
a rank-increasing recognition projector with a fixed-rank stationary cut,
assert that a physical observation occurs, or infer a physical clock or force.

Frozen inputs:

- [SRC-1–5](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/seam-residue-generated-cut/THEOREM.md):
  finite relation roles, persistent response B, partition projection P,
  typed residual E=(I-P)BP, and retained least adequate recognition.
  SRC's pointwise algebra and retention contract are inherited, not
  derived from mere balance or reciprocity.
- [OCT](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/observation-causal-time/THEOREM.md):
  logical causality and intrinsic recognition order. Its atomic assertion
  count is not identified with the partition rank count below.
- [SGC-1/2](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/layered-shunya/GENERATOR_CLOSURE.md):
  positive metric, oriented doubled carrier, constant stationary relative
  generator on the principal branch, under the inherited cut action.
- [SCE-1/2/7](https://github.com/Monty-Dabas/Publications/blob/e8d02901bf227b20e96e167fe37195ba4b86735d/papers/layered-shunya/shunya-change-equivalence/THEOREM.md):
  marked endpoint/Cayley equivalence and its branch and marking obstructions.
  This exact antecedent is pinned to PR #404's pinned head; the elementary
  inverse identities needed here are also proved below.

No new dynamical or source assumption is introduced. The graph embedding
is an explicitly specified mathematical representation, not a premise about
nature. Its unit slope is a convention; RCG-6 proves the dependence on that
choice. Graphs of operators, spectral calculus and projection algebra
are standard. The result is their typed bridge and exact change budget
for the existing SRC recognition law.

## RCG-1. The actual innovation is a projection, with an exact activation law

Use SRC's finite real matching fibre H=R^V, with its unweighted positive
pairing. Let P=P_pi project onto the cell-constant functions for partition
pi. Let F_B(pi) be SRC-1's uniquely least adequate next cut; put
Q=P_F, D=Q-P. The retained inclusion Ran P subset Ran Q gives PQ=QP=P.
Therefore

    D*=D, D²=Q²-QP-PQ+P²=Q-P=D,
    DP=PD=0, DQ=QD=D.

The innovation subspace is Ran Q intersect (Ran P)^perp.
Let E=(I-P)BP. By adequacy, QE=E and PE=0, hence DE=E.
In particular Ran E subset Ran D, with D the innovation of the *least
partition algebra* that absorbs E. It need not equal the linear range
projection of E, because SRC's pointwise closure can generate additional
directions. In fact, by SRC-1's factorization equivalence,

    E=0  iff  F_B(pi)=pi  iff  D=0.

Also Tr D=rank Q-rank P=|F_B(pi)|-|pi|. The proof uses the actual typed
residual and the inherited adequacy contract, not a presumed nonzero
generator. The full typed residual and current cut determine D uniquely;
the source B or a sufficient representation of it is needed for further
iterations (SRC-5).

### Why a direct SGC identification would be wrong

The raw reflections j_P=2P-I, j_Q=2Q-I obey

    j_Q j_P = I-2D.

On Ran D the return is -I. If D is nonzero, the Cayley coordinate is
singular and the rank split of the two reflections differs. A continuous
fixed-rank involution path cannot join them: a continuous integer-valued
rank must be constant. Even a formal principal-log selection at -1
would discard the short-branch constraint. Thus SRC and SGC do not
directly share the same cut type.

## RCG-2. Canonical fixed-rank encoding on the ordered doubled fibre

Use the ordered direct sum H+H, with its inherited positive direct-sum
pairing, and the oriented quarter-turn R=[[0,-I],[I,0]] as in SGC.
For any orthogonal projection P, take its graph
Gamma(P)={(x,Px): x in H}. Orthogonal projection onto this graph is
L_P (L_P* L_P)^(-1) L_P*, with L_P x=(x,Px). As P²=P,
(I+P)^(-1)=I-P/2. Thus its marked reflection is exactly

    J(P)=2 Proj_Gamma(P)-I = [[I-P, P],[P, -(I-P)]].

Consequently J(P)*=J(P), J(P)²=I, its positive and negative ranks both
equal dim H, and its upper-right block recovers P exactly. The graph
and projection formulas require no new source property or fitted
coefficient. They choose graph slope one as the coordinate convention.
The ordered two-copy orientation is explicit, as in SGC, not inferred
from the unmarked SRC projector.

For an orthogonal change of frame U (in particular a relabeling of roles),
J(UPU*)=diag(U,U) J(P) diag(U*,U*) and R commutes with diag(U,U).
Thus encoding, reconstruction and the following change law are covariant
under SRC's role permutations; no ordering of role labels is selected.

## RCG-3. Exact signed change generated by recognition

Take Q from RCG-1; write Dbar=diag(D,D). On the orthogonal splitting
H=Ran P + Ran D + Ker Q, the graph reflections are identical except on
Ran D. On that summand J(P) is diag(I,-I) and J(Q)=[[0,I],[I,0]].
It follows, also by block multiplication, that

    W = J(Q) J(P) = I-Dbar + R Dbar,
    W* = I-Dbar - R Dbar,
    W*W=I,  J(P) W J(P)=W*.

The spectrum is contained in {1,+i,-i}; no -1 occurs.
Define A=(W-I)(W+I)^(-1), the SCE signed Cayley coordinate. Since
Dbar²=Dbar, R²=-I and R commutes with Dbar,

    A = R Dbar,          A² = -Dbar,
    W = (I+A)(I-A)^(-1),
    J(Q) = W J(P).

For explicit verification, (W+I)A=W-I, and W+I is invertible on both
summands. Also I-A is invertible since A*=-A. Thus the displayed inverse
is exact. A is anti-adjoint and anticommutes with J(P) (only the newly
recognized graph directions carry A). This is an admitted SCE short seam
on a fixed-rank fibre, not a postulate that a rank-changing raw cut rotates.

In particular the exact recovery chain is

    (P,E) -> Q=P_F -> D=Q-P -> A=R diag(D,D),
    D=upper-left block of -A²=lower-left block of A,
    Q=P+D.

So recognition generates signed change **if and only if** the typed seam
is nonzero, in the retained SRC contract and the fixed graph convention.
The preceding marker P is necessary for recovery of the ordered
transition. Reversing the ordered endpoints inverts W and negates A;
it does not give an admissible reverse SRC refinement. Reversing the
two-leg orientation changes signed coordinates, not the partition.

## RCG-4. The inherited stationary generator of an individual recognition

On the above short branch the principal log is exactly

    G=log W=(pi/2) R Dbar=(pi/2) A,
    G*=-G, G J(P)=-J(P)G.

Here pi denotes the mathematical constant, not the partition label.
In the fixed common frame set J(s)=exp(sG)J(P), 0<=s<=1. The
anticommutation implies J(s)*=J(s), J(s)²=I and constant split.
At s=1 it is J(Q), by the exponential on Ran Dbar and its complement.
Differentiation gives (dJ/ds)J=G, dG/ds=0. This is precisely the
inherited SGC stationary equation on the unit affine seam; G is
selected by the recognized endpoint, not supplied as another datum.
The principal branch is also selected by the native midpoint cost, without
a strict-response assumption on unchanged directions. Indeed between
J_0=J(P) and J_1=J(Q), minimizing the sum of two chord costs is maximizing
Tr[J(J_0+J_1)] over involutions of the fixed split. The sum M=J_0+J_1
is invertible since W has no -1 eigenvalue. In an eigenbasis of M, the
diagonal entries of J lie in [-1,1], so Tr(JM)<=Tr|M|, with equality
only for J=sign(M). Moreover
M=2 cos((-iG)/2) exp(G/2) J_0 and the first factor is strictly
positive, commutes with exp(G/2)J_0, and has no null directions.
Thus sign(M)=exp(G/2)J_0, an admissible fixed-split involution.
Iterative midpoint subdivision gives the same path on every dyadic
parameter; continuity identifies its extension. Other windings are
excluded by the same principal/short branch convention, not by mere
cut balance.

The local path is a continuous representation of a discrete recognition
arrow. Its intermediate graph subspaces need not be partition algebras,
and the actual SRC operation need not occur as that path in a material
system. Nor does SRC fix the affine seam's physical duration. Repeating
recognition generally changes G; no global constant generator for an
entire nontrivial multi-step chronology is inferred.

## RCG-5. Orthogonal composition, no hidden cancellations, exact budget

Consider any retained refinement chain P_0<=...<=P_m, whether full SRC
steps or admissible partial repairs. Set D_i=P_i-P_(i-1) and
A_i=R diag(D_i,D_i), G_i=(pi/2)A_i, each in the same fixed doubled
frame. For i<j, P_i<=P_(j-1), so expanding D_i D_j gives zero.
Consequently

    A_i A_j=0 (i!=j), [A_i,A_j]=0,
    D_tot=Sum D_i=P_m-P_0,
    A_tot=Sum A_i=R diag(D_tot,D_tot),
    W_tot=W_m ... W_1=J(P_m)J(P_0)=(I+A_tot)(I-A_tot)^(-1),
    log W_tot=Sum G_i.

For the product identity multiply the individual returns and telescope
the intervening reflection squares, or expand the product whose cross
terms vanish on orthogonal supports. The logarithm follows from the
same short spectrum on the disjoint supports; no global logarithm
additivity assumption is needed. This is exact finite change
composition, not equality of a physically timed concatenated path and
the stationary unit-interval representative of its net endpoints.

Write r_i=Tr D_i and r_tot=rank P_m-rank P_0. With the unnormalized
Hilbert-Schmidt pairing and the existing SGC chord cost c(J,K)=||J-K||²/4,

    ||A_i||² = 2 r_i,
    ||G_i||² = (pi²/2) r_i,
    c(J(P_i),J(P_(i-1))) = r_i,

because J(Q)-J(P)=[[-D,D],[D,D]], and Tr D²=r_i. These
three costs add exactly (squared norms on orthogonal supports).
In particular c(J(P_m),J(P_0))=r_tot. Every strict recognition
increases that intrinsic rank count by at least one. It is not the
number of SRC rounds, the OCT atomic assertion count, energy or seconds.

SRC-2/2b supplies the same maximal endpoint P_* for all maximal
admissible local repair routes. Hence the total signed coordinate,
principal generator, and chord cost are independent of which such
route is used. A different route can have a different decomposition,
event count and chronology; RCG does not determine those. In the
declared SRC finite domain the process reaches zero residue and zero
new change within |V|-|pi_0| strict updates. It can retain nonzero
cumulative change even after the current new change is zero.

## RCG-6. Representation normalization and underdetermination

The graph operation is useful precisely because it makes the rank
obstruction explicit, not because the selected angle is a universal
natural constant. For any real t!=0, use Gamma(tP) instead.
On Ran P its reflection is

    [[(1-t²)/(1+t²), 2t/(1+t²)],
     [2t/(1+t²), -(1-t²)/(1+t²)]];

on Ker P it is diag(1,-1). For nested P,Q the relative return is
identity off the innovation and the planar rotation with
cos(theta)=(1-t²)/(1+t²), sin(theta)=2t/(1+t²) on it.
Since theta=2 arctan(t) is in (-pi,pi),

    A_t=t R Dbar,      G_t=2 arctan(t) R Dbar,
    c(J_t(P),J_t(Q))=2t²/(1+t²) rank D.

This follows by the same rational Cayley inverse; the chord cost
follows from the two changed diagonal and two off-diagonal entries.
Thus the signed support, reconstruction after retaining t, activation
and orthogonal composition remain exact, but numerical magnitudes
depend on the representation. The t=1 convention contributes no
new physical premise. The existence of this family disproves a
representation-independent derivation of a unique nonzero rate or
physical constant from SRC alone.

There is an independent source-scaling obstruction. Replacing B by a
nonzero scalar multiple aB scales E by a, leaves equality of typed
profiles and hence F_B, D and the unit-slope A unchanged (SRC-1).
For B=0 the next cut is P itself. Therefore a nontrivial profile split
can persist under arbitrarily small nonzero scaling and vanish at zero.
The recognition law supplies a discrete mathematical distinction,
not a continuous material response magnitude or a force law.

## RCG-7. Scope, negative controls, reproduction

- The same static raw cut admits no change (zero residual) and nonzero
  change (a response with nonconstant profiles). A cut alone cannot
  initiate a selected change. The inherited source, retention and
  full typed comparison suffice for the unique least next *cut*.
- Two distinct ordered transitions may have the same innovation D
  and change A when the initial cut is discarded. For four roles,
  independently split the two cells {0,1} and {2,3}. The innovation
  of splitting {0,1} is the same before or after splitting {2,3}.
  The marked pair is essential. This also displays route ambiguity.
- A nonzero seam does not determine its own future source: SRC-5's
  two graph responses have identical initial typed residue, different
  eventual cut ranks. The present bridge does not override that
  negative control or the SRC reversible implementation barrier.
- The graph representation remains reversible as an ordered
  relative change, but the state-only SRC successor is noninjective
  (SRC-3). Forgetting the old marker is substantive; neither a
  reversible physical realization nor irreversible physical time is
  established by this bridge.
- No identification of the SRC relation response B with the actual
  arithmetic response Y of Layered Shunya or ICT is made. The two
  source domains are distinct. No RH positivity or physical event
  occurrence follows from this work.

The general statements are the written exact proofs. The companion
standard-library Python verifier uses exact rational matrices, exhaustive
finite simple graph/partition cases through four roles, explicit
source/branch/route/normalization controls, and deterministic frozen JSON.
The quarter-turn logarithm is certified via its exact rational sine
and cosine endpoint and the written principal spectral argument, not
by a floating-point approximation to pi. No empirical data or formal
proof-assistant verification is claimed.

    python3.12 -B papers/cut-recognition-generated-change/verify.py --check

[Verifier](verify.py) · [Frozen certificate](CERTIFICATE.json).
