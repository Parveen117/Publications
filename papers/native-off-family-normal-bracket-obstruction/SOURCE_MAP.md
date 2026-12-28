# QG-H162 — Sources and verification

- H86.3, H86.5 and H86.6 give both canonical brackets, the spatial
  curvature density, kinetic energy and spatial generator.
  H87.3 gives the reduced electric energy \(E/\sqrt A\) and magnetic
  momentum density. These formulas determine the displaced data and
  their canonical evolution before restriction to the test family.
  [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) ·
  [H87](../native-maxwell-thermo-balance/THEOREM.md)
- H112 provides \(\Gamma\) and its projective derivative. H113 proves
  the first-order all-lapse statement on its flat electric family.
  H154.7–14 gives both functional derivatives of \(C\) and the bare
  second-order residual with its electric adjustment.
  [H112](../native-normal-response-frame/THEOREM.md) ·
  [H113](../native-cubic-normal-rate-curl/THEOREM.md) ·
  [H154](../native-second-order-normal-bracket-gate/THEOREM.md)
- H156 supplies the derivative counterterm, H157 the mean-dependent
  correction, and H158 a separate illustration of off-family
  underdetermination. H162 evaluates H157’s actual fixed Hamiltonian.
  Its references, ordering of lapse brackets and definitions of the
  proper means stay fixed.

Run [verify_exact.py](verify_exact.py) with Python and SymPy to
replay the constant-scale test. It derives canonical variations and
tests the nonzero mean-column and local variation of the displaced
mean term. The odd and mean-sensitive Fourier pairs retain the
required electric-energy corrections. Run
[verify_inhomogeneous.py](verify_inhomogeneous.py) for the varying
scale, including its curvature terms, constraints and first-order
bracket.

The off-family results refer to the classical reduced chart and the
particular projective and normal-rate trial. They do not change the
exact bare ADM constraint algebra or provide a general quantum
anomaly theorem.
