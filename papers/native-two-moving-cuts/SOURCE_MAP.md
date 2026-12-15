# H246 sources and controls

The local links use the Publications sources reviewed at
[394ff67](https://github.com/Parveen117/Publications/tree/394ff67202cfffe2db53a3569264235fdeea1ed1).

- [R36, equations 36.1 and 36.5–6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) supplies the ordered response product. [R10](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_DESCENT_R10.md) describes a separate, conditional passage to tangent geometry.
- [CID-D2, sections 1 and 5](../native-cut-transport-feedback/THEOREM.md) supplies the action, controls and weights. [CID-D3](../native-coupling-reconstruction/THEOREM.md) describes the ambiguity of the two coefficients and a control deformation. [AGD-1, sections 1 and 2](../native-action-geometry-dynamics/THEOREM.md) fixes the one-cut inertia and periodic convention used here.
- [H205](../native-complementary-cut-spin-current-area/THEOREM.md) supplies the marked corner comparison only.
- H246 adds the moving second reference, with one pair energy and independent inertias. These choices must be justified separately.

Run `python3.12 papers/native-two-moving-cuts/verify_exact.py` from
the repository root with SymPy installed. The [checker](verify_exact.py)
multiplies the response and control matrices, differentiates the potential,
checks the special angles, the two inertia conditions and the two quantum
preparations by exact Fourier shifts. Swap symmetry, the travel integral
and the finite-interval bound use the written argument.
