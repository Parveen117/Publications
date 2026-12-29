# Counting distinctions and reading phase

**Can the same response tell us how much change occurred between two observations?** On the five-role OCT example the answer depends on what the second instrument resolves. Counting new assertions and reading an oriented cut give two exact, composable internal coordinates. They can disagree even on the first assertion.

> One assertion can rotate the raw phase by 1/24 or by 5/24 of its final turn. Both readings have the same count of 1/9. No change of units can remove that discrepancy.

## What the graph permits

| Assertions | Possible raw phase units out of 24 |
| --- | --- |
| 0 | 0 |
| 1 | 1, 2, 3, 4, 5 |
| 2 | 2, 3, 4, 5, 6, 7, 8, 9 |
| 3 | 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 |
| 4 | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 |
| 5 | 11, 12, 13, 14, 15, 16, 17, 18 |
| 6 | 14, 15, 16, 17, 18, 19, 20 |
| 7 | 16, 18, 19, 20, 21, 22 |
| 8 | 20, 21, 22, 23 |
| 9 | 24 |

Each row gives every attainable phase at one count, across all complete proofs. Compare the possible units divided by 24 to the count divided by nine. No probability distribution or preferred proof is used.

## Three conclusions

**An obstruction.** For any positive independent gain on each of the five response columns, the largest phase increment is at least three times the smallest. The bound is sharp. Even an arbitrary count-only predictor incurs a worst-case error of at least 3/16 on the raw normalized phase.

**A construction.** An invertible linear mixing of the same five columns makes the four distinct row profiles equidistant. The resulting phase agrees with count at every reachable set. Both instruments can share the same initial cut, final cut and stationary generator.

**A physical limit.** Stationarity selects an affine coordinate on a moving oriented orbit. It leaves the placements of logical events on that orbit to a coupling law. A physical interpretation requires evidence for the coupling, the event realization and a reference standard. No external time enters the construction.

---

# One response, two records

## 1   Reconstruct the OCT graph

Let A be the symmetric zero-diagonal adjacency on roles 0 through 4 with unit edges 04, 14, 23, 34. Write Aᵢ for row i. Within each cell, split roles by their vector of sums into the present cells. From a single cell the row sums are (1,1,1,2,3), giving {012 | 3 | 4} and then {01 | 2 | 3 | 4}. Rows 0 and 1 coincide. Here ij denotes an unordered pair, and the vertical bars separate cells.

Seven pairs are distinguished immediately. Either remaining pair 02 or 12 can be added once the current assertion set S contains one of the following two supports.

> H₃ = {03, 13, 23, 34}     and     H₄ = {04, 14, 24, 34}

**Proof.** As long as 0 and 2 stay together, distinguishing them requires separating their neighbors 4 and 3. The terminal cell 01 cannot split. The two coarsest eligible partitions isolate 3 or isolate 4, giving exactly the supports above. The same argument applies to 12. Thus {34,02} passes the compulsory pairwise order but fails the support test. A reachable prefix is a logical record, which need not itself be a partition.

## 2   Define independent decoders

An edge adds one ready pair e to S. Count reads C(S) = |S| directly from the retained assertions. The phase instrument receives the two corresponding rows of A at that coincidence. It compares their five columns, with no access to C, the proof rank, or the desired duration. In the raw instrument let w(ij) be the number of differing columns, equal to the squared Euclidean row distance for binary A.

| Pair | 02 | 03 | 04 | 12 | 13 | 14 | 23 | 24 | 34 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| w | 2 | 1 | 4 | 2 | 1 | 4 | 3 | 2 | 5 |

The phase device below gives the normalized reading P(S) = (Σ w(e)) / 24, summing over S. Thus the decoder uses a separate process signal. The joint construction shares the response and pair labels. It does not establish stochastic independence, passive access to an unknown quantum state, or autonomous physical coupling.

**Why squared contrast?** Suppose response charge is invariant under orthogonal coordinate changes, additive under concatenation of orthogonal channels, nonnegative and nonzero somewhere. Rotation reduces it to f(u), with u the squared norm. Concatenation gives f(u+v) = f(u)+f(v). Positivity gives monotonicity. Integer subdivision, then rational approximation from both sides, gives f(u) = f(1)u with f(1) positive. These are detector assumptions. OCT alone imposes none of them.

---

# The oriented phase instrument

## 3   From the EMK square to a measured turn

Use signed horizontal and vertical involutions X and Y on the EMK square A, B, C, D. X exchanges A with B positively and C with D negatively. Y exchanges A with C and B with D negatively. The square has sign −1, so XY = −YX. Put R = XY and Z = X. Then R² = −I, Rᵀ = −R and ZRZ = −R. The square fixes a plane structure after an order is chosen. Its parity alone cannot count windings.

