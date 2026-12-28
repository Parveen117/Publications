# RRP-2 — Coherent path proof transport

9 December 2026. Written theorem for the refinement-recognition proof programme. This develops the exact, clock-free transport layer from the framework's MR-03 cocycle construction. The category/colimit argument is standard mathematics applied to the declared typed record and memory gates. The derived-metric completion remains conditional.

## 1. Typed refinement data

Let D be a nonempty directed preorder: any two stages d,e have a common later stage f. At each d choose a set X_d of typed recognition records, including the source, target, complementary channel and any declared memory required by the target. For d<=e declare a transition t_ed:X_d -> X_e. A comparison is lawful only when its recovered middle identity and type/normalization conditions hold. Exact coherent refinement requires

    t_dd = identity,       t_fe ∘ t_ed = t_fd   (d<=e<=f).     (1)

No parameter d is assumed to measure elapsed time. The full lambda/compass carrier is the intended native input; the theorem below only requires a declared typed diagram and never assumes a primitive Hilbert space.

An optional memory implementation uses the normalized MR-03 cocycle omega on the base arrow category, valued in an abelian group M. The lift of an arrow a with label m is (m,a), and

    (n,b) star (m,a) =
       (n+m+omega(b,a), b∘a).                              (2)

Cocycle closure makes star associative. For a *chosen refinement diagram* to satisfy (1) as lifted arrows, it additionally needs the label equation

    mu_fd = mu_fe + mu_ed + omega(a_fe,a_ed)                (3)

for every composable pair, where a_ed denotes the base arrow underlying t_ed. Equation (3) is an independent check: the general cocycle identity alone does not select coherent mu values. If memory is gauged by a coboundary, transport each label by the corresponding MR-03 gauge isomorphism and compare gauge-invariant claims.

## 2. Exact coherent-refinement theorem

Define finite representatives (d,x) with x in X_d. Say

    (d,x) ~ (e,y)

if there is f>=d,e with t_fd(x)=t_fe(y) as *complete typed records*, including the admitted memory, after lawful middle recovery. This equality is not merely equality of scalar shadows.

**RRP-2a (path identity).** Under (1), ~ is an equivalence relation. Its classes are exact refinement classes. No finite stage is claimed to stabilize permanently.

Proof: reflexivity uses f=d and t_dd=id. Symmetry uses the symmetric equality. For transitivity, suppose x and y agree at f and y and z agree at h. Choose k>=f,h. Apply t_kf to the first equality and t_kh to the second. Equation (1) identifies both resulting copies of y with t_ke(y), so t_kd(x)=t_kg(z). The witness k proves transitivity.

**RRP-2b (claim descent).** Let P_d be a predicate on X_d such that, for every lawful arrow,

    P_e(t_ed(x)) iff P_d(x).                               (4)

Then P([(d,x)]) := P_d(x) is well defined on exact refinement objects.

Proof: if representatives x and y agree at f, equation (4) carries both predicate values to their equal record at f. They therefore agree. A one-way implication in (4) would not suffice to infer a predicate back from the common stage.

This is proof transport with explicit hypotheses. A mathematical theorem established for a complete representative remains the same theorem when described in another lawfully comparable reference chart. The theorem does not say a *particular numerical certificate* stored in the new chart is sufficiently sharp; transporting that certificate requires a declared proof map or a fresh sound bound.

## 3. A conditional infinite-completion theorem

Suppose a target-faithful representation has been *derived and declared* after the native cut construction. It maps transported records into one complete metric space Z through maps j_d:X_d -> Z which respect (1): j_e(t_ed x)=j_d(x) for exactly transported records. These maps need not be injective; target faithfulness is separately required for the particular residual claim, or injectivity must be proved after the declared null-seam quotient. Let z_d in Z be a net of approximate records. Suppose there are predeclared sequences of stage thresholds d_k and positive rational bounds eta_k,epsilon_k tending to zero, such that for every d,e>=d_k

    dist(z_d,z_e) <= eta_k,                                (5)

