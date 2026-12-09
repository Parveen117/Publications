# QG-H172 — Sources and finite verification

- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md)
  specifies the zero-charge two-flavor Fock representation and \(c=2\).
- [H160](../native-auxiliary-centerless-quantum-return/THEOREM.md)
  defines the reversed auxiliary modes and two-chirality sums and
  differences. [H163](../native-auxiliary-hilbert-state-gate/THEOREM.md)
  specifies the closure of each tensor-core difference and proves a
  Hilbert kernel result with three modes.
- [H164](../native-auxiliary-heat-defect-gate/THEOREM.md) proves
  divergence for one heat-damped sequence. H172 gives a sharp uniform
  lower bound independent of the sequence. [H169](../native-auxiliary-weak-gluing-forms/THEOREM.md)
  works in a different test-space topology.
- Groenevelt and Koelink, *Meixner functions and polynomials related
  to Lie algebra representations*, Theorem 2.2 and Remark 2.3,
  give the general tensor-product decomposition of a positive and a
  negative discrete series of \(\mathfrak{su}(1,1)\), including a
  complementary-series summand when \(k_1+k_2<1/2\).
  [arXiv:math/0109201](https://arxiv.org/abs/math/0109201).
  For the ladder based at \(E\) the rescaled operators
  \(K_\pm=L_{\mp2}/2,\ K_0=L_0/2+1/8\) give \(k=E/2+1/8\).
  The two vacuum ladders therefore have \(k_1=k_2=1/8\).
  H172 supplies a direct weighted-difference proof with H160's mode
  normalization and tensor-core domains. It makes no priority claim
  for the underlying discrete-series tensor-product spectrum.

Run the [exact finite verifier](verify_exact.py) to check tensor-mode
matrix elements on finite occupation states, shifted ladder endpoints,
the scalar ground-state identity and finite-cutoff Rayleigh quotients.
These computations retain the output of a raising mode at the first
level above a cutoff. The infinite-domain lower bound and its
attainment follow from the theorem's coefficient and cutoff arguments.

The closed result concerns the designated auxiliary Fock double.
It leaves native metric dynamics, a joint quantum operator algebra,
and the physical inner product open.
