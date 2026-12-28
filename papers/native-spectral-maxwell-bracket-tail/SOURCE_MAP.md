# H209 sources and verification

| Source | Role |
| --- | --- |
| [H170 full transverse ADM chart](../native-full-transverse-adm-spin-bridge/THEOREM.md) | Equations H170.2–6 give the six canonical pairs, Maxwell and gravitational densities, positivity conditions and exact continuum brackets at smooth data. |
| [H196 full transverse spectral regulator](../native-full-transverse-spectral-spin-constraint-gate/THEOREM.md) | Defines the exact Galerkin restriction, flat test data, symmetric coupled ordering, and the independent gravitational third-order symbol. |
| [H202 double-frequency threshold](../native-spectral-edge-constraint-threshold/THEOREM.md) | Its single matched-harmonic Maxwell witness fixes the sign and normalization of (3). Its gravitational witness survives every finite cutoff at the edge. |
| [H81 sharp local Sobolev gate](../native-sharp-local-sobolev-gate/THEOREM.md) | Prior edge-tail estimates and critical witnesses for perturbative gravitational coefficients on a different chart. H209 obtains the exact bilinear norm of the full flat Maxwell error and distinguishes fixed critical data from moving unit-ball witnesses. |
| [H139 two-polarization mixed quantum return](../native-two-polarization-mixed-quantum-return/THEOREM.md) | Prior positive-energy two-chirality computation in a fixed zero-mode sector gives a centerless H–H return and the mixed central term. H209 uses the hard-cutoff canonical chart and a specified Gaussian embedding to obtain the H–H identity directly. |

Run `python3.12 papers/native-spectral-maxwell-bracket-tail/verify_exact.py` with SymPy. Fourier coefficients and pairings use exact rationals and Gaussian rationals. Controls evaluate the projected Hamiltonian bracket independently of the edge formula on multiple bands, including fixed-field and moving-edge examples. A non-diagonal real lapse pair checks the discarded multiplier factorization, skew condition, trace and support. Gaussian controls check the shell vacuum energy and the action on a radial spectator and on an angular excitation.

The finite computations check signs and examples. The uniform estimate, critical fixed-data result, stabilization on the dense test space and smooth nonlinear classical statement are proved in the manuscript. The frozen quantum background does not contain the metric-momentum operators of the coupled problem.
