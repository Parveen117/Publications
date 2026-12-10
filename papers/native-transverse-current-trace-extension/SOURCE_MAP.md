# QG-H211 sources and verification

| Source | Use |
| --- | --- |
| [R35's signed envelope](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_SIGNED_ENVELOPE_R35.md) and [R36.3, .5 and .6](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md) | Clifford first jets, dispersion, free two-direction leading law, finite real-frequency solutions and native current. Its exact finite-lattice step has different status. |
| [H195](../native-source-dependent-cut-gram-electrovac-test/THEOREM.md) and [H198](../native-paired-cut-electrovac-obstruction/THEOREM.md) | Fixed real component plane, directional Gram adapter, and obstruction under the one-spatial-direction free ansatz. |
| [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) and [H203](../native-information-current-exchange-gate/THEOREM.md) | Imported analytic Einstein–Maxwell trace, its full incident axes, sharp mixed cost and current-derivative sign. |
| [H205](../native-complementary-cut-spin-current-area/THEOREM.md) | General incoming wedge and spin, conditional on the chosen corner area identification. |
| [B. K. Driver, PDE notes, Theorem 4.7](https://www.math.ucsd.edu/~bdriver/231-02-03/Lecture_Notes/pde4.pdf) | Classical analytic Cauchy–Kovalevskaya theorem for noncharacteristic data. H211 gives its series and convergence proof for the source matrices used here. |

Publications inputs are present at
[0bc45d3](https://github.com/Parveen117/Publications/tree/0bc45d319ef5de589cadf5cd226a942b3577d74b).

Run with Python 3.12 and SymPy:

```sh
python3.12 papers/native-transverse-current-trace-extension/verify_exact.py
```

The script reconstructs a nontrivial polynomial trace as an exact
two-direction leading solution; checks its full current, the H199
corner exchange and the evanescent control; and tests Fourier
polarizations and a complete bounded triangular jet inversion with
integer spatial frequencies. It also checks an axes-preserving
approximation and its truncation bound, and the propagating
continuation multiplier. The proof handles arbitrary analytic
traces and finite jet orders. No general analytic solution of the
sideways problem is asserted to be a finite Fourier preparation.
