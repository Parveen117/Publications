# NTO-43–48 — Native selection identifiability, connected calibration and the fidelity–resource transition

20 December 2026. Continuation of [NTO-37–42](../THEOREM.md), parent bd79cbafa7b8edd77c71a75a893bacef2e8c2cf7 (dependent draft PR #342). The question is now whether the finite native dynamics themselves force the comparator, perfect recognition and controller resource. This chapter gives an explicit non-uniqueness theorem, conditional identifiability mechanisms and an exact new fidelity-resource prediction. It does not assume that nature always optimizes a chosen objective.

## 1. NTO-43 — The universal selection claim has countermodels

Retain the actual nonzero-curvature regular rank-two source H,K,P and J=K/omega, N=2P-I, A=JN as before. Let E=(I+A)/2 and F=(I-A)/2. Both are H-self-adjoint projectors. In NTO-38 the mirror comparator used the differential operator F on an initially empty record carrier; NTO-40 required projective discrimination of the event and reference on the same carrier; NTO-41 applied a common normalized quadratic residual to the actual addressed source, observer and marker commands. Each is a particular licensed apparatus/control class.

Consider the following larger, entirely conservative mirror-equivariant comparison family, with independently chosen real alpha,beta:

\[
D_{\alpha,\beta}=\alpha E+\beta F,\qquad
G_D=\begin{pmatrix}0&-D^\dagger\\ D&0\end{pmatrix},\qquad
T_D=(I-G_D)^{-1}(I+G_D).
\tag{1}
\]

Every such generator is H⊕H-anti-dagger and its finite Cayley map preserves the complete signed record, with exact reversal. In each eigensector of A the map is an ordinary two-carrier rotation with half-angle parameter alpha or beta. As in NTO-38 its grade-even phase-complete lift is available on the expressly enlarged native mixing catalogue, not assumed to conserve the original unlifted source J.

Three choices are enough: D=F routes the mirror-odd component entirely to the record and leaves the even component in the head. D=E does precisely the converse; D=I routes both without sorting. D=0 leaves all inputs untouched. These use the SAME source H,K,P, the SAME positive invariant form, native anti-dagger action, full reversible ledger and even the same mirror equivariance [D,A]=0. They produce distinct records and none of these requirements forbids the rivals. For example on v with both parities nonzero, D=F gives (Ev,Fv), D=E gives (Fv,Ev), D=I gives (0,v). The unequal records are not a mere change of coordinate: the physical head and record labels were independently fixed. Norm preservation and conservation of distinction do not identify a unique comparator.

Similarly the fixed frozen relative action permits W=I, -I, ±J and intermediate lawful rotations where available via finite words, and does not specify which event must be recognized. Disjoint independently addressed controllers admit multiple invariant cost metrics (section 3). Even with the common metric fixed, section 5 establishes that a finite resource objective can prefer an imperfect event. Hence the conjunction "native conservative dynamics forces the differential comparator AND perfect event discrimination AND the previous controller cost" is not a theorem of the stated axioms. This is a countermodel proof, not an appeal to conventional physics or a missing numerical search. Deriving a unique universal law requires additional source or apparatus constraints that rule these countermodels out. The next four results isolate concrete constraints and their independently testable consequences, rather than replace one objective with a differently named objective.

## 2. NTO-44 — Target-relative uniqueness of the differential detector

Suppose the apparatus must register a predeclared actual difference of two mirror-related inputs v and Av, insensitive to their common linear offset. For any linear two-port map L(x,y), exact common-mode rejection L(x+h,y+h)=L(x,y) for all h implies L(x,y)=M(x-y): write L(x,y)=M1 x+M2 y, hence M1+M2=0. On aligned source and mirror branches the signal is M(I-A)v. If the output keeps mirror parity in the same aligned real carrier, require its effective map D to commute with A. Since A has two distinct one-dimensional eigenspaces, any commuting real endomorphism is alpha E+beta F (in rank two; not a higher-rank conclusion).

A retained detector of the **mirror difference** must annihilate the even common mode DE=0 and separate every nonzero odd difference (DF nonzero). The form is then necessarily D=beta F, beta nonzero. Equivalently the source equivalence relation for this target is v~v' iff (I-A)(v-v')=0. Its quotient is dimension one, and any faithful minimal signed linear record for that quotient must preserve the odd projection up to rescaling/sign after parity alignment. If the normalized comparator is calibrated to unit odd-sector transfer magnitude, |beta|=1; a retained orientation tag chooses + or -. The effective positive representative is F=(I-A)/2 exactly. Thus the operator and complete-transfer normalization used earlier follow from a minimal sufficient mirror-difference record, linearity, mirror parity, common-mode rejection and unit signed calibration. No fitting of Q or maximization of the seam has entered this proof.

