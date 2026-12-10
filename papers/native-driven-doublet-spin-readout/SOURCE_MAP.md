# H227 sources and verification

- [H226 projected polarization connection](../native-quantum-doublet-shape-holonomy/THEOREM.md) provides the fixed marked-coordinate realization, externally prescribed positive oscillator Hamiltonian, endpoint first-excited doublet and its geometric connection.
- [H187 hyperbolic shape area](../native-transverse-spin-hyperbolic-area/THEOREM.md) supplies the positive shape orientation and parallel-vector convention \(\Theta=-\frac12\int\Omega_{\mathbb H}\).
- [Wilczek and Zee, *Appearance of Gauge Structure in Simple Dynamical Systems* (1984)](https://doi.org/10.1103/PhysRevLett.52.2111) gives the general degenerate adiabatic connection. [Rossignoli and Kowalski, *Stability, complex modes, and nonseparability in rotating quadratic potentials* (2009)](https://doi.org/10.1103/PhysRevA.79.062103) studies normal modes and stability for rotating quadratic systems. H227's formula manipulates the specific reciprocal kinetic and potential matrices of H226. The finite-dimensional Bogoliubov and squeezed-oscillator methods are established tools.

Run `python3.12 papers/native-driven-doublet-spin-readout/verify_exact.py`. Exact checks start from the four-dimensional rotating-frame symplectic generator, transform both circular annihilators, verify the propagator and squeezed-vacuum recurrence, evaluate two exact echoes and a large-leakage control, and check the hyperbolic polar metric for the loop. The finite-rate bounds are shown in the manuscript.

The apparatus, drive period and metric parameters are prescribed model inputs. The return probabilities and angles are theoretical outcomes for this oscillator. They do not establish a measured spin, a dynamical metric, or a coupled field-theory quantum observable.
