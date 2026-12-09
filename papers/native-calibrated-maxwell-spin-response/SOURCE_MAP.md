# QG-H161 — source, orientation, and audit map

## Typed inputs and prior work

- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md), especially H155.3, H155.3a,
  H155.6, and H155.1–2: fixed incoming characteristic metrics,
  rotating Maxwell polarization, analytic Einstein–Maxwell
  development, pseudoscalar jet, mixed shape commutator, and
  finite signed holonomy. Its
  [source map](../native-maxwell-polarization-holonomy-response/SOURCE_MAP.md) credits the established
  colliding-wave initial-value problem to Alekseev–Griffiths
  and the general Einstein–Maxwell initial-data distinction
  to Witten. H161 changes none of those field equations.
- [H148](../native-metric-transverse-holonomy/THEOREM.md) supplies the ambient
  Levi-Civita spin curvature and marked transverse orientation.
  [H147](../native-relational-holonomy-phase/THEOREM.md) and
  [H151](../native-vacuum-cut-holonomy/THEOREM.md) supply the signed parallel
  transport phase and its separate cut representation.
- Classical source-free Maxwell duality is used as an **exact
  negative control**, derived directly in H161.10–11. It
  preserves Einstein–Maxwell stress but rotates the two
  electromagnetic scalar invariants. Thus the H161 relation
  has an explicitly fixed incident duality representative.

For context, the characteristic collision problem with
arbitrary polarization is treated by G. A. Alekseev and
J. B. Griffiths, [arXiv:gr-qc/0410047](https://arxiv.org/abs/gr-qc/0410047).
L. Witten's [initial-value paper](https://doi.org/10.1103/PhysRev.120.635)
already cautions that equal initial metric/Ricci information
does not uniquely determine off-surface geometry. The local
coefficient and the duality restriction in H161 are deductions
from the specified H155 data, not claims of general priority.

## Exact reproduction

1. Orient spacetime by \(du\wedge dv\wedge dx\wedge dy\).
   Expand \(\mathcal F=f_a du\wedge dX^a+h_a dv\wedge dX^a\);
   direct exterior algebra gives
   \(\mathcal F\wedge\mathcal F
    =2(f_yh_x-f_xh_y)\,du\wedge dv\wedge dx\wedge dy\).
   The H155 corner data yield \(\partial_u\mathcal I|_0=2pr\lambda\).
2. Use \(X=-2prK_d\), \(Z=-2pr\lambda L_d\),
   \([K_d,L_d]=-2J\), and H148's
   \(-[G^{-1}G_u,G^{-1}G_v]/4\). Its leading coefficient is
   \(\mathcal K=-p^2r^2\lambda u^2v+O(d^4)\).
   Multiplication by \(uv\) proves H161.5 and differentiation
   gives H161.6 exactly at the corner.
3. Set \(U=pu,V=rv,\mathcal N=2pr\); transform the
   two-form, not merely its coefficient. The ratio
   \(d\omega/(dU\wedge dV)\), the phases, and \(\mathcal N\)
   are invariant under reciprocal affine null rescaling.
   Integrate the \(O(\hat d^4)\) remainder over the optical
   square to obtain \(O(\varepsilon^6)\).
4. In the aligned exact Bell–Szekeres control, compute
   \(\mathcal F_0^2=-4pr\). A constant \(\pi/4\) Maxwell
   duality rotation gives \(\mathcal I=-2pr\) with exactly
   the same diagonal metric and \(d\omega=0\). This violates
   the unqualified relation at order \(uv\), documenting
   the necessity of the fixed duality calibration.

Run `python3.12 verify_exact.py` in this directory. It checks
the exterior-product orientation, commutator coefficient,
null/phase-coordinate normalization, corner derivative,
finite weighted integral, and duality counterexample. The
analytic existence and field-equation propagation remain
in H155's independent audit.

## Claim ledger

**Closed:** a leading sourced pseudoscalar-to-mixed-Weyl
corner-jet identity and weighted optical-loop response for
H155's specified Einstein–Maxwell family, with exact
reflection/aligned controls and an exact duality obstruction
to universality. The optical formulation is relational to
marked incident phase scalar fields and orientation, not
independent of them.

**Open:** a duality-invariant source observable with a
similarly simple spin-response law; finite-region universal
constitutive dynamics; a physical loop detector; native
cut-carrier selection; arbitrary refoliation; and the joint
quantum constraints and state space. Nonzero Ricci stress
alone does not imply nonzero selected transverse spin.
