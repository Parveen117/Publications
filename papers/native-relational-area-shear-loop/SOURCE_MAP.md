# QG-H152 — source and finite review map

## Public and companion inputs

- [H148](../native-metric-transverse-holonomy/THEOREM.md):
  positive block metric, induced spin curvature and
  one-parameter negative control.
- [H149](../native-vacuum-holonomy-witness/THEOREM.md):
  explicit Ricci-flat Bianchi II/Taub metric, its
  Gram–Schmidt connection and finite phase.
- [H147](../native-relational-holonomy-phase/THEOREM.md):
  path-phase cycle and its transport sign.
- [H137](../native-two-polarization-active-zero/THEOREM.md)
  and [H146](../native-parallel-transverse-frame/THEOREM.md):
  sourced yet spin-flat metric where the area–shear
  coordinate chart is singular.

The earlier H137/H146/H147 files were read at
Parveen117/Publications@78baeb84e579b3d2faa831c370df2b148d31c97f;
H148/H149 are companion results in PR #308. The
standard area-time GR method is documented by
Andersson, van Elst and Uggla, §2.1,
https://arxiv.org/abs/gr-qc/0310127.
No priority is claimed for areal coordinates or
the Taub vacuum family.

## Reproducible proof checks

1. Reconstruct \(G\) algebraically from \(a,q,p\);
   use \(A=ae^p,B=ae^p q,\sqrt{\det G}=a\)
   in H149's frame formula to get H152.3.
2. Substitute H149's complete metric and verify
   \(a=t,q=x,p=\log[2/(1+a^2)]\),
   the negative area-gradient norm and the
   \(-3/10\) scalar-level loop integral.
3. Check \(da\wedge dq=du\wedge dv/2\)
   for the stated null-coordinate order.
   Constant \(p\) is an off-shell negative
   control; H137 is a separate on-shell one.
4. Integrate the two \(q\)-varying edges,
   apply the triangle and unit-circle chord
   inequalities, and compare \(1/5\)
   with H149's rational \(591/2000\) margin.
   This is an analytic proof, not a detector
   or on-shell perturbation test.

## Claim ledger

Closed: base-coordinate invariant scalar-level
loop in H149's on-shell vacuum, area as a
derived timelike label, exact null wedge,
two blindness controls and finite phase
stability under a declared connection error.
Open: generic two-scalar metric reconstruction,
transverse-basis-independent calibration,
detector, native full-carrier metric choice,
source response and joint quantum states.
