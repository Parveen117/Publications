# QG-H186 — Sources and verification

- H184 fixes the reduced electric constraint and the exponential
  \(e^{(2\alpha-\beta)/3}\). H185 constructs its volume-time energy
  and Klein–Gordon evolution. H186 treats characteristic data in a
  different pair of coordinates on the same ordered equation.
  [H184](../native-homogeneous-electric-shape-clock-gate/THEOREM.md) ·
  [H185](../native-electric-volume-clock-cauchy-gate/THEOREM.md)
- A. Balmaseda, D. Lonigro and J. M. Pérez-Pardo, “On the Schrödinger
  Equation for Time-Dependent Hamiltonians with a Constant Form
  Domain,” *Mathematics* **10** (2022), 218. Their Assumption 3.8 and
  Theorem 3.10 give Kisyński's unitary evolution theorem for a smooth
  family of strictly positive forms with common form domain. H186
  checks these properties for each fixed nonzero null momentum,
  using time reversal for the negative generator.
  [Reference](https://arxiv.org/abs/2112.11063)

The verifier checks the canonical change, the strong and weak
versions of conservation, null kinetic factor, exact translation
symmetry, Fourier generator sign, and a noncommuting finite-matrix
unitarity test. It also checks the vacuum dispersion identity and
normalization of the null flux. The analytic proof establishes
unbounded-operator well-posedness, momentum measurability and
packet propagation. It does not identify the global trace of an
arbitrary H185 solution on a null slice or quantize inhomogeneous
Einstein–Maxwell fields.
