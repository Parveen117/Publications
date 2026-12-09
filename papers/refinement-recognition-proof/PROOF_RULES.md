# RRP-3 — Proof rules for relations under refinement

9 December 2026. Proposed calculus with a soundness theorem. These rules express already valid mathematical implications in the framework's typed proof-packet language; they do not create new axioms of arithmetic or settle an open problem by notation.

## 1. Judgements and evidence types

A typed context Gamma fixes the carrier, arrows, source, target, zero adapter, domain, exact arithmetic, admissible history and declared construction rules. A finite reading at stage d has the form

    Gamma |- (d, x_d, H_d) : R in [l_d,u_d],

where H_d retains complementary channels and memory, and the inclusion is proved with exact rational bounds. Its stage label may index a refinement, a width, a finite bank and a precision separately. These indices are not identified with physical time or with one scalar lambda coordinate.

A proof packet may contain any of the following evidence types:

    ALG          exact finite derivation with a declared universal rule;
    ENC          sound enclosure, including all omitted source terms;
    TAIL         proven all-stage modulus or complete complement bound;
    PATH         functorial typed transport, memory and target compatibility;
    SOURCE       exact actual-source identity and its dependencies;
    DOMAIN       a coverage theorem for every input in the claimed domain;
    CONTROL      a specified construction that must be rejected;
    ADAPTER      proven full-carrier to zero-reading compatibility.

A collection of ENC packets for finitely many cases is not an ALG or DOMAIN theorem. A SOURCE token cannot be supplied by choosing weights after the desired sign is seen. A CONTROL failure invalidates the proof contract.

## 2. Sound inference rules

**Exact algebra.** A derived identity R(x)=0 is accepted when every substitution and composition is legal under Gamma and the argument is given for all typed x in the stated domain. It is not inferred merely because sampled exact inputs have zero residual.

**Refinement.** From a sound enclosure I_d and a lawful arrow d->e, the next sound enclosure I_e may narrow I_d if the diagram's source, history and type conditions commute. Narrowing a projected interval does not discharge an unmeasured complementary channel. Empty intersections reject the path.

**Zero rule.** If a SOURCE/ALG/ENC/TAIL argument proves, for every k and every sufficiently deep admissible stage, |R|<=epsilon_k with a predeclared epsilon_k->0, infer R=0 in the target-faithful completed domain. A finite list of decreasing epsilon values cannot invoke this rule. If the proved quantity is only an observer shadow, infer only shadow zero.

**Ordered-evidence and bounded-error rules (RRP-5).** The stage order, scalar order and target metric have distinct types. A lawful refinement may certify I_d sqsubseteq I_e by I_e subseteq I_d. A numerical judgement x approx_epsilon y requires a sound 0<=d_Z(x,y)<=epsilon on a named carrier. Reflexivity, symmetry and triangle composition yield bounds 0, epsilon and epsilon+eta. A Lipschitz transport F with declared constant L carries epsilon to L epsilon; a general uniform transfer needs a proved modulus. A stage-dependent map must preserve a vanishing error on every claimed eventual quadrant. Raw lambda tensors have no primitive numeric order merely because a diagram carries arrows.

**Derived equality introduction (RRP-5).** For fixed separated-metric targets, sound bounds d_Z(x,y)<=epsilon_k for every k with a predeclared epsilon_k->0 derive x=y. For two-depth processes additionally prove joint Cauchy completion and an eventual **cross-distance** bound on every product quadrant; then their completed targets agree. A rational interval hull with an all-stage shrinking width is an exact scalar instance. In a pseudometric or nonfaithful observer, derive only quotient or observer identity. A one-sided sign inequality derives nonnegativity under the sign rule below, not equality.

**Equality use and lifting (RRP-5).** Exact equality supports well-typed substitution. Observer identity supports only predicates factoring through that observer. To lift to a target, prove target factorization through the observer or a source-specific inverse error modulus that also closes the complementary memory tail. To push an approximate identity through a moving frame, prove the relevant error transfer; legal pointwise maps alone are insufficient. See [the ordered-equality theorem](ORDERED_EQUALITY_THEOREM.md) for proofs and counterexamples.

**One-sided sign rule.** If for every k, q(x)>=-epsilon_k on the stated complete domain and epsilon_k->0, infer q(x)>=0. If for one stage q(x_d)>=delta and a sound total transfer error is <delta, infer strict positivity for that x. Both statements require the actual source and a sound transfer of every omitted term; positivity of a finite principal block alone is insufficient for an unrestricted domain.

**Negative-witness rule.** If q(x_d)<=-delta and a sound upper bound on |q(x)-q(x_d)| is <delta, infer q(x)<0. An excluded negative witness is not itself a global positive proof.

**Reference-transport rule.** From an exact claim P_d(x) and a coherent, typed refinement transport satisfying P_e(t_ed x) iff P_d(x), infer P_e(t_ed x). For quadratic readings a change of coordinates T must also transport the form by Q_T(z)=Q(T^(-1)z), unless T is proved to preserve Q. To transfer a specific error certificate, require its own monotone bound map or recalculation; shared truth alone does not sharpen an interval.