This is a *conditional identification*, not a spontaneous physical sorting law. A common-mode detector valid for the sum target would choose E instead. A different physical response that senses both parities needs a different record. Neither the source curvature nor an unconditional information ledger determines which physical variable is being compared. The exact finite controls contrast these rival detectors under the same source and extend them across the retained λ jets.

## 3. NTO-45 — When native calibration fixes relative controller units

The previous actuator budget at balanced contact used actual scaled source/observer generators a u J, b u J with a=3/4,b=1/4, and one unit marker-transfer controller J_tag per genuinely new recorded block. The three controller spaces are separately addressed, so there is a nontrivial identifiability issue in choosing their common resource metric.

Use three real rank-two controller carriers in independently H-orthonormal frames. Identify the normalized marker carrier with an isometric copy of the plane *only as part of the calibrated apparatus*. In common coordinates each controller contains a native quarter-turn. Let U_j act by a quarter-turn on the j-th plane and trivially on its other two planes. The space of symmetric forms invariant under the full independent local family is

\[
\mathcal M_{\rm local}
=\{\lambda_s I_2\oplus\lambda_o I_2\oplus\lambda_t I_2\}.
\tag{2}
\]

Proof: U_j² is -I on plane j and +I elsewhere, so invariance under it kills all off-diagonal blocks in the j-th row and column. A real symmetric 2×2 form invariant under a quarter-turn is scalar. Conversely every form in (2) is invariant. Positivity allows any three positive scalars. Thus disjoint norm-preserving actions cannot establish a common absolute or relative controller charge. This is the earlier U28 connected-component invariant-form principle applied to the actual previously independent source, observer and marker resource slots.

Now add **independently checked calibration links**, not necessarily issued during the frozen measurement word: for linked slots j,k a nonzero U27 native mixing Cayley action with nonzero mixing sine rotates two equally typed planes together, with diagonal blocks zI and off-diagonal ±tI. Invariance of (2) implies t²(lambda_j-lambda_k)=0 from either transformed diagonal block. Therefore each actual mixing link forces equality of the two involved scales. With source–observer and observer–marker connected, only a single overall unit remains. One link gives two independent scales; disconnected slots remain uncalibrated. The exact controls solve the entire symmetric-form nullspace on three actual H-coordinate planes, giving dimensions 3,2,1, and test rival positive metrics and actual nontrivial mixing Cayley matrices. The maps are in isometrically aligned frames; we do not assume an uncalibrated physical coupling between unrelated units.

Under **connected invariant calibration**, and if the orthogonal-additive isotropic residual law of NTO-19 applies to actual scaled controller commands, the actuator resource weights in NTO-41 are fixed up to common normalization. At balanced contact the prior dimensionless cost per block follows:

\[
C_i=1+\tfrac58 u_i^2,\qquad
\rho_{tag/drive}=\tfrac85 .
\tag{3}
\]

If the marker carrier instead has relative unit lambda_t=1/2 with source and observer scales both 1 (lawful under disjoint calibration), the effective ratio is 4/5, below the NTO-35 two/three complete-exchange cost switch (0.93,0.95). The three-block word then beats two even at perfect recognition. Calling every marker unit does not solve this ambiguity: independent mixing must actually establish a shared preserved metric.

The common form also does not force *which residual counts as cost*. A covariant orthogonal-additive cost of the finite action displacement T_q-I, rather than of its scaled generator qJ, is equally calculable; for one normalized rotating plane their respective quadratic loads are 4q²/(1+q²) and q². Both have meaningful exact units but different values under resegmentation. A physical controller-energy or work measurement must identify which, if either, is realized. Neither connected symmetry nor the trace ledger proves a particular laboratory work/energy law.

## 4. NTO-46 — An exact fidelity versus controller-resource frontier

