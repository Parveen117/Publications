# H255 sources and checks

- [H254 (5)](../native-common-calibration-mixed-law/THEOREM.md) is the conditional interaction used throughout. The extra incoming pair, its normalization and the shared calibration are retained.
- [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md), [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) and [H205](../native-complementary-cut-spin-current-area/THEOREM.md), checked at [Publications at 55fcb57](https://github.com/Parveen117/Publications/tree/55fcb57c0c7efe7d0017bb24252841bf79495fe3), fix the spin sign, the characteristic equations and the one-way cut convention. H255 uses different field profiles from H199's two-parameter example. Its smooth strip argument is included in section 2.
- [QG-R1, R1–R2 and R7](../native-relative-curvature/THEOREM.md) defines the loop comparison, squared comparison area and return defect. Here the two orders give the response links. The identity reference and the choice of crossing preparations are specified in section 4.
- [H248](../native-moving-zero-passenger/THEOREM.md) and [H250](../native-matter-cut-order/THEOREM.md) motivate equal-endpoint and equal-receiver tests. The two entries of H255 are directional derivatives of shape and field in H254. The optional quantum receiver is an extra encoding. It has no asserted equivalence with H250's quantized helical oscillator.

Run `python3.12 -B papers/native-transported-relation-spin/verify_exact.py`
with SymPy. The [checker](verify_exact.py) derives the affine equation,
checks skew adjointness and its generators, evaluates the two moment
conditions on exact polynomial windows, checks the matching scalar
calibration, pulse products, spin convention, both lower bounds, the
four-direction reconstruction for general unit pairs, the explicit
Cayley vectors of the pulse cell and the independent receiver overlap. The argument for arbitrary smooth
pulses, existence on a strip and the norm bounds are analytic.
