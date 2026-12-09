# QG-H151 — typed source and scope map

## Public programme sources

- [RKF N01/N06](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/operator_foundation/theory/01_NATIVE_ALGEBRA.md)
  supplies the \(R,K\) block, cut grading and exact identity
  \(\Phi_P(ab)-\Phi_P(a)\Phi_P(b)=PaQbP\).
  [F00-E](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorems/foundation/F00E_NATIVE_EULER_FROM_IOTA_COMPLEX.md)
  describes completed cut-field Euler coefficients. The finite
  rational matrix replay does not evaluate the actual
  \(\sin(3/20)\) without analytic completion. H151 declares
  a comparison embedding of classical real angles into that
  completed field; F00-E alone does not select it. No private
  atomic-model input is used.
- [EMK-C1](../emk-ugd-algebra/CONNECTION_CALCULUS.md),
  especially C7, supplies the commuting-derivative comparison
  connection. H151-T4 specifies an adjoint module rather than
  reusing C2's regular right module without an adapter.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  defines signed pair-phase transport and the loop product.
- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  derives transverse Levi-Civita curvature and the phase sign.
- [H149](../native-vacuum-holonomy-witness/THEOREM.md)
  proves the explicit vacuum Einstein metric, frame connection,
  rectangle flux and H147 phase. The cut is chosen here; its
  selection is not asserted by Einstein's equations.
- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md)
  and [H150](../native-holonomy-quantum-constraint-gate/THEOREM.md)
  keep the quantum matter central term and common-domain gate
  separate from the classical spin representation.

Public source snapshot on 9 December 2026:
`Parveen117/Publications@78baeb84e579b3d2faa831c370df2b148d31c97f`;
`Parveen117/Recognition-Kernel-Framework@744ec1882d65a32f15fb732109c9f8c42350640b`.

The matrix rotor and double-cover mechanism are standard
\(\mathrm{Cl}(2,0)\)/Spin(2) geometry, e.g. Francis and
Kosowsky, *The Construction of Spinors in Geometric Algebra*,
https://arxiv.org/abs/math-ph/0403040, §III.A. H151's
programme-specific statement is the typed sign and cut-return
adapter for H149's particular on-shell loop.

## Focused independent review

Multiply the four explicit real matrices in H151.1–3 and verify
\(E(v)^2=|v|^2I\), the angle doubling, both trace signs and
the parity of \(K\) and \(RK\). Evaluate \(PU(\beta)QU(\gamma)P\)
and compare with cos-addition. Substitute the **actual** H149
edge integrals and H147's parallel-vector sign; the returned
coefficient is positive. In a flat inverse-angle control the
same cut defect survives despite vanishing geometric holonomy.
Finally conjugate by \(U\) and \(-U\) to establish spin-sign
blindness. On the declared adjoint module verify
\([R/2,E(v)]=E(Jv)\) and H151.12. Run
`python3.12 verify_exact.py` with SymPy for the exact polynomial
matrix controls. The strict sign of the return also follows from
\(\sin u\ge u-u^3/6>0\) at \(u=1/10,1/4\); the finite
rational matrix check does not itself evaluate these sine values.
These are standard Spin(2) algebra, not experimental data.

## Claim ledger

Closed: typed classical connection-to-operator representation,
two-coordinate reconstruction of the oriented SO(2) phase, the
exact on-shell two-leg compression defect and its flat negative
control, and adjoint spin-sign blindness. Open: physically
selected cut/observer, native full-carrier completion, arbitrary
spacetime transport, coupled Maxwell source-response law,
all quantum constraint brackets and physical states.
