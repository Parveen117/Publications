# QG-H206 — Sources and exact controls

| Source | Role |
| --- | --- |
| [R36, Native curvature observer](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Native density, characteristic channel currents and controlled leading flow. |
| [H195, directional Gram adapter](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-source-dependent-cut-gram-electrovac-test/THEOREM.md) | Two-real-component Gram readout and marked assignment of native characteristics to physical null lines. |
| [H199, interacting cut equations](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-mixed-cut-electrovac-feedback-lift/THEOREM.md) | Exact input family, normalized Maxwell data, local analytic existence, projected Einstein–Maxwell equations and additive area. |
| [H201, sector-selector gap](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-interaction-sector-selector-gap/THEOREM.md) | Input nonuniqueness, sharp-product family and one previously known third Gram component. |
| [H203, information-current exchange](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-information-current-exchange-gate/THEOREM.md) | Native current formulas retained as algebraic readings on interacting fields; cone-deficit identity and its two-component hypothesis. |
| [H204, analytic enclosure](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/native-interacting-cut-analytic-enclosure/THEOREM.md) | Finite patch bounds in original H199 coordinates for its bounded parameter set. |
| [Information Invariance, corrected paper and evidence](https://github.com/Parveen117/Publications/blob/0bc45d319ef5de589cadf5cd226a942b3577d74b/papers/information-invariance-corrected/README.md) | Finite-chart response invariance, faithful coarse observation, complementary-cut controls and the paper's open physical adapters. No identification of its thermal curvature with R36 or gravity enters H206. |

The new calculation differentiates the declared projected H199 system in incident-area coordinates and inverts the R36 density/current readings in the marked channel basis. It assumes access to the interacting readouts. It supplies neither a native Maxwell interaction nor a physical detector. The finite-difference estimate additionally requires a two-sided measured square, accurately known coordinates, noise bounds and bounds on the indicated fifth derivatives.

Run with Python 3.12 and SymPy:

```sh
python3.12 papers/native-relational-matter-strength-inverse/verify_exact.py
```

The verifier differentiates the Einstein and Maxwell right-hand sides at the corner, computes the two complete mixed third Gram matrices and checks the inverse and sign ambiguity. It tests the clock branches algebraically, the loss of all strength information in the entire area deficit, the sharp-family subcase, finite-difference moments and exact stability identities. H199 carries the analytic existence proof; H206's finite-read error estimates rely on the written smoothness argument.