> T = (4095 I + 128 R) / 4097 = exp(θR),     θ = 2 arctan(1/64).

Use one fixed R41 process T at the end of each complete R40 word. Each changed binary channel contributes three wraps in the raw instrument. The factor three is a choice of resolution so the second instrument in section 8 uses the very same T. It cancels in normalized raw phase. A wrap is a composed arrow, with no assigned duration.

**Direct readout.** Prepare v = (1,1,0,0) in the signed basis. For the process output z read c = vᵀz/2 and b = (Rv)ᵀz/2. Since v and Rv are orthogonal of squared norm two, z = Tⁿv gives (cos(nθ), sin(nθ)). Decode the unique turn from this pair. The verifier uses an exact rational lookup independent of S. The whole run stays on a short arc since 72θ < 144/64 < 3 < π. In particular all 73 readings are distinct.

**Direct implementation.** Store a legal cyclic queue of pair labels as a process register. A single fixed R41 process rotates by T raised to three times the squared row contrast of the head pair, then shifts the queue. The inverse shifts back and undoes that controlled rotation. This is a permutation of orthogonal label sectors with isometric blocks. It uses one word per comparison, independently of the contrast. The factored implementation above uses a variable number. Their process signals agree at every boundary although the controller marks generally differ. The retained queue is a preparation option, absent from the abstract proof graph.

**Resolution.** The minimum Euclidean distance between distinct quadrature pairs is 2 sin(θ/2) = 2/√4097 since the arc is shorter than π. Closed noise balls are disjoint exactly for radius below 1/√4097. At equality a midpoint causes ambiguity. This bound applies to the full 73-point code.

## 4   The same cut is a stationary SGC orbit

Let U = T⁷² and y = (1 + cos(72θ))/2. The strict positive source yI on the positive leg satisfies 0 < y < 1. In a basis paired by R, the two legs have the SGC block form with generator G = 72θR. Thus the relative cut and its sampled points satisfy

> J(s) = exp(sG) Z,      J(n/72) = Tⁿ Z,      J(s) Z v = exp(sG) v.

**Proof.** Conjugating R by Z reverses it, so J is symmetric and squares to I. Differentiation gives J′J = G, hence G′ = 0. The even part of U is (2y−1)I and the chosen positive orientation gives arccos(2y−1) = 72θ. This is precisely the SGC short-branch reconstruction. Each raw sample has n = 3 Σ w(e), giving P = n/72 by direct multiplication. Nothing equates s to C/9.

Here y is induced by the instrument return. It is a constructed strict response, distinct from the five-role adjacency and from the arithmetic source bank of PR #354. Identifying those objects would require another theorem.

---

# When clocks compose

## 5   A local test for a global reading

Give each ready arrow (S,e) a real lifted increment a(S,e). A scalar on reachable sets with these differences exists exactly when every simultaneously ready pair passes the diamond identity. Write S+e for insertion.

> a(S,e) + a(S+e,f) = a(S,f) + a(S+f,e).

**Proof.** A state reading telescopes on both routes. Conversely take two proofs of the same set. Move the next desired event left through the other proof until their prefixes agree one step further. It was ready at the common prefix, and adding facts preserves all positive supports. Every swap is therefore legal and preserves the sum by the identity. Induct. Integration from the empty set defines a unique reading up to origin. Positivity gives strict increase. Changing just the initial 03 increment by one primitive turn spoils the 03,04 diamond.

For process arrows use the ordered product instead of sums, with the later factor on the left. Equality of both products is the corresponding test for a common transport from the origin when the arrows are invertible. On a single oriented plane with fixed R, angles add modulo 2π. Equality on the circle can hide a full turn. A real clock needs recorded winding or an unambiguous lift, and the diamond equality must hold in that lift.

## 6   Can one clock replace the other?

For real state readings C and P, a map P = f(C) exists exactly when P is constant on every C-level. A strictly increasing map also needs ordered images of different levels. This follows by assigning to each attained level its common value. A reversible conversion requires matching level sets and order. Valid conversions compose by substitution. For affine maps the composed coefficients are (a₂a₁, a₂b₁+b₂) for successive slopes a₁,a₂ and offsets b₁,b₂.

**Global affine test.** On the connected prefix graph, P = aC+b with a positive exactly when every edge has ΔP = aΔC. Necessity follows by subtraction, sufficiency by telescoping. Two distinct readings fix the coefficients if the test passes. With fixed event charges, even a count-only function forces equal charges for any two co-ready events, by comparing the two immediate successors. All roots are co-ready. After H₃, both later events are ready alongside 04. Thus all charges must coincide here.

