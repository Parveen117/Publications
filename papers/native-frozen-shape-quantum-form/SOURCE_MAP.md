# H223 sources and verification

| Source | Ingredient |
| --- | --- |
| [H170 full transverse ADM chart](../native-full-transverse-adm-spin-bridge/THEOREM.md) | Canonical transverse Maxwell pair and both metric-dependent energy forms. |
| [H222 densitized shape bracket](../native-densitized-shape-bracket/THEOREM.md) | The densitized lapse and the adapted canonical matter chart at a fixed diagonal inhomogeneous shape. |
| [H209 Maxwell bracket tails](../native-spectral-maxwell-bracket-tail/THEOREM.md) | Choice of normalized real Fourier modes, Gaussian embeddings, subtraction of both free-polarization zero-point sums, and stabilization of the frozen-flat normal and shift generators. |
| [H139 two-polarization current return](../native-two-polarization-mixed-quantum-return/THEOREM.md) | The separate chiral Fock calculation distinguishes the H–H return from a possible mixed central term. |
| [H213 positive-metric refinement](../native-positive-fourier-quantum-refinement/THEOREM.md) | A coupled metric refinement and its principal-tensor mismatch use different variables, domains and comparisons. |

Run `python3.12 papers/native-frozen-shape-quantum-form/verify_exact.py`. The verifier uses exact Fourier matrices for unrelated nonconstant lapse tests and both polarization signs. It independently compares the canonical finite bracket to the shift and the discarded gradients, checks edge support and the Wick trace, and verifies orthogonal high-mode coefficients for nonzero-mean and zero-mean shape deformations. The oscillator check uses the real Gaussian derivative and the normalized second Hermite mode.

Norm convergence, weak equality and the absence of a Hilbert-vector representative follow from the written estimates, Gaussian matrix elements and Bessel's inequality. The construction neither identifies a physical vacuum nor quantizes the full metric, Gauss system or mixed constraint brackets.
