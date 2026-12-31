# NCR-1–8 — Noncommutative circular recognition, holonomy and exact memory

31 December 2026 IST. Author: Monty.

Direct independent-geometry continuation of [CRD-1–8, PR #444](https://github.com/Monty-Dabas/Publications/pull/444),
pinned head `ced02ead6b23912c7f4c34234cb81b1cd95ba8ab`.
Retain the [corrected EMK-G3 deck](ACTUAL_DECK.md), the
[EMK primitive algebra](../emk-ugd-algebra/README.md), its
[connection calculus](../emk-ugd-algebra/CONNECTION_CALCULUS.md),
[UGD-A0 strict equality](../emk-ugd-algebra/UGD_ALGEBRA_CONTRACT.md),
and [SGC invariant-change generator](../layered-shunya/GENERATOR_CLOSURE.md).
Śūnya's frozen dynamic-cut wording is unchanged. RH is not a premise
or a target of this paper. No new foundational or physical axioms.

**Result.** Complementary affine involutions with *different* directions
can produce a genuine transport even when their composed linear
orientation has finite order. The complete group is an extension of
the linear orientation group by an exactly generated translation ledger.
The finite-orientation multiplication cocycle and its splitting
obstruction are derived explicitly; a native-like rational fixture has
a finite orientation group but no order-preserving section. Three
fixed rational cuts can also generate a localized translation module
with unbounded denominators, hence no nontrivial additive integer
readout at all. A finite future-complete observable recursion recovers
the least linear additional memory, despite the possibility of an
infinite nonstabilizing exact lattice. The proofs apply to the stated
rational affine representation, not every UGD numeral or physical cut.

## 0. Change-composition contract

Take the admitted free-coordinate affine carrier V=Q^d.
The affine map g=(A,b) acts by g(x)=Ax+b with A invertible rational.
When an integer lattice or a selected phase decoration is used it
must be separately preserved by the relevant operators. In particular
a continuous rational rotation is not silently identified with a
finite phase alphabet. The primitive strict UGD carry algebra is
not assumed associative: this is the separate transport representation
used by CRD. No physical metric or new definition of Śūnya is implied.

The chosen complementary actions are C_i=(J_i,a_i), with
J_i^2=I and (I+J_i)a_i=0. The second condition is not assumed to
follow from the first: it is precisely the affine involution
condition. The directions J_i may differ and need not commute.
In a positive Euclidean example J_i can be orthogonal involutions,
but the first four results need only invertibility and the above
involution equations. Multiplication of operators is rightmost first.
Words count recognition comparisons, not physical time.

## NCR-1. Composition, return and the missing invariant drift

Direct comparison of two affine operations gives

    (A,b)(B,c) = (AB,b+Ac),
    (A,b)^(-1)=(A^(-1),-A^(-1)b).                        (1)

For a word C_(i_n)...C_(i_1),

    A_w=J_(i_n)...J_(i_1),
    b_w=sum_(j=1)^n J_(i_n)...J_(i_(j+1)) a_(i_j).       (2)

An empty matrix product in (2) is I. Induction using (1)
proves both identities. The pair (A_w,b_w) determines the
whole operator: evaluate at zero to obtain b, then on a
basis after subtracting b. One value g(x) alone is not this
operator record.

For a pair of cuts g=C_j C_i=(A,b), repeated composition gives

    g^n=(A^n, sum_(k=0)^(n-1) A^k b), n>=1.            (3)

Suppose the linear part A has finite order r. Let N_A=sum_(k=0)^(r-1) A^k.
Then A N_A=N_A, and

    g^r=T_(N_A b),             A(N_A b)=N_A b.          (4)

The drift is invariant under origin shifts x'=x-c, because b
changes to b+(A-I)c and N_A(A-I)=0. If N_A b is nonzero
there is no positive circuit count returning ANY state: a
hypothetical return at n would imply return at nr, whose
translation is n N_A b!=0 over Q. If N_A b=0 the entire
operator returns at r; its exact order is r because its
linear part already has order r. A rational fixed point also
exists in the latter case, namely r^(-1) sum_(j=0)^(r-1) g^j(0).
An affine map preserves an affine average, and g cyclically
permutes these points. Conversely a fixed point implies
N_A b=0 by (4). This averaging need not stay in a specified
integer lattice. For an A-invariant lattice L_0 with b in L_0, the residual
class is b modulo (I-A)L_0 in ker(N_A|L_0)/(I-A)L_0 when N_A b=0.
It is killed by r, since for such b the rational fixed point
above becomes a lattice vector when multiplied by r.
This generalizes CRD-2's parity obstruction without dividing
integer sheet coordinates without permission.

**Exact drift example from different involutions.** In Q^3 let

    J1=diag(1,-1,-1), a1=e3,
    J2=diag(-1,1,-1), a2=0.

Both J_i are orthogonal and both C_i square to the identity.
For g=C2 C1 the linear part is A=diag(-1,-1,1), b=-e3.
Hence r=2 and g^2=T_(-2e3). The orientation closes in two
turns but the full fibre does not return at any positive turn.
These are algebraic affine half-turns with an offset; no
physical time evolution is inferred. In the same-J CRD-1
contract the product has A=I and only anti-invariant
translations; the nonzero invariant drift in (4) is a
genuine additional case when directions vary.

The primitive EMK matrices also supply a direct noncommuting
fixture: K=diag(1,-1), R=[[0,-1],[1,0]], J2=RK=[[0,1],[1,0]].
Both K and RK are involutions and (RK)K=R, R^2=-I.
Thus the order loop (J2 K)^2=-I is not identity even though
each act separately squares to identity. J2 K=R and K J2=R^(-1).
This uses the actual frozen EMK primitive relations, not a
new assumed relation between metric and affine curvature.

## NCR-2. Exact orientation–translation sequence and finite generator theorem

Let H be the group generated by the admitted finite list C_i, and
L=<J_i> its *actual image* under the homomorphism g->A.
Define the translation ledger

    D={d in V : (I,d) in H}.

It is an additive subgroup. For g=(A,b),

    g T_d g^(-1)=T_(A d).

Hence D is invariant under L, and projection gives the exact sequence

    1 -> D -> H -> L -> 1.                               (5)

No chosen section or splitting of (5) is assumed. If L is
infinite, this statement is still true, but does not itself
give a finite algorithm to determine L or its relations.

Suppose now L is finite. For each A in L select one actual
word s(A)=(A,b_A) with that linear part; set s(I)=I.
The linear group can be enumerated by adjoining products
with the J_i until the set is closed; under the finite-L
hypothesis this terminates, and closure verifies the list.
Take the actual corresponding affine words to obtain b_A.
Define the Schreier-type edge offsets

    delta(A,i)= b_A + A a_i - b_(A J_i).                 (6)

Each occurs as the translation s(A) C_i s(A J_i)^(-1),
so lies in D. Conversely every word can be rewritten by
successive right multiplication: if its current representation
is T_d s(A), appending C_i gives exactly T_(d+delta(A,i)) s(A J_i).
All inverse letters are the same cuts. If the word is a
translation, the final A is I and s(I)=I. Therefore

    D = span_Z { delta(A,i): A in L, all i }.            (7)

At most |L| times the number of cuts offsets suffice. This
is a finite, exact generator list, not a need to enumerate
all transport words. For any orientation A, the allowed
offsets form precisely b_A+D. Thus the pair (A,d), where
d=b-b_A, is a complete reachable operator label. Any
finite common denominator of (6) makes D a subgroup of a
fixed integer lattice. Its basis and rank are consequently
well-defined; use the subgroup argument in CRD-5. More
generally finite generation holds whenever all the J_i
preserve a common finite-rank integral lattice containing
the offsets: then all H translations are in that lattice.
This latter fact need not provide an algorithm if L is infinite.

## NCR-3. Noncommutative memory law and the splitting obstruction

With the section above (or any section when L is infinite),
define

    c(A,B)=b_A + A b_B - b_(AB) in D.

The exact recognition record multiplication is

    (A,d)*(B,e)=(AB,d+A e+c(A,B)).                       (8)

Proof: substitute (A,b_A+d),(B,b_B+e) in (1), then subtract
b_(AB). In particular c(A,I)=c(I,A)=0. Associativity of (8)
is expressed by the identity

    c(A,B)+c(AB,C)=A c(B,C)+c(A,BC).                     (9)

Both sides expand to b_A+A b_B+AB b_C-b_(ABC).
The action A e and c(A,B) are separately load-bearing:
one cannot add sheet offsets as if the basis were unchanged.
CRD-1's same-J formula is the special split case with the
inversion action of the orientation bit. A different section
b'_A=b_A+u_A with u_A in D changes the cocycle to

    c'(A,B)=c(A,B)+u_A+A u_B-u_(AB).                    (10)

Thus (5) splits (admits a group-homomorphic section into the
actual H) iff the equations c'(A,B)=0 have a solution u_A in D,
with u_I=0. For finite L these are finite integer linear
equations in a lattice basis, because the action on D is
integral in that basis. This is an exact solvability
criterion, not an assertion of a particular split. A change
of section is not an origin shift. An origin shift changes
b_A by (A-I)c_0, which cancels from c(A,B).

If |L|=m, summing (9) over C in L gives, with S(A)=sum_C c(A,C),

    m c(A,B)= S(A)+A S(B)-S(AB).                         (11)

Here C->BC permutes L. Enlarging only the *translation
coefficient module* to its rational span allows the formal
choice u_A=-S(A)/m, making (10) zero. That is a rational
splitting of the enlarged semidirect extension, not
necessarily a valid section of the original group.
In a discrete sheet one must prove that an origin/section
correction belongs to the actual reachable D, not just its
rational span. There can be a genuine integral obstruction.

**Non-split fixture, from NCR-1.** With its two Q^3 cuts let
g=C2 C1 and s=C1. We have s^2=I, s g s=g^(-1);
g has infinite order since g^(2n)=T_(-2n e3). Every word is
g^n s^p for n in Z, p in {0,1}, by moving s past g.
The orientation group consists of {I,J1,J2,A} with
A=J2 J1 of order two, and projection of g^n s^p is
A^n J1^p. These four linear matrices are distinct, so the
kernel is precisely {g^(2n):n in Z}, i.e. D=2Z e3.
Every lift of A is g^(2n+1), whose square is the nonzero
translation T_(-2(2n+1)e3). No element of that coset has
order two. A homomorphic section would send the order-two
element A to an operator of order two: impossible.
Equivalently for the section with s(A)=g, c(A,A)=b_A+A b_A
=-2e3. Under any permitted u_A in 2Z e3, its new value is
-2e3+2u_A, never zero. The formal rational correction
u_A=e3 would cancel it but does not belong to the actual D.
This is an explicit sheet-lattice obstruction even for
a finite linear orientation group; signs or finite visible
phase alone cannot erase it.

## NCR-4. Finite native orientation control: exact rank-two translation ledger

Use the frozen native K,R,RK matrices in NCR-1, and add an
offset copy C3=(K,e2). It is an involution since K e2=-e2.
The two centered cuts (K,0),(RK,0) generate the linear
orientation group L=<R,K>. Its relations are R^4=I, K^2=I,
K R K=R^(-1). Any word becomes R^n K^p with n mod 4, p mod 2.
The eight corresponding matrices are distinct (four rotations
and four determinant-negative matrices), so |L|=8.
Thus this is a finite realization using the EMK primitive
orientation matrices, with a separately declared offset,
not a claim that the old G3 offset is forced by these matrices.

The product C3(K,0) is T_e2. Conjugating by (R,0) gives
T_(R e2)=T_(-e1). So all of Z^2 is reachable as translations.
Every generator has integral matrix and integral offset,
hence D⊆Z^2; equality follows. The centered L is already
contained in H, so (5) splits here and c=0 for centered
section. The exact record is a label for one of eight
orientations plus the two integer displacement coordinates.
If the readout retains only determinant, different rotations
already alias (I and -I for example). If it retains orientation
but only the first displacement coordinate, the reachable
translations T_0 and T_e2 alias. The lost direction can be
exposed by one future quarter-turn R. This is a finite
noncommutative witness that complements the non-split case;
it does not identify an affine commutator with EMK metric curvature.

## NCR-5. Three rational cuts generate infinite scale memory

Finite generator count alone does NOT imply finite generation
of the translation ledger when linear orientations can have
unbounded denominators. Here is an exact counterexample,
with all three J_i orthogonal involutions. Identify Q^2
with Q+iQ, and take centered K(z)=conjugate(z),
J(z)=r conjugate(z), where r=(3+4i)/5 and |r|=1.
Then J^2=K^2=I. Their product R=J K is multiplication by r.
Add the third involution C(z)=conjugate(z)+i.
It squares to identity since K(i)=-i. The word C K=T_i.

First R has infinite order. For n>=1, if r^n=1 then
(3+4i)^n=5^n in Z[i]. Reduction modulo 5 with i->2
is a ring homomorphism (2^2=-1 mod 5).
It sends 3+4i to 1, so the equality would give 1=0 mod 5.
In fact the two integer coordinates of (3+4i)^n cannot
both be multiples of 5, by that same homomorphism.
Thus the rational denominator of the vector r^n is
exactly 5^n in the sense of the least common denominator
of its two coordinates. Centered K,J generate the infinite
dihedral group L, since K R K=R^(-1), R has infinite order,
and det K=-1 while det R=1. The normal form R^n K^p
(n in Z, p in {0,1}) is unique.

Because the centered L is in H, the translation ledger D
is precisely the additive span of all L images of i:
that span is invariant under L, its translations are generated
by conjugating T_i, and together with L it generates all three
cuts. Define B=Z[1/5]={m/5^n:m in Z,n>=0}. We prove the
exact identification

    D = 4 B + i B.                                      (12)

The right side contains i and is invariant under K and R,
R^(-1): real x=4u, imaginary y=v transform under R to
x'=(3x-4y)/5=4(3u-v)/5 and y'=(4x+3y)/5,
which again have this form. For R^(-1) change the signs
of the off-diagonal entries, with the same conclusion.
Thus D is contained in the right side.
Conversely R+R^(-1)-I=(1/5)I as a rational linear map.
For any d in D, R d+R^(-1)d-d=d/5 belongs to D.
This produces i/5^n for all n. Also R i=(-4+3i)/5, so
subtracting 3i/5 gives -4/5, hence -4 in D.
Iteration of division by 5 now generates all of 4B+iB.
This proves equality rather than merely exhibiting a few
large denominators. The extension splits because the
centered L is present, but the lattice is not finitely generated.

**Consequences for exact memory.** Every d in D is divisible
by 5^n in D for every n. Thus every additive map f:D->Z
is zero: the integer f(d) must be divisible by every 5^n.
No finite collection of integer additive coordinates can
retain nonzero D. Adding finitely many finite-valued phase
channels still cannot inject this infinite D, even when
orientation is known. The statement is about specified
additive readouts, not arbitrary encodings or unbounded
precision phase encodings. Two exact rational coordinates
suffice for the full translation. They are minimum among
rational-linear coordinates because D spans Q^2
(and any one rational linear functional has a nonzero
rational direction, which can be scaled into 4Z+iZ).
If only the first free coordinate is visible, the hidden
subgroup is iB; one extra rational coordinate suffices there.

This differs from CRD-6's expanding dyadic generator sequence:
here only THREE FIXED involutions already generate all
denominator levels. Exact word recognition can have constant
rational rank while requiring an unbounded arithmetic scale
for the ledger. It also separates a finite UGD phase
decoration from the actual infinite orientation group.
No unproved uniform lattice closure is imported.

## NCR-6. Minimum relative ledger rank for finite orientation

Assume D is finitely generated (in particular NCR-2's finite-L
case), and retain the actual full orientation A. Choose
a rational linear visible map P:V->W. This theorem concerns
the translation/position part of the record: one may read
P b or P d since knowing A and the section gives their
difference. Two translations with equal visible record differ
by H_0=D intersect ker P.

Let T have as columns the finite generating displacements
of D from (7). Write q=rank_Q T, v=rank_Q(P T).
As in CRD-5, clear rational denominators to view the lattice
inside fixed integer units. Then

    h=rank_Z H_0=q-v.                                    (13)

Proof: the rational span of H_0 is exactly image(T) intersect
ker P. Indeed for any rational vector T y in that intersection,
multiply y by a common denominator to obtain a point of H_0.
The rank formula follows by restricting P to image(T).
On the free subgroup H_0 select h independent coordinate
rows; their integer readings after fixed rescaling distinguish
all hidden translation differences. Conversely any fewer
additive integer readings give a rank-deficient map from
the free h-generator group to an integer lattice; clearing
denominators yields a nonzero hidden kernel element.
Thus (13) is both necessary and sufficient for whole
operator recognition given orientation and visible coordinates.
A finite phase decoration retained in a compatible separate
sector does not change this rational rank (multiply the
integer coefficients by its finite order), but it can
change the lattice index and must remain in actual decoding.
We do not treat a finite phase congruence as a rational
coordinate.

Neither the label for the actual orientation nor its faithful
finite representation is included in h. For finite L one
can store a finite exact label. If only its determinant is
retained, the lost orientation data is a separate problem
and (13) is not full recognition. For example in NCR-4 the
translation rank is 2 and visibility of the first coordinate
gives h=1, while zero visible translation coordinates require
h=2. In the non-split example (NCR-3), D=2Z e3, so visibility
of only the first two coordinates requires h=1 even though
the direction group is finite. In NCR-5 this finite-generation
proof does not apply; indeed rational rank still 2 but no
fixed integer additive ledger exists. That is an exact
failure of the representation contract, not an extra
integer memory rank inferred by rounding.

## NCR-7. Future-complete recognition: a finite adaptive closure

Whole-operator recognition above is not the only possible
target. Suppose an observer asks only for all predicted
future linear readings of a state after arbitrary future
cut words, with known operations and fixed P:V->W.
Because the same affine continuation is applied to two
states, its offset cancels in their difference: if states
differ by z, future readings differ by P A z.
Define the row spaces of exact rational covectors

    W_0=row(P),
    W_(n+1)=W_n+sum_i W_n J_i.

Induction gives W_n spanned by all rows P A over linear
words A of length at most n. If W_(n+1)=W_n this row space
is invariant under every letter; it then stays unchanged
for every larger n. Since dimension is at most d, the
first fixed stage occurs by d-rank(P) (earlier if equality
occurs, including P=0). Let W_* be this stable space and
N=annihilator(W_*). It is the largest common J_i-invariant
subspace of ker(P): it is invariant by row-space closure,
and any invariant subspace of ker(P) is killed by every
future row. These statements remain true for infinite L;
no enumeration of L is needed.

An on-state linear observation distinguishes all the declared
future readings iff its kernel is contained in N. The least
number of EXTRA rational-linear state readings beyond P is

    rank W_* - rank P.                                  (14)

Sufficiency: append independent rows extending row(P) to W_*.
Then future rows are linear combinations of retained rows.
Their affine offsets for any known future word follow by (1).
Necessity: the combined row space must contain W_*, or its
kernel contains a vector not in N (finite-dimensional linear
duality). This same vector supplies a negative control with
the identical present but a different future. The induced
affine action descends to V/N, because N is invariant, and
its offsets are read in that quotient. Thus this is an exact
future-complete running recognition state, not necessarily
full reconstruction of the original state or of the cut word.

For whole-affine operators g,h, all-input future observations
are the same precisely when all columns of A_g-A_h and
the difference b_g-b_h lie in N: expand P A_future (g(x)-h(x))
at x=0 and then on a basis. Thus the future-complete quotient
also distinguishes the induced observable operators; it
need not distinguish the full underlying A_g,b_g.

There is a reachable-ledger variant of (14). When D is
finitely generated and A retained as in NCR-6, let O be a
row-basis matrix of W_*. Whole-translation recognition needs
h in (13), but if only all future readings are the target,
the precise required count of additional integer additive
readings (fixed rescaling of rational rows) is

    h_future=rank_Q(O T)-rank_Q(P T) <= h.               (15)

To see this, the present-blind lattice H_0 has rational span
image(T) intersect ker P. Its image under O has dimension
rank(O T)-rank(P T), since row(P)⊆row(O) and subtracting the
visible dimension counts exactly the extra future image.
Select that many independent rows of O on this span.
If fewer integer additive readings are used, their rational
linear map on a free basis of H_0 cannot have a kernel
contained in the O-kernel; otherwise its rank would at
least equal the O-image dimension. Clearing denominators
gives an actual lattice witness. The requisite rows are
integer on D after common denominator rescaling. When D is
not finitely generated, the rational state statement (14)
remains valid; the integer rescaling argument in (15)
does not. No future laboratory time or stochastic
measurement law is used.

For the native finite example NCR-4, P=(1,0) initially
misses e2. P R=(0,-1) supplies the second direction at
depth one (or use the generator RK). Thus W_*=Q^2 row space,
N=0, and both h and h_future are 1 for D=Z^2 with this P.
If all permitted linear directions are diagonal signs and
P=(1,0), the second coordinate is forever blind: W_*=row(P)
and h_future=0 even if independent hidden translations exist.
This control distinguishes predicting selected observations
from retaining the full operation. For NCR-5, using the
same P and rational J gives row rank 2 after the first
extension despite D=4B+iB having no nonzero integer additive
readings. **Observable dimension stabilizes without exact
integer arithmetic scale stabilization.**

## NCR-8. Boundary with CRD, SGC and recognition calculus

The source [AEG adaptive geometry](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md)
constructs minimal invariant word banks. [CRF and IMC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/INTRINSIC_MEMORY_CALCULUS.md)
derive future-memory rank for declared positive-linear
compressions. NCR-7 is a dual finite-word observable
quotient on the affine contract, and NCR-2–6 additionally
retain the integer/rational reachable translation subgroup
rather than replacing it by its vector-space span. Their
rank and exact arithmetic constraints are not automatically
the same as the CRF first-return kernel. SGC's conserved
generator holds for its own stationary-action hypotheses;
we supply no global Hamiltonian, elapsed time or selection law
for the arbitrary changing reflection directions.
A nonzero direction/cocycle residue is not by itself
physical curvature, entropy production, or a proof of RH.
All those links require their own admitted comparison.

The exact small Python certificate checks the frozen CRD
proof and native EMK algebra provenance, affine multiplication
and powers, finite Schreier offsets, cocycle and section
change, norm/linear-return examples, native finite group,
non-split parity, localized rational translation controls,
infinite-order mod-5 witnesses, observable closure ranks,
finite-ledger rank and negative controls. Universal results
are the written proofs, not tests. No old certificate replay
or high-scale numerical computation is performed.

Next available direction: a source-faithful rule selecting
the varying J_i and their offsets from recognition data,
rather than specifying a representation by choice. This
packet derives all stated operation memory once the
typed acts have been supplied; it does not derive the
physical applicability of those acts from zero alone.
