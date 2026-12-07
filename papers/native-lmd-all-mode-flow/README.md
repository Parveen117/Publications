# QG-H6 — Full selected detector family across material charts

7 December 2026. Continuation of [QG-H5](../native-lmd-joint-flow/THEOREM.md).

The selected LMD detector already has one countable joint outcome
\((u,v)\). H6 transports the full outcome as a family: the configuration
label uses H4's affine calibration and every conjugate label follows the
cotangent pullback. The pushed Gaussian reference law has the transported
configuration covariance \(2hC_g\) and dual covariance
\((h/2)C_g^{-1}\). The physical \(D(k)\) marginal retains its spectral
meaning with chart-dependent added noise.

An explicit transported isometry constructs the full POVM family from
the frozen parent and LMD material unitary. This is mathematical
covariance of a **family**, not one immutable apparatus, a new physical
gravity interaction or a spacetime-curvature result.

- [Construction, proof and remaining gates](THEOREM.md)
- [Pinned sources and audit map](SOURCE_MAP.md)
- [Canonical quantum-gravity research record](../../QUANTUM_GRAVITY_RESEARCH.md)

The finite-matrix [cotangent check](tests/test_all_mode_transport.py)
verifies the inverse transpose, transformed Gaussian covariance,
zero-label invariance and a wrong-primal-map negative control.
It does not certify the infinite-dimensional Stone-domain statement.
