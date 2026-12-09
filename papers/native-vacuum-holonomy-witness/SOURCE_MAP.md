# QG-H149 — sources, exact audit and claim ledger

## Public programme dependencies

- [H148](../native-metric-transverse-holonomy/THEOREM.md):
  block-metric Levi-Civita connection and loop sign. It does not
  impose field equations on its disk metric.
- [H147](../native-relational-holonomy-phase/THEOREM.md):
  normalized signed edge phase and its connection-holonomy cycle.
- [H137](../native-two-polarization-active-zero/THEOREM.md) and
  [H146](../native-parallel-transverse-frame/THEOREM.md): exact
  sourced Einstein–Maxwell Ricci and zero spin/holonomy control.
- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md)
  and [H140](../native-two-flavor-projective-cross-gate/THEOREM.md):
  open joint quantum anomaly gate.

Source head read before this development:
`Parveen117/Publications@78baeb84e579b3d2faa831c370df2b148d31c97f`.

## Primary GR sources and priority

- L. Andersson, H. van Elst and C. Uggla, *Gowdy
  phenomenology in scale-invariant variables*,
  https://arxiv.org/abs/gr-qc/0310127, §2.1, equations
  (2.1)–(2.3), supplies exactly the metric/reduced-field-equation
  convention used in H149.2–5. Its stated ordinary \(T^3\)
  periodicity is **not** assigned to our local \(Q=x\) example.
- D. Bernard and B. Julia,
  https://arxiv.org/abs/hep-th/9712254, especially (12)–(16),
  describe the established SO(2) connection and shape-gradient
  commutator in classical reduced gravity. This mechanism and
  standard Gowdy equations are prior art; H149 asserts a
  programme-specific exact H147 adapter and finite-phase control.
- Masayuki Tanimoto, https://arxiv.org/abs/gr-qc/0402058,
  §2 (Bianchi II/Taub invariant-form vacuum family). H149.1
  belongs locally to this known family; its \(Q=x\) expression
  is a local Gowdy-form chart, not an original Einstein solution.

## Independent reproducibility audit

1. Positivity and signature: for \(t>0\),
   \(G_{yy}=2t/(1+t^2)>0\), \(\det G=t^2>0\), base conformal
   factor positive.
2. Insert H149.2 in the cited primary (2.1)–(2.3) with
   \(\tau=-\log t\); independently differentiate all three
   metric fields and verify the two evolution equations and both
   constraints as exact identities.
3. Direct full four-dimensional check with Python 3.12 and
   SymPy 1.14: construct all Christoffels from H149.1 and
   \(R_{ij}=\partial_k\Gamma^k_{ij}-\partial_j\Gamma^k_{ik}
   +\Gamma^k_{k\ell}\Gamma^\ell_{ij}
   -\Gamma^k_{j\ell}\Gamma^\ell_{ik}\). All sixteen entries
   simplify identically to zero; this is independent of using
   the reduced field equations. Run `python3.12 verify_exact.py`
   in this directory; the same script checks the block-frame
   connection and curvature by independent matrix products.
4. Integrate the exact one-form over the four edges, apply
   H147's **parallel transport minus sign**, and compare with
   Stokes. Certify \(\sin(3/10)>0\) from its alternating bound.
5. Cross-check the H137 physical opposite control: its
   \(R_{UU}>0\) at an active packet but H146.3 has \(\Omega=0\).

## Claim ledger

Closed: one explicit **local** vacuum Einstein solution with
nonzero transverse/base Riemann and nonunit H147 loop phase for
explicitly supplied geometric test vectors; exact loop flux and
rational nontriviality bound; non-injectivity of loop-only reading
between flat vacuum and the separate on-shell H137 wave.
Open: ordinary untwisted \(T^3\) global extension of \(Q=x\),
physical detector and path selection, an Einstein–Maxwell
two-shape response to H145 source phases, native carrier metric
map, generic refoliation and joint quantum constraints and states.