**Both directions fail for the raw device.** The prefixes {03} and {34} have identical count but different phase. The prefixes {34} and {03,04} have the same phase but counts one and two. Each complete proof separately admits an increasing interpolation. No single conversion covers all proofs.

---

# What calibration can change

## 7   A sharp obstruction for separate column gains

Use a positive diagonal quadratic detector with column weights d₀ through d₄. Its charge wᵈ(ij) is the sum of d over changed columns. Examine these four row supports in this order.

> A₃ = {2,4}     →     A₀ = {4}     →     A₂ = {3}     →     A₄ = {0,1,3}

Along that list, the successive change sets are {2}, {3,4}, {0,1}. They partition the five columns. Consequently

> wᵈ(34) = wᵈ(03) + wᵈ(02) + wᵈ(24).

**Proof of sharpness.** The largest charge is at least three times the smallest by this identity. With d = (1/2, 1/2, 1, 1/2, 1/2), each adjacent distance in the list is one and the other distances are two or three. Duplicating row 0 as row 1 adds no larger distance. Hence the optimal ratio is exactly three. Independent positive gains cannot give affine agreement, even on a single complete proof, which contains all nine charges.

## 8   Exact existence test for mixed linear sensors

When the event family compares every pair of distinct row prototypes, some positive definite quadratic detector equalizes all their charges if and only if those prototypes are affinely independent.

**Proof.** Subtract one prototype. If each squared pair distance is h > 0, the remaining difference vectors have Gram matrix with diagonal h and off-diagonal h/2. Its quadratic form is h/2 times the sum of squared coefficients plus h/2 times the square of their sum. It is positive definite, proving necessity. Conversely map an independent difference basis to vectors with that Gram matrix in its span and extend to an invertible map of the ambient space. Pull back the Euclidean metric. Comparisons absent from the event family would weaken the condition.

**Explicit second detector.** For input x let u = (x₀+x₁)/2 and set

> Bx = (x₄−x₂, x₃−u, x₂, u, (x₀−x₁)/2).

The last three entries recover x₂, x₀ and x₁, then the first two recover x₄ and x₃. Rows 0, 2, 3, 4 map respectively to the first four unit vectors. Every event gives squared distance two. Assign four primitive wraps per squared unit, giving eight per event and 72 in total. Thus both devices give the same endpoint U and the same SGC generator. Only the mixed device has P = C/9 throughout. Its affine agreement is engineered and cannot validate equal physical durations.

---

# Identifying an affine coordinate

## 9   A test without a preferred parameter

Consider any regular twice differentiable curve of self-adjoint involutions on a fixed finite positive fibre with metric connection. Use any increasing smooth chart u on this curve. Write K = (DᵤJ)J, r = ‖K‖ in the Hilbert–Schmidt norm, and H = K/r. Assume r > 0 throughout. Define L by integrating r du from the initial cut.

> An increasing stationary chart exists exactly when DᵤH = 0.
> All such charts are aL + b, with a > 0.

**Proof.** Under an increasing regular change u = u(t), the generator is multiplied by du/dt. Thus H and the length element r du are invariant. In coordinate L the generator is H. If a chart has parallel generator, metric compatibility makes its norm constant, so its unit direction is parallel and L is affine in that chart. Conversely parallel H gives a stationary generator in L and in every positive affine transformation of L. For normalized endpoints use s = L/L(final). This proves existence and uniqueness in the stated class without treating the initial chart as a clock.

**SGC check.** In a parallel frame, a stationary curve satisfies J(t) = exp((t−t₀)G)J(t₀). With s = f(u), the new generator is f′G and its derivative is f″G. For G nonzero a nonlinear warp loses stationarity. A fixed cut with G = 0 admits every chart, and a pause prevents a regular strictly advancing length clock. For J(s) with s = u² the balance J² = I still holds but the derivative of the generator is 2G on the interior.

## 10   What finite observations decide

In a fixed parallel frame, ordered samples on a proposed oriented branch of a known generator G must satisfy JⱼJᵢ = exp((sⱼ−sᵢ)G). Conversely the adjacent versions and one initial cut reconstruct every sample by multiplication. On an injective branch this uniquely locates every sample. For a single plane the signed quadratures recover the angle. Across several planes all observed angles must give the same parameter after division by their respective nonzero rates. A blind mode, an unresolved turn, or a mere list of endpoints can destroy uniqueness. No finite sample excludes arbitrary excursions between observations.

