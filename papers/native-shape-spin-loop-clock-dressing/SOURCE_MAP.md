# QG-H192 — sources, controls and scope

## Internal dependencies

- [H184](../native-homogeneous-electric-shape-clock-gate/THEOREM.md)
  derives the fixed-flux shape potential and the joint modular
  transformation of \(S\) and \(\pi\). H192 selects its \(T\)
  stabilizer for \(\pi=(p,0)\).
- [H186](../native-electric-null-clock-shape-evolution/THEOREM.md)
  proves positive-form, nonzero-null-momentum unitary evolution and
  the negative-momentum positive null-flux packet norm. H192
  applies that argument on the complete \(T\) cylinder with the
  same form dependence and an explicit Hardy lower bound.
- [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md)
  identifies the selected classical spin curvature with half
  hyperbolic shape area for an admitted transverse metric.
- [H189](../native-modular-spin-frame-transition/THEOREM.md)
  computes modular frame transitions and the horizontal \(T\)
  cusp-loop phase. H192 tests this particular phase against the
  electric null-clock operator.

## Established mathematics and claim boundary

The hyperbolic-plane Laplace operator, one-dimensional Hardy
inequality, unitary propagator conjugation, and Heisenberg
solution-space observables are standard ingredients. H192 derives
their exact interaction for the stated fixed-flux potential and
H189's specific half-area loop phase. The time-dependent unitary
existence argument uses the common positive-form theorem cited in
[H186's source map](../native-electric-null-clock-shape-evolution/SOURCE_MAP.md).
No new universal quantization prescription or physical QG spin
observable is claimed.

## Reproduction

`python3.12 verify_exact.py` checks the fixed-flux \(T\) action,
the cusp phase and local curvature, the exact differential
commutator including the \(u\)-dependent electric potential,
and the total-derivative identity underlying the nonzero packet
expectation. It also checks a finite-dimensional exact
propagator-conjugation analogue for the sign and intertwining
identities. The analytic proof establishes the common-form
evolution and direct-integral packet extension; the script does
not numerically certify the full unbounded-operator theorem.
