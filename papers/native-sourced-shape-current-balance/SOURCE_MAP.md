# QG-H194 — sources, reproduction and scope

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  fixes the admitted full transverse ADM–Maxwell chart and coupling
  convention. [H182](../native-transverse-spin-normal-constraint/THEOREM.md)
  contains the exact block-Ricci divergence formula used in H194.4.
- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md)
  derives the nonlinear double-null Einstein–Maxwell equations and
  their local analytic development. H194.5 is a matrix-current
  rewriting of its tracefree transverse equation; the corner
  \(-4prK\) is an independent coefficient check.
- [H176](../native-oriented-shear-gram-bound/THEOREM.md) gives the
  sharp shear Gram determinant and opposite-spin pair.
  [H187](../native-transverse-spin-hyperbolic-area/THEOREM.md) gives
  the half-pullback area identity reused in H194.8.
- Two-Killing vacuum Einstein reductions and their relation to
  modified SL(2) chiral models have longstanding prior art. See
  V. Husain, *Einstein's equations and the chiral model*, Phys. Rev.
  D **53**, 4327 (1996),
  [arXiv:gr-qc/9602050](https://arxiv.org/abs/gr-qc/9602050).
  The current and balance formulas here are derived in H170's
  specific source-bearing, marked block-metric conventions. No
  general novelty claim about symmetry reduction is made.
- For the colliding electromagnetic characteristic setting,
  see G. A. Alekseev and J. B. Griffiths,
  [Phys. Rev. Lett. **87**, 221101 (2001)](https://doi.org/10.1103/PhysRevLett.87.221101)
  and their [detailed treatment](https://arxiv.org/abs/gr-qc/0410047).

Run `python3.12 verify_exact.py` with SymPy. The verifier takes
H155's exact mixed metric equation at an arbitrary symbolic
\(G=I\) event with independent symmetric metric jets and Maxwell
polarizations. It checks the current source, Maurer–Cartan identity,
both null-energy balances, the spin-two classical polarization product
and magnitude, a nonidentity rational positive matrix, H155's exact
corner coefficient and the H170 opposite-spin seed. The theorem proves the
general-base relation from block Ricci; a symbolic jet test is not
a global solution/existence theorem.

No cut-to-metric law, full four-dimensional observable, quantum
constraint or experimental spin detector follows from this note.
