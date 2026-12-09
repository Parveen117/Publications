# QG-H170 — source, normalization and verification map

- [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md)
  fixes \(2\kappa_g/\sqrt q\) for the DeWitt kinetic term and
  \(-\sqrt q R^{(3)}/(2\kappa_g)\) for the spatial curvature,
  plus the diagonal restricted symplectic and shift generators.
- [H87](../native-maxwell-thermo-balance/THEOREM.md)
  fixes the Maxwell coupling and one-polarization **density
  specialization**. A one-polarization field need not preserve
  \(G=B I\) under the full Einstein–Maxwell evolution: its
  transverse stresses can create shear. The full \(G,P\) chart
  is used for H170's inherited constraint-algebra assertion.
  H87.14 already takes independent transverse metric variations
  and correctly identifies its null-balance exception
  \(e^2\pi^2=e^{-2}(a')^2\), with zero anisotropic stress.
- [H112](../native-normal-response-frame/THEOREM.md),
  [H157](../native-global-normal-bracket-repair/THEOREM.md),
  [H162](../native-off-family-normal-bracket-obstruction/THEOREM.md)
  distinguish the scalar normal-rate branch and its tested repairs.
- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  derives the transverse Levi-Civita commutator and its oriented
  SO(2) channel. [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md)
  provides the local analytic electrovac metric with noncommuting
  transverse shape jets. H170.10 is a local chart change, not a
  new exact solution or global periodic identification. H155
  normalizes \(R_{\mu\nu}=2T_{\mu\nu}[F]\). H170 uses
  \(R_{\mu\nu}=(\kappa/e^2)T_{\mu\nu}[F]\); matching
  the same unscaled field therefore requires \(\kappa/e^2=2\).
- Standard ADM constraints are due to Arnowitt, Deser and Misner,
  [*The Dynamics of General Relativity*, arXiv:gr-qc/0405109](https://arxiv.org/abs/gr-qc/0405109).
  H170's classical closure is inherited under an invariant
  x-dependent block reduction, not a novel ADM algebra.

`verify_exact.py` checks the general kinetic and curvature
formulas against the H86 diagonal specialization, the H87
Maxwell reduction, the H155 null-to-ADM metric conversion,
and every exact constraint and spin value of H170.11–13.
The spatial scalar curvature formula H170.3 follows from the
proper-length Christoffel computation; the symbolic replay
also evaluates it for a nontrivial off-diagonal profile and
checks a local two-shape connection curvature independently.

**Closed:** a full transverse classical canonical chart and
an exactly constrained same-source opposite-spin pair,
requiring shear momentum to distinguish the loop response.
**Open:** a native recognition-to-metric/action map, a selected
shape-sensitive counterterm on the full chart, joint
Einstein–Maxwell quantum operator algebra, regulator, physical
inner product and detector. A statement about H157 outside its
domain is deliberately not asserted.
