# What does an entropy gate remember?

A detector can give the right bit at all four ideal inputs and still fail on a valid signal. A second problem arises when the bit is correct but erases a distinction needed later. Recognition Entropy Gates v5 separates these questions.

[Worked model](README.md) · [Proofs](THEOREM.md) · [Python](entropy_gates.py) · [Exact record](certificate.json) · [Tests](test_entropy_gates.py)

## Try three changes

Run this from the root of a Publications clone with Python 3.12. The experiment uses exact fractions and a synthetic response model. It requires no hardware or network connection.

```sh
cd papers/entropy-gates
python3.12 -IB verify.py
python3.12 -IB test_entropy_gates.py -q
python3.12 -B - <<'PY'
from entropy_gates import example, evaluate

p = example()
full = evaluate(p)
single = evaluate(dict(p, decoder=[1, 0, 0, 0], threshold="11/8"))
print("One coordinate:", single["best_margin"], single["status"])
print("Two coordinates:", full["best_margin"], full["status"])

reverse = evaluate(dict(p, L=[list(col) for col in zip(*p["L"])]))
for result in (full, reverse):
    event = result["rows"]["10"]["corners"][2]
    print("Cost, score, orientation:", event["q"], event["score"],
          tuple(map(str, event["orientation"])))

p["after"]["winding"] += 1
print("Same phase, changed winding:", evaluate(p)["reason"])
PY
```

| Change | What stays fixed | What the reader can verify |
|---|---|---|
| Replace the first-coordinate detector with a two-coordinate detector | Input ranges, response map, error allowance and required margin | The worst-case margin rises from 3/32 to 1/8. Only the second detector meets the 1/8 requirement. Each has its own optimal threshold. |
| Transpose the response operator | At drives (1, 0), both cost 2 and score 4/5 remain fixed | The orientation changes from (0, −1, 0) to (0, 1, 0). Scalar cost cannot tell the two directions apart. |
| Add one winding to the final branch record | The visible phase stays at 1/4 turn | The lifted phase moves from 5/4 to 9/4 turns. The fixed-sector check withholds the bit. |

## Follow the theory

1. **Which observations are sufficient?** [The observer in the equation](../../OBSERVER_IN_THE_EQUATION.md) explains how to specify the target before choosing a measurement.
2. **Where does the margin come from?** [Theorems 2 and 3](THEOREM.md) bound all allowed signals by their corner responses. A pair of points in the two convex hulls proves that no unit-norm linear detector on this response frame can do better. A conventional linear detector with the same features ties the bound.
3. **Why retain orientation?** [The Onsager return comparison](../native-thermodynamic-curvature/ONSAGER_RETURN_CUT.md) distinguishes a scalar dissipative response from an ordered comparison. The transpose example above isolates this distinction without changing the truth table.
4. **Why retain winding?** [Scalar branch memory](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9fc2c2e1dd3600f430682b1e7c5db00dec936ecc/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md) explains the lost whole turn. [The unitary winding theorem](../unitary-winding/THEOREM.md) asks a different question about the shortest path in a retained sector.
5. **How can a gate be composed?** [The full-adder proof](THEOREM.md) assumes each stage restores its output to a valid input range. The [quantum calculator's reversible construction](https://github.com/Parveen117/quantum-classical-provisional/blob/2cc96563ffe4592e56f1c17b626b1c0a551c1ed9/native_relational_qc/REVERSIBLE_LOGIC.md) instead retains input registers and toggles a separate target.

The normalized margin quantifies tolerance to score error. It says nothing about joules per bit. Independent calibration, unseen trials, and the cost of input restoration would be needed for a physical comparison.

## Related research drafts

These links point to specific public draft revisions. Their arguments are independent of the v5 replay. The examples above require only the files on the default branch.

| Question | Further reading |
|---|---|
| Which curvature is being measured? | [Seam curvature terminology](https://github.com/Parveen117/Publications/blob/542149efe2d4eaa15cfd528ce67135ec786ab17a/SEAM_CURVATURE.md) ([#343](https://github.com/Parveen117/Publications/pull/343)) and [two models agreeing at a seam](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/README.md) ([#346](https://github.com/Parveen117/Publications/pull/346)) |
| Can a receiver recover information absent from its first reading? | [An evolving screen and a fixed cut](https://github.com/Parveen117/Publications/blob/baf2924e25ea78551812441273df9b4b78b3e58c/papers/emk-evolving-screen/README.md) ([#347](https://github.com/Parveen117/Publications/pull/347)) |
| Can a sequence of visible answers hide whether a state returns? | [Feedback and recurrence](https://github.com/Parveen117/Publications/blob/f06d32f14d46d03a0771dd3a31859152a223aa8e/papers/emk-cut-feedback/README.md) ([#349](https://github.com/Parveen117/Publications/pull/349)) |
| When does orientation retain enough history? | [Signed seam history](https://github.com/Parveen117/Publications/blob/883693304383ede6ae3b4ae16f17c791c2cbac47/papers/signed-seam-history/README.md) ([#350](https://github.com/Parveen117/Publications/pull/350)) |
| Can residual distinctions generate a new observation and an order? | [Residue-generated cuts](https://github.com/Parveen117/Publications/blob/36465ba4b2eae09441ee04cf5b747c682bbf23fd/papers/seam-residue-generated-cut/README.md) ([#351](https://github.com/Parveen117/Publications/pull/351)) and [Causal precedence and recognition time](https://github.com/Parveen117/Publications/blob/8d38bd2b6467040e5f8b12a99ebe5b4f8adc0a60/papers/observation-causal-time/THEOREM.md) ([#352](https://github.com/Parveen117/Publications/pull/352)) |

An observed difference between histories alone does not establish physical irreversibility or a clock.
