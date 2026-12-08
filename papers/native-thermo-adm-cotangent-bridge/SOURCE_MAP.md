# Source and review map — QG-H86

| Source | Imported result | Boundary |
| --- | --- | --- |
| [CP-5](../ugd-kahler-propagation/THERMO_GAUGE_COMPLETION.md) | Explicit stable potential, positive Hessian patch and \(\zeta_v=5/(4\Delta^{3/2})\) | Selected prototype, no material equation of state |
| [MG-5 to MG-8](../native-common-cone-limit/sources/MG.md) | Sixteen thermo channels provide an invertible local coframe-variation interface for a selected Einstein action | H86 restricts that **existing** adapter; it does not derive its constitutive choice |
| [H59](../native-local-adm-bracket-bridge/THEOREM.md) | Smooth off-shell \(H\)-\(H\), \(D\)-\(H\) Einstein identities | Classical closure is transported by a local symplectomorphism |
| [H68](../native-bandlimited-leading-quantum-bracket/THEOREM.md), [H70](../native-next-order-fourier-quantum-bracket/THEOREM.md), [H82](../native-finite-order-canonical-padding/THEOREM.md) | Diagonal ADM one-form, exact density and the classical Fourier padding criterion | Nonlinear thermo cutoffs do not preserve an ADM Fourier band |
| [H85](../native-moving-lambda-gravity-response/THEOREM.md), [H84](../native-formal-weyl-contact-cancellation/THEOREM.md) | Moving response grade and formal Weyl-ordering gate | Coordinate pullback does not select a physical quantum ordering or repair the H84 covariance defect |

**New written argument.** Substitute CP/MG's \(Q=x\), \(s=0\), \(\zeta(v)\) into the diagonal spatial coframe, and pull the already admitted ADM canonical one-form back to the two regular \(v\) channels. Direct substitution yields (H86.5)–(H86.6), so H59 brackets transfer on smooth fields. The \(\xi'\) term in (H86.8) is the gauge-fixed compensator for \(q_{xx}\)'s tensor law. Fixed-entropy pressure uses \(P_{\rm th}=1-5v\), a **constitutive coordinate relation**, not an Einstein matter source.

**Focused check.** Python 3.12/SymPy gives \(a_v(0)=5/54\), \(a_{vv}(0)=-425/5832\), \(a_{vvv}(0)=125/1296\), pressure responses \(-1/54,-17/5832\), and exact canonical coordinate bracket one. The symmetric \(3,5,7\) source contrast expands as \(5/54+(125/1944)\eta^2+\cdots\). The quadratic \(2K\) harmonic is \(-425\delta^2/23328\). The proof is the local cotangent lift and chain rule; the algebra checks do not establish physical selection, continuum or quantum closure.

**Open.** Keep independent \(Q\) variation or its compensator, derive an actual stress-energy/pressure action map with units, test quantum \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\) brackets and ordering across nonlinear canonical charts, then construct states/quotient and readout. Prime labels are a chosen finite catalogue here.
