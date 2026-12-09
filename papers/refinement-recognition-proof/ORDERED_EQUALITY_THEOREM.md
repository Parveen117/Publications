# RRP-5 — Ordered evidence and derived equality

9 December 2026. A typed extension of RRP-1–4. This chapter makes the proposed “less-than-or-equal-to sign of convergence” precise. It uses **order and sound inequalities as proof-bearing evidence**, and derives target equality only after the stated zero, separation, path and domain obligations close. Ordinary exact equality remains available for finite algebra and in the metalanguage. These theorems are instances of established order, metric and completion mathematics packaged as rules for this framework; no universal completeness or new real-number construction is claimed.

## 1. Three typed judgements

Fix a context Gamma containing a source, domain, target, full history and memory, lawful transports, observer, topology and claim. Never silently identify the following:

1. **Information order.** For nonempty closed rational enclosures I,J, put I sqsubseteq J iff J subseteq I. Thus I_d sqsubseteq I_e says e carries at least as sharp an enclosure as d. This reverse-inclusion order concerns evidence; it is not the numerical relation between the enclosed values. A full-record refinement must separately transport its history.
2. **Numerical bound.** Write Gamma |- x approx_epsilon y : Z only when a sound packet proves 0 <= d_Z(x,y) <= epsilon in a named metric or pseudometric Z. For a sign claim, use the distinct judgement q >= -epsilon. A one-sided bound a <= b+epsilon does not control b-a.
3. **Completed identity.** Write Gamma |- x equiv_T y when a finite proof packet establishes equality of their completed target T-readings. Its semantics is T(x)=T(y). If T is not faithful on full records, it is target identity, not equality of the underlying histories. Exact finite identity x=y retains its ordinary meaning.

A useful packet names whether its epsilon is rational, how it is computed, and the complete quantifier domain. A list of shrinking observed errors is not an all-stage error rule.

## 2. RRP-5a: bounded-error calculus

Let d be a metric or pseudometric. Sound judgements obey:

    x approx_0 x;
    x approx_epsilon y  ==>  y approx_epsilon x;
    x approx_epsilon y, y approx_eta z
        ==> x approx_(epsilon+eta) z.                 (1)

The last rule is the triangle inequality. If a typed transport F is L-Lipschitz on the stated domain, then

    x approx_epsilon y  ==>  F(x) approx_(L epsilon) F(y). (2)

More generally a proved nondecreasing uniform modulus d(Fx,Fy)<=omega(d(x,y)), with omega(t)->0 as t->0, permits the error omega(epsilon). For stage-dependent F_(n,r), the actual obligation is omega_(n,r)(epsilon_(n,r))->0 **uniformly on the claimed eventual quadrant**, or a separately proved direct transferred tail. Pointwise continuity at each stage does not supply it.

Proof: (1) is reflexivity, symmetry and the triangle axiom; (2) is the declared Lipschitz inequality. Repeated use along a finite proof DAG adds or lawfully transforms explicit error budgets.

**Amplifying-frame control.** x_n=1/n and y_n=0 satisfy |x_n-y_n|<=1/n, but the stage-dependent legal maps F_n(t)=n t have |F_n(x_n)-F_n(y_n)|=1. Approximate equality cannot be transported through an unbounded family without a surviving modulus. Likewise the exact polynomial family f_n(t)=t^n/n on [0,1] converges uniformly to zero since its supremum is 1/n, while f'_n(1)=1 at every stage. A derivative rule needs a topology controlling derivatives.

## 3. RRP-5b: equality as the collapse of two-sided order

In an antisymmetric partial order, a=b if and only if a<=b and b<=a. In a preorder, these two inequalities define an equivalence class, not necessarily equality of records. For a,b in the real numbers, if for every k a<=b+epsilon_k and b<=a+epsilon_k with epsilon_k>=0 and epsilon_k->0, then a=b. Equivalently, 0<=|a-b|<=epsilon_k for all k. For a separated metric, the same assertion with d(a,b) proves a=b.

Proof: both inequalities bound |a-b| by epsilon_k. If |a-b|>0, choose k with epsilon_k<|a-b|, contradiction. In a metric, d(a,b)=0 implies a=b by separation. Conversely a=b admits every nonnegative bound. This is a necessary-and-sufficient **mathematical criterion** for fixed points in the declared metric, not a decision algorithm or a guarantee that a computable certificate exists.

