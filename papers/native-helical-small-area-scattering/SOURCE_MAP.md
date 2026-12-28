# H243 sources and controls

| Source | Role |
| --- | --- |
| [H233, helical reduction](../native-helical-einstein-maxwell-reduction/THEOREM.md) | Supplies the spatial metric, positive helical gradient term and winding sector. |
| [H234, quantum area clock](../native-helical-quantum-area-clock/THEOREM.md) | Gives the invariant coupled radial Hamiltonian, form domain, polarization matrices and time-dependent propagator at nonzero longitudinal momentum. |
| [H235, physical spin loop](../native-helical-relational-spin-observable/THEOREM.md) | Identifies the oriented spatial-circle holonomy used in the limiting measurement. |
| [H237, Dirac and clock equivalence](../native-helical-dirac-clock-equivalence/THEOREM.md) | Identifies the physical packet measure and the clock-conditioned realization of the holonomy. |
| [H239, large-area spectrum and spin law](../native-helical-large-area-spectrum/THEOREM.md) | Identifies the scaled phase distribution on specially prepared ground channels. Section 4 gives an unscaled concentration bound for general data. |
| [Phan Thành Nam, *Mathematical Quantum Mechanics*, chapter 8](https://www.math.lmu.de/~nam/LectureNotesMQM1819.pdf) | Standard Cook criterion for isometric wave operators. Here the proof estimates the actual time-dependent residual of a comparison vector with a moving spatial cutoff. |

Run [the exact control](verify_exact.py) with Python 3.12 and SymPy. It checks the radial measure conjugation, curved radial current, free group velocity on both branches, the full two-particle matrix along a subcritical ray and the nonzero potential at the unit-speed boundary. It also evaluates a normalized example of the limiting velocity distribution and the inverse phase-gradient factors controlling its nonconstant spin moments. It checks the hyperbolic Hessian, twice-iterated Laplacian, kinetic virial identity and exact potential derivative that give the large-area bound. Existence of the wave operators, the uniform-in-time probability result, and the Haar limit follow from the analytic estimates in the theorem.