Keep the identified conditional controller class: actual one-pass balanced graph, zero memory, frozen paired Cayley generators with a=3/4,b=1/4, independently recorded fresh marker per block, the positively normalized common metric (3), and same-carrier two-channel event versus reference readout. Earlier NTO-40 imposed exact event recognition. Here let the required *complementary-port transfer load* be eta in (0,1]. This is a normalized projection load, not an experimentally calibrated recognition probability or a Born rule. For a relative rotation through Phi the load is sin² Phi. For any eta, let theta=arcsin(sqrt(eta)) in (0,pi/2]. Any signed/wrapped word realizing the target must have total absolute relative phase at least theta. The rising half-angle relation and phase are

\[
t(u)=\frac{8u}{16+3u^2},\qquad
f(u)=2[\arctan(3u/4)-\arctan(u/4)]
\tag{4}
\]

on 0<=u<=4/sqrt(3), where f rises to pi/3. Let g=f⁻¹ on this ascending branch, h=g². NTO-28's strict concavity proof gives strictly increasing strictly convex g and h. Negative steps or the descending root do not reduce total cost: replacing a step with its smaller rising-branch amplitude retains the same absolute phase. Convexity and triangle inequality give the optimal cost for a feasible count n,

\[
C_n(\theta)=n+k n h(\theta/n),\qquad k=5/8 ,
\tag{5}
\]

attained at n equal signed steps on the rising branch, with no wasted winding. This is a global finite-word statement over the stated frozen catalogue, not just an equal-word trial. At eta=0 the zero-block reference of cost zero is admitted; at positive eta at least one block is required.

**Theorem (one/two-block frontier).** For all positive eta, the global optimum has at most two blocks, and there is a unique sharp switch eta_* such that one block is optimal below eta_*, two above, with both tied at eta_*. The switch obeys

\[
\boxed{0.6722<\eta_*<0.6724.}
\tag{6}
\]

Notably a single block is geometrically feasible up to eta=3/4, but after eta_* it is already resource-suboptimal, before the one-block impossibility begins. The boundary concerns the declared calibrated controller/readout architecture, not a new universal constant.

**Proof that larger counts cannot win.** For n>=4 the tag cost alone is >=4, while C2(theta)<=C2(pi/2)<2+(5/8)*2<4 from the exact NTO-35 brackets u2<0.977. For n=3, the phase-dependent saving 2h(theta/2)-3h(theta/3) is strictly increasing in theta>0 (differentiate to get h'(theta/2)-h'(theta/3)>0). At theta=pi/2 this saving E2-E3 is less than 0.95 by the proven rational brackets of NTO-35, so multiplying by k still gives less than 1, the extra tag cost. Therefore C2<C3 throughout the specified interval. This comparison uses the written convexity proof and exact endpoint estimates, not a numerical sampling of theta.

**Proof of unique switch.** On the one-block feasible interval theta in (0,pi/3], the difference

\[
C_1-C_2=-1+k[h(\theta)-2h(\theta/2)]
\tag{7}
\]

is strictly increasing by strict convexity. It is negative close to zero (the two-block tag cost is larger), and at theta=pi/3 one block costs 1+(5/8)(16/3)=13/3, which exceeds the two-block cost even at theta=pi/2. Thus by continuity and strict monotonicity a unique equality exists in the open interval. Above the one-block ceiling eta=3/4, only two among the remaining candidates can be optimal.

For the exact boundary set X=v² where v=g(theta/2) is the per-block amplitude in the two-block word. Equality (7) gives Y=g(theta)²=2X+8/5. The tan half-angle addition formula for the two equal steps, with ascending amplitudes, implies

\[
\frac{64Y}{(16+3Y)^2}
=\frac{256X(16+3X)^2}{((16+3X)^2-64X)^2}.
\tag{8}
\]

Positive rising parameters remove the sign ambiguity. In particular the switch is the unique feasible equality for the exact polynomial

\[
Y[(16+3X)^2-64X]^2-4X(16+3X)^2(16+3Y)^2=0,
\quad Y=2X+8/5.
\tag{9}
\]

