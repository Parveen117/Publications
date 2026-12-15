# H251 sources and controls

- [H234](../native-helical-quantum-area-clock/THEOREM.md), [H240](../native-helical-clock-loop-observability/THEOREM.md) and [H244](../native-helical-matter-readout-of-spin-cost/THEOREM.md), checked at [Publications at 12bca42](https://github.com/Parveen117/Publications/tree/12bca42ea6ea29a9e682233f68f7b1f6291185d1), give the constrained unitary evolution, the scalar-loop parity obstruction and the test-vector Taylor argument.
- [H250, section 1](../native-matter-cut-order/THEOREM.md) fixes all parameters, signs and channel labels used in this chapter.
- O. E. Lanford III, [Selected Topics in Functional Analysis, Theorem IV.C.3](https://people.math.harvard.edu/~knill/history/lanford/papers/LanfordFunctionalAnalysis.pdf#page=75), gives the bicommutant theorem including ultraweak closure. H251 proves the scalar commutant for the specified detector before applying that theorem.

Run `python3.12 papers/native-helicity-observable-algebra/verify_exact.py`
with SymPy. The [checker](verify_exact.py) expands the radial
differential commutators on a symbolic test and checks the extremal
row and reflection at occupations 2, 4, 6 and 8. A time-dependent
matrix test includes the lower-order diagonal terms. The all-sector
induction, operator domains and density statements use the proof.
