# QG-H197 — sources, exact checks and boundary

- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md)
  fixes the canonical Einstein–Maxwell block chart and homogeneous
  dynamics used here. [H184](../native-homogeneous-electric-shape-clock-gate/THEOREM.md)
  proves that a homogeneous electric momentum \(\pi\) is conserved.
- [H193](../native-constrained-cut-momentum-inverse/THEOREM.md)
  gives the constrained homogeneous circle \(P_\theta\), its
  identical zero-jet source and geometry readings, and the scalar
  logarithmic rate \(4+\cos\theta\). This note derives the
  reflection-history obstruction and an oriented-axis first
  derivative that complements that scalar rate.
- [H183](../native-relational-clock-atlas-spin-loop/THEOREM.md)
  uses a Maxwell-derived unit electric axis and the oriented
  quarter-turn in a different, inhomogeneous local clock atlas.
  H197's electric axis is the homogeneous version with its
  Levi-Civita normal derivative. No global clock atlas is inferred.
- [H194](../native-sourced-shape-current-balance/THEOREM.md)
  provides a distinct classical polarization-product source identity;
  it does not itself invert the H193 momenta.

Run `python3.12 verify_exact.py` with SymPy. It checks H193's
constrained circle, reflection action, flux-scalar rate, the
Levi-Civita half-connection contribution to the unit electric-axis
rate, the unit-circle inverse and a nonidentity homogeneous
Hamiltonian/Maxwell reflection control. The equality of *entire*
local reflection-even scalar histories uses covariance and uniqueness
of the smooth homogeneous ODE, as proved in the theorem; the script
tests its algebraic prerequisites, not a numerical global evolution.

The inverse is limited to H193.7's one-parameter initial data
with fixed positive electric flux and marked transverse orientation.
An oriented derivative is essential. No result here measures a
physical detector, identifies a full Dirac observable, constructs
field-theory quantum constraints, or derives the native source map.
