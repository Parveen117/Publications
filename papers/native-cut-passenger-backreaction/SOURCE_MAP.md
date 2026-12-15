# H249 sources and controls

- [H248](../native-moving-zero-passenger/THEOREM.md) constructs the two controlled excursions and fixed receiver. [H246, section 4](../native-two-moving-cuts/THEOREM.md) and [H247, sections 5–6](../native-cut-potential-and-inertia/THEOREM.md), reviewed at [ed1022d](https://github.com/Parveen117/Publications/tree/ed1022de9bd18f75689264ddaf8f3f266da24fc8), specify the Fourier preparations and the alternative force.
- [AGD-1](../native-action-geometry-dynamics/THEOREM.md) gives the one-cut periodic convention. [RPM-1](../native-relational-pointer-measurement/THEOREM.md) is an earlier ideal pointer model on a different physical phase space. Its apparatus and physical constraints are not transferred here.
- The local derivative inequality uses the elementary binary Fisher information bound. See L. Lucchesi and M. L. Chiofalo, [Many-Body Entanglement in Short-Range Interacting Fermi Gases for Metrology](https://arxiv.org/pdf/1904.03059#page=9), equations (4)–(8), for the statistical background. H249 derives the inequality by Cauchy–Schwarz and evaluates the cost for the two specified preparations.

Run `python3.12 papers/native-cut-passenger-backreaction/verify_exact.py`
with SymPy. The [checker](verify_exact.py) tests both signs, the
unconditional shift moments, the attaining derivatives, the normalized
integral, and the separate-visit construction. The all-meter lower
bounds use the written argument. These are model calculations without
experimental calibration.
