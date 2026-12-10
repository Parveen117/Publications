# QG-H231 — Sources and verification

| Source | Role |
| --- | --- |
| [H226, marked quantum polarization doublet](../native-quantum-doublet-shape-holonomy/THEOREM.md) | Fixed positive harmonic, Gaussian vacuum, marked doublet isometry and quantum projected connection. |
| [H187, classical spin and shape area](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-transverse-spin-hyperbolic-area/THEOREM.md) | Marked hyperbolic metric, area orientation, transport sign and finite-loop classical identity. |
| [H227, rotating doublet](../native-driven-doublet-spin-readout/THEOREM.md) and [H230, driven endpoint representations](../native-moving-shape-fock-transport/THEOREM.md) | Dynamics of a driven Hamiltonian, including rate dependence. H231 prescribes successive doublet projections. |
| [E. Sjöqvist, D. Kult and J. Åberg, “Manifestations of quantum holonomy in interferometry,” Physical Review A 74, 062101 (2006)](https://doi.org/10.1103/PhysRevA.74.062101) | Prior discrete holonomies for sequences of quantum subspaces and their interferometric interpretations. H231 evaluates a specific family in which each overlap has equal singular values and its polar part is the geodesic transport in the shape metric. |
| [F. Wilczek and A. Zee, “Appearance of Gauge Structure in Simple Dynamical Systems,” Physical Review Letters 52, 2111–2114 (1984)](https://doi.org/10.1103/PhysRevLett.52.2111) | General background on the smooth degenerate-subspace connection compared to the endpoint map. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-finite-doublet-triangle-return/verify_exact.py
~~~

The verifier checks the matrix covariance and determinant identities on a general upper-half-plane pair, the reciprocal-eigenvalue factors, all three rational triangle maps, both traversal orientations, final linear probabilities, circular quadratures, and the vacuum metric expansion. The identification with geodesic parallel transport and the spectator limit are proved in the text. The analysis supplies no physical preparation, projection or interferometric reference.
