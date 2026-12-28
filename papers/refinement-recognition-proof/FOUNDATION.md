# Refinement-recognition proof: a first formal calculus

9 December 2026. Research draft. This note develops a proof language from rational refinements and recognition histories. It states a mathematically proved interval layer under explicit assumptions, a conditional lift to the native carrier, and the remaining foundational obligations. It does not claim that rational interval completion or the Pythagorean theorem are new.

## 1. Intended reading

A finite reading is a bounded claim about a relation; refinement changes the available resolution. A proof is a finite description of rules that hold at every admissible refinement, together with a means to close the remaining uncertainty. The source of truth is the relation and its invariant transport, not an observed sequence of increasingly convincing decimals. No physical elapsed time is inferred from refinement depth.

Rational endpoints are repeatable reference marks. They are dense and do not have privileged ontological status as fixed points. Both rational and irrational values admit narrowing rational enclosures. A finite exact descriptor, such as the unique positive solution to t^2=2 inside [1,3/2], can identify an irrational without listing its digits.

## 2. Native datum and typed interface

Declare a full lambda/compass operator carrier C_lambda with typed cuts, admissible arrows gamma, lawful composition, retained complementary channels, a recognition record R_lambda, and a history/memory record M_lambda. Declare source/target types and a transport T_gamma on both records before evaluating a target claim. The zero-reading functor pi_0 is an adapter, not the primitive carrier. A scalar interval reading s_lambda from a specified record to rational intervals is an additional adapter.

A native proof packet names: carrier and domains; exact claim; construction and allowed arrows; transport and composition/cocycle law; source and target records including complementary memory; a separating target observer; finite invariants; explicit tail or stabilization modulus; negative controls; and the zero-specialization equation, where justified:

    pi_0(Construct_lambda(inputs)) =
        Construct_0(pi_0(inputs)).

This packet supplies the necessary target to attempt a native theorem. No abstract interval computation alone establishes the existence of C_lambda, a derived positive form, memory faithfulness, or this compatibility equation.

## 3. Exact scalar refinement layer

Let D be a directed set of finite reading stages. A rational enclosure is I_d=[l_d,u_d] with l_d,u_d in Q and l_d<=u_d. A refinement arrow d -> e must satisfy I_e subset I_d; a stated modulus N(k) guarantees width(I_d)<2^(-k) for every d>=N(k). Assume a bounded initial stage d_0 below every stage, nonempty compact intervals, and at least one cofinal refinement path. Directedness gives the finite-intersection property: finitely many stages have a common later stage whose nonempty interval lies in all of theirs. Compactness of I_(d_0) gives a nonempty total intersection, and the width modulus makes it a singleton x. In a countable chain, this is the familiar nested-interval theorem; equivalently, the rational lower endpoints have a least-upper-bound completion. The ordinary real completion is used here as an explicitly declared scalar adapter, not silently installed as the native ontology.

Two paths A and B identify the same scalar x precisely when every I_n^A meets every I_m^B, provided both chains are nested closed nonempty and shrink to a point. Proof: if their limiting points differ, sufficiently short enclosing intervals are disjoint; if they agree, each pair contains that point. A practical common-refinement certificate chooses, for each n,m, a nonempty rational K_(n,m) contained in I_n^A intersect I_m^B, with coherent restrictions at deeper stages. The rational K may be a singleton when the common point is rational; if the two intervals only touch at an irrational point, rational K need not exist. For rational endpoints their intersection endpoints are rational, so any nonempty intersection is itself such a rational interval.

This is scalar identity only. A framework recognition class additionally requires recovered middle identity, lawful transport, and closing or lawfully ledgered phase, scale, complementary memory, residue and holonomy. Two equal projections can carry different histories.

### Theorem RRP-1 (sound enclosure proof)

Let F be a declared real-valued relation on the completed scalar domain and x the point recognized by a nested rational refinement. Suppose a finite rule establishes for *every* stage d that F(x) belongs to the certified rational interval J_d=[a_d,b_d]. Suppose a predeclared bound eps(k) tends to zero and, for every d>=N(k), J_d is contained in [-eps(k),eps(k)]. Then F(x)=0.

Proof: |F(x)|<=eps(k) for every k. If |F(x)|>0, choose k with eps(k)<|F(x)|, a contradiction. The finite rule must justify membership and all-stage tail bounds; checking a finite list of stages does not establish the premise.

In many applications a sound inclusion extension F# provides F(I_d) subset J_d. Continuity with a proved modulus can make width(J_d) tend to zero, but continuity alone does not force J_d toward zero. A separate exact invariant, isolation rule or zero-centering certificate is required. An alternative proof of nonzero uses a finite stage at which 0 is excluded from a sound enclosure.

### Theorem RRP-2 (path transport)

If A and B have the common-refinement property above, a proved relation F(x)=0 about their identified scalar has the same truth value on both paths. This follows because both paths identify x. To transport a *certificate* to B, one must additionally give a proof-transport map from A's enclosures to B's, or an independently proved effective enclosure modulus on B. Soundness alone does not make B's existing enclosures arbitrarily sharp: the permanently loose bound [-1,1] is sound for F(x)=0 but never certifies its closure. A native analogue requires additionally that T_gamma preserves the claimed record or transports its pairing and memory, and that composed transports agree. Scalar path identity alone gives no native path independence.

## 4. Pythagoras as a relational recognition theorem

