# ES-1–7 · Can a different screen reveal what the same cut hides?

**24 December 2026 · Mathematical research draft**

A detector receives three coordinates through a fixed cut and displays two. Suppose two inputs agree on the displayed pair and differ in the third coordinate. The receiver can exploit an independently accessible third signal. It cannot recover that signal by processing a saved two-coordinate image alone.

The main result separates **how far a screen has to move** from **how a family of screens turns**. In the model below three equally economical receivers have different curvature. A constraint that preserves the first measured vector can force a nonzero integrated curvature when the required sensitivity varies. The screen can generate this effect even with a flat source.

| Question | Result | Proof |
|---|---|---|
| What survives the cut? | A target must be constant on the fibres of the upstream cut. | [ES-1](THEOREM.md) |
| How much new memory is needed? | The rank of the target on the remaining blind directions. Fixed requests commute at the level of cumulative spans. | [ES-2](THEOREM.md) |
| What if the screen cannot grow? | Paired EMK apertures attain the sharp worst-case error at a fixed squared chordal cost, even against adaptive competitors. | [ES-3–4](THEOREM.md) |
| How can a reading choose the next setting? | Preserve its direction and couple the orthogonal port to the missing component. | [ES-5](CURVATURE.md) |
| Is minimum change itself curvature? | No. The ordered response depends on how tilt and direction vary together. Boundary winding and unequal boundary costs give a sharp flux bound. | [ES-6–7](CURVATURE.md) |

## One exact experiment

Let each reading have Euclidean error at most $1/100$. Require the hidden coordinate to be accurate to $3/100$. The cheapest second setting has squared chordal cost $9/25$. For a first record $(3,4)$ retain the unit row $(3/5,4/5,0)$ and take the new row $(-16/25,12/25,3/5)$. On the input $(3,4,2)$ this row reads $6/5$. Divide by $3/5$ to recover $2$. The first record determines the two rows before the third component is measured.

A second experiment carries an oriented marker while the direction of the first record makes one positive turn. At that same cost the fixed, following and reflected rules predict returns of $0^\circ$, $+72^\circ$ and $-72^\circ$ respectively in the selected transport. Only the following rule preserves all first vectors. This comparison holds the upstream cut, the target and error budgets fixed. It measures the receiving protocol.

## Exact replay

In Python 3.12 with SymPy 1.14.0 installed, run from the repository root.

```bash
python3.12 -IB papers/emk-evolving-screen/verify.py
python3.12 -IOB papers/emk-evolving-screen/verify.py
```

The [verifier](verify.py) compares 305 checks in 28 groups and UTF-8 source hashes with [certificate.json](certificate.json). The [implementation](screen.py) includes a cut-loss witness, a minimal record extension, an exact noise-to-tilt calculation and a screen selected from the measured vector. No external data, repository checkout of other projects or network access is needed for the replay. The optional `--write PATH` creates a separate new reference and refuses overwrite.

Counts include related identities and control cases. Each matrix equality counts once. The checks cover algebra, exact ambiguity pairs, arbitrary-parameter identities, several ranks, sign reversal and deliberately mismatched signals. The general minimax lower bound, the conditional winding implication and the smooth-transport argument are written proofs. No laboratory performance, gravitational dynamics, autonomous physical selection law or priority claim follows.

## What is inherited and what is supplied?

- [Cut topology](../../EMK_CUT_TOPOLOGY.md), [CF-1](../coherence-first-thermodynamics/THEOREM.md) and [recognition residue](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/RECOGNITION_RESIDUE_CALCULUS.md) give the distinction, tagged complement and typed record. The geometric calculation additionally chooses a finite real representation with a positive calibration.
- [MR-02](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/893fdfad347d1560db506f841e1a47ae726a3250/theorum/morphic_recognition/02_path_blindness_minimal_memory_repair.md) and [CRC-1](../native-cut-record-completeness/THEOREM.md) supply the kernel and minimum linear record criteria. [NTO-12](../native-thermodynamic-curvature/lambda-constitutive/THEOREM.md) separates receiver choice from the equilibrium source. [R11](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/27bd4a3ea14b915f7ca283bdc90647232c9b226b/02-relational-response/SPECTRAL_CURVATURE_OBSERVER_R11.md) supplies the hidden-loop example. Local sources were read at [Publications decba766](https://github.com/Parveen117/Publications/tree/decba766cc50be5dad6ca5bc790c6ae215611dc9).
- The squared chordal metric is classical. See [Conway, Hardin and Sloane, equation 5.4](https://arxiv.org/pdf/math/0208004#page=20). In three dimensions the plane perpendicular to a unit normal is the sphere's tangent plane. The marker calculation agrees with [classical latitude transport, Example 18.10](https://math.ucla.edu/~sucharit/120A-notes.html). A conventional orthogonal receiver with the same rows gives identical results.
- The development here joins a two-reading bounded-error contract to an explicit receiver selected by a measured vector and compares its curvature with equally optimal alternatives. The error model, geometric cost, preservation rule and marker transport are declared inputs. The fixed cut by itself selects none of them.
