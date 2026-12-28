# QG-H169 — Source map and finite checks

## Inputs

- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md),
  H139.3–6 and §4: complete two-flavor current Fock domain and the
  constant flavor rotation preserving the quadratic Virasoro modes.
- [H160](../native-auxiliary-centerless-quantum-return/THEOREM.md): independent reversed auxiliary Fock
  double and exact centerless H/D mode algebra.
- [H163](../native-auxiliary-hilbert-state-gate/THEOREM.md): the formal diagonal distribution, its
  infinite Hilbert norm, and the empty normalizable strong kernel.
  H169 works in a separately declared locally convex test topology.
- [H164](../native-auxiliary-heat-defect-gate/THEOREM.md): the heat-damped diagonal path fails
  to approximate the constraints in Hilbert graph norm. H169's
  positive form is separately selected on the algebraic test dual.
- Giulini and Marolf, [*On the Generality of Refined Algebraic
  Quantization*, arXiv:gr-qc/9812024](https://arxiv.org/abs/gr-qc/9812024),
  §§II–III: rigging maps, positivity, test spaces, and observable
  intertwining. H169 verifies only the observable subalgebra stated
  in its theorem, and does not invoke their full uniqueness claims.
- Affleck, Oshikawa and Saleur,
  [*Quantum Brownian Motion on a Triangular Lattice and c=2 Boundary
  Conformal Field Theory*, arXiv:cond-mat/0009084](https://arxiv.org/abs/cond-mat/0009084),
  §II.A: prior-art formal gluing sums and their infinite norm.

Public H139 snapshot:
`Parveen117/Publications@206316d8aeca329120c0589eff91f5a3502bfe68`,
inspected 10 December 2026. H160/H163 are staged in the preceding QG packet.

## Exact finite controls

1. \(L_n\) is invariant under a constant \(SO(2)\) flavor
   rotation because the two flavors enter as a quadratic sum;
   \(U_\theta\) commutes with H160's full H and D modes.
2. For each \(\phi\in\Phi\), the rotating diagonal pairing is a
   finite trigonometric polynomial. Every \(F_k(\phi)\) vanishes
   outside a finite set, so no convergence convention is needed
   in the positive form H169.4.
3. Test both slots of H169.6 for *every* H/D mode, positivity
   H169.5, vacuum normalization H169.7, and rotation covariance
   H169.8–9.
4. At level one, the vector H169.10 gives \(F_\theta=e^{i\theta}\),
   while the vacuum gives \(F_\theta=1\). Vary \(w_1\) with
   \(w_0=1\) to witness distinct normalized positive forms.
5. For H169.12, subtract the identical plus/minus level-one
   vectors. The selected form kills the difference. Rotating only
   the matter plus chirality commutes with all modes, but turns
   that null vector into one of squared norm
   \(w_1|e^{-i\alpha}-1|^2\). Thus full-commutant covariance fails.

Closed: explicit positive weak forms on the stated test topology,
with exact constraint and selected compact-observable checks;
nonuniqueness under those checks, plus a concrete full-commutant
obstruction. Open: an action-selected measure, a form that does
satisfy full Dirac observable covariance, BRST/group averaging, native
geometry and a coupled quantum physical inner product.
