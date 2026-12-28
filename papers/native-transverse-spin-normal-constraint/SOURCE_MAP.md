# QG-H182 — Sources and verification

- H170 defines the full reduced ADM–Maxwell chart, lapse and shift
  convention, curvature potential, positive-energy constrained pair,
  and spacetime normalization used here.
  [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
- H174 gives the signed proper-area spin curvature, its spatial
  transformation and the fixed-point spatial constraint witness.
  [H174](../native-canonical-spin-dirac-gate/THEOREM.md)
- H176 gives the shear Gram determinant and \(d_{\rm full}\).
  H179 uses geometric clocks to select the event of a reduced
  solution observable.
- The lapse-Hessian term in the ADM momentum evolution is the
  variational derivative of the smeared scalar curvature. H182.5
  independently checks its sign in this reduced chart.
  [Arnowitt, Deser and Misner](https://arxiv.org/abs/gr-qc/0405109)

The focused verifier computes the reduced Euler derivatives with
arbitrary symmetric \(G,G',G''\), independent \(A,A'\) and general
\(N,N',N''\). It compares every component against the ADM Hessian
formula, checks both rate remainders, and tests their cancellation
from the commutator and quadratic trace. An explicit non-diagonal
example has nonzero raw lapse gradients and noncommuting rates.
The final test varies the unit-lapse density including electric
stress and evaluates both signed constrained fixed-point witnesses.
The analytic proof explains the spin-frame and shift terms.

These are classical Poisson identities for the supplied Hamiltonian
and symmetry reduction. The relational choice of an observation point
and the quantum constraint problem require separate arguments.
