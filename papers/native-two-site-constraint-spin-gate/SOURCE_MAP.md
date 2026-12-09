# QG-H190 — sources, reproduction and scope

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  supplies the full transverse ADM–Maxwell canonical chart and
  its exact smooth classical hypersurface-deformation brackets.
- [H87](../native-maxwell-thermo-balance/THEOREM.md)
  gives the single-polarization continuum Maxwell densities
  and their normal–normal/shift brackets on the admitted chart.
- [H178](../native-spd2-quantum-kinematics/THEOREM.md)
  constructs centerless finite-cell cone kinematics, while
  explicitly leaving spatial differences and Hamiltonian
  ordering open. H190 chooses a **different, local tangent**
  Schrödinger representation to isolate the two-site gate.
- [H174](../native-canonical-spin-dirac-gate/THEOREM.md)
  and [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md)
  give the classical selected spin commutator and its shape-area
  expression. Their leading flat-shape coefficient is H190.3.
- [H180](../native-homogeneous-shape-constraint-gate/THEOREM.md)
  is a homogeneous vacuum constraint; it does not test the
  two-site spatial Maxwell algebra.

The two-site forward difference, kinetic/potential terms,
and Weyl ordering are declared choices in H190, not inherited
regulators. The explicit Poisson residual and the operator
commutator are computed independently. The structural
idempotent argument excludes a nonzero Leibniz derivation of
the ordinary pointwise two-site algebra, but does not constrain
noncommutative or continuum-limit spatial constructions.

`verify_exact.py` checks both classical brackets for arbitrary
smearings, acts with Weyl-ordered differential operators on an
arbitrary smooth symbolic test function, checks the nonzero
Gaussian residual, the zero centered two-site stencil and
skew-adjoint derivative obstruction, and replays the spin coefficient
from \([K,L]=-2J\). All checks use a common dense Schwartz
domain. Analytic self-adjointness of the spin operator follows
from its complete measure-preserving linear flow.

**Closed:** exact failure of the chosen two-site forward
\(D\)–\(H\) algebra on a common operator core, with no
ordering anomaly; a nonzero leading tangent spin operator.
**Open:** full positive-SPD shape operator, sitewise coupled
gravity/matter constraints, regulator continuum limit,
physical state, and relational quantum loop.
