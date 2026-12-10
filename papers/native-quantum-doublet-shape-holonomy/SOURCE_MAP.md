# QG-H226 — Sources and verification

| Source | Role in the argument |
| --- | --- |
| [H170, full transverse ADM–Maxwell sector](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-full-transverse-adm-spin-bridge/THEOREM.md) and [H222, densitized matter Hamiltonian](../native-densitized-shape-bracket/THEOREM.md) | Marked transverse canonical variables, inverse shape in potential energy, shape in the kinetic energy, and the lapse convention. Constant spatial shape and one positive real harmonic give (H226.1). |
| [H148, marked transverse Levi-Civita transport](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-metric-transverse-holonomy/THEOREM.md) and [H187, spin and signed hyperbolic area](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-transverse-spin-hyperbolic-area/THEOREM.md) | Classical coordinate connection, marked orientation, half-area identity and parallel-vector sign used in the quantum comparison. |
| [H223, frozen-shape quantum form and its representation](../native-frozen-shape-quantum-form/THEOREM.md) | Positive real sine and cosine oscillators, Gaussian spectators and the separate zero-mode Schrödinger factors. H226 compares shapes in fixed physical potential coordinates. |
| [F. Wilczek and A. Zee, “Appearance of Gauge Structure in Simple Dynamical Systems,” Physical Review Letters 52, 2111–2114 (1984)](https://doi.org/10.1103/PhysRevLett.52.2111) | Prior projected geometric connection for degenerate adiabatic subspaces. H226 computes that connection in this oscillator family and compares it with the selected classical connection. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-quantum-doublet-shape-holonomy/verify_exact.py
~~~

The script applies the oscillator differential operator directly at a non-diagonal unimodular shape, contracts the differentiated Gaussian against the full fourth-moment tensor in the general upper-half-plane chart, checks the projected connection and its curvature sign, integrates an oriented rectangle, and verifies the determinant and spectator-overlap identities. Isolation of the marked harmonic, the real-shell multiplicity and the infinite-product argument are justified in the text. The result assumes a spatially uniform source shape, a common finite-mode Hilbert realization and an externally specified parameter path.
