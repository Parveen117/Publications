# QG-H201 — Sources and exact-check scope

- [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md)
  supplies the characteristic Einstein–Maxwell cut lift, its entire
  incident traces and Maxwell calibration, the analytic local solution
  and constraint propagation, the exact area relation, spin, and sharp
  corner interaction bound. H201 differentiates the H199 system and
  compares its different calibrated inputs. An exact corner jet is
  not itself proof of a solution on an open patch; the local existence
  step is inherited from H199.
- [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md)
  defines the proposed source-dependent directional probe
  `G=C^T C` and the native one-dimensional leading source. [H148](../native-metric-transverse-holonomy/THEOREM.md)
  fixes the marked spin sign.
- The broader characteristic problem for interacting gravitational and
  electromagnetic plane waves, including vacuum as a special sector,
  predates this note: G. A. Alekseev and J. B. Griffiths,
  [*Solving the characteristic initial value problem for colliding
  plane gravitational and electromagnetic waves*](https://arxiv.org/abs/gr-qc/0105029)
  and [the detailed treatment](https://arxiv.org/abs/gr-qc/0410047).
  H201 makes no priority claim about classical colliding-wave theory.

The [exact verifier](verify_exact.py) checks the prescribed incoming
cut matrices, the source-free/electrovac null constraints at arbitrary
positions along both axes, common area and spin, the vacuum versus
calibrated mixed-cut matrices, the exact norm gap, and the third-jet
formula by two algebraic routes. It relies on H199's analytic
existence and constraint-propagation proof for the open-patch claims.
