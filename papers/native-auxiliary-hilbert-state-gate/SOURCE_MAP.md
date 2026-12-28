# QG-H163 — Sources, independent checks and scope

## Framework inputs

- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md),
  H139.3–6: two independent currents per chirality, positive-energy
  finite-particle Fock core, \(c=2\) Virasoro relation.
- [H160](../native-auxiliary-centerless-quantum-return/THEOREM.md), H160.1–8: an independent isomorphic
  auxiliary copy with \(G_n=-Q_{-n}\), the centerless combined
  normal/spatial algebra, and the finite-particle strong-kernel
  proof. H163 extends precisely this representation to Hilbert
  vectors on a declared graph domain.
- [H150](../native-holonomy-quantum-constraint-gate/THEOREM.md):
  scalar shifts and common unitary frames cannot remove H139's
  fixed matter central term. H160/H163 instead enlarge the Hilbert
  representation and do not contradict that result.

Public H139/H150 snapshot:
`Parveen117/Publications@206316d8aeca329120c0589eff91f5a3502bfe68`,
inspected 9 December 2026. H160 is staged in the same reviewed quantum-gravity packet as H163.

## Prior art and independent review

- Ishibashi's original boundary-state construction:
  [N. Ishibashi, *The Boundary and Crosscap States in Conformal
  Field Theories*, Mod. Phys. Lett. A 4 (1989) 251](https://doi.org/10.1142/S0217732389000320).
- Affleck, Oshikawa and Saleur,
  [*Quantum Brownian Motion on a Triangular Lattice and c=2
  Boundary Conformal Field Theory*, arXiv:cond-mat/0009084](https://arxiv.org/abs/cond-mat/0009084),
  §II.A, equations (2.16–2.19): gluing
  \(L_n-\bar L_{-n}\), diagonal tower sums, and their explicitly
  infinite norm. H163's construction is an algebraic analogy;
  it does not assert a physical conformal boundary.

Independent proof audit checked the Hilbert–Schmidt transpose map,
the finite-dimensional eigenspace of a nonzero compact intertwiner,
and the trace contradiction \([L_2,L_{-2}]=4L_0+I\). Reducibility
under the Virasoro subalgebra leaves the trace argument intact.

## Reproduction checklist

1. In the normalized real current occupation basis,
   \(L_{-n}^{\mathsf T}=L_n\). The second tensor action transposes
   to right multiplication by \(L_n\).
2. \(S_0\psi=0\) makes the Hilbert–Schmidt coefficient operator
   block diagonal in finite-dimensional \(L_0\)-eigenspaces.
3. \(S_{\pm2}\psi=0\) makes it and its adjoint commute with
   \(L_{\pm2}\) on the finite-energy core. Nonzero compact
   \(K^\dagger K\) then yields a finite-dimensional invariant
   eigenspace, contradicting the positive trace of
   \([L_2,L_{-2}]\).
4. The diagonal formal coefficient matrix is \(I\), which
   commutes with every \(L_n\), while its Hilbert–Schmidt norm
   squared is \(\sum_Ed_E=\infty\). The generating function of
   two-color partitions gives H163.10.

Closed: no normalizable strong state for H160's model on the
declared graph domain; a specified formal algebraic-dual gluing
solution. Open: a physical distributional inner product, weak/BRST
state space, native gravitational/ghost action, joint regulator,
and all coupled constraint brackets.
