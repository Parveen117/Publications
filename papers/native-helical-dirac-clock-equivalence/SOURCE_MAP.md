# H237 sources and exact controls

| Source | Role |
| --- | --- |
| [H233, helical Einstein–Maxwell reduction](../native-helical-einstein-maxwell-reduction/THEOREM.md) | Winding sector, reduced scalar constraint and residual compact spatial shift. |
| [H234, quantum area clock](../native-helical-quantum-area-clock/THEOREM.md) | Specifies the lapse, ordering, form domains, quantitative lower bound, strong propagator and radial gauge representation used here. |
| [H235, relational spin observable](../native-helical-relational-spin-observable/THEOREM.md) | Derives the spatial-circle holonomy as a function of the quantized shape radius and fixes the sign convention. |
| [Giulini and Marolf, *On the generality of refined algebraic quantization*](https://arxiv.org/abs/gr-qc/9812024) and [Marolf, *Group averaging and refined algebraic quantization*](https://arxiv.org/abs/gr-qc/0011112) | General framework for constraint averaging and its dependence on tests. H237 derives its fiber measure directly for the specified helical constraint. |

Run [the exact control](verify_exact.py) with Python 3.12 and SymPy. It checks the moving-frame derivative and strong-observable commutator signs in a noncommuting two-level example, the two branch weights, the logarithmic threshold test, the delta-derivative reduction and the phase wrapping of a normalized radial packet. The direct-integral domains, strong spectral commutation and Hilbert-space completion are proved in the text.
