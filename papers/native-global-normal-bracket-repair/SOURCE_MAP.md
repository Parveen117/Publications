# QG-H157 — Sources and verification

- H86/H87 provide the reduced ADM–Maxwell variables, the half-normalized
  transverse momentum pair and the electric Hamiltonian \(E/\sqrt A\).
  [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) ·
  [H87](../native-maxwell-thermo-balance/THEOREM.md)
- H112.1–9 supplies the normal rate, its spatial weight and the two
  normal metric variations. H113 proves all-lapse first-order
  cancellation for any smooth flat electric profile of fixed mean
  \(g\) and adjusts the electric energy. Mean and normalization
  variations in those formulas are retained here.
  [H112](../native-normal-response-frame/THEOREM.md) ·
  [H113](../native-cubic-normal-rate-curl/THEOREM.md)
- H154.6–12 gives the reduced bracket of \(A,\Gamma\), both functional
  derivatives of \(C\), and the order-\(a^2\) change from the adjusted
  electric energy. H156 supplies the derivative correction and the
  surviving \((\cos2x,\cos4x)\) check that H157 must reproduce.
  See the H154 and H156 chapters in this continuation.

The all-lapse proof identifies the coefficients of a scalar
differential operator using unrestricted spatial derivatives of
\(\gamma\), then restores each of the spatial averages in the original
projective variation. A separate replay uses exact Fourier arithmetic
on profiles with several sine and cosine harmonics, nonzero lapse means
and distinct electric momenta. The cubic witness retains all canonical
cross and self brackets and both electric-energy adjustments.

Run the H156 **verify_local_operator.py** with Python and SymPy for the
unrestricted coefficient identity and Fourier specialization. Run the
adjacent [verify_profiles.py](verify_profiles.py) for the direct
multi-frequency checks. Run [verify_next_order.py](verify_next_order.py) for
the exact cubic and quartic witness, its electric adjustments and direct
full-bracket samples. These finite examples supplement the
all-lapse operator proof in [Theorem](THEOREM.md).

The counterterm is an explicitly constructed spatially nonlocal classical
functional on the positive-mean-momentum domain. Its coefficients and
geometric references are fixed in the canonical variations. It advances
the normal bracket to second order on the specified branch and fails at
third order there. The two-flavor matter cocycle, off-family refoliation,
quantum operator domains and physical states are separate questions.
