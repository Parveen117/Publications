# H232 sources and verification

| Source | Role |
| --- | --- |
| [H226 projected doublet connection](../native-quantum-doublet-shape-holonomy/THEOREM.md) | Defines the marked first-excited polarization sector at a specified external shape and its half-area connection. |
| [H227 finite driven oscillator](../native-driven-doublet-spin-readout/THEOREM.md) | Supplies exact circular Bogoliubov coefficients, bounded slow-drive quadratures, doublet leakage and the endpoint polarization sign. |
| [H187 shape-area curvature](../native-transverse-spin-hyperbolic-area/THEOREM.md) | Fixes the shape-plane orientation and signed parallel-transport angle. |
| [H170 canonical gravity chart](../native-full-transverse-adm-spin-bridge/THEOREM.md) | Defines the surrounding transverse gravitational and matter variables. Its full dynamical metric is outside the fixed-radius rotor Hamiltonian. |

Run `python3.12 papers/native-autonomous-shape-rotor-doublet/verify_exact.py`. Independent Cartesian oscillator matrices check the angular-generator sign, doublet compression and outside norm. The small matrices retain all levels reached by one angular action on a first excitation. Other exact controls check the co-rotating scalar phase, pointer frequency parity, sine-window localization and the two growing-time parameter scalings.

The positivity and domain statements, Duhamel bounds and wavepacket comparison have written proofs. The model adds positive inertia, a fixed radius and a single positive oscillator, and uses Schrödinger time. Neither physical metric dynamics nor a laboratory detection has been inferred.