The one-sided sign rule has a different conclusion: q>=-epsilon_k for all k yields q>=0, and does not yield q=0. The fixed witness a=0,b=1 satisfies a<=b at every depth yet a!=b; a=0,b=1/8 satisfies |a-b|<=2^(-k) only for k<=3, so a finite prefix cannot invoke equality.

## 4. RRP-5c: two-depth equality of completed processes

Let D=N_0 x N_0 have the product order, Z be a complete separated metric space, and x_(n,r),y_(n,r) be two **jointly Cauchy** Z-valued nets. They have limits x and y. Choose any predeclared positive epsilon_k->0. Then

    x=y
    iff for every k there exist N(k),R(k) such that
        d_Z(x_(n,r),y_(n,r)) <= epsilon_k
        for every n>=N(k), r>=R(k).                 (3)

Proof: if the cross-distance has the eventual bound, continuity of d gives d(x,y)<=epsilon_k for every k and hence x=y. Conversely, if x=y, joint convergence places each net within epsilon_k/2 (or any stricter half-bound) of its limit throughout an eventual quadrant; the triangle inequality gives (3). Completeness supplies limits from the Cauchy premises. This equivalence concerns existence of thresholds. An **effective proof packet** must give a finite rule or source-specific argument for the thresholds and the joint Cauchy premises; mathematical existence alone is not an algorithm.

The same rule holds for any directed stage category with the corresponding eventual quantifiers. Equality along one selected diagonal is weaker than (3). Even zero cross-distance does not create a completed value without Cauchy convergence: x_(n,r)=y_(n,r)=(-1)^n has equal readings at every stage and no joint limit.

## 5. RRP-5d: rational enclosure equality

Let (I_d) and (J_e) be nonempty nested closed rational intervals in directed systems, each with a bounded initial interval containing its later intervals and a sound all-stage width modulus tending to zero. Directedness makes each family have the finite-intersection property; compactness of its initial interval makes the total intersection nonempty, and the width modulus makes it a singleton. Denote the represented points by x and y. Put

    h(d,e)=max(upper(I_d),upper(J_e))
           -min(lower(I_d),lower(J_e)).             (4)

Then x=y if and only if, for every k, h(d,e)<=2^(-k) for all d,e beyond some separately declared thresholds. This is a joint **rational hull** modulus. If x=y, each interval contains x and sufficiently small widths make their hull small. If the hull tends to zero, it always contains x and y, hence |x-y|<=h(d,e)->0. This complements RRP-1's exact cross-intersection criterion; a claimed finite certificate must establish the universal thresholds.

The hull measures joint scalar uncertainty. It does not by itself compare two lambda histories, winding records or native path transports. Those require RRP-4a full-record square closure, a retained defect, or an explicit quotient target.

## 6. RRP-5e: observer quotient and faithful lifting

Let O:C->S be an observer into a separated metric S and set delta_O(a,b)=d_S(Oa,Ob). This is generally a **pseudometric** on full records C. The zero bound proves Oa=Ob, or equality in the quotient C/~_O where a~_O b iff Oa=Ob. It does not prove a=b in C. For example a=(0,0) and b=(0,1) have identical first-coordinate readings but distinct memory.

A **uniform rule for all admitted pairs** lifting Oa=Ob to Pi a=Pi b is sound if and only if Pi factors through O on the admitted domain: define the induced map on im O by Pi_bar(Oa)=Pi a, which is well defined exactly when equal O-readings have equal Pi-targets. A particular pair can agree at Pi without this uniform rule. In the finite linear setting factorization is exactly RRP-4b's ker O subseteq ker Pi. To transfer **quantitative** bounds, provide a source-specific inverse estimate, for example

    d_T(Pi a_(n,r), Pi b_(n,r))
      <= rho(delta_O(a_(n,r),b_(n,r))) + mu_(n,r),    (5)

where rho:[0,infinity)->[0,infinity) is nondecreasing with rho(0)=0 and rho(t)->0 as t->0, and the observer error delta_O(a_(n,r),b_(n,r))->0 and mu_(n,r)->0 on every eventual quadrant. Then the target cross-error vanishes. Equality of **completed** target readings additionally requires the target nets to converge, for example by joint Cauchy estimates in a complete separated T. A bare injectivity assertion without an applicable modulus does not supply an explicit error budget. A **lift of this observer result** to full-record identity needs a separating full-record metric or faithful adapter and compatible PATH evidence. An observer zero cannot erase a complementary memory defect by decree.

