# Recognition Energy Economy (REE-1–7)

31 December 2026 · Cross-repository finite mathematical programme · Celextrix Private Limited

**Question:** how much work can be avoided while preserving the same recognized service, including necessary complementary memory, verification and security? REE is an accounting and optimization theorem package, not a new physics axiom or a claim of planetary energy reduction. Its hypotheses are finite engineering profiles derived from the existing recognition constructions. The conventional finite optimization results are not claimed as new discoveries.

## REE-1 — Service equivalence before cost

Let S be a nonempty declared finite population of complete source records, and F:S→Y the complete required service (decision, retained receipt, authenticated evidence and required future responses, as applicable). A probe bank B with observation maps p determines F iff every pair s,t with F(s)≠F(t) is separated by some p∈B. Proof: the equal-signature classes admit a unique target value exactly when F is constant on each; otherwise the pair is a blindness witness. The target and admissible actions must be fixed BEFORE comparing costs. For cryptographic services retain actual authentication, validation and finality requirements, not an unverified substitute for them. For AI retain task quality, coverage, abstention and error requirements, not just the accepted subset. This criterion is relative to S, not a proof of population coverage.

## REE-2 — Exact adaptive acquisition and planning overhead

For a current fibre U and remaining probes B, assign strictly positive scalar costs c(p) in a single declared unit. A complete policy must terminate with F constant on each reached leaf. Define

    V(U,B)=0 if F|U is constant;
    V(U,B)=min_p [c(p)+max_v V(U∩p⁻¹(v),B\{p})] otherwise.

Minimize over splitting probes; empty minimum is +∞. Induction on remaining probes proves exact worst-case optimality: every adequate tree must first split unless already done, and each branch must itself be adequate; attaching optimal branches attains the minimum. Non-splitting queries are unnecessary under fixed costs and known U. For the optimal fixed bank K (minimum weighted cross-target cover), V≤sum_K c: query K and stop once recognized. This is the upstream finite adaptive theorem, shared with conventional decision trees. When execution incurs additional per-query overhead h(p), substitute c(p)+h(p); add one-time planning cost H≥0. If the fixed implementation costs C_fixed including ITS overhead, an adaptive implementation with worst cost V_h is strictly better in worst case iff H+V_h<C_fixed. For repeated workloads the measured setup/amortization term must use the actual number of services; a favourable worst-case comparison alone does not imply a mean or pointwise saving. A matched comparator may use the same adaptation; no strict advantage over that optimum follows.

## REE-3 — Complementary memory and EMK repair are lower bounds, not joules

Let A be the current finite linear observation and T a target row map on the same declared source. The minimum number of additional unrestricted linear coordinates sufficient to recover T is d=rank([A;T])−rank(A). Necessity: each scalar adds at most one dimension modulo row(A). Sufficiency: representatives of a basis of row([A;T])/row(A), chosen from target rows, span every missing target modulo A. A restricted catalogue can require MORE than d, or be insufficient; e.g. A empty, T=(1,0), available rows (1,1),(0,1) require two. This is the C-IEL recognition result.

In adaptive EMK, a finite orthogonal retained cut P and declared generator list yield E=( (I−P)T_i|ran P )_i and Gram Γ=E*E. Any adequate extension contains ran E, and adding ran E suffices; thus missing rank=rank Γ. With a rank-k cap the upstream AEG-2 squared response residual is the sum of omitted Γ eigenvalues. A vanishing projected curvature defect does not imply full repair (AEG-3). In complementary-memory IMC-2, the extra linear coordinates for the stipulated preparation/future horizons equal rank of the return Hankel block; for a fixed finite invariant model IMC-3 gives the minimal running linear state. These statements require their original source/pairing/linearity hypotheses. They cannot establish a physical energy or storage-bit count by themselves.

Conditional cost corollary: if a particular fixed-width representation stores each required extra independent coordinate separately at cost at least e≥0 per coordinate over the stipulated horizon, this component costs ≥e d (respectively e rank Γ or e m for the relevant memory target). An attaining coordinate count is not an attaining energy bound unless accessibility, encoding, updates, durability and overhead are costed. No lower bound is asserted for arbitrary nonlinear encodings, compression, real-number precision, erasure or unconstrained computation. The squared Hilbert–Schmidt response norm is not thermal energy.

## REE-4 — Disjoint energy boundary and shared-operation union

For a concrete trace, assign each physical event a unique identity and a nonnegative additive cost w_e in a declared unit. An identity includes device, interval, operation instance and security context; repeated executions are distinct. For each service requirement i let R_i be its actual required event set; shared events may be reused only if admissible, same result/context and actually executed once. Set U=⋃_i R_i. Then

    C(U)=Σ_{e∈U}w_e
        =Σ_i Σ_{e∈R_i}w_e − Σ_{e∈U}(multiplicity(e)−1)w_e.

