# QG-H166 — source, geometry, and duality audit

## Inputs and prior work

- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md), especially H155.3–6 and
  H155.1–2, supplies the analytic local Einstein–Maxwell
  family, fixed characteristic gravitational data, incident
  Maxwell rotation, full field-equation argument, shape jets,
  and selected curvature/loop. Its
  [source map](../native-maxwell-polarization-holonomy-response/SOURCE_MAP.md) credits prior
  Einstein–Maxwell characteristic collision work.
- [H148](../native-metric-transverse-holonomy/THEOREM.md) identifies the transverse
  Levi-Civita curvature as ambient Riemann, while
  [H147](../native-relational-holonomy-phase/THEOREM.md) fixes the signed loop phase.
  [H161](../native-calibrated-maxwell-spin-response/THEOREM.md) gives the calibrated
  pseudoscalar jet and an exact electromagnetic-duality
  counterexample to its universal extension.
- Source-free Maxwell duality and the invariance of its
  stress tensor are classical prior mathematics. H166's
  contribution is the explicit **H155-specific** oriented
  stress-shape commutator and its exact corner/loop audit.

## Typed distinctions

| Object | What selects it | Duality and frame behavior |
| --- | --- | --- |
| \(f,h\) | H155's calibrated incident electromagnetic fields | Opposite constant duality rotations; raw components depend on marked axes |
| \(T_{ab}\) | Einstein–Maxwell stress, restricted to the positive transverse plane | Exactly electromagnetic-duality invariant; tensor under frame changes |
| \(\mathsf S=G^{-1}T_\perp\), \(D_u\mathsf S\) | Stress plus H148's metric/connection | Duality invariant; covariant under oriented frame changes |
| \([\mathsf S_o,D_u\mathsf S_o]_J\) | Oriented commutator at H155's corner | Signed frame-covariant scalar; determined by H155 incoming data |
| \(d\omega\) | Full H155 Einstein–Maxwell development and marked transverse orientation | Duality invariant because its metric is unchanged; selected Weyl channel |

The corner coefficient is source-determined **conditional on
the fixed incoming geometry and vanishing free gravitational
shear**. Away from the corner, constructing \(\mathsf S\) and
comparing it along \(u\) uses the metric; no metric-free
constitutive law is implied.

## Reproduction

1. From H155's 2+2 Maxwell ansatz derive
   \(T_{ab}=-e^M(f_ah_b+h_af_b-(f^{\mathsf T}G^{-1}h)G_{ab})\).
   At the corner \(G=I\), \(G_u=M_u=h_u=0\), and
   \(f_u=p\lambda(0,1)\). Check H166.5 as an
   interaction-side limit; each isolated single-wave region
   separately has \(T_{ab}=0\).
2. H155's gravitational shape jets are exactly twice the
   resulting stress-shape jets. Using
   \([K_d,L_d]=-2J\) and H148's
   \(-[G^{-1}G_u,G^{-1}G_v]/4\), check H166.6–7,
   including the factor from \(\partial_u^2(u^2v)=2v\).
   Separately check that \(g_o,\mathcal F_o,T_o\) have no
   \(\lambda\) dependence, while this curvature derivative
   has nonzero \(\lambda\) slope. This proves the scoped
   zero-jet insufficiency statement.
3. Transform the entire curvature two-form under
   \(U=pu,V=rv\), normalize by \(\mathcal N=2pr\), and
   integrate \(U^2V\) over \([\varepsilon,2\varepsilon]^2\).
   Check the reciprocal boost \(u'=cu,v'=c^{-1}v\).
4. Apply the Hodge star on the four null/transverse basis
   two-forms at the corner. It rotates \(f\) and \(h\)
   oppositely, leaving the stress bilinear and its derivative
   unchanged for arbitrary constant duality angle. The
   aligned \(\alpha=\pi/4\) field has H161's changed
   pseudoscalar yet the same \(d\omega=0\).

Run `python3.12 verify_exact.py` in this directory. It
independently checks the stress formula, Hodge duality action,
generic bilinear invariance, commutator and exact jet signs,
optical-phase normalization, finite-loop coefficient, and
aligned/duality controls. The local analytic development
and constraint propagation are established upstream in H155.

## Claim ledger

**Closed:** a signed, frame-covariant and
electromagnetic-duality-invariant corner stress-shape response
identity for H155 and its constant-duality orbit; exact
controls; a finite optical-loop leading coefficient; and
zero-jet insufficiency within this fixed-data family.

**Open:** a comparable universal law across arbitrary
Einstein–Maxwell initial gravitational data, an operational
observer/cut, a native information-carrier metric, general
refoliation, and the joint quantum constraint/physical-state
problem. H149's vacuum spin and H155's aligned sourced
spin-flat member forbid identifying this selected loop with
all curvature or with Maxwell energy alone.