In a *declared positive quadratic representation*, let u and v be changes from a recovered common source, with a derived real symmetric bilinear or complex Hermitian pairing B, quadratic reading Q(w)=B(w,w), and typed additive composition law. The right-angle condition is B(u,v)=0 (or Re B(u,v)=0 for complex Hermitian readings). Then

    Q(u+v)=Q(u)+Q(v)+2 Re B(u,v)=Q(u)+Q(v).

If Q(u)=a^2, Q(v)=b^2, Q(u+v)=c^2, we obtain c^2=a^2+b^2. This is an algebraic proof for the declared representation. It neither requires numerical convergence nor derives positivity/pairing from raw cuts. The foundational task is to derive B and its composition law on the full carrier, preserve the relevant complement, and prove the zero-reading recovers this familiar formula.

For (a,b)=(1,1), construct a rational interval path I_0=[1,3/2]. At each step bisect I_n at rational m. Retain [m,u_n] when m^2<2, otherwise retain [l_n,m]. The initial inequalities l_0^2<=2<=u_0^2 and l_n>=0 persist. Each width halves. Thus the unique recognized c satisfies c^2=2: at each stage l_n^2<=2<=u_n^2 and u_n^2-l_n^2=(u_n-l_n)(u_n+l_n)<=3 width(I_n) ->0. The exact finite descriptor (t^2-2,1<t<3/2) already identifies c; bisection supplies a resolution process and an independently checkable tail law. The formula for the diagonal is exact even though the decimal is unending.

A moving reference does not automatically preserve Q. If T is invertible, transport the form by Q'(z)=Q(T^(-1)z), or restrict T to Q-isometries; then Q'(Tu+Tv)=Q(u+v). A shear of the usual plane sends the orthogonal pair (1,0),(0,1) to (1,0),(1,1), which is not orthogonal under an *unchanged* Euclidean dot product. Thus a reference-independent Pythagorean theorem needs a declared co-transport of the pairing, not just repeated zooming.

## 5. Convergence inside convergence

For two independent depths n and m, a claim of joint stabilization requires:

    for every eps>0, there are N,M such that
    all n>=N and m>=M have defect(n,m)<eps.

A certified monotone modulus may instead control a cofinal diagonal schedule, but then the theorem must specify that schedule and cannot claim all joint paths. Nested sequences of limits alone are insufficient. Exact negative control: f(n,m)=1 if m>=n, and 0 otherwise. For each fixed n, lim_(m->infty) f(n,m)=1, so lim_(n->infty) lim_(m->infty) f=1. For each fixed m, lim_(n->infty) f(n,m)=0, so the reverse iterated limit is 0. No joint limit exists. This is the mathematical reason to retain reference-change history and a joint tail bound.

A second negative control: I_n^A=[0,2^(-n)] and I_n^B=[1-2^(-n),1] both shrink, but to different points. Shrinking by itself gives no cross-path identity. A third: equal scalar shadows with different memory or nontrivial loop holonomy fail native recognition even when every scalar interval matches.

## 6. Definition: proof-bearing refinement

A proposed theorem is *proved relative to its declared carrier and rules* only if:

1. The target and representation are typed, and all assumptions and dependencies are named before the proof.
2. Every step is a lawful arrow or an exact identity. The invariant and any necessary correction are specified before seeing the target residue.
3. All finite enclosures are sound; a uniform tail/stabilization theorem closes the infinite quantifier. Nested depths have an explicit joint modulus for unordered convergence; a stated cofinal schedule certifies only convergence along that schedule.
4. Competing reference paths have a common-refinement or typed transport certificate; target-faithful memory, complementary channels and recovered middle identity are checked where the claim needs them.
5. The statement gives the exact domain and shows how a counterexample would be rejected. Finite computation is labelled calibration; the universal mathematical argument is written separately.

This definition is a proposal for *proof discipline*. RRP-1 and the conditional algebraic Pythagorean identity are the results proved here. The construction of a universal native lambda-carrier and target-faithful completeness theorem remains open. Calling this a wholly new branch solely because rational intervals are refined would ignore existing interval and constructive mathematics; the prospective contribution is the typed recognition/transport/memory proof language and a genuinely useful theorem that cannot be obtained just from scalar completion.

## 7. Sources and status

- Recognition-Seam primitive-to-completion hierarchy, Recognition-Kernel-Framework/theorum/27_rsc_primitive_to_completion_hierarchy.md@744ec1882d65a32f15fb732109c9f8c42350640b: stabilized morphic objects, recovered middle identity, recognition-Cauchy completion and predeclared Smriti tails.
- RNKE proof protocol, Recognition-Kernel-Framework/theorum/morphic_recognition/RNKE_PROOF_PROTOCOL.md@744ec1882d65a32f15fb732109c9f8c42350640b: proof obligations, negative controls, and limits of finite verification.
- CHD-2 binary invariant synthesis, Publications/papers/native-cut-generated-history/BINARY_INVARIANT_SYNTHESIS.md@0abd7a7e920d485c3e9fd9903a82e141b5c81f1c: positive quadratic records and exact sqrt(2) descriptor.
- Recognition return R2, Recognition-Kernel-Framework/research/recognition_return/r2/README.md@744ec1882d65a32f15fb732109c9f8c42350640b: exact finite rational enclosures and an explicit case where unique tail-independent completion fails.

Status: RRP-1 and the stated conditional algebraic identities are PROVED_ALGEBRAICALLY using standard scalar completion and quadratic algebra; scalar path identity and the counterexamples are PROVED_ALGEBRAICALLY. Native-carrier derivation, faithful path-memory completion, universal reference transport and physical interpretation are INCOMPLETE. No proof-assistant or independent novelty/priority verification is claimed.
