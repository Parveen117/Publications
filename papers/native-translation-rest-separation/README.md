# NTR-1 — Translation charges, current and rest turn

9 December 2026. [Exact source theorem](THEOREM.md) ·
[rest-turn construction](REST_TURN.md) ·
[localization cost and reversal](LOCALIZATION_COST.md) ·
[finite-shell chart](FINITE_SHELL.md) · [claim ledger](CLAIM_LEDGER.md) ·
[selected pair certificate](certificates/NTR1_rest_turn.py) ·
[finite-source coefficient replay](certificates/NTR2_finite_source.py).

In R35/R36's actual retained source, an exact finite-support packet can
change its **total cut current after one step**, even while its norm,
translation-shift overlaps and increment defect are conserved. The
source-derived pair turn \(J\) is the unique uniform local direction that
anticommutes with both leading spatial generators; adding a rate \(g\)
opens a controlled leading rest gap but changes the continuation. Its
finite memory correction is explicit. A chosen nonlinear chart puts the
exact scalar phase bands on a bounded null shell; that chart is neither a
physical momentum nor an exact source boost.
The selected complementary-reading control has equal channel intensities
and leading frequency for a rest turn and a transverse translation, but
their real and imaginary overlaps distinguish the two histories.
For a single-address plus-only packet, the source's nine exact coefficients
force **more than half its squared norm** into the complementary channel after
one block, reversing the signed cut contrast. A selected broad square
packet's leakage instead tends to zero with its side length.

This is a source-scoped mathematical separation of current, translation
charges and rest frequency. The physical energy–momentum, rest mass,
apparatus, rods and clocks remain open; see [CGR-1's physical gate](../native-cut-gram-cone/PHYSICAL_GATE.md).

The written proof of the one-step finite-source result uses R35's exact
Laurent first jet and R36's complete paired observer. NTR1 checks selected
pair algebra and leading-flow controls only. NTR2 independently transcribes
the pinned R35/R36 finite coefficients with rational arithmetic and frozen
source-summary checks; it does not run the original full upstream chain.

```bash
python3.12 papers/native-translation-rest-separation/certificates/NTR1_rest_turn.py
python3.12 -B papers/native-translation-rest-separation/certificates/NTR2_finite_source.py
```
