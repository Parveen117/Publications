# QG-H242 sources and verification

| Source | Input to this chapter |
| --- | --- |
| [R36 sections 2, 3, 5 and 6 and equations 36.13–19, revision 9b1eaed](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Native paired observer and its isometric inverse, leading free Fourier phase and planar generators, information density, prepared-state current and current deficit. The state-dependent readings here are distinct from R36's unprepared response tensor. |
| [H208, section 1](../native-completed-cut-current/THEOREM.md) | Multiple real roles can occur inside the same paired image. Its characteristic channel basis is rotated relative to the original basis used here. |
| [H233, equations 2–7 and 9](../native-helical-einstein-maxwell-reduction/THEOREM.md) | The sourced helical Einstein–Maxwell sector, coefficient symplectic form, scalar and angular constraints, matter force and fixed normalized complex oscillator coordinate. |
| [H234, section 1](../native-helical-quantum-area-clock/THEOREM.md) | Area-clock and residual rotation conventions, hyperbolic shape polar coordinates, integer winding and the circle's density normalization. H242 uses the classical equations. |
| [H235](../native-helical-relational-spin-observable/THEOREM.md) | The difference between a marked transverse direction and a polarization analyzer defined relative to the helical shape. |

Run with Python 3.12 and SymPy.

~~~sh
python3.12 papers/native-helical-stokes-information-bridge/verify_exact.py
~~~

The verifier constructs the complex and realified readings, canonical
brackets, stress matrix and variation, shape-coupled precession, marked
and relative sign reconstructions, constrained opposite-sign radius
jets and free-mode mismatch. It includes a two-role counterexample to
single-pair purity. It tests symbolic identities within the declared
comparison. It does not supply a dynamical derivation of the
Einstein–Maxwell Hamiltonian or experimental polarization data.
