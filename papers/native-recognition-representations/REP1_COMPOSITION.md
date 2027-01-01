# REP-1 — Compositional prepared recognition and exact interface memory

Monty · 1 January 2027 · continuation of [REP-0](THEOREM.md).

## Audit and design decision

This is **not** another general representation engine or a repeat of
static sufficiency, joint recognition, or the representation horizon.
REP0-T1–T5 already provide the minimal prepared carrier, the Hankel rank,
finite equivalence, typed zero-specialization, and the compressed
returning-memory obstruction. The separate [RIP v0.1 application
adapter](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c04496f559a95fb9aac2548182050733fb48f705/applications/recognition_unified/REPRESENTATION_INTEROPERABILITY.md)
already implements exact linear task-factorization and typed transfers.
The research-branch URRC, RHT, JRSR and MPRC already treat general
future/context quotients, joint gluing, semantic cost, and horizon
obstructions; see the [pinned audit](REP1_SOURCE_MAP.md).

The **missing interface investigated here** is compositional use of
REP-0 prepared representations: when can an engine replace a component
by its minimum carrier without changing the responses of a larger
interconnected system? Which hidden memory is indispensable when
several noncommuting labelled operators cross one cut? When is a finite
layer a lawful representation rather than a truncation? These are
different questions from simply choosing an instantaneous application
coordinate system.

Use precisely REP-0's declared finite-dimensional vector spaces over
the characteristic-zero cut-complex field F, with lawful labelled
actions A_s=rho(s), preparation B, paired observer/target O=(C,L).
Use ordered words with the rightmost action first. All maps are
linear unless explicitly declared otherwise. A source may be reduced
to its reachable span R=span{A_w Bu}; let N be REP0-T1's all-future
invisible subspace. The symbol port means a declared typed preparation
or readout map; it does not imply that an instrument exists. If repeated
input injection is not an admitted operation of an application, the
interconnection below is a conditional engineering contract, not a new
law of the source. No new positive pairing, physical clock, Hilbert
primitive, UGD carry law or universal physical equivalence is introduced.

## REP1-T1 — Hierarchical sufficient prepared representations

Restrict to R before taking a quotient. Let q:R→W be a surjective linear
map. The following are equivalent:

1. There exist descended generator actions, preparation and readout
   satisfying q A_s=Ā_s q, qB=B̄ and O=Ōq.
2. ker q is invariant under every A_s and is contained in N∩R.

**Proof.** (1) implies invariance by intertwining. Moving q across
each word gives O A_w=Ō Ā_w q, so every element of ker q has zero
future response. For (2), set Ā_s(qx)=q A_s x and Ō(qx)=O x.
Invariance and the empty-word observation condition make these
definitions independent of the representative. Set B̄=qB.
Any relation among the original actions on R also holds on W:
apply the difference of the two sides to qx and use surjectivity.
Induction gives the same responses for every word. QED.

This is an intermediate-representation form of REP0-T1/T4 and
N03, not a new foundational premise. The admissible intermediate kernels
are exactly the invariant subspaces K⊆R∩N. Their sums and intersections
are again admissible (no assumption of a full lattice of physical
measurement cuts). If K⊆J are admissible, there is exactly one
surjective compatible map R/K→R/J sending [x]_K to [x]_J,
with kernel J/K. Thus a nested hierarchy legitimately descends,
and dimensions telescope. If a chain has kernels K_0⊆...⊆K_m,
the accumulated removed **linear coordinates** are dim K_m−dim K_0,
not a bound on computation time, bit count or physical entropy.
Every such quotient factors uniquely onto the REP0-minimal
R/(R∩N); equal response does not imply equal full state.

For an invertible typed transformation X'=T X, actions conjugate,
input is TB, output is OT^{-1}. Every word response and its rank
are identical; the two carriers are strongly isomorphic. Conversely
REP0-T2 supplies exactly such an intertwiner on the respective
minimal carriers. Additional named structure (pairing, dagger,
topology, positivity, cut, units) is preserved only when its own
intertwining/compatibility identity is supplied. In particular q
is NOT automatically a homomorphism of operator algebras or an
isometric embedding. The source-to-readout zero-specialization
requires the extra algebra and typed boundary equations in REP0-T4.
RIP's instantaneous sufficiency is only the empty-word part of this
all-future criterion.