Exact equality permits substitution into any well-typed extensional function. Observer equality permits substitution only for predicates factoring through that observer. Passing equality of **limits** through approximate stage operations additionally requires continuity or a certified transfer modulus; x_n=1/n->0 but 1_(x>0)(x_n)=1 does not tend to 1_(x>0)(0)=0.

## 7. Pythagoras and source application boundaries

For a declared symmetric bilinear pairing B, define Q(w)=B(w,w) and D=Q(u+v)-Q(u)-Q(v)=2B(u,v). Exact orthogonality B(u,v)=0 yields D=0 by finite algebra. Alternatively, sound two-sided source bounds |B(u,v)|<=epsilon_k/2 for every k yield |D|<=epsilon_k and then D=0 by RRP-5b. A one-sided bound B(u,v)<=epsilon_k/2 does not suffice: B(u,v)=-1 satisfies it for nonnegative epsilon_k while D=-2. Lengths require the previously declared positive Euclidean representation and lawful metric transport.

| Existing source | What its inequality establishes | Equality rule boundary |
| --- | --- | --- |
| TVSP lambda geometry 13 | Positive collinear subdivision preserves macro holonomy and native length **exactly**. The midpoint error bound cM/(4N) proves convergence of L_N to L under its Lipschitz hypotheses. | It does not assert L_N=L at a finite N, or identify separate response derivative layers with partition resolution. Native memory/path equality still needs an adapter. |
| RH ASM and BRT-T74 | A bounded-width working all-profile nonnegativity result and explicit finite reductions; the all-integer-width actual-source sign remains open. | A one-sided sign bound could establish q>=0 with source-wide quantifiers. Neither positivity nor finite width calibration yields q=0 or the all-width RH condition. |
| YM93 | Gap>=16/125 in the declared 0<=theta<=1/100 finite-volume window. | A positive lower bound is a sign statement; it is not equality of spectral limits or a continuum mass-gap bridge. |
| NS26/NS33 | Fixed-smooth-time top-cut cancellation and a selected positive corner sign. | Pointwise-in-time equality at each fixed t cannot replace an integrated endpoint bound or the separate corner persistence estimate. |

## 8. Soundness extension, certificate boundary and sources

Add ORDER, BOUND, COMPOSE, TRANSFER, COLLAPSE, QUOTIENT and LIFT as typed nodes to RRP-3's finite proof DAG. Each node preserves its **specified** semantic judgement by §§1–6; thus the same induction proves conditional soundness when every source leaf, modulus, path square, separating metric and coverage hypothesis is valid. Missing hypotheses leave the target INCOMPLETE. The finite verifier supplies selected exact positive/negative controls, not universal, native or formal-assistant certification.

Source pins:
- Publications/papers/refinement-recognition-proof/FOUNDATION.md@e1ef53c33dd75f9fb5c69358cf3e0febc7480324: directed rational enclosures and common-refinement identity.
- Publications/papers/refinement-recognition-proof/PROOF_RULES.md@e1ef53c33dd75f9fb5c69358cf3e0febc7480324: exact algebra, zero, one-sided sign, nested-depth and DAG soundness.
- Publications/papers/refinement-recognition-proof/BIFILTERED_TOWER_THEOREM.md@e1ef53c33dd75f9fb5c69358cf3e0febc7480324: full-record squares, finite target factorization and conditional joint completion.
- Recognition-Kernel-Framework/theorum/thermodynamics/lambda_geometry/13_refinement_and_continuum_length.md@744ec1882d65a32f15fb732109c9f8c42350640b: exact subdivision and continuum midpoint error.
- Publications/RH_ARITHMETIC_SEAM_REDUCTION.md, RH_BOUNDARY_REGULAR_TRIAL.md, papers/yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md, papers/navier-stokes-cut-memory/NS26_COMPENSATED_HIGH_PASS_GATE.md and NS33_CORNER_KERNEL_AND_TRANSPORT.md@e1ef53c33dd75f9fb5c69358cf3e0febc7480324: source-specific bounds and their claim ledgers.
- Mathlib 4 order/metric libraries: partial-order antisymmetry and distance-zero characterizations are standard reference facts, not new results.
