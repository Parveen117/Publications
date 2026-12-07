# QG-H7 source and review map

Read 7 December 2026. The general probe decomposability argument was
already developed in MDD-1. H7 supplies its LMD-specific source and
selected-parent witness.

| Source | Exact input | Boundary |
|---|---|---|
| [MDD-1 apparatus theorem](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-material-detector-dilation/THEOREM.md), blob 70ad112c4c50afd678694c371cadf9d538caaa7c | T1: decomposable \(J\)-only effects are phase blind in smooth MPQ | Logical precedent; different covariance and physical reduction, no certificate transfer |
| [LMD source](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-logarithmic-material-density/THEOREM.md), blob 3d1e7627083a5b9806add989d72b3277c706265f | \(J_h(w)\) is configuration multiplication; \(D_0\) Stone generator | Logarithmic LMD covariance |
| [LMD common parent](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-common-parent/THEOREM.md), blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd | \(v_0\) is spectral \(D_0\) plus \(N(0,h/4)\) noise | Selected countable POVM |
| [QG-H6](https://github.com/Parveen117/Publications/blob/1e782a3ee0205f56000c42ee9c47c6688e7bffe1/papers/native-lmd-all-mode-flow/THEOREM.md) | Full chart-indexed parent and \(v_0\) transport | Merged mathematical family, not physical hardware |

Check the phase sign in
\(D_0e^{-ibs_0/h}=(D_0+b)e^{-ibs_0/h}\), and the total
variance \(h/4+h/4=h/2\). For \(b>0\), the threshold
\(v_0>b/2\) has probability difference
\(2\Phi(b/\sqrt{2h})-1\). The conclusion excludes the
declared independent-probe, decomposable interaction class.
It does not exclude other noncommuting couplings or prove a
sufficient local device.

The [finite coherent regression](tests/test_phase_witness.py)
checks the shifted \(v_0\) characteristic against direct Gaussian
quadrature. The decomposable-protocol no-go and its error floor are
analytic, not Monte Carlo conclusions.
