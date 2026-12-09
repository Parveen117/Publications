"""Check the arbitrary-profile H156 trial using exact differential operators.

Run with Python and SymPy. An operator [c0,c1,...] acts on a lapse as
c0 + c1*d/dx + ... . Periodic integration defines the formal adjoint.
"""

from math import comb

import sympy as sp

g, kappa, energy = sp.symbols("g kappa energy", nonzero=True)
jets = sp.symbols("q qx qxx qxxx q4 q5 q6 q7 q8", real=True)
q, qx, qxx = jets[:3]
delta = q-g
b = -2/(3*g)
F = delta**3/(24*g)
H = delta**2/(8*g)
Urate = energy - q**2/2
C0 = b*(qxx+q-g)/2 + F
alpha = -kappa/(12*g**2)
beta = -kappa/(72*g)
chi = 5*kappa/(576*g**2)
c = -kappa/(36*g**2)
potential_prime = 2*alpha*delta + 3*beta*delta**2 + 4*chi*delta**3
half = sp.Rational(1, 2)


def derivative(expr, order=1):
    """Total derivative with independent jets of an arbitrary smooth q(x)."""
    for _ in range(order):
        assert not sp.sympify(expr).has(jets[-1]), "Increase the jet order"
        expr = sp.expand(sum(jets[i+1]*sp.diff(expr, val)
                             for i, val in enumerate(jets[:-1])))
    return expr


def add(*ops):
    return [sp.factor(sum(op[j] for op in ops if j < len(op)))
            for j in range(max(map(len, ops)))]


def scaled(op, scale):
    return [scale*entry for entry in op]


def compose(left, right):
    result = [0]*(len(left)+len(right)-1)
    for i, a in enumerate(left):
        for j, v in enumerate(right):
            for n in range(i+1):
                result[j+n] += a*comb(i, n)*derivative(v, i-n)
    return [sp.factor(value) for value in result]


def adjoint(op):
    return [sp.factor(sum((-1)**i*comb(i, j)*derivative(op[i], i-j)
                          for i in range(j, len(op)))) for j in range(len(op))]


# H154.7 derivatives with every spatial average temporarily stripped out.
P = [-half-b*(q+g)/4+F/2-q*H, b*qx/4, -half-b*q/2]
V = [b/2+H, 0, b/2]
L = [half, 0, half]

# The nonsymmetric part of the flat H156.2 normal variation W[N].
# Undifferentiated terms proportional to NM cancel in the antisymmetric pairing.
W = [0, c*(4*delta*derivative(Urate)-delta*q*qx+2*qx*Urate),
     2*potential_prime+4*c*derivative(q, 2)+2*c*delta*Urate,
     4*c*qx, 4*c*delta]

# In the pairing int N R[M] the self-bracket is 2k(P*V - V*P).
# The electric adjustment is kb(C0 L - L C0); subtraction of the H156
# cross variation adds W-W*. These identities hold for arbitrary smooth lapses.
local = add(scaled(compose(adjoint(P), V), 2*kappa),
            scaled(compose(adjoint(V), P), -2*kappa),
            scaled(compose([C0], L), kappa*b),
            scaled(compose(L, [C0]), -kappa*b),
            W, scaled(adjoint(W), -1))
assert local == [0, 0, 0, 0, 0], local
print("Local residual coefficients at derivative orders zero through four:", local)

# Restore the means from H154.7:
# P_full[N]=P[N]+a(x)*<N>+m*<qN>, V_full[N]=V[N]+m*<N>.
# V*[1]=b/2+H. The <qN> wedge <M> coefficient m*(b/2+m) vanishes.
m = -b/2
a_mean = half + b*(q+3*g)/4
assert sp.simplify(m*(b/2+m)) == 0
assert sp.simplify(adjoint(V)[0]-b/2-H) == 0
assert sp.simplify(2*kappa*m+kappa*b) == 0
weight = sp.factor(2*kappa*(-m*adjoint(P)[0]+compose(adjoint(V), [a_mean])[0])
                   + kappa*b*C0/2)
z = sp.symbols("z")
coefficients = sp.Poly(sp.expand(weight.subs(q, g+z)), z)
expected_coefficients = [
    kappa/(72*g**2), kappa/(24*g), kappa/(9*g**2),
    2*kappa/(9*g)-kappa*qxx/(9*g**2)]
assert [sp.factor(v-w) for v, w in zip(coefficients.all_coeffs(),
                                       expected_coefficients, strict=True)] == [0]*4
print("Reconstructed mean-weight coefficients in descending powers of q-g:",
      coefficients.all_coeffs())
# Only the spatial constant 2*kappa/(9*g) drops out of the wedge.
reduced_weight = weight-2*kappa/(9*g)

# Exact Fourier support on the branch q=g+eps*cos(2x).
eps, t = sp.symbols("eps t")
gamma = g+eps*sp.chebyshevt(2, t)
norm_H = H.subs(q, gamma)
norm_weight = reduced_weight.subs({q: gamma, qxx: -4*(gamma-g)})


def average(poly):
    """Circle mean of a polynomial in t=cos(x)."""
    terms = sp.Poly(poly, t).terms()
    return sp.factor(sum(v*sp.binomial(n, n//2)/2**n
                         for (n,), v in terms if n % 2 == 0))


def radial_moments(n):
    cos_n = sp.chebyshevt(n, t)
    return [average(cos_n*f) for f in (1, gamma, norm_H, norm_weight)]


def wedge_residual(left, right):
    A, B, Hn, Un = left
    a, bq, Hm, Um = right
    return sp.factor(A*Um-a*Un-kappa*b*(B*Hm-bq*Hn))


modes = [radial_moments(n) for n in range(11)]
expected = {
    (0, 2): kappa*(5*eps/(18*g**2)-eps**3/(64*g**2)),
    (0, 4): kappa*eps**2/(32*g),
    (0, 6): kappa*eps**3/(576*g**2),
    (2, 4): kappa*eps**3/(96*g**2),
}
for i, left in enumerate(modes):
    for j, right in enumerate(modes[i+1:], start=i+1):
        assert sp.simplify(wedge_residual(left, right)-expected.get((i, j), 0)) == 0
# The four weights are polynomials of degree at most 6 in cos(x). Thus all
# moments above frequency six vanish; every sine moment vanishes by parity.
print("Surviving cosine pairs, with residual divided by 2*pi:",
      {pair: sp.factor(value) for pair, value in expected.items()})