The exact signs at X=1323/5000 and X=2647/10000 are positive and negative respectively; both yield feasible rising Y<16/3 and two-block total half-angle tangent squared below 1/3. The left sign means the one-block amplitude required to achieve the same phase is smaller than sqrt(Y) and C1<C2; the right sign reverses the inequality. The load eta(X)=4T/(1+T)^2, T=256X(16+3X)^2/((16+3X)^2-64X)^2, is strictly increasing on this bracket (it is a rising amplitude-to-phase map up to pi/2). Exact rational substitution gives (6). The zero target permits the zero-block identity; at exact equality the two optimal counts have their own equal-phase rising words (and signs tie when orientation is not fixed). All formulas use a normalized paired return; independent recutting or a changed tag cost invalidates this frontier and must be recalibrated.

## 5. NTO-47 — Why finite cost does not force perfect recognition

A realistic alternative to hard-constrained perfect recognition is to penalize the residual reference-port load while paying for the actual controller. For the balanced class, define for a finite word with total phase Phi

\[
\mathcal F_\ell=C_{\rm ctrl}+\ell\cos^2\Phi,qquad 0\le\ell<\infty .
\tag{10}
\]

Here ell is a physically uncalibrated finite scalar price of the unresolved diagonal load. It is not chosen by the native algebra. This is a countermodel objective using the same permitted actuators and positive quadratic residual form. It yields a new non-selection theorem:

**No finite squared-error price forces the perfect-recognition word to be optimal in this catalogue.** By (5)–(7) the best exact recognition has two equal rising amplitudes u_*<1 with 2 f(u_*)=pi/2. For any finite ell, put

\[
r=\frac1{4(1+\ell)},\qquad v=(1-r)u_* .
\]

The same two independently recorded blocks, each amplitude v, are a finite and still lawful realization with 0<2f(v)<pi/2. No continuum of time steps is invoked. Since for 0<=u<=u_* the derivative f'(u) lies between zero and 1, the phase deficit is at most 2r u_*. Thus the residual cos²(2f(v)) is at most 4r² u_*². The exact controller saving is

\[
2k u_*^2[1-(1-r)^2]=2k u_*^2(2r-r^2)>2k u_*^2 r .
\]

Because 4 ell r<1<2k=5/4, the extra squared-error price is strictly less than the saved resource. Therefore the imperfect word beats *every* perfect word under (10), since it beats the minimum-cost perfect word. No asymptotic limit of the number of blocks, external random dynamics or a numerical search is needed. The verifier evaluates the cross-multiplied exact algebraic costs of these explicit imperfect words for ell=0, 1/10, 1, 10, 100, 1000 and 10^6, including the very small deficit; the proof covers every finite nonnegative real ell.

This also identifies the missing type of selection condition. Perfect recognition can be a hard resource-constrained task (NTO-40), or a consequence of a suitable nonsmooth price on the *unresolved amplitude* rather than its squared load. To give a concrete sufficient operator-residual control, consider

\[
\widetilde{\mathcal F}=C_{\rm ctrl}+6|\cos\Phi|.
\tag{11}
\]

In the same normalized cost units (11) selects perfect recognition, hence two blocks, globally. It is a conditional sufficient price, not a universal value.

Proof: fold each actual phase to theta=arcsin|sin Phi| in [0,pi/2] and use the minimum controller cost for that theta. At theta=0 the residual price is 6, greater than C2(pi/2)<4. For 0<theta<=pi/3, at least one tag is required and cos theta>=1/2, so total cost >=4>C2(pi/2). For pi/3<theta<pi/2, one block is impossible and (5)–(6) make C2(theta) optimal. Its derivative C2'(theta)=2k g(theta/2)/f'(g(theta/2)). On the rising amplitudes here u<1 and exact

\[
f'(u)=\frac{1-3u^2/16}{(1+9u^2/16)(1+u^2/16)}>\frac{208}{425}.
\]

Hence C2'<2k(425/208)<3. With epsilon=pi/2-theta>0, cos theta=sin epsilon>=2 epsilon/pi>epsilon/2, so the residual price 6 cos theta strictly exceeds 3 epsilon, larger than any controller saving from reducing theta. At perfect recognition the penalty vanishes and two equal signed pi/4 blocks minimize the residual-free cost. If the event orientation is not fixed, both signs remain tied. The finite analytic inequalities are strict; this does not claim six is a necessary or sharp price. The alternatives (10), (11) are different resource models that can be tested; neither conserved native dynamics nor the equilibrium λ source selects between them. Nature may prefer partial distinction under a finite smooth resource tradeoff.

## 6. NTO-48 — Physical discrimination contract, not an infinite regress of assertions