**Transport condition.** A prescribed generator extends as a parallel field independent of path exactly when every loop transport commutes with it. Necessity follows by returning to the base. For sufficiency compare any two paths by closing one with the inverse of the other. The EMK loop −I commutes, whereas conjugation by X sends R to −R. Preserving a generator need not preserve a scalar lift or a particular initial cut. Those require their own return tests. Changing source depth by SGC compression is also distinct from subdividing an orbit.

---

# The physical calibration question

## 11   What the native controller supplies

R40 uses q = 2N+6 program edges and Q tick marks. Starting at zero, after l elementary arrows the marks are j = l mod q and m = floor(l/q) mod Q. Thus j+qm recovers l modulo qQ. R41 applies T only at each word end. After n words the joint output is the carrier Eⁿu₀, the process Tⁿv and the mark n mod Q, with tensor products understood. The process signal is separate from the R41 phase of the tick label itself. Using that label as the sole phase measurement would just re-encode the counter.

The factored interface associates a finite block of words with a row comparison. A route can be retained reversibly as a label of an admissible proof, together with a position in its cyclic list of 72 wraps. Successor shifts that position, applies the word and preserves the label. Its inverse decrements and applies the inverse word. Block boundaries are the coincidences. This realizes all routes as sectors, with no rule choosing a sector or making a transition occur. Closure of the marked list does not imply return of the process. Keeping Q = 128 resolves 0 to 72. At Q = 64 the unassisted marks alias 0 and 64. The inherited carrier bound 2nε is a relative state bound, not an angular accuracy claim.

## 12   What would fix a physical scale?

Suppose only the joint ordered readings are available. Any increasing common relabeling of a hypothetical duration coordinate leaves all those observations intact, by composing both readout functions with its inverse. For nine steps the linear and squared labels have increments 1/9 and (2k+1)/81 for k = 0,…,8. Both telescope to one. Even perfect agreement of two internal clocks leaves this common warp possible.

**Exact conditional test.** Independently justify a material reference with additive intervals on the same event pairs, a stable response law in the specified operating conditions, correct pairing and resolved winding. For positive internal increments dᵢ and reference amounts in independent closed boxes [Lᵢ,Hᵢ], one shared positive conversion factor exists exactly when

> (0, ∞) ∩ ⋂ᵢ [Lᵢ/dᵢ, Hᵢ/dᵢ] is nonempty.

**Proof.** Divide each interval constraint by dᵢ. Every point of the intersection is feasible and every feasible factor lies in it. A singleton fixes scale in that reference unit. One origin then fixes offset. Correlated errors require their joint feasible set. For exact amounts all ratios must coincide. One interval fits a rate but cannot test its constancy.

**Control.** For d = (1,5), reference boxes [2,3] and [10,11] allow [2,11/5]. Equal increments fail. A held-out d = 2 with box [6,7] rejects the previously allowed rates. These are synthetic intervals. Physical activation, clock stability, response back-action and traceability to a unit remain to be established.

---

# Continuum correspondence

## 13   Exact conditions along a refining family

Take a family of complete records of length m tending to infinity with a fixed operational correspondence. Write xᵢ = i/m for the count fraction and pᵢ > 0 for normalized phase increments with sum one. Let Fₘ be the linear interpolation of the cumulative phase at these nodes. These are comparisons of two records. No primitive continuum duration has been assumed.

> Dₘ = max over k of |sum of the first k increments − k/m|.
> Eₘ = (1/m) Σᵢ (m pᵢ − 1)² = m Σᵢ pᵢ² − 1.

**Position theorem.** The two normalized clocks converge uniformly to one another exactly when Dₘ tends to zero. On a family of schedules take the supremum over schedules for schedule-independent convergence. For a specified continuous increasing target F, replace k/m by F(k/m) in the node error. This criterion is necessary and sufficient, since interpolation adds at most the modulus of continuity of F at mesh 1/m. For the identity, the maximum is attained at a node. Strictly increasing continuous target maps onto [0,1] give continuous inverses, with inverse convergence by uniform continuity of the limiting inverse.

**Generator theorem.** On the same nonzero branch set Jₘ(x) = exp(Fₘ(x)G) Z. Away from knots the relative generator is Fₘ′G. Its squared integrated distance from G is exactly ‖G‖² Eₘ, by integrating on each segment. Hence Eₘ → 0 is necessary and sufficient for strong mean-square generator convergence. Integrating the speed error and applying Cauchy–Schwarz gives Dₘ² ≤ Eₘ. Uniform convergence of segment generators requires and suffices that max |m pᵢ − 1| → 0.

