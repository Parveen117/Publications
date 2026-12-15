# H253 sources and checks

## Earlier work in this repository

Reviewed at [Publications 57f6807](https://github.com/Parveen117/Publications/tree/57f6807f5b5ac964f0b5f82aa528877f26e84aa0).

- [H246, sections 1–2](../native-two-moving-cuts/THEOREM.md) specifies
  the real block, commutator and half angle of the eigenline. H253
  introduces a different, explicitly assumed flow.
- [H248](../native-moving-zero-passenger/THEOREM.md) and
  [H250](../native-matter-cut-order/THEOREM.md) motivate route
  comparisons. The state and detection hypotheses in H253 are
  classical and do not inherit the helical Hamiltonian.
- [Information Invariance CC2](../information-invariance-corrected/CROSS_CUT_COST.md)
  distinguishes a restricted reading from actual erasure. In H253 a
  complete isotropic reset removes the state difference before a
  common second pulse.

## Optical background and water evidence

- S.-Y. Lu and R. A. Chipman, [Interpretation of Mueller matrices based on polar decomposition](https://doi.org/10.1364/JOSAA.13.001106)
  (1996), and M. Menzel et al., [Mueller matrices, equations 5–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5508822/)
  (2017). Direction-dependent optical transmission is standard. The
  normalized real filter in H253 gives an explicit competing mechanism.
- A. Berger et al., [Impact of nuclear quantum effects on the structural inhomogeneity of liquid water](https://doi.org/10.1073/pnas.1818182116)
  (2019), figures 2–4. The echo fits refer to the diagonal of a
  Raman–terahertz–terahertz response at specified temperatures.
- P. Zalden et al., [Molecular polarizability anisotropy of liquid water revealed by terahertz-induced transient orientation](https://doi.org/10.1038/s41467-018-04481-5)
  (2018), molecular and electronic components, retardation and model
  estimates. This motivates a candidate readout. It does not establish
  H253's two-channel state or equal-pulse semigroup.
- S. J. Hirst et al., [Nature 366, 525–527](https://doi.org/10.1038/366525a0)
  (1993). The reported failure to reproduce a particular high-dilution
  effect concerns a distinct claim from ultrafast relaxation.

## Scope of the checks

Run `python3.12 -B papers/native-dynamic-cut-retention/verify_exact.py`
from the repository root with SymPy. The [checker](verify_exact.py)
tests the algebra of the generator and reciprocal flow, normalized
congruence, order after erasure, angle dependence and an eight-setting
example using direct matrices with arbitrary offset and gain. The
example uses exact synthetic inputs. The conditions for a real sample
and the origin of a signal have to be established experimentally.
