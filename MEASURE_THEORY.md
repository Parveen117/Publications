# Measure theory in the Recognition Kernel programme

**Reader and AI guide • 22 December 2026**  
Start with the finite refinement-count construction. Then choose a route for function completion, probability, quantum measurement or incomplete observations. The word *measurement* in a paper title alone tells you little about its underlying measure.

**What is established in the native construction?** Finite refinement-count content, common refinements, finite additivity, completion in symmetric-difference distance, simple integrals and specified function completions. The source explicitly keeps general countable additivity and the continuous native measure programme separate. The concrete proof of that boundary is in [T01-E1/E2/E3, Theorem 7.1 and its final paragraph](book/recognition-kernel-collected-volume/fragments/f093.tex#L384-L434).

**What was public before this guide?** The collected volume contains the source chapters at [Publications revision d3e4521](https://github.com/Parveen117/Publications/tree/d3e4521fb76959ce2babc43e6c7ae380c031ef75/book/recognition-kernel-collected-volume/fragments). Their historical source labels refer to RH-Framework. The links below open the public copies. No access to that original project is required. Read the later chapter and the correction record before interpreting an earlier “open” or “proved” label.

## 1. The construction, in dependency order

| Topic | Public source and exact entry | What the result supplies |
|---|---|---|
| Cut scalars and completion | [T01-A/B/C, f094](book/recognition-kernel-collected-volume/fragments/f094.tex), Lemma 2.1, Theorems 3.2 and 6.1 | For z = r + tι, the tail mass is D(z) = abs(r) + abs(t). Recognition energy is N(z) = r²+t². The two completion rules have different inputs. |
| T01-E1. Cylinder content | [f093 §§1–5](book/recognition-kernel-collected-volume/fragments/f093.tex#L22-L267), Theorems 3.1, 4.1, 5.1 | Count distinct cells divided by the product of the three grid sizes. Refinement preserves content. Finite inclusion–exclusion and grid translation invariance follow on a common refinement. |
| T01-E2. Cauchy classes | [f093 §§6–7](book/recognition-kernel-collected-volume/fragments/f093.tex#L272-L434), Lemma 6.1 and Theorem 7.1 | Content is continuous in symmetric-difference distance. Boolean-ring operations pass to the completion. This is a complete finite-content algebra. |
| T01-E3. Simple integrals | [f093 §9](book/recognition-kernel-collected-volume/fragments/f093.tex#L465-L549), Theorems 9.1 and 9.2 | Both cell sums, of D and N respectively, survive common subdivision and integer cell translation. |
| T01-E4A/B/C. Function spaces | [f091 §§2–6](book/recognition-kernel-collected-volume/fragments/f091.tex#L39-L334), Theorems 3.1 and 5.1, §6 | Tail completion, the recognition pairing and bounded simple multipliers. Apply the correction below to the scalar step in §3. |
| T01-E4D. Mean and variation | [f090 §§2–4.1](book/recognition-kernel-collected-volume/fragments/f090.tex#L55-L182) | The displayed mean split and bound are one-step results. Read the later alternating-product restatement for the iterated question. The heading and status labels in this historical fragment are not fully aligned. |
| T01-E5A/B. Rational UGD | [f092](book/recognition-kernel-collected-volume/fragments/f092.tex), Theorems 2.1, 3.1, 4.1 and 6.1 | Rational packet linearization, lattice action, translation and preservation of finite content. [§10](book/recognition-kernel-collected-volume/fragments/f092.tex#L440-L449) leaves E5C and E6 open in this source. |

### Correction that matters for a replay

The historical [f091 §3 proof](book/recognition-kernel-collected-volume/fragments/f091.tex#L124-L144) prints a scalar product equality. Apply the [25 September correction, §1](papers/corrections-2026-09-25/README.md#1-tensor-cut-tail-mass-and-function-completion). The usable bound is

    I₁(z f) ≤ D(z) I₁(f).

On one unit cell take z = f = 1 + ι. The left side is 2 and the right side is 4. The inequality is sufficient for continuity of multiplication by a fixed scalar. The [new exact control](papers/invariants-of-incomplete-observation/check_content.py) checks this strict example, a rational grid example with 27 refinement choices, and all 625 integer quadruples in the box from −2 to 2.

## 2. A worked application to incomplete observations

Take two equally weighted cells with response strengths 1/4 and 3/4. The first three normalized cell averages of K, K² and K³ are 1/2, 5/16 and 7/32. Copying each label to its children leaves those averages unchanged. The resulting dispersion is 3/25. A population with the same positive strength on every cell instead gives zero.

[IO-6](papers/invariants-of-incomplete-observation/THEOREM.md#7-io-6-native-refinement-and-completion) proves continuity of the moments in normalized tail distance, identifies the blind limit of the normalized ratio, and characterizes a rank deficiency by approximation with a fixed finite set of positive levels together with zero. The argument explicitly uses real comparison limits and compactness of [0,1]. It needs no assertion of a general native probability space.

From a clean checkout, run the following without installing packages.

```sh
python3.12 -IB papers/invariants-of-incomplete-observation/check_content.py
python3.12 -IB papers/invariants-of-incomplete-observation/verify.py
```

[Exact output and comparison counts](papers/invariants-of-incomplete-observation/certificate.json) · [Full SU(2) replay and experiment](papers/invariants-of-incomplete-observation/README.md). These finite checks are newly supplied examples. They do not replay every historical source certificate.

## 3. Other uses of measure theory in Publications

| Domain | Source | Scope and limitation |
|---|---|---|
| Positive moment models | [ILC-1, T1–T4](papers/native-infinite-layer-cut/THEOREM.md) | Two confluent positive forms and finite layer recovery. The all-order condition remains a separate obligation. |
| Probability tightness | [PWC-1, T1–T3 and T6](RH_PROBABILITY_WAVE_CLOSURE.md) | Tail control and conditional convergence of a positive wave. Signed residuals are not probability. The required source convergence is not established for the full RH problem. |
| Non-identification | [NOE-1, T6–T7](RH_NESTED_OBSERVER_EXTENSION.md) | A positive extension can miss an actual source reading. The separate density hypothesis matters. |
| Positive functionals | [YM-46, source contract and T3](papers/yang-mills-certified-benchmark/YM46_INFINITE_VOLUME_STATE.md) | A normalized positive functional on local observables. The chapter explicitly leaves a countably additive path-measure representation separate. |
| Operator moments | [YM-64, T3](papers/yang-mills-certified-benchmark/YM64_VACUUM_ADAPTED_TOWER.md) | An operator-valued moment tower in a specified gauge model. Physical continuum obligations remain in T6. |
| Quantum measurement | [RMG-1, RMG-T1, §2](papers/native-resolved-material-geometry/THEOREM.md#L65-L114) | A countably additive positive operator-valued measure on the supplied Hilbert space. Section 4 gives a resolution-dependent obstruction. This has additional structure beyond finite content. |

For historical source control see the [native derivation audit](book/recognition-kernel-collected-volume/fragments/f089.tex), [collected ledger](book/recognition-kernel-collected-volume/fragments/f088.tex) and [corrections](papers/corrections-2026-09-25/README.md). For a concrete earlier use of T01, inspect the [YM-27 Python adapter](papers/yang-mills-certified-benchmark/certificates/ym27_rh_framework_dock.py).

## 4. What a new result must specify

An independent report should identify the carrier, event algebra, allowed operations, additive or countably additive rule, topology of completion, and any classical representation introduced along the way. For a general native continuous measure claim, show where the event σ-algebra and countable-additivity proof enter. For an ordinary Haar, Jacobian or function-space identification, name the added topology and the precise comparison map. A finite certificate alone cannot supply these steps.
