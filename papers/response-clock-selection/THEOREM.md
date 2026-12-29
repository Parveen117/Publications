# Which interaction selects the phase of a distinction?

29 December 2026 · Finite relational clocks, with an independent response test

The [count and phase comparison](count-and-phase/THEOREM.md) built a clock by explicitly assigning a turn to each changed channel. Here the input to an interaction consists of **signed row differences**. Four reversible operations return the auxiliary record and leave a measurable relative phase. No event weight, elapsed time, equal duration, rate per assertion or numerical differentiation enters the four operations.

**Selection result.** If two additive control families close their crossed loop on the complete auxiliary record, and the physical input ports pass the connected U27 control symmetry test below, the loop phase for a repeated input is proportional to its squared norm, modulo the phase period. The orientation, overall strength and lift need separate checks. On the raw OCT ports and an unwrapped positive branch this selects the 1:5 ratio for events 03 and 34. The conclusion can fail under a different physical port coupling even with exactly the same stationary orbit and endpoint.

**Scope.** This is a conditional mathematical selection law and a proposed discrimination protocol. The interaction, addressable controls, physical port identification, phase reference and occurrence of a word need evidence. No material observation, clock standard, independent validation or universal selection by nature is claimed.

## 1. Inherited results and the added interface

* [OCT-2 through OCT-6](https://github.com/Parveen117/Publications/blob/87a6463fcec9ff80b79b0704290f7544f3f349bd/papers/observation-causal-time/THEOREM.md) give the assertion graph. With the one-cell origin on the unit tree 04,14,23,34, its nine assertions compare the four distinct rows of the adjacency A, with row 0 duplicated as row 1. The prior witness is reconstructed in this folder from its edges.
* [R40.2–5](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_AUTONOMOUS_ECHO_R40.md) supply reversible program control and finite wrap accounting. [R41.1–3,7](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_RELATIONAL_CLOCK_R41.md) give the mark phase and shift commutator including wrap, and leave physical calibration open.
* [U27–28](https://github.com/Parveen117/Publications/blob/cecd0e8803083665e1210105005cc223d4189668/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md) classify the real pairing for independently addressed rotations and link mixing. Here each response column is assigned one two-component port. We test invariance of the **end-to-end** loop under these active controls. Label adjacency uses the same tree as OCT by an explicit design choice. Connectivity suffices. OCT does not prescribe this port graph.
* [NTO-19–21](https://github.com/Parveen117/Publications/blob/cecd0e8803083665e1210105005cc223d4189668/papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/THEOREM.md) derive quadratic cost from orthogonal additivity at a given pairing. [NTO-31](https://github.com/Parveen117/Publications/blob/cecd0e8803083665e1210105005cc223d4189668/papers/native-thermodynamic-curvature/lambda-constitutive/observer-selection/invariant-coupling/word-selection/closure-selection/THEOREM.md) shows why conservation alone leaves the aperture open. Below the quadratic reading comes from a crossed return. No residual-cost law is imposed.
* [SGC-1,2,6,7](https://github.com/Parveen117/Publications/blob/a44237e93c5c32e74bb5d09e5d7338f24ae93f1b/papers/layered-shunya/GENERATOR_CLOSURE.md) fix the stationary short branch once given its source and orientation. We construct a finite phase source. No arithmetic source tower is used.

The shift–phase relation, bilinearity of central commutators, double-centering of distances and invariant-form arguments are standard mathematics. The specific results below concern their combination on the OCT interface, including the even-modulus obstruction, the exact alternative apparatus and a signed cross measurement.

## 2. Record closure implies a bilinear interaction

Let the control labels be vectors over the integers modulo Q, with Q = 256 in the example. Let S(x) and D(y) be two families of unitary arrows on a finite auxiliary record, additive separately up to scalar phases. Thus S(x+x') differs from S(x)S(x') at most by a scalar, and likewise for D. The labels are response amplitudes, not durations. Use the oriented word, rightmost factor first,

    C(x,y) = D(y) S(x) D(y)⁻¹ S(x)⁻¹.

**Theorem 1.** Suppose C(x,y) fixes by conjugation all mark projectors and the projectors onto the normalized sum of every adjacent pair of marks along a connected graph on the basis. Then C(x,y) is scalar. If the condition holds for every x,y, the scalar has the form

    C(x,y) = ζ^(xᵀ B y) I,        ζ = exp(2πi/Q),

for a unique matrix B modulo Q in the addressed basis.

**Proof.** Fixing the mark projectors makes the return diagonal. Fixing a sum projector makes its two phases equal. Connectivity forces a common phase. Now commute D(y) past S(x)S(x'). Each interchange contributes a scalar, so their product is exactly the interchange factor for S(x+x'). The projective factors cancel. The same argument applies on the other arm. Thus the scalar is a character separately in both arguments. Repeating any input Q times returns the zero label, so every scalar is a Q-th root of unity. Evaluate the exponents on basis pairs and expand by addition. This proves existence and uniqueness. The converse scalar-return property is immediate.

**Observation matters.** A diagonal return with phases 1 and ζ preserves both basis populations but fails their sum-projector test. Even a genuinely scalar phase is invisible to measurements on the closed record alone. Introduce a coherent reference alternative with identity on one arm and the controlled loop on the other, in a fixed common frame. For a normalized balanced input the two path amplitudes are proportional to (1,ζ^n). Two signed quadratures read cos(2πn/Q) and sin(2πn/Q). This requires coherent comparison and signed orientation. An incoherent mixture, an uncontrolled overall phase, or an untracked phase in the reference path does not implement the test. The certificate uses exact phase exponents, without inferring a material phase measurement.

## 3. Which quadratic form survives the interaction controls?

Use m independently addressed two-component ports. For each port have the signed quarter-turn (u,v) ↦ (−v,u). For each link have a signed interchange of two full ports (p,q) ↦ (−q,p). These are the q = 1 Cayley arrows of U27, with inactive coordinates unchanged. Require the following test for each generator L and every pair of inputs, holding the instrument fixed.

    C(Lx,Ly) = C(x,y).

This is an active symmetry claim. Changing the description of the controls and the apparatus simultaneously would establish only coordinate covariance. Under Theorem 1 the test reduces to checking all basis pairs for each generator.

**Theorem 2.** On a connected port graph with at least two ports, every such loop satisfies

    xᵀ B x = g Σⱼ xⱼ²   (mod Q)

for a single g. No symmetry of B and no division by two are required. Conversely each g is possible. This theorem determines the repeated-input reading. It need not determine all off-diagonal cross readings.

**Proof.** Write B as two-by-two blocks. In each diagonal block, quarter-turn invariance forces the form aI+bR with R the oriented quarter-turn, so the skew part contributes zero. Signed interchanges along edges equalize a and b over the connected graph. For different ports i,j a half-turn of i alone changes the sign of block Bᵢⱼ. Its entries therefore satisfy 2t = 0 modulo Q. Independent quarter-turns on i and j permute its rows and columns up to signs. Since t = −t, all four entries are equal. Link interchanges generate all port permutations up to signs on a connected graph, so opposite blocks have equal entries. Their contributions to the repeated-input reading cancel since twice each entry vanishes. This proves the result even at a power of two. B = gI realizes every coefficient using section 4.

For Q = 256 the full invariant matrix has two free residues a,b and one common cross-block entry 0 or 128. The last two parameters disappear from the quadratic reading. A skew contribution can still appear in a cross test involving opposite legs. The replay solves all 100 coordinate relations on the five-port graph by signed equivalence classes. It explicitly retains the order-two solution.

**Real analogue and its limit.** With additive real arms and a continuous scalar return, the phase on each real basis line is exponential of a linear functional. Indeed choose a continuous angle near zero. The local addition defect is continuous and integer multiples of 2π, hence zero near zero. Rational subdivision and continuity give linearity there and repeated addition extends it globally. Applying this separately gives a bilinear exponent: the linear coefficients in the first argument add in the second by testing all real multiples, and are continuous via the local angle near the origin. The same block argument over the reals gives g times squared norm on the diagonal, in accord with U28. There is an important representation boundary. On a fixed finite complex dimension d, determinant of a commutator is one. A scalar commutator must satisfy c^d = 1. A continuous family on connected real labels is then trivial at every input. Nonzero exact continuous response needs a different representation or a controlled limit. The cyclic theorem makes no such limit assumption.

**Failure control.** Disconnect port 0 by deleting link 04. Gains 2 on that port and 1 elsewhere now preserve every remaining generator. In real symmetric coordinates the dimensions of the compatible forms for the full tree, this deleted tree and no links are 1, 2 and 5. Connectedness without access to the separate generators is insufficient.

## 4. A reversible mechanism with no per-event reward

Take Q = 256. Let r be a vector of ten cyclic marks. A product of ten R41 shift and phase registers gives

    S(x)|r⟩ = |r+x⟩,       D(y)|r⟩ = ζ^(yᵀr)|r⟩.

Apply S(x), D(y), S(−x), D(−y) chronologically. This is a cyclic permutation of the word in section 2, with the same scalar return. The first phase depends on r+x and the last subtracts the phase at r. Thus every input mark returns, while the relative phase exponent is

    yᵀ(r+x) − yᵀr = yᵀx   (mod Q).

Wrap contributes multiples of Q and disappears from the character. The calculation holds on every mark, hence on superpositions. If using R41's full tick with a commuting carrier continuation, also undo that continuation on the inverse leg. A phase processor with a level-dependent defect need not close. For instance a phase proportional to r² leaves 2r+1 on a unit shift, with 128 possible residues.

For a ready pair ij put d = Aᵢ−Aⱼ and let E insert each of its five entries on the first leg of the corresponding port. The raw design supplies x = Ed and y = 3Ed. The common gain 3 fixes resolution for the comparison below. No loop instruction contains a squared norm or a desired event phase. Conditional labels are supplied by the response interface. Four stages can be cycled by the R40 program-mark construction, with the inverse word acting in reverse. This supplies a prepared reversible operation, without asserting that the universe selects a program or activates an OCT proof.

| Pair | 02 | 03 | 04 | 12 | 13 | 14 | 23 | 24 | 34 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw exponent | 6 | 3 | 12 | 6 | 3 | 12 | 9 | 6 | 15 |
| Mixed exponent | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |

For the raw design the resulting phase is 3‖d‖² in exponent units. The sum is 72, strictly below Q/2. Normalizing by the total gives the raw clock of the earlier comparison. Every legal diamond has the same sum in either order. Pair reversal changes both signs and preserves the reading, while reversing the whole word negates it. Doubling one arm doubles the lifted exponent, doubling both quadruples it within the unaliased range.

### Resolving the unknown gain

A total endpoint of 72 modulo 256 alone gives 24g = 72 modulo 256. Thus g can be 3+32j for j from 0 to 7. With independently established increasing motion on a total lifted arc of 72, every edge is represented by its positive residue and their sum is 72. Only g = 3 survives. Indeed two weight-one edges rule out g ≥ 67. At g = 35 those two already use 70 and a weight-two edge alone adds 70. The g = 3 sum is exactly 72. A missed positive winding invalidates the lift argument. A measured signed unit-pair cross response can instead supply g modulo Q directly.

### Link to SGC

Let R be the EMK quarter-turn, Z a reflection reversing R, and Θ = 2π·72/256 = 9π/16. Set G = ΘR. The strict source y = (1+cos Θ)/2 yields the stationary short branch J(s) = exp(sG)Z, since J² = I and J′J = G. Each cumulative lifted exponent n places the sample at s = n/72. This realizes the phase as a relative rotation in the comparison plane, identified via the quadratures. The earlier rational-turn witness has different absolute angle and the same normalized readings. A fixed reversal of orientation or a globally inconsistent transport needs the SGC-6 frame test. Stationarity of the interpolated curve cannot certify unseen windings in an actual run.

## 5. Why identical endpoints do not select the physical ports

**Theorem 3.** Even with a reversible, additive, central interaction kernel, a fixed choice of signed OCT rows, a common orientation, a complete word, and identical SGC generator and endpoints, the response that reaches the physical ports matters. The observable data listed here alone do not determine the coupling.

**Proof by two apparatuses.** Keep the same S and D of section 4. For the second apparatus use x = y = E Fd with the integer map

    Fd = (2d₄−2d₂, 2d₃−d₀−d₁, 2d₂, d₀+d₁, d₀−d₁).

This is twice the real invertible mixer in [the precursor, section 8](count-and-phase/THEOREM.md). It maps the four distinct rows to twice four different orthonormal vectors. Every difference thus gives squared norm eight. The second apparatus has exactly the same total 72, with a different split. The integer map is not claimed invertible modulo 256. Coherent loading can retain the source and add its image to a blank target, whose inverse subtracts that image. These apparatuses have different wiring before the loop. Although the internal shift–phase kernel is identical, the mixed apparatus fails the active raw-port test of Theorem 2. For example F applied to the column basis inputs 2 and 4 has squared norms eight and four. If raw labels are what the controls actually mix, the observed equality of all nine increments would falsify nonzero connected symmetry under this interface.

**Boundary of selection.** Applying the active controls to both *inputs before any hidden wiring* tests the entire instrument. If the arms are projectively additive on this tested space and the loop passes the return and connected control tests, no unknown linear intermediate wiring can change the conclusion of Theorem 2 on that space. Testing symmetry only after a hidden port map cannot do so. With a zero response, loss of orientation, an untested input leg or unresolved aliasing, abstain from a unique positive clock claim. This is the remaining distinction between an algebraic interaction model and an identified physical mechanism.

## 6. Recover the coupling and challenge it on an unused input

[CID-D3](https://github.com/Parveen117/Publications/blob/cecd0e8803083665e1210105005cc223d4189668/papers/native-coupling-reconstruction/THEOREM.md) separates parameter reconstruction from an independent prediction. Here the probes are finite crossed returns. There is no acceleration or external parameter. Suppose a symmetric real quadratic response is being tested on the contrast span with an unambiguous lift. Use oriented differences

    z₁ = A₃−A₀,       z₂ = A₀−A₂,       z₃ = A₂−A₄.

Their nonempty disjoint supports make a basis of that span. Indeed the four distinct rows form this successive chain, so every contrast is a signed consecutive sum. Write tᵢⱼ for an unsigned pair's lifted loop exponent. The unique candidate Gram matrix H on this basis is

    H₁₁ = t₀₃,     H₂₂ = t₀₂,     H₃₃ = t₂₄,
    2H₁₂ = t₂₃ − t₀₃ − t₀₂,
    2H₂₃ = t₀₄ − t₀₂ − t₂₄,
    2H₁₃ = t₃₄ − t₂₃ − t₀₄ + t₀₂.

**Proof.** Expand the squared responses of the three single differences, two adjacent sums and total sum. These six equations have the displayed inverse. A positive definite metric on this span exists exactly when H is positive definite and duplicate readings 13,12,14 agree with 03,02,04 respectively. Sufficiency follows by evaluating all contrasts in the reconstructed basis. For a semidefinite candidate use the positive semidefinite test and separately check strictness on observed events. The six readings are minimal for an unconstrained symmetric form without a known total or another side condition: fewer scalar linear constraints have a nonzero kernel, and a small perturbation of a positive definite form in that kernel stays positive definite. If only ratios are measured the common scale is free. The unknown form outside the contrast span is invisible. Adding a positive multiple of hhᵀ with h = (1,−1,0,0,0) changes no observed row distance.

The two predicted matrices in units of one phase exponent are

    Hraw = diag(3,6,6),          Hmix = [ 8 −4  0 ]
                                       [−4  8 −4 ]
                                       [ 0 −4  8 ].

### An independent signed intervention

Use z₁ on the shift arm and z₂ on the phase arm, preserving each instrument's loading rule. The raw device predicts **0** because the supports are disjoint. The mixed device predicts **−4** (252 modulo 256). For verification of the symmetric part of an unknown bilinear kernel, also exchange the two inputs and average the two consistently lifted readings. One directed reading alone may include an antisymmetric term. The two specific designs here are symmetric. This probe uses different inputs on the two arms and is absent from the nine repeated-input returns.

For an absolute signed error radius ε on the resulting reading in the stated units, the two closed prediction intervals are disjoint exactly when ε < 2. At ε = 2 they meet at −2. A reading outside both intervals rejects both specified models at that error budget. Without calibrated gain, compare to a separately measured nonzero 03 reading. The predicted ratios are 0 and −1/2. Denominator uncertainty must be propagated, and a denominator interval containing zero prevents this division. Agreement on this one intervention only distinguishes the two declared candidates. Many other quadratic forms can pass a single test.

**Experimental order.** Fix port identities, inverse words, orientation, reference drift budget, and branch checks first. Test superpositions as well as basis marks. Vary initial marks to challenge centrality, and test arm addition and active control symmetries before inferring a raw law. Record all nine returns and hold the directed cross experiment aside. Check duplicate rows and the six-reading reconstruction, then compare the withheld interference readings with the prediction. Missing or ambiguous observations are unresolved. Compatibility with a phase law still leaves an arbitrary shared physical rate unless a stable physical reference is supplied.

## 7. What has been established

* A scalar crossed return and separate arm addition force a bilinear phase. Active connected quarter-turns and exchanges force its repeated-input law, including the even-modulus case.
* The literal R41 mark interaction realizes the selected law on raw ports. The mixed realization shares the endpoints and refutes unconditional selection. The form seen by the nine assertions can be recovered and independently challenged.
* No inference of elapsed seconds, unavoidable occurrence, a unique microscopic Hamiltonian, or universal equality of physical intervals follows. The proposed signed cross measurement and active raw-port controls have not been performed on hardware.

See [the replay guide](README.md), [Python verifier](verify_selection.py) and [exact snapshot](selection.json).