## REP1-T2 — Port-complete compositional substitution

For each of finitely many prepared components i, let (R_i,A_{i,s},B_i,O_i)
be its reachable restriction and q_i its minimal quotient. Let global
external inputs u_k, a declared label s_k, and the joint present
readout y_k=(O_i x_{i,k})_i be available. An admitted port wiring can
set each new input v_{i,k} by any specified deterministic typed rule

    v_{i,k}=F_{i,k}(s_k, y_k, u_k)
    x_{i,k+1}=A_{i,s_k} x_{i,k}+B_i v_{i,k}.

One may let the label selection be a deterministic function of prior
readouts and external inputs too. All selected actions must be
admitted. This is an explicitly declared ordinary finite update
model; it does not assert that every native partial Morphic overlay
is such a sum or that its environmental control rule is known.

**Theorem.** Replacing every component by its REP0-T1 minimal
representation, keeping each declared port and the same wiring,
preserves every global output under every admitted ordered history
and every external input sequence. This holds for arbitrarily
nested finite networks composed in this way, including nonlinear
deterministic port feedback. Initial states must have corresponding
reachable classes; in particular prepared states B_i u_i do.

**Proof.** R_i is invariant under every A_{i,s}, contains im B_i,
and is linear, so these recurrences stay in R_i. At a step assume
z_i=q_i x_i. Then the respective port outputs agree; the deterministic
wiring and any label choice give the identical typed v_i. Apply q_i
to the update to obtain z_i^+=Ā_{i,s} z_i+B̄_i v_i, proving the
induction hypothesis for the next step. The initial condition starts
it. For a nested group, expose only its declared ports and compose the
proved state projection with the parent wiring. Induction on depth
proves nested substitution. This does not reclassify a nonlinear
feedback group as a finite linear REP-0 system or claim its minimality. This does not require
joint state recovery, common physical source, commuting updates, or
any independent choice of hidden variables. QED.

For linear feedback with all component input and output ports
exposed, the direct-sum carrier has
D_s=diag(A_{i,s}), B=diag(B_i), O=diag(O_i). Use a label catalogue
whose component projections contain all local labels (e.g. a product
of local catalogues with identities where needed). Let F_s map the
joint output to joint input and M_s=D_s+B F_s O. In the unfedback
system prepared reachability and invisibility are respectively
the sums of the local reachable and invisible spaces, because both
input and output maps expose every component separately. The coupled
system has exactly the same reachable and invisible subspaces:

    R(M,B)=R(D,B),     N(M,O)=N(D,O).                (REP1.1)

Indeed M_s−D_s has image contained in im B; every subspace containing
im B is invariant under M_s iff invariant under D_s. This proves
the first equality by minimality of the reachable closure. On any
subspace contained in ker O, M_s−D_s vanishes, so invariance for the
two catalogues is equivalent. The largest invariant subspace inside
ker O is therefore identical, proving the second. REP0-T2 now gives

    rank H_coupled = sum_i rank H_i.               (REP1.2)

Thus no extra linear state dimension is forced **by this declared
port-only feedback** when all interface ports remain exposed; no
claim is made about minimal dimension after external preparation or
readout is restricted, when further quotienting may be possible.
The response family itself generally changes under feedback; only
the minimum dimension and the valid substitution are asserted.

Newly wired actions M_s need not satisfy the algebraic relations
of the old D_s (e.g. M_s^2=I need not hold). This theorem is for the
new actual labelled action catalogue, represented in the free word
algebra or a quotient by its separately verified relations. It
does not silently transport cut, grading or dagger to a modified
source.

### Exact obstruction to bypassing the ports

