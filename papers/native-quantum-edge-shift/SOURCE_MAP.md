# Source and verification map — QG-H99

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H87-T4](../native-maxwell-thermo-balance/THEOREM.md) | Opposite momentum ends and positive-\(P\) classical branch | Noncompact gravity is never periodized |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Uniform short-time classical slab and \(\sup|W'|=\sqrt2\kappa_gP_-\) for \(\sigma=-1\) | No common slab over unbounded quantum energy follows |
| [H95](../native-coherent-minimum-balance/THEOREM.md) | Active chiral oscillator representation on finite matter cell | \(\hbar_*,L\) and edge phase are chosen regulator data |
| [H98](../native-quantum-edge-balance/THEOREM.md) | Integrated momentum graph, dressed field and positive-end projection | H99 supplies explicit shifts; neither paper derives an ADM boundary pair |
| [H97](../native-silent-current-local-return/THEOREM.md) | Local stress return | A global oscillator dressing leaves it open |

**Algebra checks.** On the finite-particle domain
\([M,S^{\pm n}]=\pm nS^{\pm n}\) and
\([W,a_n]=-na_n\), so
\([M-W,S^{-n}a_n]=0\).
Unitary edge shifts give the exact uncut CCR.
For the positive projection, the omitted
creation-then-annihilation path contributes
\((N_n+1)\mathbf1_{\{W+n>M_{\max}\}}\),
proving (H99.7). In a one-mode regulator
the commutator's diagonal is \(1\) below
the top level and \(-M_{\max}\) at the top;
its trace is zero. The fixed-outgoing
contract changes \(P_-\) by half the
active energy and retains positive ends,
but unbounded energy removes a uniform
H93 slab estimate.

**Open.** Derive an edge conjugate from H86/EMK
boundary symplectic data, choose physical
boundary conditions, implement the
operator-valued interior metric and lapse,
resolve positive coframe with energy
superposition, renormalize local stress,
close \(H,D,\mathrm{Gauss}\) on one domain,
and identify any native readout.
