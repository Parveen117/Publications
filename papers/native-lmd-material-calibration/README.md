# QG-H4 — Coordinate-aware noisy density calibration

7 December 2026. Continuation of the LMD quantum-gravity programme
after [QG-H3](../native-lmd-raw-shape-response/THEOREM.md).

A smooth material-coordinate change transforms the physical source
field and the noisy detector field with **different** affine weights.
H4 constructs a family of detector noise calibrations that moves with
the chart. The necessary noise drift is \(h\log g'/2\), and its covariance
is transported. Both positive Wick measures then obey the same
material-density pullback and retain the detector's conditional
first-moment calibration.

The source posterior needs a separate, explicit correction when the
prior is transported. Heat smoothing must move with the chart too.
These are configuration-outcome results for every fixed smooth flow,
not covariance of the full conjugate-label POVM or a 3+1 gravity law.

- [Theorems and proof](THEOREM.md)
- [Pinned source map and review boundary](SOURCE_MAP.md)
- [Canonical quantum-gravity research record](../../QUANTUM_GRAVITY_RESEARCH.md)

The [finite chart check](tests/test_material_calibration.py) tests the
affine cocycle and a non-rigid heat-kernel pullback, including total mass
and a fixed-kernel negative control. It does not certify the singular
Wick-measure continuum law used in the theorem.
