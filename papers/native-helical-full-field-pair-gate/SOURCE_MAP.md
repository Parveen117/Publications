# H238 — Sources and controls

| Source | Use |
| --- | --- |
| [H222, densitized shape Hamiltonian](../native-densitized-shape-bracket/THEOREM.md) | The full transverse Maxwell energy used in the marked physical Fourier coordinates, with homogeneous densitized test lapse. |
| [H233, helical Einstein–Maxwell sector](../native-helical-einstein-maxwell-reduction/THEOREM.md) and [H234, its area-clock quantization](../native-helical-quantum-area-clock/THEOREM.md) | Classical screw-fixed fields, rotating body coefficients, and number preservation for the quantized finite matter oscillator. H238 freezes the helical shape and reinstates additional field modes. |
| [H223, frozen-shape quantum form](../native-frozen-shape-quantum-form/THEOREM.md) and [H224, shape transformations and Fock obstruction](../native-coupled-shape-cotangent-lift/THEOREM.md) | Distinct questions about an adapted representation and static shape-dependent canonical comparisons. |
| [H230, homogeneous driven field](../native-moving-shape-fock-transport/THEOREM.md) | Smooth time-dependent homogeneous shape and its evolved endpoint identification, distinct from a sudden switch on the fixed spatial helix. |
| [D. Shale, “Linear symmetries of free boson fields,” Transactions of the American Mathematical Society 103, 149–167 (1962)](https://doi.org/10.1090/S0002-9947-1962-0137504-6) | Bosonic implementability criterion for the bounded canonical maps of the high oscillator pairs. |

Run with Python 3.12 and SymPy:

~~~sh
python3.12 papers/native-helical-full-field-pair-gate/verify_exact.py
~~~

The verifier contracts the Fourier coefficients of the physical shape with complex polarization vectors in the unadapted electric and magnetic terms separately, at both signs of the winding. It checks every pair and number matrix element in a sample cutoff, charge selection, the exact cutoff sum, the high-pair symplectic generator and the exceptional-time energy coefficient. It also runs the [body-band checks](verify_threshold.py) for the common positive width below the winding, the zero-mode edge and incompatibility above the winding. The large-cutoff conclusions use the written summability arguments. The frozen-background test gives no theorem about a full quantum sector with dynamical geometry.
