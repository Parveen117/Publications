# QG-H144 — source and review map

## Exact dependencies

- [H87](../native-maxwell-thermo-balance/THEOREM.md), H87.7--9,
  H87.13: canonical Maxwell equations, exact null-branch
  propagation and reduced classical lapse/shift generators.
- [H93](../native-balanced-seed-exact-development/THEOREM.md):
  positive exact development for the constrained initial wave.
- [H137](../native-two-polarization-active-zero/THEOREM.md),
  H137.1--5: two-polarization constrained null datum and
  identical-metric angle family.
- [H138](../native-paired-event-polarization-record/THEOREM.md):
  typed zero-record intensity/dot/wedge slots.
- [H142](../native-signed-maxwell-event-pair/THEOREM.md):
  explicit source bumps and their signed event integrals.
- [H143](../native-smooth-energy-windows/THEOREM.md), H143.1--9:
  differentiable smooth cumulative-energy vectors and signed phase.

## Focused checks

Derive \(\dot u_a=(v u_a)'\) separately for both polarizations
using H87.7 and \(e^2\pi_a=-u_a\). Differentiate
\(u(t,X_t)\partial X_t/\partial x_0\) for \(\dot X_t=-v\), including
both \(v'\) terms. On the positive-energy neighborhood, check that
the two calibrated weight supports remain in the rising flanks for
a sufficiently short smooth path. Differentiate
\((D+\mathrm iW)/\sqrt{N_1N_2}\) under arbitrary scalar
\(\delta C_1,\delta C_2\). For H144.6, explicitly insert
\(\pi_z=\psi/e^2\) into the Maxwell normal equation and use H143.3
to check \(\dot S=0\), \(\dot v_{2z}=C_2\), \(\dot\chi=\mathrm i\).

## Claim ledger

Closed: local weak invariance of a signed classical relation along
every admitted smooth reduced lapse/shift gauge path through the
constrained null two-packet sector, plus a concrete off-shell
noninvariance control. Open: transverse refoliations, global packet
stability, apparatus, native field/metric lift, quantum operators,
coupled local constraint closure and physical states.