Proof: count each summand by its multiplicity. The last term is the exact overcount in a naive additive report. For baseline B and candidate A (sets of events at the common boundary), define D=B\A and N=A\B. Cancelling shared events gives

    C(B)−C(A)=Σ_{e∈D}w_e−Σ_{e∈N}w_e.

Include all setup, data acquisition, retained storage over equal horizons, encoding, compute, verification, communication, retries, fallback and cooling where inside the boundary. On a device with interacting or overlapping operations, use disjoint metered intervals or a validated allocation model, not an ungrounded sum of component counters. Across devices use disjoint supply boundaries; a wall meter PLUS its GPU/CPU submeter is double-counting. If common operations cost differently in the two executions, assign distinct event IDs or bound paired signed differences directly. A lower count in any one class, e.g. application bytes or GPU operations, cannot prove a lower total.

## REE-5 — Robust cost interval and strict admission

Given the REE-4 event model and nonnegative bounds l_e≤w_e≤u_e (possibly correlated), then

    L=Σ_D l_e−Σ_N u_e ≤ C(B)−C(A) ≤ Σ_D u_e−Σ_N l_e=U.

Proof: termwise inequalities including the sign reversal for added cost. The extrema are attainable over the full independent box by selecting endpoints; correlation can tighten but not invalidate the enclosure. Admit a strictly positive saving only if L>0. If U<0 the candidate is strictly worse; otherwise report unresolved including exact zero and contact, not a benefit. This is analogous to the existing C-IEL entropic interval gate, not a thermodynamic interpretation of that gate. With calibrated energy intervals in joules and disjoint physical event boundaries this is a conditional joule enclosure. With declared unit, bytes, scalar acquisitions, rank reductions, gas or simulated weights it is ONLY a proxy enclosure. Do not multiply gas by ETH price and label it joules.

General paired meter version: with intervals [b_l,b_u], [a_l,a_u] on total whole-boundary energies for equivalent services, the paired saving is [b_l−a_u,b_u−a_l]. For n predetermined paired trials sum endpoints, or divide by n for mean per trial. This deterministic bound covers the recorded trials if all intervals cover their respective totals; it is not a population confidence interval. Separate sampling uncertainty and calibration uncertainty. Use synchronized sampling/integration with a conservative instrument error, missing samples and interpolation error bound (or decline to certify). On shared supply use totals rather than invented per-event joule weights.

## REE-6 — Relational transport break-even and negative control

RTA's pinned nested repair counts 41+4d+3s application bytes for successful s-stage depth d (digest hit 41), and 41+4k for fixed budget k. Thus saved bytes are 4(k−d)−3s. Let β≥0 be an externally calibrated constant marginal per-byte energy for the relevant boundary ONLY if such a linear model is justified, and let Δ be all extra staged cost after common work cancels (extra round trips, retries, codec work, etc.). Under that model the net energy difference is β[4(k−d)−3s]−Δ. For β uncertain, take both signed endpoints and subtract the upper/lower bound on Δ. This is merely a specialization of REE-5, not a network energy law. With k=16,d=1,s=1, the saving is 57 bytes; a positive cost of 58 in units where β=1 reverses the modeled benefit. At depth 16 and five stages there are 15 MORE bytes even before extra overhead. The 22 upstream fixtures report 21,584 vs 22,042 bytes (14 improve, 8 worsen); matched staged conventional syndrome coding ties. No assumption about radio airtime, packetization or WAN energy follows.

## REE-7 — Aggregate adoption and no rebound illusion

For disjoint service classes j and fixed equivalent workloads n_j≥0, if s_j is a valid per-service lower saving (including per-use overhead), and H is an upper bound on shared rollout/transition energy not yet counted, then total saving ≥Σ_j n_j s_j−H. This follows by summation for the stipulated workloads and disjoint boundaries, or by first taking the union in REE-4. If demand changes, let baseline count n and new count rn, equal service definition, old per-service energy e>0, new energy e'≥0, and extra setup H≥0. New total is rne'+H, so saving iff rne'+H<ne. Even if e'<e, sufficient demand growth reverses the comparison. Example: 100 services at 10 units versus 200 at 6 units yields −200 units, not +40% savings. No planetary extrapolation without representative measured service mix, shared boundaries, rollout, rebound, embodied-energy scope and uncertainty.

## Source status and reproduction

See SOURCES.md for immutable upstream source pins and numerical evidence; HARDWARE.md for an experimental handoff. The standalone Python certificate tests only these declared finite mathematical cost models, including exhaustive matched fixed/adaptive checks, blind and overhead negatives, coordinate-count and interval checks. Existing upstream evidence is cited rather than silently reclassified as new measurements. No prior proof, baseline, receipt or CI workflow is replaced.
