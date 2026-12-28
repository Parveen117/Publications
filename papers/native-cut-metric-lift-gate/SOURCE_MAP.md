# QG-H168 — Sources, reproduction and scope

## Framework inputs

- [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), equations
  H86.2–6, gives the actual admitted ADM metric
  \(q=\operatorname{diag}(A,B,B)\), the tied transverse momenta and
  its selected canonical chart. The theorem does not cover a general
  off-diagonal transverse \(G_{ab}\).
- [H148](../native-metric-transverse-holonomy/THEOREM.md), equations
  H148.1–6, derives the transverse SO(2) connection **from** the
  full block metric. Its commutator formula makes the conformal
  blindness transparent.
- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md),
  H155.3–6, has independently varying trace-free shape jets,
  including an off-diagonal component and a sourced nonunit loop.
  The general polarization collision characteristic problem has
  established prior art: [Alekseev–Griffiths,
  arXiv:gr-qc/0410047](https://arxiv.org/abs/gr-qc/0410047).
- [H162](../native-off-family-normal-bracket-obstruction/THEOREM.md),
  H162.5–6, provides exactly constrained curved spatial data, a
  positive electric momentum and a nonzero first-order normal
  bracket for H157's fixed trial. H168 adds the exact observation
  that its transverse SO(2) spin connection is zero.
- [H147](../native-relational-holonomy-phase/THEOREM.md) uses
  specified oriented vectors and transport to define its U(1)
  phase. In a source-free vacuum its Maxwell vector preparation is
  absent; H168's Ricci-flat witness tests the geometry-only cut
  record rather than claiming a source-prepared H147 event.

## Atomic and relational inputs

- [Atomic-model generalized Euler state](https://github.com/Parveen117/Atomic-model/blob/200dbef8aa6ee8892ac2beb43280bb4209622548/docs/GENERALIZED_EULER_ATOMIC_STATE_SPACE.md)
  distinguishes a projected phase from sheet, seam, winding, memory
  and empirical evidence. Its own interface declines to infer
  geometry from atomic labels.
- [Atomic sectoral v1](https://github.com/Parveen117/Atomic-model/blob/200dbef8aa6ee8892ac2beb43280bb4209622548/emk_sectoral_atomic_physics_v1.py)
  is a pedagogical internal-unit source and does not supply the
  spacetime Gram responses H168.7 or an Einstein action.
- [Extra-ideas R36](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md)
  derives a response metric on its selected phase-probe directions;
  it explicitly says this is not yet a spacetime metric. Its paired
  cut readout is a different target from H168's variable transverse
  Gram response.
- [Recognition topology RT-03](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md)
  proves the principal U(1) projection forgets the integer real
  phase lift. Adding that integer alone does not determine G.

## Reproduction

Run `python3.12 verify_exact.py` from this folder. It computes the
full 4D Christoffel/Riemann/Ricci tensors for both H168.5 and
H168.6a and checks Ricci flatness and their distinct tidal
components. The former preserves two coordinate-axis cut projectors
and the corner first metric jet; the latter preserves projectors
onto all fixed marked lines by its exact transverse conformal
relation, but not the first corner jet. The verifier checks the induced
SO(2) connection for diagonal and conformally scaled transverse
metrics, H162's displayed three-curvature, and the three-probe Gram
inverse with a concrete two-probe collision. For the H162 bracket
coefficient itself, also run
`python3.12 ../native-off-family-normal-bracket-obstruction/verify_inhomogeneous.py`
from this paper folder after publication;
that script varies the H86/H87 Hamiltonian before substitution.

**Closed:** conformal blindness of the selected induced connection,
the precise H86/H155 chart mismatch, two nonisometric Ricci-flat
negative controls with different cut scopes, and conditional marked transverse-metric
reconstruction from three linear Gram probes.

**Open:** derive those Gram values from a native cut/event source,
select the base metric and matter action, generalize H86's cotangent
chart to two transverse shear modes, prove full off-family classical
constraint closure, and construct coupled quantum constraints and
physical states on one common domain.