**Nested-depth rule.** A joint bound beyond independent thresholds permits an unordered joint limit and, when the iterated limits exist, identifies their value. A specified cofinal schedule with its own modulus proves only the value along that schedule. It cannot license interchange of iterated limits or a joint limit without a separate joint/uniform hypothesis. Separate iterated limits do not license an unordered joint limit.

**Domain-coverage rule.** From proofs on a family of domains D_K and a theorem that their union contains every input in D, infer a D-wide statement only if the local proof has the required quantifiers for every K, respects overlaps, and handles changes of source/domain at their boundaries. A tested list K=1,...,K_0 is not a proof of the generator for all K.

**Zero-adapter rule.** A native theorem may be read in the zero chart only if the zero specialization is typed, compatible with the construction and lawful transport, and the particular claim is preserved: prove P_lambda(x) implies P_0(pi_0 x), or an explicitly typed target-interpretation square. A zero-chart theorem lifts back only with a faithful lifting theorem; a non-injective projection cannot create one.

## 3. Soundness theorem for finite proof DAGs

Let a finite directed acyclic proof graph contain typed nodes and only the rules above. Suppose every leaf axiom and source identity is true in the declared model; every enclosure is sound; every asserted all-stage modulus, domain-coverage lemma and path/adapter compatibility has a valid written proof; and every CONTROL behaves as declared. Then each terminal judgement is true in its stated typed domain.

Proof: order the finite DAG topologically and induct on its nodes. At a leaf the assertion is true by hypothesis. ALG, PATH and reference/adapter rules preserve truth by their declared equalities and commutative diagrams. ENC and refinement preserve sound inclusion. TAIL and ZERO follow from the Archimedean implication: a nonnegative number no greater than epsilon_k for all k with epsilon_k->0 must be zero. RRP-5's ordered-evidence rules preserve nested inclusion; its bounded-error rules preserve sound inequalities by the triangle or declared transfer modulus. Its equality introduction uses metric separation, joint completion and target faithfulness at the exact strength recorded in the node; quotient equality never licenses full-record substitution. The one-sided sign and negative-witness rules follow by their respective inequalities. Nested-depth conclusions follow only at the strength of the declared bound (joint or scheduled); DOMAIN conclusions follow from the proved coverage hypotheses. Each node is therefore true, so the terminal node is true. If a required leaf is missing, the graph has status INCOMPLETE, not PROVED.

This is a proof of the calculus's conditional soundness. It does not verify arbitrary leaf theorems, ensure every true statement has a certificate, or establish completeness/decidability of the calculus.

## 4. Worked uses and stopping points

**Pythagoras.** A declared real symmetric or complex Hermitian positive pairing B and two changes u,v with Re B(u,v)=0 provide an ALG derivation Q(u+v)-Q(u)-Q(v)=0. Alternatively, an all-stage sound two-sided bound |Re B(u,v)|<=epsilon_k/2 proves that zero residual by derived equality; a one-sided bound cannot. Reference transport either preserves B or co-transports it; refinement of the length reading gives sound numeric enclosures for sqrt(Q(u+v)). Deriving B from full native cuts remains a separate ADAPTER/foundation obligation.

**Square root of two.** An exact rational bisection invariant l_n^2<=2<=u_n^2 and width 2^(-n-1) is an ENC and TAIL proof. The resulting positive value c has |c^2-2|<=3·2^(-n-1) at every stage, so the ZERO rule establishes c^2=2.

**Riemann Hypothesis.** The conditional RH gate in RH_PROOF_GATE.md asks for SOURCE, ENC, TAIL and DOMAIN proofs for every integer width cap K and precision j using the *actual* arithmetic form. Presently only the declared bounded width result through L=1 is recorded; the all-K certificate generator is absent. The calculus must report INCOMPLETE. Its negative controls reject attempts to promote a finite moment prefix or a source-independent cut invariant into the missing sign.

## 5. Adversarial checks and status

The exact two-depth array f(n,m)=1 for m>=n and 0 otherwise defeats the nested-depth rule if only separate iterated limits are used. The MR-03 scalar-shadow/memory pair defeats the PATH rule if memory is discarded. CLA-T3 defeats any domain rule that promotes an arbitrary fixed finite moment prefix to all-degree positivity. A shear with an unchanged Euclidean form defeats a reference rule that silently treats arbitrary frames as isometries.

Status: rule soundness PROVED_ALGEBRAICALLY under declared leaf hypotheses, including RRP-5's separated-target and quantified-modulus premises. Universal completeness of the calculus, automatic source proof discovery, full native lambda-carrier construction, arbitrary formal-assistant verification, and all-width arithmetic positivity: OPEN.

Sources:
- Publications/papers/refinement-recognition-proof/FOUNDATION.md@codex/refinement-recognition-proof-20261209 (scalar enclosure).
- Publications/papers/refinement-recognition-proof/COHERENCE_THEOREM.md@codex/refinement-recognition-proof-20261209 (exact path descent and conditional completion).
- Publications/papers/refinement-recognition-proof/RH_PROOF_GATE.md@codex/refinement-recognition-proof-20261209 (actual-source universal target).
- Recognition-Kernel-Framework/theorum/morphic_recognition/RNKE_PROOF_PROTOCOL.md@744ec1882d65a32f15fb732109c9f8c42350640b (proof-obligation and negative-control discipline).
