# H252 sources and controls

- [H234](../native-helical-quantum-area-clock/THEOREM.md) and [H244, section 4](../native-helical-matter-readout-of-spin-cost/THEOREM.md), checked at [Publications at 12bca42](https://github.com/Parveen117/Publications/tree/12bca42ea6ea29a9e682233f68f7b1f6291185d1), specify the physical sector and an earlier selective filtering experiment.
- [H250](../native-matter-cut-order/THEOREM.md) gives the terminal helicity test. [H251, sections 2–4](../native-helicity-observable-algebra/THEOREM.md) gives the Taylor expansion, radial derivative and triangular helicity rows. H252 constructs a forward experiment on restricted input spaces.
- J. S. Pedernales et al., [Efficient Quantum Algorithm for Computing n-time Correlation Functions](https://arxiv.org/abs/1401.2430), describes the established auxiliary-qubit approach to ordered correlations. Section 2 uses conditional signs and proves a separation result for the packet spaces here. Section 1 uses phase changes directly on the matter channel.

Run `python3.12 papers/native-forward-matter-tomography/verify_exact.py`
with SymPy. The [checker](verify_exact.py) checks phase extraction
and the subset sum on noncommuting projectors, difference weights,
every emitted weight and setting of the [two-quantum schedule](schedule.py)
on an independent moving-projector example, the symbolic
occupation-two determinant, and radial polynomial
recovery for dimensions one through four under an exact positive
test weight. These checks concern algebra. They give no calibration
of a finite-time helical propagator or laboratory apparatus.