The question "why would nature itself choose these conditions?" has a concrete scope answer: no unique universal selection follows from the currently established conservative native rules. The same source and admissible action family admit the countermodels of NTO-43, the distinct positive invariant metrics (2), and the finite imperfect optimizer counterexample (10). Adding only more exact numerical controls cannot remove this logical non-identification. The following are now independently specifiable and falsifiable rather than inferred from the desired output:

| Choice | Conditional selection mechanism | Distinct falsification control |
|---|---|---|
| Differential comparator | actual two-port mirror comparison, linear common-mode rejection and parity-faithful rank-one readout | sum versus difference gate; same conserved norm |
| Common controller unit | actually linked native calibration family, invariance of a common positive form | remove marker calibration link and test change of relative resource scale |
| Finite event target | independently required fidelity eta or independently measured error price | switch at eta_* in (0.6722,0.6724); one-block ceiling 3/4; smooth finite squared price does not select exact recognition |
| Perfect event and two-block optimum | hard exact contract, or sufficient nonsmooth absolute-residual price, with connected metric, frozen graph and fresh tags | lower fidelity, disconnected tag or changed cost residual, partial transfer or memory/recut |

For a prospective optical/native-controller test, preregister the compared mirror branches and common-mode perturbations, measure the actual mixing links and controller residual metric independently, establish which resources are charged and which readout errors are penalized, then sweep the target transfer loads across the new switch (without fitting the controller weights to its observed position). The phase and full source/observer histories must be retained, including complementary signed channels. Test reduced tag scale, changed objective and the difference between an absolute-amplitude versus quadratic-load price. An intentionally programmed device that implements these matrices verifies the representation; it does not demonstrate that a natural thermodynamic material chooses the same constraints. A quantitative empirical material prediction requires a separate independently calibrated mapping and comparison against conventional control/transport models. No absolute physical clock, energy, universal entropy law, priority, or actual graphene/Onsager-Casimir result is claimed.

## Exact certificate

[Verifier](verify_selection_boundary.py) and [deterministic certificate](SELECTION_BOUNDARY_CERTIFICATE.json). Standard library Fraction, contextual rational source jets from frozen prior verifiers, exact invariant symmetric-form equation rank on the actual normalized source carriers, formal quadratic-ring sign comparisons, and rational half-angle cross multiplication. Controls include rival mirror-even/odd comparators, common-mode rejection and parity selection, actual disconnected/one-link/connected metric nullity, alternative normalized marker price and endpoint-action residual, exact polynomial and fidelity switch bounds, one-block peak cost, perfect target word, and finite strictly cheaper imperfect word for seven squared-error prices. The all-real theorems are proved above; the finite controls are reproducible witnesses, not a numerical proof across all real systems or empirical certification.

    python3.12 -IB papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/word-selection/closure-selection/dynamic-realization/endogenous-selection/verify_selection_boundary.py --check

**1270 exact controls passed**, generation and byte-for-byte --check, SHA-256 d3681f01e8bf2a39a7f0924c673660231e1e8165760c310139d25c1f8707131b. Prior six certificates (8226 controls) replayed unchanged; combined 9496 finite model checks. Application-first fixture: 15 challenges, 30 examples, 30 reversals, 30 missing-input rejections, 90 transitions, SHA-256 76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5. Synthetic and model-bound controls, not field validation. CI or main merge not claimed for this continuation.

Pinned predecessors: [U27–28 native connected calibration and compatible forms](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md); [CF-2 target-relevant retention](https://github.com/Parveen117/Publications/blob/6f8c92b33da4589bde995cf7dfa1ba651c68a1bf/papers/coherence-first-thermodynamics/THEOREM.md); [NTO-19–24](../../../../THEOREM.md), normalized quadratic cost; [NTO-25–30](../../../THEOREM.md), finite Cayley phase catalogue; [NTO-31–36](../../THEOREM.md), conservative distinction and time-free tagged objective; [NTO-37–42](../THEOREM.md), explicit reversible comparator and controller budget.

Projection, equivariant linear maps, invariant-form classification, convex optimization, exact penalty methods and Cayley rotations are established mathematics. The proposed contribution is the source-bound selection non-identifiability theorem, its conditional connected-calibration repair, the exact pre-ceiling fidelity–resource switch and finite perfect-recognition obstruction/control for the specified native coupled apparatus. Independent prior-art review and physical validation remain open.
