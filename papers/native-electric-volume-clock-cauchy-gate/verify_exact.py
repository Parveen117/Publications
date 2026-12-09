"""Exact finite-mode checks of H185; global PDE claims use its analytic proof."""

import sympy as sp

I = sp.eye(2)
O = sp.zeros(2)
K = sp.Matrix([[3, 1], [1, 2]])
W = sp.diag(1, sp.Rational(1, 2))
H0 = K**2 - W
assert (H0 - I/3).is_positive_definite
assert W.is_positive_definite
assert H0 * W != W * H0
t = sp.symbols("t", real=True)
a = sp.exp(2*t/3)
H = H0 + a*W
first_order = O.row_join(I).col_join((-H).row_join(O))
energy_metric = sp.diag(H, I)
kg_metric = sp.I * O.row_join(I).col_join((-I).row_join(O))


def residual(generator, metric):
    return sp.simplify(generator.H * metric + metric * generator + metric.diff(t))


assert residual(first_order, kg_metric) == sp.zeros(4)
energy_rate = residual(first_order, energy_metric)
assert energy_rate == 2*a*sp.diag(W, O)/3
assert sp.simplify(2*energy_metric/3 - energy_rate) == 2*sp.diag(H0, I)/3
print("Noncommuting positive spatial matrices give conserved KG and exact energy rate/bound")

c = sp.symbols("c", positive=True)
graph_pos = I.col_join(-sp.I*K)
graph_neg = I.col_join(sp.I*K)
graph_c = I.col_join(-sp.I*c*K)
assert H.subs(t, 0) == K**2
assert graph_pos.H * kg_metric * graph_pos == 2*K
assert graph_neg.H * kg_metric * graph_neg == -2*K
assert graph_pos.H * kg_metric * graph_neg == O
assert graph_c.H * kg_metric * graph_c == 2*c*K
assert sp.simplify(first_order.subs(t, 0)*graph_pos - graph_pos*(-sp.I*K)) == sp.zeros(4, 2)
assert sp.simplify(first_order*graph_pos - graph_pos*(-sp.I*K)) == O.col_join((1-a)*W)
print("Positive and negative graph signs, orthogonality and frozen evolution residual passed")

# Spectral block of a single K-eigenvalue, for pivot dual and midpoint scales.
lam = sp.symbols("lam", positive=True)
J = sp.I*sp.Matrix([[0, 1], [-1, 0]])
plus = sp.diag(lam**2, 1)
minus = J.H * plus.inv() * J
assert minus == sp.diag(1, lam**(-2))
mid = sp.diag(*(sp.sqrt(plus[i,i]*minus[i,i]) for i in range(2)))
assert mid == sp.diag(lam, 1/lam)
datum = sp.Matrix([1, -sp.I*lam])
assert (datum.H * mid * datum)[0] == (datum.H * J * datum)[0] == 2*lam
print("Energy dual, interpolated half-order norm and KG completion weights passed")
