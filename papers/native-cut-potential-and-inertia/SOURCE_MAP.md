# H247 sources and controls

The links to previous Publications work refer to sources reviewed at
[394ff67](https://github.com/Parveen117/Publications/tree/394ff67202cfffe2db53a3569264235fdeea1ed1).

- [Information Invariance v5](../information-invariance-corrected/paper/information_invariance_v5.tex), definition and Theorems A and I, gives the circulation condition and the freedom in compatible dynamics. [CC2](../information-invariance-corrected/CROSS_CUT_COST.md) gives the matched intact and pinched detector comparison.
- [R36, equations 36.1–7](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) gives the finite phase cost and the ordered product. [CRC-1, section 5](../native-cut-record-completeness/THEOREM.md) gives the cut reflections. [CT-2](../native-cut-energy-transport/THEOREM.md) gives the single-cut compression.
- [CID-D2](../native-cut-transport-feedback/THEOREM.md) and [AGD-1](../native-action-geometry-dynamics/THEOREM.md) supply the fixed-axis action and circle convention extended in [H246](../native-two-moving-cuts/THEOREM.md). H247 adds the pooling hypothesis, finite increment map, variable inertia and symmetric divergence ordering.
- [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md), [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) and [H205](../native-complementary-cut-spin-current-area/THEOREM.md) supply the marked probe, incoming traces, recentered tangents and conditional exchange comparison. Extending tangent directions to whole pulses is an additional hypothesis.

Run `python3.12 papers/native-cut-potential-and-inertia/verify_exact.py`
with SymPy installed. The [seven control groups](verify_exact.py) cover
the order and contrast, static work and dynamics, pulse doubling and
a nonlinear alternative, the angular identity and H199 specialization,
inertia, uniform-mode projection and both transfer harmonics. The
variable-coefficient Fourier example tests cancellation with an
auxiliary kinetic coefficient. The general positivity, ellipticity,
concavity and identifiability arguments are analytic. The
[interactive example](cut_explorer.html) is for visual comparison.