**Cut correspondence.** For a fixed injective branch the curve is a homeomorphism onto its compact image. Uniform phase convergence and uniform convergence of the corresponding cuts are equivalent by uniform continuity in both directions. Directly the cut error is at most ‖G‖ Dₘ. A moving instrument additionally requires a common frame, consistent orientation, and control of changes to the orbit. In a controller approximation the R40 bound vanishes uniformly if the maximum number of wraps times ε tends to zero and capacity covers the full record.

## 14   A schedule-dependent limit on the same response

Take b independent labeled copies of the OCT proof system, with no cross-copy supports. Normalize the total charge by 24b and count by 9b. For a fixed total SGC arc each primitive turn is now subdivided by b on the same branch. At every prefix the discrepancy is the average of the copy discrepancies, each of magnitude at most 2/9 by section 15.

**Proof.** Complete copies one by one, starting each with 04,14,23,34. Only one copy can have nonzero discrepancy, so the peak is exactly 2/(9b). Alternatively complete those four roots in all copies first. The peak is then exactly 2/9. Both schedules are legal. For any schedule the squared charges per copy sum to 80, so Eₘ = 9 × 80/24² − 1 = 1/4. Thus the first family converges uniformly while its local rate error persists. The second family fails even uniform agreement. This product construction adds copies, without positing an infinite history of the original five roles.

## Two further controls

For even m, sampled square phase has maximum step below 2/m yet Dₘ = 1/4 at the midpoint. Alternating steps 3/(2m), 1/(2m) yield Dₘ = 1/(2m) but Eₘ = 1/4. Thus dense readings alone need not give an affine limit, and uniform agreement of positions can conceal rate oscillation. No spacetime metric follows.

---

# Exact bounds and reproducibility

## 15   How much does count forget?

At fixed k let Lₖ and Hₖ be the smallest and largest reachable raw charges. The table follows by starting at the empty set, adjoining every supported event, and merging equal sets. Every reachable prefix occurs by induction on its length, and each successor is legal by construction. Adding incoming path counts counts each complete proof once by its last edge.

| Count k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sets | 1 | 7 | 21 | 35 | 35 | 25 | 21 | 19 | 8 | 1 |
| Lₖ | 0 | 1 | 2 | 4 | 7 | 11 | 14 | 16 | 20 | 24 |
| Hₖ | 0 | 5 | 9 | 13 | 16 | 18 | 20 | 22 | 23 | 24 |

**Minimax proof.** At count four, {03,13,23,24} gives 7 and {04,14,23,34} gives 16. Any one prediction must miss an endpoint by at least half their normalized separation, 9/48 = 3/16. Taking (Lₖ+Hₖ)/48 at every rank attains that bound, since no range is wider. The midpoints are strictly increasing and match both endpoints. If the predictor is forced to be endpoint-matched affine, it is k/9. Its largest error is 16/24 − 4/9 = 2/9, as the table confirms. At rank seven, charge 17 is absent. The endpoints of a range do not guarantee that every intervening value is attainable.

## 16   What was checked

Run **python3.12 -IB verify.py --check** in this directory. The verifier uses standard-library integers and fractions. It reconstructs all 52 partitions, 173 reachable sets, 580 arrows, 819 local diamonds, 4,487 strict comparable pairs and 38,304 complete schedules by dynamic programming. It compares a four-coordinate process with a separately generated rational phase decoder. It checks both sensors, the mark arithmetic, adverse cases and nine dyadic refinement sizes and two schedules at nine copy counts. These are finite algebraic checks. The general results follow from the proofs. No physical data or archived arithmetic source replay enters the pass condition.

## Sources and scope

[OCT-2 through OCT-6](https://github.com/Parveen117/Publications/blob/87a6463fcec9ff80b79b0704290f7544f3f349bd/papers/observation-causal-time/THEOREM.md) supply the logical construction and counterexample. [SRC-6](https://github.com/Parveen117/Publications/blob/36465ba4b2eae09441ee04cf5b747c682bbf23fd/papers/seam-residue-generated-cut/THEOREM.md) supplies the signed square. Section 3 specifies its matrices and sign-sensitive observation directly.

[R40.2–5](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_AUTONOMOUS_ECHO_R40.md) and [R41.1–3, 7](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_RELATIONAL_CLOCK_R41.md) supply the prepared controller, process and cyclic limits. [SGC-1, 2, 6, 7](https://github.com/Parveen117/Publications/blob/a44237e93c5c32e74bb5d09e5d7338f24ae93f1b/papers/layered-shunya/GENERATOR_CLOSURE.md) at the [PR #354 merge](https://github.com/Parveen117/Publications/pull/354) supply the stationary cut equation and its scope. The row coupling, gain comparison and convergence tests here are additional mathematical constructions.
