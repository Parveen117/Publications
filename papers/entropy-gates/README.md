# Recognition Entropy Gates v5

**When may a response be read as a bit?** A two-input gate can return the correct
four bits at ideal inputs and still fail on permitted variations. This paper
connects five thermodynamic and memory checks to E-AND, E-NAND, XOR and a
one-bit full adder. It gives a worst-case guarantee for a declared finite
model. The inputs are synthetic. No physical gate has been tested here.

Also indexed as **entropic gates**, **entropy logic** and **entropy gates**.

[Three experiments and their theory](THEORY_MAP.md) · [Theorems and proofs](THEOREM.md) · [Implementation](entropy_gates.py) ·
[Exact certificate](certificate.json) · [Verifier](verify.py) ·
[Regression tests](test_entropy_gates.py)

## Try it in a fresh clone

From the Publications root, with Python 3.12 and the standard library, run

```sh
cd papers/entropy-gates
python3.12 -IB verify.py
python3.12 -IB test_entropy_gates.py -v
```

The verifier recomputes the record and compares canonical bytes. Use
`python3.12 -IB verify.py --emit` to inspect a fresh record without overwriting
the reference. In an ordinary Python session in this directory, try

```python
from entropy_gates import example, evaluate, circuit

p = example()
print(evaluate(p)["E_NAND"])       # 00, 01, 10, 11 give 1, 1, 1, 0
print(circuit(p, 1, 1, 1)["sum"])  # 1, with carry 1
p["after"]["winding"] += 1        # same principal phase
print(evaluate(p)["reason"])       # EG5: sector changed
```

## What survives uncertainty?

Both inputs independently range over [0, 1/4] for zero and [3/4, 1] for one.
The output score can shift by up to 1/32 in either direction. The threshold
is optimized separately for each comparison. Scores use one common normalized
response frame. The required residual margin is 1/8.

| Readout on the same model | Best threshold | Guaranteed margin after error | Meets requirement |
|---|---:|---:|---|
| First coordinate alone | 11/8 | 3/32 | No |
| Two-coordinate unit decoder | 997/800 | 1/8 | Yes |
| Conventional linear detector with the same two features | 997/800 | 1/8 | Yes |

The second feature is the interaction response. Access to it explains the
gain over the one-coordinate detector. A convex-hull witness proves optimality
among all linear decoders of norm at most one on this frame. The matched
conventional detector ties exactly. The additional output is evidence for the
decision, including when the gate must abstain.

The replay covers 16 rectangle corners, 2,312 endpoint-noise grid checks,
35 rejection cases, all eight full-adder inputs, and a transpose example
where the scalar response stays fixed while orientation reverses.
The regression suite has 13 tests. The analytic bounds cover every point
in the stated rectangles. Samples alone would leave the interior open.

## From entropy logic to a complete check

The early entropy-logic design used a bilinear threshold. The v4 architecture
added five checks and allowed an individual check to run on its own. This
public v5 implementation requires the whole model before a bit can be
certified. A positive value on one force, a scalar barrier or a correct
nominal truth table alone is insufficient. All source needed to replay this
version is in this directory.

| Gate | Required evidence | What the check distinguishes |
|---|---|---|
| EG-1 | Response matrix and exact Gram factor | Dissipative quadratic response versus oriented circulation |
| EG-2 | Contractive decoder in the same frame | Readout, unused capacity and six transverse squares |
| EG-3 | Response cost derived from that same factor | Exact normalized cost and bounds on its nonlinear barrier |
| EG-4 | Explicit nonzero defect directions | Cross-sector leakage into the response or decoder |
| EG-5 | Two complete branch records | Same visible phase with a different return history |

A local pass leaves `action = ABSTAIN_UNCERTIFIED_CHANNEL`. The model digest
binds a representation to its result. It cannot authenticate the observations.
The certificate concerns the specified rails, factor, sector and bounded error.
A changed or missing model needs fresh verification.

## Why it belongs in Publications

The [native thermodynamic return analysis](../native-thermodynamic-curvature/ONSAGER_RETURN_CUT.md)
asks which response changes survive an observation. The [winding paper](../unitary-winding/THEOREM.md)
explains why an endpoint can hide a whole turn. Here both distinctions become
executable rejection tests before a Boolean truth table is used.

A truth table can be embedded reversibly in the
[quantum calculator](https://github.com/Parveen117/quantum-classical-provisional/blob/2cc96563ffe4592e56f1c17b626b1c0a551c1ed9/native_relational_qc/REVERSIBLE_LOGIC.md)
by preserving the inputs and toggling a target. The classical regenerative
adder here assumes a fresh valid output rail at every stage. This replay
does not implement a coherent thermodynamic device or measure energy savings.

**Next experiment.** Independently calibrate the response frame and rails,
freeze the decoder and threshold, then record unseen noisy inputs, the
interaction coordinate, control costs and reset behavior. Compare both
readouts and the matched linear detector on the same trials. One in-domain
score outside its certified bounds falsifies that model or its calibration.
A claim about heat per operation also requires independent energy measurements
including readout and regeneration.