Let A=[[1,0],[1,1]], B=e1, O=e1^T. The scalar response O A^k B=1
for every k≥0. The reachable span is the whole two-coordinate
carrier (Ae1−e1=e2), but e2 is future-invisible; the minimum has
one coordinate. A new internal action K=[[0,1],[1,0]] swaps e2
into e1. Then OK e2=1, and qK no longer factors through q=O.
This is not a port-only update: its difference from the old action
does not vanish on ker O. The old minimum cannot be used to certify
the enlarged task. More generally, for an arbitrary proposed
linear cross-map E_ij from component j to i, a declared local
quotient descends that map iff E_ij ker q_j⊆ker q_i, and the map
preserves the prepared reachable restrictions when those restrictions
are being used. Necessity and sufficiency follow from well-definedness
on cosets. If these tests fail, extend the input/reachable
contract or use the existing N03/MR-05 future-closure repair on
the actual expanded typed catalogue. Do not infer the omitted
directions from a previously sufficient readout.

## REP1-T3 — Ordered multi-label complementary return law

Here we apply REP0-T5 and the corner calculus of IMC-1–3.
Let P be any declared idempotent and Q=I−P; write the supplied
carrier as V_P⊕V_Q. No orthogonality is needed for this algebraic
part. For every *full* admitted labelled action use blocks

    A_s = [[D_s, B_s],
           [L_s, T_s]],

where D_s is the visible corner, B_s:V_Q→V_P, L_s:V_P→V_Q,
T_s:V_Q→V_Q. These symbols are local corner names, not new
primitives. In particular the full actions preserve any declared
native relations; their corners individually need not.

For a chronological word (s1,...,sk), write the full state
(x_j,h_j), j=0,...,k. Direct iteration gives

    h_k = T_sk ... T_s1 h_0
          + sum_(j=0)^(k−1) T_sk ... T_s(j+2) L_s(j+1) x_j,
    x_(k+1) = D_s(k+1) x_k + B_s(k+1) T_sk ... T_s1 h_0
          + sum_(j=0)^(k−1)
                B_s(k+1) T_sk ... T_s(j+2) L_s(j+1) x_j.       (REP1.3)

An empty product is the identity. Induction on the hidden recurrence
proves the first equation; substitution proves the second. The
coefficient for an excursion leaving through t, traversing hidden
word w, and returning through s is the ordered matrix

    G(s,w,t)=B_s T_w L_t.                            (REP1.4)

One generator recovers IMC-1 and the first-return kernel. For two or
more labels, an average, an unordered histogram, or replacing
T_w by a product in another order is not an exact operation.

**All-word compression criterion.** With all visible preparations
allowed and h_0=0, replacing every action by D_s reproduces every
visible word response iff G(s,w,t)=0 for every s,w,t.

If all G vanish, (REP1.3) reduces to x_{k+1}=D_s(k+1)x_k.
Conversely, if a nonzero G exists choose one whose hidden word
has minimum length m. For the chronological word t,w,s of length
m+2, expand its visible corner by inserting P+Q between actions.
Every term other than the all-visible product is a product
containing a visible-to-hidden-to-visible excursion. A proper
excursion has fewer than m internal hidden steps and is zero by
minimality. The only possible nonzero additional term is the
full excursion G(s,w,t), a contradiction to all-word equality.
This proves the criterion and the existence of an actual ordered
witness, not a statistical uncertainty statement.

There is a finite exact gate: let d=dim V_Q and let l be the rank of
the combined departure map [L_t]_t. If l=0, every G is zero.
Otherwise form R_j=span{T_w L_t v: |w|≤j}. R_0 has dimension l,
strict increases add at least one dimension, and equality at
successive levels implies permanent stability. Hence R_(d−l)
has stabilized. All G vanish iff B_s kills R_(d−l) for every s.
Equivalently, testing all compressed ordered words through length

    d−l+2 ≤ d+1                                   (REP1.5)

suffices to certify all-word compression. This sharpens the
general dimension comparison gate REP0-T3 for this specific
block structure; it is a finite declared-carrier test, not a
claim of a polynomial enumeration of all words. The same test
can be implemented by subspace closure instead of enumerating
the exponentially many words.

