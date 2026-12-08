# Source and verification map — QG-H100

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) | Exact restricted ADM potential \(P\,\delta A+2R\,\delta B\) | The chart is a selected admitted Einstein sector |
| [H87-T4](../native-maxwell-thermo-balance/THEOREM.md) | Flat-coframe balanced initial data, \(P_x=-u^2/(2e^2)\), \(\pi^y=-u/e^2\) | Noncompact momentum tails, fixed endpoints for flux claim |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Full classical short-time solution \(Q=1+W(U)-W(-V)\), \(E=Z'/(W'\sqrt Q)\) | Compact fixed-end variations only; no global evolution |
| [H89](../native-chiral-balance-quantum-gate/THEOREM.md) | Dirac-reduced chiral mode bracket | H100 obtains the same form by pulling back **full** initial data |
| [H97](../native-silent-current-local-return/THEOREM.md), [H98](../native-quantum-edge-balance/THEOREM.md), [H99](../native-quantum-edge-shift/THEOREM.md) | Quantum stress return, edge graph and declared shift phase | Pullback supplies no independent boundary phase |
| [Lee and Wald, *Local symmetries and constraints*](https://doi.org/10.1063/1.528801) | Primary covariant symplectic-current framework | Applied only to admitted MG-7 action and compact fixed-end variations |

**Focused checks.** H86's canonical one-form at
\(A=B=1\) loses its gravitational variation
terms on the exact H87 family and leaves
\(-e^{-2}\int\alpha'\delta\alpha\).
Antisymmetrization gives
\(2e^{-2}\int f g'\), whose normalized
sine/cosine coefficient yields
\(\{a_s,a_c\}=e^2/(2k)\), matching H89.
Fixed \(\delta\mathcal I=0\) makes
\(\delta P_\pm=0\) and the evolved H93
metric variations compact. The chiral
kernel \(\{u,u\}=-e^2\partial\delta/2\)
gives the Witt smear algebra
\(\{T[f],T[g]\}=T[f'g-fg']\)
and the induced \(-P_x/2\) bracket
for the solved momentum-gradient response.

**Open.** Varying-end symplectic extension
and edge conjugate, boundary gauge choice,
positive quantum coframe, quantum
Einstein–Maxwell local Dirac constraints
and native physical readout.
