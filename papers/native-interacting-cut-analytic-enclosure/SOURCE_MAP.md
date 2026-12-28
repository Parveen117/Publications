# QG-H204 — source and certificate boundaries

- [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md)
  supplies the mixed cut and Maxwell characteristic vector field, incoming
  full-axis constraints and their propagation, and the classical local
  Einstein–Maxwell interpretation. H204 supplies explicit constants for
  its Picard step on a small complex bidisk. The imported field equations
  and Maxwell calibration remain imported.
- [H201](../native-interaction-sector-selector-gap/THEOREM.md)
  supplies the independent sector and strength-selection gap; an analytic
  enclosure of an H199 solution does not eliminate it.
- [RCP-1, T1](https://github.com/Parveen117/Publications/blob/62bb313e363279077eb25b77a3806d4825ca04a7/papers/recognition-coherent-process/THEOREM.md)
  proves compact-uniform Banach-holomorphic completion with summable
  source-specific increments and derivative tails for one complex
  parameter. H204 extends its Cauchy-tail method to two complex null
  parameters, with a separately verified H199 Picard contraction;
  RCP's clock-scan law and matrix loop are not physical input here.
- [RKF T45](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/45_directed_arithmetic_analytic_closure_theorem.md)
  requires validated arithmetic radii to be added to analytic tails.
  H204's finite constants are rational and have zero arithmetic radius
  in the accompanying exact check; a future approximate field evaluation
  would need its own outward arithmetic enclosure.
- [EGR-2](https://github.com/Parveen117/Publications/blob/62bb313e363279077eb25b77a3806d4825ca04a7/papers/native-nonlinear-gravity-continuation/THEOREM.md)
  is a separate finite Euclidean nine-cell analytic implicit-function
  development. Its selected source action and Jacobian do not establish
  H199's Lorentzian characteristic PDE or its physical matter assignment.

`verify_exact.py` replays the rational constant ledger, the Picard
invariance and tail, the finite nonzero-spin threshold, and the corner
matrix calculation with exact SymPy arithmetic. The universal operator
norm inequalities and complex holomorphic fixed-point proof are written
in the theorem; a finite replay is not an automatic proof of all its
functional-analytic hypotheses.