Sharp example: take the cyclic shift on d+1 basis vectors
(e0,...,ed), A e_j=e_(j+1 mod d+1), P onto e0. Then l=1.
All returns of lengths 1,...,d vanish while P A^(d+1) P=P.
For d=2 this already gives zero one- and two-step return but
nonzero three-step return. Even with just a single label,
testing a two-factor generator corner need not see longer memory.
This does not contradict REP0-T5's multiplicativity criterion
for **all** pairs in a dagger-closed positive algebra.

## REP1-T4 — The minimal compositional hidden representation

Use the same split. Define

    H_R = span{T_w L_t v : all w,t,v∈V_P},
    H_N = {h∈H_R : B_s T_w h=0 for all s,w}.

Both are invariant under all T_s, and H_N lies in each ker B_s.
Give the hidden system the concatenated input L=[L_t]_t and stacked
output B=[B_s]_s, keeping the labels, with internal generators T_s.
This is an admitted prepared **hidden word system** over its
actual free word algebra. We do not assume that compression T_s
represents the original algebra A_Lambda. REP0-T1/T2 give its
minimal state H_R/H_N and Hankel rank

    m = rank H_return = dim H_R−dim H_N,
    H_return[(s,v),(w,t)]= B_s T_v T_w L_t.           (REP1.6)

This is a block matrix with scalar coordinates resolved only when
calculating rank. A finite exact computation uses reachable and
observable span stabilization, with word lengths bounded by d−1
on the nonzero hidden spans. The formula needs no positive norm.
It is the multi-generator extension of the one-operator
first-return memory in IMC-2/3, not a new claim about its proofs.

More strongly, for the **full original action catalogue, preparation
of every visible vector** via v↦(v,0), and full visible readout
(x,h)↦x, the minimum full recognition state dimension is exactly

    rank H_full = dim V_P + m.                      (REP1.7)

**Proof of reachability.** The space V_P⊕H_R contains the prepared
visible states and is stable under every full generator, so contains
the full reachable subspace. Conversely the reachable span contains
all visible states. From A_t(v,0), subtract its visible component to
obtain (0,L_t v). If (0,h) is reachable, applying A_s and subtracting
its visible component gives (0,T_s h). Iteration and linear
combinations give (0,H_R). Thus the two spaces coincide.

**Proof of invisibility.** A future-invisible state has zero visible
component by the empty-word readout. Along any sequence with zero
visible outputs its hidden evolution is just T_w h. The condition
that every next visible output vanish is exactly B_s T_w h=0 for
all w,s. Conversely these equations make the hidden state invisible
for every full word by induction. Thus the intersection of the
invisible and reachable subspaces is 0⊕H_N. Apply REP0-T1/T2
to obtain (REP1.7). This supplies both an attaining recursion
(x,[h]) and the exact lower bound over all linear realizations
of the declared prepared full-visible response, not only over
coordinate truncations. QED.

If fewer visible preparations or a restricted target are declared,
the same state is sufficient on that subtask when its inputs and
readout factor through it, but the lower bound need not be necessary.
If a new port accesses directly into the hidden complement, the
hidden prepared span must include that incoming preparation.
No blanket claim is made about finite nonlinear encodings, physical
energy, or compressed byte size.

### EMK / UGD exact example

Use REP-0's actual R,K on F^2 and P=e1e1^T. For the two labels
R and K,

    D_R=D_K=T_R=T_K=0,
    L_R=L_K=1,   B_R=−1,  B_K=1.

Thus B_s L_t is nonzero, hidden Hankel rank is one, and the full
minimum with visible dimension one is two cut-complex coordinates.
The ordered words RR and KK give opposite signs, and a one-coordinate
visible corner loses both. The full two-channel operator algebra
obeys R²=−I, K²=I, RK=−KR; the visible corner maps alone do not.
The two-coordinate solution is the inherited EMK source, not a
physical time model or a substitution of UGD stored-state digit
carry for associative multiplication. A reduced coordinate count
does not replace the full native algebra.

## REP1-T5 — Λ tower hierarchy and the finite-horizon boundary

