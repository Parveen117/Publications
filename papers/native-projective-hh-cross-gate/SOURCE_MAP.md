# Source and verification map — QG-H110

| Source | Input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) | Classical diagonal ADM cotangent and off-shell H–H closure; kinetic \(\dot A=N\kappa_g(2P-4R)\) at flat geometry | Classical selected sector, not an ordered operator algebra |
| [H87](../native-maxwell-thermo-balance/THEOREM.md) | \(h_m=(e^2\pi^2+u^2/e^2)/(2\sqrt A)\), \(d_m=\pi u\), Gauss reduction, and flat gravitational densities | Witness uses an electric profile, distinct from H93 null wave |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md) | \(\mathfrak S[A]\) and normalized global length | Its nonlocal mean variation contributes to the bracket |
| [H109](../native-mixed-projective-hamiltonian/THEOREM.md) | Conditional matched term for the flat D–H transformation | H110 tests its independent H–H cross bracket |

**Algebra check.** At \(A=1\), \(\delta S=\tfrac12[(\delta A)''+\delta A-\langle\delta A\rangle]\). With \(\delta_NA=N\gamma\), the antisymmetric cross variation gives (H110.6). For \(N=1\), \(M=\cos2x\), \(\gamma=\gamma_0+\epsilon\cos2x\), the derivative term is \(-2\pi\epsilon\), the mean term \(+\pi\epsilon/2\), total \(-3\pi\epsilon/2\). The explicit datum (H110.7) has \(h_g+h_m=d_g+d_m=\mathrm{Gauss}=0\) and positive flat metric, so the unmatched term remains on a classical constraint surface.

**Open.** This is a Poisson-level leading correction check, not the full quantum commutator. Determine all action-sourced \(O(\hbar)\) terms and ordering, including metric momentum and matter cross terms; then test H–H, D–H, D–D, Gauss and boundary terms on one common domain with a physical state.
