# QG-H175 — Representation theory and finite controls

[H139](../native-two-polarization-mixed-quantum-return/THEOREM.md)
fixes the zero-charge two-current Fock space, integer energy grading
and central charge \(c=2\).
[H160](../native-auxiliary-centerless-quantum-return/THEOREM.md)
specifies the reversed auxiliary modes.
[H163](../native-auxiliary-hilbert-state-gate/THEOREM.md)
defines the closures of the individual tensor-core differences.
[H172](../native-auxiliary-sharp-mode-gap/THEOREM.md)
contains the sharp \(m=2\) result and the weighted-difference
decomposition from which the present classification develops.

For \(m\ge2\), the rescaling
\[
 K_+=L_{-m}/m,\quad K_-=L_m/m,\quad
 K_0=L_0/m+K_m^{\rm Vir}/(2m^2),\qquad
 K_m^{\rm Vir}=(m^3-m)/6
\]
identifies a ladder at energy \(E\) with lowest weight
\(k=E/m+\alpha/2\), where \(\alpha=K_m^{\rm Vir}/m^2\).
In particular the two vacuum ladders have \(k_1=k_2=\alpha/2\).

Groenevelt and Koelink's Theorem 2.2 and Remark 2.3 describe the
positive/negative discrete-series tensor product of
\(\mathfrak{su}(1,1)\). For equal parameters it has a
complementary-series summand when \(k_1+k_2<1/2\) and a principal
series integral when \(k_1+k_2\ge1/2\). This is the same threshold
\(\alpha=1/2\) as in H175. The paper also credits earlier work of
Ørsted and Zhang on equal parameters. H175 gives a direct proof
in H160's normalization and closed domains, with explicit minimizing
vectors or cutoff sequences. The underlying representation-theoretic
threshold has prior art. [Groenevelt and Koelink, arXiv:math/0109201](https://arxiv.org/abs/math/0109201).

Run the [finite verifier](verify_exact.py) for rational checks of
the ladder normalization, ground-state identity and finite cutoff
Rayleigh quotients across both regimes. These controls check the
finite algebra. The sharp infima and the distinction between
attainment and nonattainment follow from the infinite-domain proof
in the theorem.
