# Source and verification map — QG-H126

| Source | Reused relation | Scope |
| --- | --- | --- |
| [H87](../native-maxwell-thermo-balance/THEOREM.md), [H93](../native-balanced-seed-exact-development/THEOREM.md) | Preserved null Maxwell balance and exact four-dimensional classical background | Corrected Hamiltonian has no demonstrated full four-dimensional evolution |
| [H119](../native-nonflat-transverse-hh-obstruction/THEOREM.md), [H121](../native-null-wave-time-curl/THEOREM.md) | Complete reduced normal flow and local first-order corrected-constraint argument | The H–H calculation is a **reduced** canonical bracket along a real classical null solution |
| [H123](../native-co-moving-projective-reference/THEOREM.md), [H124](../native-next-time-null-obstruction/THEOREM.md), [H125](../native-quadratic-relation-time-tower/THEOREM.md) | Mixed bracket compensator, earlier first-order gates and exact arbitrary-profile second-time response | The new coefficients are selected only at the displayed third time order |

**Exact symbolic reproduction.** Run python papers/native-cubic-relation-time-tower/CUBIC_RESPONSE_CHECK.py. The script is standalone and uses SymPy. It forms H93's exact positive metric and canonical momentum time jets through the degree required for $\eta t^3$, keeps the finite $t^4$ metric term before differentiating $R$, and propagates the null Maxwell energy. Its sixteen-slot algebra inserts H119's full reduced normal flow. After varying H125 and the five cubic densities, it integrates all derivatives of a symbolic compact lapse $M$ by parts. The resulting arbitrary-function coefficient is H126.3. The script solves the five linear equations, asserts H126.4, asserts an identically zero third-time coefficient after substitution, and verifies independence of the left-end shift $d$.

**Compatibility.** Every cubic density is spatial weight one and has zero value and first normal response at $B=1$. Its first-time and second-time antisymmetric null cross vanishes because the lower-order $\delta_N(B-1)^3$ factor is lapse-proportional. On H120's $u=0$ family the derivative terms are suppressed by $\epsilon^3$, so the first transverse arbitrary-smear gate is retained. The local first-order corrected-constraint argument is H121.7 with the new smooth density evaluated on the exact classical background.

**Open.** No finite-time convergence, general nonflat first-class algebra, full four-dimensional action/ADM completion, higher coupling orders, boundary-charge construction or nonzero quantum physical state is established.
