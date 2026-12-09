# Source and review map — QG-H141

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H87 Maxwell–ADM balance](../native-maxwell-thermo-balance/THEOREM.md) | H87.3, H87.9 and H87.13 energy density, shift rules and classical bracket | Two independent flavor copies are used on the selected reduced chart |
| [H135 positive area/energy relation](../native-positive-area-relation/THEOREM.md) | H135.2–3 spatial/gauge-square method and H135.6–7 finite area graph | Matrix trace extends the selected energy, not full Dirac observability |
| [H136 finite area memory](../native-transverse-area-memory/THEOREM.md) | Geometry depends on the positive intensity and gives an end ratio | Geometry cannot reconstruct polarization orientation |
| [H137 two-polarization exact wave](../native-two-polarization-active-zero/THEOREM.md) | H137.1–5 exact metric and separated-packet angle family | Its noncompact chosen foliation and torus remain admitted |
| [H138 paired-event record](../native-paired-event-polarization-record/THEOREM.md) | Complementary dot/wedge distinguishes oriented source pairs | H141 determinant loses the sign of the oriented wedge |
| [H139/H140 quantum gates](../native-two-polarization-mixed-quantum-return/THEOREM.md), [H140](../native-two-flavor-projective-cross-gate/THEOREM.md) | Both physical polarizations alter the selected mixed quantum target | The classical matrix is not a quantum constraint repair |

**Focused derivation.** The integrand \(u_a u_b/(e^2\sqrt A)\)
is a weight-one x-density by H87.9, so its compact integral is
unchanged by a spatial diffeomorphism. Independent flavor
Maxwell Poisson brackets add, gravity–matter mixed antisymmetric
pieces cancel, and \(\{\mathsf M,A\}=0\) removes the possible
field-dependent-shift term in its classical two-normal square.
Positivity is a weighted Gram-matrix identity. H137's separated
profiles give two positive rank-one terms and determinant
\(K_\phi K_\psi\sin^2\theta\) in the initial and exact finite
H93/H135 area charts. These are written classical results for a
chosen source and boundary configuration.

A focused independent Python 3.12.16 SymPy check took arbitrary
positive packet weights and symbolic sine/cosine components,
confirmed the exact two-by-two determinant, and checked invariance
of determinant and trace under the rational common frame rotation
of H138. This corroborates the finite matrix algebra only.

**Novelty and measurement boundary.** Positive polarization
coherency matrices and their determinants are standard algebraic
tools. The specific claim is the exact H137 same-metric witness,
spatial-shift response and finite H135-style boundary-area graph
in this programme. The determinant needs an electromagnetic
polarization-sensitive reading; a metric-only instrument cannot
obtain it. Spatial x invariance and zero two-normal commutator
do not establish invariance under individual normal generators,
general transverse rotations as spacetime isometries, apparatus
calibration, native event selection or quantum-gravity closure.