and for every d>=d_k a sound target residual estimate

    norm R(z_d) <= epsilon_k.                              (6)

Assume R:Z -> Y is continuous at the recognized limit, with Y a normed target space; its observation is faithful for the *claim being proved*, including any adverse complementary memory coordinate. Then z_d converges to a unique z and R(z)=0. Every cofinal refinement schedule has the same limit and target relation.

Proof: (5) is a uniform Cauchy modulus for a directed net. Completeness of Z gives z and every cofinal subnet converges to it. Continuity sends R(z_d) to R(z), while (6) forces the norm of that limit to zero. A norm is separating, so R(z)=0. The result does not construct Z, prove its source-specific faithfulness, or turn a shadow-only bound into (6).

For a zero-reading adapter pi_0, the additional naturality requirement is

    pi_0,e ∘ t_ed = t_0,ed ∘ pi_0,d.                       (7)

For completion to commute with this adapter, it must be continuous on the completed domain, and the respective limit and construction maps must be defined:

    pi_0(lim_d z_d) = lim_d pi_0(z_d),                     (8)
    pi_0(Construct_lambda(inputs)) =
        Construct_0(pi_0(inputs)).                         (9)

Equations (7)–(9) are separate obligations, not consequences of the theorem alone. An observer may be faithful for one specified relation without reconstructing all source data.

## 4. Negative controls and what they reject

**Chosen labels can break a lawful cocycle.** Take stages 0<1<2, base arrows all identity, omega=0, mu_10=1, mu_21=1 and mu_20=0. The cocycle is lawful, but (3) would require mu_20=2. The two-step lift and direct lift disagree; the proposed diagram is not coherent.

**Shadow equality can hide memory.** In the MR-03 lift, (0,a) and (1,a) project to the same arrow a but differ as complete records. A scalar-only equality must not establish ~. This is also the failure exhibited by the framework's Stage 1.5 recognition-completion packet.

**Cauchy shadows can hide divergent memory.** Let all scalar intervals equal [0,0], while undeclared memory takes the integer value n at stage n. The projected scalar is constant; the full record is not Cauchy and fails (5).

**A discontinuous zero adapter cannot transport a limit.** On positive rationals approaching zero, pi_0(x)=1 for x>0 and pi_0(0)=0. Then the limit of the zero readings is 1 but the reading of the limit is 0. Thus (8) needs continuity on its actual domain.

**A sound loose enclosure need not prove closure.** A path B using the bound [-1,1] for a genuinely zero scalar relation is sound at every stage, but it cannot furnish a vanishing error certificate. Exact equality of represented values under RRP-2a is not an automatic numerical proof certificate for B.

## 5. Status and next construction gate

RRP-2a and RRP-2b are PROVED_ALGEBRAICALLY for a declared coherent typed diagram. The completion result is PROVED_ALGEBRAICALLY under the stated representation assumptions by standard metric completion; it is not a proof that the representation exists for every full native carrier. MR-03 establishes the conditional cocycle lift but its law does not construct the particular refinement labels required by (3).

The next foundational task is a source-specific construction of Z, R and pi_0 from the full lambda/compass cuts and pairing, with recovered middle identity, complement and memory retained. One successful classical chart or finite certificate cannot discharge that construction gate.

Sources:
- Recognition-Kernel-Framework/theorum/morphic_recognition/03_cocycle_lifted_path_recognition.md@744ec1882d65a32f15fb732109c9f8c42350640b (normalized cocycle and memory lift).
- Recognition-Kernel-Framework/theorum/27_rsc_primitive_to_completion_hierarchy.md@744ec1882d65a32f15fb732109c9f8c42350640b (recovered middle identity and stronger-than-shadow completion).
- Recognition-Kernel-Framework/theorum/30_stage15_exact_recognition_completion_certificate.md@744ec1882d65a32f15fb732109c9f8c42350640b (exact scalar-shadow and memory controls).
- Publications/papers/refinement-recognition-proof/FOUNDATION.md@codex/refinement-recognition-proof-20261209 (RRP-1 scalar enclosure theorem).
