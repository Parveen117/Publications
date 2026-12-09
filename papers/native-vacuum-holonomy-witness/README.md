# QG-H149 — vacuum Einstein holonomy witness

[Theorem](THEOREM.md) · [Source and claim map](SOURCE_MAP.md)

An explicit **Ricci-flat** metric has induced transverse
Levi-Civita spin connection \(\omega=dx/(1+t^2)\). Its exact
curvature flux across a chosen rectangle is \(-3/10\), so H147's
signed transport cycle is \(e^{3i/10}\ne1\). A rational sine
bound verifies nontriviality. H137/H146 supply the opposite
control: an exact Einstein–Maxwell wave with nonzero Ricci and
trivial selected transverse loop. The result connects the
classical H147 observer to an actual solution of Einstein's
vacuum equations; native metric selection and quantum constraints
remain open.

Exact symbolic check (Python 3.12 with SymPy 1.14):
`python3.12 verify_exact.py`. It recomputes H148's connection
and the full H149 Ricci tensor independently of the reduced equations.