Use the *actual* LTN-1–3 result only on its declared real algebraic
reciprocal-cut cyclic source (real field, not silently complexified).
With Z,J its two involutions, W=JZ, seed e, K_n the span of W^k e
for |k|≤n, LTN gives K_n⊊K_(n+1) and dim K_n=2n+1 on
its actual arithmetic source. LTN-3 independently proves no
global algebraic pairing radical; no RH-dependent positivity
is invoked. Put O(x)=B_L(e,x) (the supplied scalar pairing) and
admit Z,J, hence W and W^{-1}, among ordered words.

**Claim.** On every K_n an all-future representation of this
scalar target must be injective. In particular a finite
prepared linear carrier cannot reproduce the entire admitted
infinite word response.

Proof: every cyclic vector is a finite linear combination of W^k e.
By preservation of the pairing under W,
B_L(W^k e,x)=B_L(e,W^{-k}x)=O(W^{-k}x). If all such future
readouts vanish for x∈K_n, then x pairs to zero with the entire
cyclic space, hence is zero by the LTN-3 radical theorem. An
all-future sufficient linear observation on K_n must therefore
have zero kernel and rank at least 2n+1. These unbounded lower
bounds forbid a finite full-response realization: its infinite
word-response matrix would have finite rank, whereas the
future-response columns of each K_n span an independent
2n+1-dimensional space. Any finite independent family of full
response sequences is already independent on some finite set
of coordinates (descending annihilator kernels in a finite
coefficient space stabilize as constraints are added), so the
finite-submatrix Hankel definition in REP0-T2 has unbounded rank.
QED.

This converts the inherited LTN infinite-carrier result into the
actual representation-admission gate. The strict K_n is a word-radius
preparation space, **not an invariant quotient or a time step**.
For example W W^n e=W^(n+1)e leaves it by strict independence.
An arbitrary finite corner compression cannot be identified
with the next level or the exact all-future quotient. A finite
declared horizon can have a smaller rank and can be legitimately
represented as such; global zero radical does not prove a finite
Gram bank nondegenerate, much less positive. This argument imports
the LTN source result and proves its adapter consequence, not an
independent proof of the fundamental arithmetic facts, RH, or
a new positivity theorem. No limit or Hilbert completion is used.
The LTN rational-germ exception remains unchanged.

## REP1-T6 — Universal application admission contract

The results yield a proof-first interface rather than another
implementation. For each planned URRL application:

1. Declare source, prepared inputs, observer/target ports, ordered
   lawful actions and ability (if any) to inject new inputs.
2. Specify which future words/contexts the application must preserve.
   Derive a sufficient quotient with T1; prove a typed specialization
   separately when changing source algebra (REP0-T4).
3. For a layered/wired architecture, check T2 (or the actual
   cross-map conditions and existing typed-closure repair). Do not
   claim equivalence for a coupling absent from the port contract.
4. Where the cut removes a complement, use T3/T4 to decide whether
   the discarded memory returns under admitted future words and,
   when applicable, how much linear state is necessary.
5. If layers are radius truncations, use a declared finite-horizon
   target unless full invariant closure has been proved (T5).
6. Only then select direct calculation or the existing RIP/URE
   adapter. A static exact readout, a response-identical prepared
   model, an algebra homomorphism, and a norm/isometry preservation
   theorem are separate levels of guarantee.

Nothing here licenses treating environment, climate, logistics,
energy, finance or quantum state as interchangeable physical
carriers. The implementation work in RIP v0.1 remains unchanged.
URRL application adapters are deferred to a separate integration
step so that declared task/port sufficiency, rather than a
representation's name, determines the implementation.

## Evidence boundary and reproduction

The proofs above are algebraic. The [exact finite verifier](rep1_verify.py)
independently checks finite rational rank and word controls, including
the hidden complement rank, late-return counterexample, actual EMK
blocks, and feedback invariance. It uses integers and Fraction,
not numerical rank. It neither replays prior RH certificates nor
numerically tests the infinite Λ-source assertion. Its [certificate](REP1_CERTIFICATE.json)
is finite regression evidence only. No new empirical benchmarks,
universal application adapters, physical dynamics, or external
peer-review claim is made in this proof-first release.

    python papers/native-recognition-representations/rep1_verify.py
    python -O papers/native-recognition-representations/rep1_verify.py
