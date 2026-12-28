# QG-H235 sources and exact controls

| Source | Use |
| --- | --- |
| [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md) and [H225](../native-whitening-frame-spin-twist/THEOREM.md) | Transverse parallel-vector sign, signed hyperbolic area, and the spatial frame transition around a rotating shape on an oriented circle. |
| [H192](../native-shape-spin-loop-clock-dressing/THEOREM.md) | Earlier null-clock dressing of a selected configuration-space cusp loop. Its loop, Hilbert space and Hamiltonian differ from H235. |
| [H226](../native-quantum-doublet-shape-holonomy/THEOREM.md) | Projected doublet curvature under an external shape drive at a marked homogeneous harmonic. H235 checks the parity and spring-matrix differences in the helical sector. |
| [H233](../native-helical-einstein-maxwell-reduction/THEOREM.md) | Helical constraint, nonzero integer \(k\), \(2\pi\) spatial circle, residual circle action, and dynamical area and shape. |
| [H234](../native-helical-quantum-area-clock/THEOREM.md) | \(\eta=\hbar/(2\pi)\), the specified Laplace–Beltrami/Fock ordering, Friedrichs form, even invariant sectors and propagator on nonzero \(\lambda=p_{\log A}\) fibers. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-helical-relational-spin-observable/verify_exact.py
~~~

The verifier checks the marked curvature sign, spatial winding and
speed, radial commutator and energy coefficient, the relative-angle
formula, and the \(N=2\) analyzer eigenstates. The form identity and
clock-solution construction are written arguments using H234. No
numerical clock evolution or apparatus data are claimed.
