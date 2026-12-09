# QG-H167 — source and audit map

- [H155](../native-maxwell-polarization-holonomy-response/THEOREM.md)
  supplies the analytic characteristic Einstein–Maxwell system,
  incident data, cubic signed curvature, and aligned negative control.
- [H148](../native-metric-transverse-holonomy/THEOREM.md)
  supplies the oriented transverse Levi-Civita spin curvature.
- [H147](../native-relational-holonomy-phase/THEOREM.md)
  supplies the sign convention for parallel-vector loop phase.

H167 fixes \(p=r=\lambda=1\) and adds an explicit analytic radius
\(D=10^{-3}\), a uniform curvature majorant, and a bidisk Cauchy
remainder to bound one loop at \(s=D^4\). These estimates concern
the same known characteristic Einstein–Maxwell equations; the
general collision setup predates this certificate in
[Alekseev–Griffiths, arXiv:gr-qc/0410047](https://arxiv.org/abs/gr-qc/0410047).
The finite margin is a checkable, scoped mathematical control,
without an operational cut carrier or quantum constraint.

Replay the full 4D corner jets with
`python3.12 ../native-maxwell-polarization-holonomy-response/verify_exact.py`
and the rational majorants with `python3.12 verify_finite.py`.
The verifier checks the displayed inequalities, while the theorem
also proves the analytic contraction and Cauchy estimate; running
the script alone does not certify the field equations.
