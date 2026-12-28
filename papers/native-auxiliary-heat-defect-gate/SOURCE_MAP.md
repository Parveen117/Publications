# QG-H164 — Sources and finite replay

- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md),
  H139.3–6: full positive-energy two-flavor current Fock
  representation with \(c=2\) per chirality. The trace recurrence
  uses finite-energy eigenspaces of that **full** representation,
  not a truncated Virasoro regulator.
- [H160](../native-auxiliary-centerless-quantum-return/THEOREM.md): independent reversed Fock copy and
  centerless normal/spatial mode algebra on the tensor core.
- [H163](../native-auxiliary-hilbert-state-gate/THEOREM.md): formal diagonal gluing distribution,
  Hilbert–Schmidt interpretation and no normalizable three-mode
  strong state. H164 evaluates a specific normalized damping path.
- Affleck, Oshikawa and Saleur,
  [*Quantum Brownian Motion on a Triangular Lattice and c=2
  Boundary Conformal Field Theory*, arXiv:cond-mat/0009084](https://arxiv.org/abs/cond-mat/0009084),
  §II.A: prior-art diagonal gluing and infinite-norm boundary sums.
  H164's q-damped norm calculation is only for the declared H160
  current model.

Public H139 snapshot:
`Parveen117/Publications@206316d8aeca329120c0589eff91f5a3502bfe68`,
inspected 10 December 2026. H160/H163 are staged in the preceding QG packet.

## Independent exact controls

Run [verify_norm.py](verify_norm.py) with Python and SymPy. It builds
the two-current occupation basis, implements the **individual current
operators** \(J_{\pm r}\), forms \(L_m\) from their normal-ordered
quadratics, and directly sums
\(s_{m,E}=\mathrm{tr}_{\mathcal F_E}(L_{-m}L_m)\).
Its exact output is

| \(m\) | \(K_m\) | \(s_{m,E}\), \(E=m,\ldots,m+4\) |
|---:|---:|---|
| 2 | 1 | 1, 10, 46, 140, 386 |
| 3 | 4 | 4, 20, 80, 224, 580 |

The script checks H164.4 for \(E=0,\ldots,4\) with
\(d_E=1,2,5,10,20\). This exact finite calculation checks the
normalization and signs independently; the all-energy formula
and asymptotic are proved in the theorem.

Claim boundary: the q-regulated path fails norm-small constraints;
the operator algebra itself remains centerless. Other regulator
paths, weak physical forms, native geometric/ghost operators and
coupled quantum constraints are not decided.
