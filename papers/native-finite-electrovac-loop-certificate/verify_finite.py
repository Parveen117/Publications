"""Exact rational inequalities used by the QG-H167 finite-loop certificate."""

from fractions import Fraction as Q

D = Q(1, 1000)
s = D**4
Y_BALL = Q(1, 100)
PQ_BALL = Q(1, 50)
e = Q(11, 1000)
g = Q(102, 100)
a = Q(103, 100)
b = Q(23, 1000)
c = Q(103, 100)

# Axis estimates and Neumann inverse bound.
assert Y_BALL + 8*D**2 < e
assert PQ_BALL + 3*D == b
assert Q(1001, 1000) + PQ_BALL < c
assert 1/(1-2*e) < a

# Absolute bounds for the rational Einstein-Maxwell Goursat map.
ell = 2*a*b
q = 4*c*c*a
B = Q(48, 1000) + 2*b*a
assert ell < Q(48, 1000)
assert q < Q(44, 10)
assert B < Q(96, 1000)
metric_source = 2*(2*c*c + Q(44, 10)*g)
metric_geometry = Q(48, 1000)*b + 4*b*a*b
assert metric_source + metric_geometry < 16
assert 2*Q(96, 1000)*c < 16

# Difference bounds: inverse, logarithmic area, scalar Maxwell source.
delta_ell = 2*(5*b+a)
delta_q = 4*(5*c*c+2*c*a)
delta_B = Q(23, 10) + 2*(a+5*b)
assert 4*a*a < 5
assert delta_ell < Q(23, 10)
assert delta_q < 30
assert delta_B < Q(46, 10)
source_L = 2*(4*c+30*g+Q(44, 10))
geometry_L = Q(23, 10)*b + Q(48, 1000) + 4*(2*a*b+5*b*b)
assert source_L + geometry_L < 80
assert 2*(Q(46, 10)*c+Q(96, 1000)) < 10
assert 16*D**2 < Y_BALL
assert 16*D < PQ_BALL
assert 80*D < 1

# Analytic oriented curvature scalar and its Cauchy remainder.
assert 2*e+2*e*e < Q(23, 1000)
assert Q(1012, 1000)**2 > 1+Q(23, 1000)
assert Q(1012, 1000)/(1-e) < 2
assert 2*a*b < Q(48, 1000)
assert 2*Q(48, 1000)**2 < Q(1, 200)
x = 2*s/D
assert x < Q(1, 4)
assert (5-4*x)/(1-x)**2 < 8
tail_angle = 8*Q(1, 200)*(2*s/D)**4*s**2
assert tail_angle == Q(16, 25)*s**5
lower = Q(7, 2)*s**5-tail_angle
upper = Q(7, 2)*s**5+tail_angle
assert lower == Q(143, 50)*s**5
assert upper == Q(207, 50)*s**5
assert 0 < lower < upper < 1
print(f"s={s}; {lower} < theta < {upper}; rational bounds verified")
