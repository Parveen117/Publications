# IDS-1–8 — Intrinsic direction selection from ordered recognition response

31 December 2026 IST · Author: Monty.

Direct continuation of [NCR-1–8, PR #445](https://github.com/Monty-Dabas/Publications/pull/445),
pinned source head 381587f430a211b9c30dd1f0bf2de4a9d4fc0685.
The dynamic-cut definition, CRD, NCR, EMK-G3, and SGC are frozen.

**Question.** Does a cut generate its own next direction instead of an
external choice of reflection matrix? On the admitted positive linear
recognition fibre, a *marked signed missing response* selects a unique
orthogonal graph cut and a rational circular comparison. The cut alone,
or its even return at every order, does not select its sign. The full
even blocks plus a sharp number of ordered source marks do suffice.
The same graph comparisons recover the least adaptive word bank, give
an exact noncommuting-order test, and expose what is still missing for
an autonomous selection of the next source label or a physical law.

## 0. Source contract and distinctions

Use [NCR](NONCOMMUTATIVE_CIRCULAR_RECOGNITION.md),
[EMK-C1](../emk-ugd-algebra/CONNECTION_CALCULUS.md),
[EMK primitive relations](../emk-ugd-algebra/README.md), and
[SGC](../layered-shunya/GENERATOR_CLOSURE.md).
The source-positive cut and joint signed missing maps are exactly the
finite positive linear sector of
[AEG-1–6](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md)
and
[ARG-1–8](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/AUTONOMOUS_RECOGNITION_GEOMETRY.md).
Keep the two-sided first-return boundary of
[CRF](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/COMPLEMENTARY_RECOGNITION_RETURNS.md).
These are typed source data, not new physical premises.

Let H be a finite real positive inner-product fibre, with an admitted
orthogonal cut P, V=ran P, W=ran Q, Q=I-P. All adjoints refer to this
pairing, not a newly postulated spacetime metric. Let T be one declared
response, and E=Q T|_V:V->W its signed complementary response.
No assumption of self-adjoint T is needed unless explicitly stated.
Use the splitting H=V+W and write K=2P-I. The graph comparison below
uses the marked ordered pair x, E x, i.e. the retained component is x
and the complementary component is E x. This is a **defined faithful
encoding of the given signed response**, not a postulate that nature
chooses this update. If a different normalized response is supplied,
its graph may change. The signed maps, their order, and the seed are
not invented from scalar zero. For rational input in a rational
positive pairing all graph operators below are rational; no eigenvector
or square root is needed for their construction.

## IDS-1. The intrinsic rational graph cut

On V+W set

    S = [[0,-E*],[E,0]],        K=diag(I_V,-I_W).
    U = (I+S)(I-S)^(-1),         J = U K.                (1)

S*=−S and KSK=−S. I−S and I+S are invertible: if Sx=±x,
taking the real inner product with x gives 0=±||x||².
Since both factors commute, U*=U^(-1) and KUK=U^(-1).
Consequently J*=J, J²=I and

    J = (I+S) K (I+S)^(-1).                              (2)

The plus eigenspace of J is (I+S)V = graph(E), the subspace
of x+Ex with x in V. Therefore J=2P_graph(E)−I is the
**unique orthogonal complementary involution having that specific
marked plus space**. The orthogonal projector onto this graph is

    P_E = [I; E](I+E*E)^(-1)[I, E*].                     (3)

Indeed the right side is self-adjoint, idempotent, and its image is
the graph. It is well defined because I+E*E is positive definite.
This also proves (1) without spectral coordinates. In particular

    P_E|_V = [I; E](I+E*E)^(-1)
    E = (Q P_E|_V)(P P_E|_V)^(-1).                      (4)

The horizontal block is invertible, so the graph cut loses none
of the supplied signed E. Conversely any plus space of dimension
dim V whose projection onto V is bijective is the graph of a unique
E and is obtained by (1). This is a bijection between marked signed
responses and the transverse, dimension-preserving orthogonal cuts.
There is no singular chart at E=0: U=I, J=K exactly.

The primitive EMK quarter-turn, on the two-coordinate block
V=span e_0, W=span e_1, appears for the native marked response E=1.
Then S=R, U=R, J=RK by R²=−I. With E=−1 the return is R^(-1).
For general scalar slope t the exact rational formulas are

    U(t) = 1/(1+t²) [[1−t²,−2t],[2t,1−t²]],
    J(t) = 1/(1+t²) [[1−t²,2t],[2t,t²−1]].

Thus the 45-degree graph line is the slope-one response, not a
consequence that every source slope equals one. In higher dimension
the graph reflection is selected by the supplied matrix response,
without externally selecting a rotation angle or a normal vector.
This does not assert that J is a universal evolution law.

## IDS-2. Active rotation and lossless inversion

Directly from (1),

    U−I=2S(I−S)^(-1),      U+I=2(I−S)^(-1),
    S=(U−I)(U+I)^(-1).                                  (5)

Hence the return U=JK is itself a faithful coordinate for E.
Its displacement rank and fixed directions are exactly

    rank(U−I)=rank(J−K)=2 rank(E),
    ker(U−I)=ker(E) + ker(E*).                           (6)

The rank identity follows from the direct-sum images E and E*;
the kernel assertion follows since I−S preserves ker S and
is invertible. J−K=(U−I)K. Thus every nonzero active response
generates a nontrivial rotation of exactly twice its response rank.
The inactive subspace is fixed, and there is no externally chosen
extra rotating plane on it.

On a paired singular direction E x=σ y, E* y=σ x
with unit x,y and σ>0, S acts as σR. Formula (1) yields
the cosine (1−σ²)/(1+σ²) and oriented sine 2σ/(1+σ²).
This is the principal Cayley comparison of the graph, not the
arc-length rate of SGC's stationary extrinsic seam coordinate.
The inherited source path or an independent normalization is needed
to equate the two. Formula (5) also excludes −1 as an eigenvalue
of U, exactly the transverse chart boundary.

## IDS-3. Even-return nonidentifiability and its complete content

Use W_even=(U+U^(-1))/2 and W_odd=(U−U^(-1))/2.
Multiplying by I−S² yields the identities

    W_even=(I+S²)(I−S²)^(-1),
    W_odd=2S(I−S²)^(-1).                                (7)

S²=diag(−H_V,−H_W), H_V=E*E, H_W=EE*.
Consequently W_even is block diagonal, and it determines exactly
the pair of positive Grams by

    −S²=(I−W_even)(I+W_even)^(-1).                       (8)

I+W_even=2(I−S²)^(-1) is invertible. Conversely any two maps with
the same two Grams have the same even first return, hence the same
entire even sequence: (U^n+U^(-n))/2 is the Chebyshev polynomial
T_n(W_even), by the usual recurrence from U U^(-1)=I. No finite or
infinite number of these full even comparisons decides the signed
direction whenever E≠0: E and −E are two such maps, with different
U and J by (5). Already the old channel block H_V alone is weaker.
Complement symmetry, cut balance J²=I, and equal even returns are
not proofs that signed rotation is fixed or vanishes.

One complete odd return repairs the ambiguity exactly, since
W_odd(I−S²)/2=S. In particular the signed mixed block Q W_odd|_V
equals 2 E(I+H_V)^(-1); with H_V known it is an invertible
re-encoding of the entire signed E. All formulas require only
the original source pairing and signed/full-even observations.
A scalar seed return cannot be substituted for these operator blocks.

## IDS-4. Sharp smallest number of signed marked directions

Suppose both full even blocks H_V,H_W are known and compatible
with a genuine E. For each positive eigenvalue λ of H_V let
V_λ and W_λ be the corresponding eigenspaces of H_V,H_W.
Their dimensions m_λ agree by E H_V=H_W E and the restriction
E/√λ:V_λ->W_λ being a surjective isometry. Proof: injectivity
follows from ||Ex||²=λ||x||²; for y in W_λ,
E(E*y)=λ y. E kills ker H_V. Thus the full completion class
consists of an arbitrary isometry O_λ:V_λ->W_λ on each positive
block, scaled by √λ, and zero on the kernel. This characterizes
exactly the ambiguity of even return; there is no unmarked
preferred basis of a repeated block.

Let M be the set of chosen marked inputs x_1,...,x_k, and observe
the full signed outputs E x_j (or the equivalent mixed odd response
on the known rescaled marks). Then E is uniquely determined from
the even blocks and those outputs iff, for every λ>0,

    span {proj_(V_λ) x_j : 1≤j≤k}=V_λ.                  (9)

To prove sufficiency, apply the known W_λ projection to E x_j;
this gives E proj_(V_λ)x_j, which determines its block by linearity.
For necessity, if the projections miss a dimension, reflect a
nonzero orthogonal complement direction in V_λ while fixing all
the marked projections. Compose E with that reflection on V_λ,
identity on all other blocks. Both Grams and all marked outputs
are unchanged, while the map is different. Thus the sharp
number of chosen signed vector marks is

    k_min = max_(λ>0) m_λ,     (zero if E=0).            (10)

Each mark supplies a **vector** output, not one scalar bit or
one real number. A mark can simultaneously cover one direction
in each distinct eigenblock: take x_j to be a sum of the j-th
basis vector from each block having at least j elements.
This achieves (10). A repeated λ requires that many independent
marks; a simple spectrum requires just one cyclic mark.
The count is for exact reconstruction, not numerical stability.

There is an equivalent rational way to decide (9) and reconstruct,
without explicitly diagonalizing. Choose marks on ran H_V. Form the
block Krylov matrix with columns H_V^n x_j for 0≤n<rank H_V.
Using the finite minimal polynomial, its column span is exactly
the direct sum of the spans of the block projections (Vandermonde
interpolation over the distinct positive eigenvalues). Then (9)
is equivalent to its rank being rank H_V. In that basis the signed
outputs are known:
 
    E H_V^n x_j = H_W^n E x_j.                          (11)

Solve on independent columns and set E=0 on ker H_V.
For rational Grams and rational marks these are rational operations.
Rational choices attaining (10) exist because the full-rank
Krylov minor is a nonzero polynomial in the vector entries and
rational points in the rational ran H_V are dense there.
This is an existence statement, not a promise of well-conditioned
small integer marks. If only H_V is given, not H_W, the smaller
count in (10) is not guaranteed: the unknown isometric embedding
of the active H_V support must be recovered. Exactly rank H_V
independent active marks suffice and, with fewer, one can reflect
an unmarked direction after the H_V^(1/2) normalization while
preserving H_V. Thus the second full even block is load-bearing.

## IDS-5. The source-selected rotation recovers the adaptive update

Preserving the old bank V as in AEG, take a finite list of given
letters T_i, E_i=QT_i|_V, intrinsic graph cut J_i and U_i=J_i K.
Equation (3) gives

    Q J_i|_V = Q U_i|_V = 2 E_i(I+E_i*E_i)^(-1).

The right factor is invertible on V. Therefore

    V + sum_i J_i V = V + sum_i U_i V
                      = V + sum_i E_i V
                      = V + sum_i T_i V.                (12)

All terms mean linear spans. No arbitrary normal or priority
ordering of directions is needed to grow the whole adequate bank.
By AEG-1 this is the unique least next bank, an additional
rank of the row operator [E_1 ... E_m], not the sum of individual
rotation ranks. One may also keep the graph spaces themselves:
V + sum_i graph(E_i) is the same updated bank.

At each new bank recompute the signed E_i with its own P and
use (12). Induction gives the same marked word banks of AEG-1,
and termination in finite dimension. A zero joint rank implies
no further growth for that same declared list. This is a genuinely
intrinsic circular representation of the existing adaptive update,
not a new estimate of its dimension. It does not say every J_i
is itself the rank-increasing projector: each graph cut has the
old rank; taking its span with V is the rank-increasing operation.
Nor does it tell which of the labels an experiment will request.
Supplying only the joint Gram determines the new bank abstractly
up to an isometry (AEG-1), not the ambient graph or ordered signed
outputs in a fixed marked coordinate system.

For example in AEG's cyclic positive source T=X, V=L_N, the
missing word response has rank one at every finite layer of its
infinite-support absolute source. The chosen cyclic mark and signed
orthogonalized next polynomial give the actual E on this support.
The graph comparison therefore produces a two-dimensional active
rotation at each such layer. If the Jacobi coupling magnitude is
sqrt(β_N) in the normalized basis (β_N is the inherited positive
norm ratio), its graph-return cosine is (1−β_N)/(1+β_N), with
sine fixed by the marked sign. This is an algebraic consequence
on that inherited absolute source; it is not a new actual-prime
arithmetic evaluation, no signed RH pairing is used, and no
uniform positive lower bound on β_N follows.

## IDS-6. Exact noncommuting-order selector, no infinitesimal limit

For two signed maps E_i,E_j at the same base cut define S_i,S_j
by (1), A_i=I−S_i, A_j=I−S_j, and U_i,U_j. Then

    [U_i,U_j] = 4 A_i^(-1) A_j^(-1) [S_i,S_j]
                   A_j^(-1) A_i^(-1),                 (13)
    [S_i,S_j] = diag(E_j*E_i−E_i*E_j,
                      E_j E_i*−E_i E_j*).              (14)

Brackets are additive commutators XY−YX. To prove (13), substitute
U_i=2A_i^(-1)−I and expand
[A^(-1),B^(-1)]=A^(-1)B^(-1)[A,B]B^(-1)A^(-1);
[A_i,A_j]=[S_i,S_j]. Block multiplication gives (14).
Both side factors in (13) are invertible; hence the rank of
the exact finite rotation-order discrepancy equals the rank of
(14). In particular U_i U_j=U_j U_i iff BOTH blocks vanish.
No small-angle expansion or curvature approximation is used.

The retained cross Gram E_i*E_j alone can vanish, yet the
hidden block survives. Take V=span e_0, W=span(e_1,e_2),
E_1 e_0=t e_1, E_2 e_0=t e_2 with t=1/2.
Then E_1*E_2=E_2*E_1=0, but on W the second block is
t²(e_2 e_1*−e_1 e_2*) of rank two. The two exact rotations
do not commute. Both arise from valid self-adjoint positive
contractions: T_i=(I+X_i)/2, where X_i exchanges e_0 and e_i
and vanishes on the remaining coordinate. Their signs can be
reversed by replacing X_i with −X_i; even data of each unchanged.
This example directly separates a zero visible cross curvature
proxy from a nonzero operator order memory. The formula is about
a fixed-base pair of circular comparisons. Recomputing the base P
after every cut changes S_i and is a different composition.
Equation (13) is not a physical spacetime curvature tensor.

## IDS-7. Affine lift and intrinsic offset obstruction

NCR uses affine involutions rather than just linear reflections.
If a marked source anchor a is given in the admitted affine
carrier, the unique affine cut with linear part J fixing a is

    C_(J,a)(x) = J x + (I−J)a.                           (15)

It is involutive since J²=I. Conversely every affine involution
with that linear part has offset b in ker(I+J), and is obtained
from (15) by a=b/2; one may freely add a vector fixed by J to
a without changing the affine cut. Thus linear signed response
selects J but not the anchor modulo ker(I−J).
If all selected cuts (including the original one) share a
source anchor, change origin to that anchor: every affine word
becomes linear, so its pure-translation kernel is zero and
a finite linear return is a complete affine return. In an
arbitrary finite list, a shared anchor exists exactly when the
linear system (I−J_i)a=b_i for every i is consistent. This is
a rational solvability test on rational data; if an integral
anchor is required test lattice membership as in NCR.

Neither the cut involution condition nor the signed linear E
supplies the anchor. In one dimension C_a(x)=2a−x gives
C_b C_a=T_(2(b−a)), although both share exactly the same linear
J=−1. This is a nonzero drift in NCR's sense despite identical
linear direction. If there is no common anchor and the linear
orientation group is finite, the translation kernel must be nontrivial:
otherwise H is isomorphic to that finite group, and averaging
any orbit gives a common affine fixed point. For infinite
orientation this final implication is not asserted. The shared
anchor argument is source-faithful if a common anchor is actually
acquired; it cannot be imposed to discard NCR's drift.

## IDS-8. Sharp autonomy boundary and next comparison

The three distinct levels now have exact tests:

* A given signed response E in the marked linear graph protocol
  selects a unique graph cut and relative rotation (IDS-1,2).
  Its graph and return recover the same E; the relative orientation
  is covariant under simultaneous positive isometries of V and W.
* Even-only recognition does not select the sign, even at every
  return order. Both full Gram blocks plus the exact marked-vector
  count in IDS-4 remove this ambiguity. If a proposed selection
  rule uses only symmetric data, then on an equal-magnitude
  repeated eigenblock it has no equivariant way to select an
  individual nonzero signed orientation. In fact the isometry
  I_V + (−I_W) fixes P and both Grams but sends E to −E.
  Any equivariant single-valued rule based on just those data
  must be fixed by this isometry, hence its selected E is zero.
  If the Gram is nonzero, zero is incompatible. This is a strict
  no-selection theorem, not just an example of numerical ambiguity.
* The whole least bank and fixed-base operator commutators are
  determined given the declared list of source responses
  (IDS-5,6), and the affine offset requires anchor data (IDS-7).
  None supplies a priority law for labels or a metric/dynamics
  beyond the inherited admitted sector.

In particular an externally unmarked next physical action
cannot be deduced from the cut identity alone. One needs one of
the already existing source mechanisms (ordered signed response or
marked native short branch of SGC), or must openly leave the new
source law unspecified. SGC stationarity, the intrinsic cyclic
source, and the current graph protocol are different contracts;
do not silently replace one with another. All claims here are
on the specified carrier, not a new axiom of Śūnya, not an RH
proof, not a universal phase alphabet, and not an assertion that
new rotations or their order describe physical energy. No
unrestricted prime-transport or infinite-tower sign theorem
follows.

### Evidence and reproducibility

Source pins (Git blob SHA-1, at the revision named above):

- NCR: 7ace900ad93163b1df7e8ae814b0bdaaa5d5a4e4
- SGC: 39e7f174740b54b7125f54d96f5d98f18482fcd8
- EMK-C1: d07f13191ce6443ca54966b0e751a585108254d2
- EMK primitive README: 33c86acf1cbff1238df18d34aa62bedc78d74161
- RKF AEG: ff32b4ed52bf9b29ab86c19ff091b7d08b285902
- RKF ARG: 4cb9ce5df507311cc99fd800cb5ff6724413fb65
- RKF CRF: 71a1e21ae579dade3c8f8a4f1eda1dda68e4aab8

The [exact verifier](certificates/ids_intrinsic_direction.py) checks
local publication source pins, rational block identities, graph
uniqueness and inverse, active ranks, even/odd controls, sharp cyclic
and repeated-block marked-input controls, adaptive bank recovery,
fixed-base finite commutator rank and affine anchor/drift controls.
It independently compares the graph-projector and Cayley constructions.
The universal mathematics is the written argument; Python verifies
finite identities and negative controls only. Cross-repository pins
were retrieved and inspected, not replayed. No historic numerical
certificate is changed or replayed. No independent external proof
review, experimental validation or actual-prime sign closure is claimed.
