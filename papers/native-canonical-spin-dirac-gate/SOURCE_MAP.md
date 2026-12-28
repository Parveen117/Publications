# QG-H174 — source and audit map

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  supplies the full \(G_{ab},P^{ab}\) ADM–Maxwell canonical chart,
  exact constrained opposite-spin pair and its coupling/domain
  restrictions.
- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  derives the selected transverse Levi-Civita curvature
  \(-[G^{-1}G_t,G^{-1}G_x]/4\) and oriented \(SO(2)\) connection.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  defines the signed parallel-vector phase around a closed loop.
- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md)
  is a separate sourced, marked characteristic loop; H174's
  constrained ADM pair is not identified with H155's initial data.

The spatial shift and lapse weights follow directly from H170's
canonical generator. The loop variation follows from
\(\mathcal L_XF=d(\iota_XF)+\iota_XdF\) and \(dF=0\) for the
curvature two-form, then Stokes. This is standard differential
geometry, applied to the declared selected spin channel and
its coordinate/relational selection boundary.

`verify_exact.py` checks the full-chart kinetic derivative,
longitudinal rechart weights, all-x sign of H174.5,
positive-energy and constraints inherited from H170, the
fixed-point shift variation, rectangle derivative, and the
Cartan boundary identity for a two-form on the base.

**Closed:** a proper-base-area scalar spin density, an exact
on-constraint non-Dirac fixed-point witness, and the
fixed-loop/transported-loop diffeomorphism distinction.
**Open:** selecting a physical closed loop from relational
fields, arbitrary refoliation invariance, a native cut
measurement, and joint quantum constraints and states.
