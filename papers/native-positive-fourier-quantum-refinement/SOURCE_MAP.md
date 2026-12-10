# H213 sources and verification

| Source | Ingredient |
| --- | --- |
| [H170 full transverse canonical chart](../native-full-transverse-adm-spin-bridge/THEOREM.md) | Four positive-metric configuration components, two Maxwell potentials and the full coupled ADM coefficients. |
| [H196 spectral quantum chart](../native-full-transverse-spectral-spin-constraint-gate/THEOREM.md) | The open pointwise-positive region, Euclidean Fourier coefficients, compact smooth test space and implemented global translation. |
| [H202 spectral edge](../native-spectral-edge-constraint-threshold/THEOREM.md) | Classical zero-extension of fields between bands, along with a finite-band local quantum obstruction. H213 concerns normalized Hilbert-space embeddings. |
| [H209 hard-cutoff Maxwell tail](../native-spectral-maxwell-bracket-tail/THEOREM.md) | A fixed flat Maxwell background admits independent spectator Gaussians. Its local H–H result has different hypotheses from the coupled positive geometry here. |
| [H81 Sobolev gate](../native-sharp-local-sobolev-gate/THEOREM.md) | Prior uncertainty limitations for simultaneous canonical Sobolev-moment bounds. H213 obtains a shell momentum lower bound from the size of a positive geometric fiber. |

Run `python3.12 papers/native-positive-fourier-quantum-refinement/verify_exact.py`. Exact symbolic checks cover the homogeneous width, its scaling and Fourier rotation, the radial derivative identity, compact radial first-derivative integrals, and the rank-one kinetic correction, the longitudinal principal-coefficient expansion and the two-coordinate uncertainty constant. A compact polynomial profile supplies a finite Sobolev integral check. Smooth bump profiles in the proof define the compact smooth embeddings.

The positive-cone width, isometry and operator-domain results use the manuscript's general inequalities and change-of-variables proof. Translational symmetry survives refinement. The unit-lapse coupled Hamiltonian fails intertwining by the mismatch of old Maxwell principal coefficients. The local coupled quantum algebra, vacuum selection and a physical energy bound remain open.
