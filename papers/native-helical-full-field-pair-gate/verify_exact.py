"""H238 direct marked Fourier kernels and high-pair evolution controls."""

from functools import lru_cache
from itertools import product

import sympy as sp

from verify_threshold import verify_threshold


def equal(left, right):
    delta = left - right
    entries = list(delta) if isinstance(delta, sp.MatrixBase) else [delta]
    assert all(sp.simplify(value) == 0 for value in entries), delta


identity = sp.eye(2)
axis = sp.diag(1, -1)
cross = sp.Matrix([[0, 1], [1, 0]])
spin = sp.Matrix([[0, -1], [1, 0]])
shape_c = sp.Rational(5, 4)
shape_s = sp.Rational(3, 4)
equal(shape_c**2-shape_s**2, 1)


def hel(sigma):
    return sp.Matrix([1, -sp.I*sigma])/sp.sqrt(2)


@lru_cache(None)
def spatial_factor(k, fourier_label, inverse, bra_helicity, ket_helicity):
    # cos(2kx) axis + sin(2kx) cross. Both helicity arguments are
    # actual vector indices for a transpose pairing, without conjugation.
    if fourier_label == 0:
        matrix = shape_c*identity
    elif abs(fourier_label) == 2*abs(k):
        sign = fourier_label//(2*k)
        amplitude = -shape_s if inverse else shape_s
        matrix = amplitude*(axis-sp.I*sign*cross)/2
    else:
        return sp.S.Zero
    return sp.simplify((hel(bra_helicity).T*matrix*hel(ket_helicity))[0])


for sigma in (-1, 1):
    equal(spin*hel(sigma), sp.I*sigma*hel(sigma))

for k in (-2, 2):
    cutoff = 9
    labels = [(n, sig) for n in range(-cutoff, cutoff+1) if n for sig in (-1, 1)]
    norm_sq = 0
    populated = set()
    for (n, sig), (m, tau) in product(labels, repeat=2):
        sign = 1 if n*m > 0 else -1
        # Both modes' creation pieces contribute the conjugate polarization.
        electric = spatial_factor(k, n+m, False, -sig, -tau)
        magnetic = spatial_factor(k, n+m, True, -sig, -tau)
        coefficient = -(electric+sign*magnetic)*sp.sqrt(abs(n*m))/4
        expected = -shape_s*sp.sqrt(abs(n*m))/2 if sign < 0 and sig == tau and n+m == 2*sig*k else 0
        equal(coefficient, expected)
        if coefficient:
            assert n-sig*k == -(m-tau*k)
            if n > 0:
                populated.add((n-sig*k, sig))
                norm_sq += (2*coefficient)**2

        # One creation and one annihilation: both orderings on normal ordering.
        electric = spatial_factor(k, n-m, False, -sig, tau)
        magnetic = spatial_factor(k, n-m, True, -sig, tau)
        normal = (electric+sign*magnetic)*sp.sqrt(abs(n*m))/2
        if normal:
            assert n-sig*k == m-tau*k
        if abs(n-sig*k) > abs(k):
            equal(normal, shape_c*abs(n) if (n, sig) == (m, tau) else 0)

    high = range(abs(k)+1, cutoff-abs(k)+1)
    assert populated == set(product(high, (-1, 1)))
    equal(norm_sq, 2*shape_s**2*sum(p*p-k*k for p in high))

# General cutoff and cubic norm asymptotic. Assumes L>=2j.
L, j = sp.symbols("L j", integer=True, positive=True)
sum_squares = lambda n: n*(n+1)*(2*n+1)/6
cubic = sum_squares(L-j)-sum_squares(j)-(L-2*j)*j**2
equal(cubic.expand().coeff(L, 3), sp.Rational(1, 3))
equal(cubic.subs(L, 2*j), 0)
equal(cubic-cubic.subs(L, L-1), (L-j)**2-j**2)

# Exact block equations, sign of the off-diagonal term and the resulting
# positive frequency. Use c²=1+s² to keep the identity polynomial.
p, k, s, time = sp.symbols("p k s time", real=True)
c = sp.sqrt(1+s**2)
d = s*sp.sqrt(p**2-k**2)
D = sp.Matrix([[p*c, -d], [d, -p*c]])
w_sq = p**2+k**2*s**2
equal(D*D, w_sq*identity)
equal(D.T*axis, axis*D)
w = sp.sqrt(w_sq)
beta_sq = d**2/w_sq*sp.sin(time*w)**2
equal(beta_sq.diff(time, 2).subs(time, 0)/2, d**2)
alpha_sq = sp.cos(time*w)**2 + p**2*c**2/w_sq*sp.sin(time*w)**2
equal(alpha_sq-beta_sq, 1)

# At nonzero multiples of pi, p integer, sin²(ω_p t)=sin²((ω_p-p)t).
# Put h=1/p. The analytic detuning equals k²s² h/(sqrt(1+k²s²h²)+1).
h = sp.symbols("h", real=True)
detune = k**2*s**2*h/(sp.sqrt(1+k**2*s**2*h**2)+1)
equal(detune.diff(h).subs(h, 0), k**2*s**2/2)
prefactor = s**2*(1-k**2*h**2)/(1+k**2*s**2*h**2)
leading = prefactor.subs(h, 0)*(time*detune.diff(h).subs(h, 0))**2
equal(leading, time**2*k**4*s**6/4)

verify_threshold()

print("H238 exact: screw-neutral channels of the physical Fourier kernel, cubic")
print("vacuum-image norm, two-mode evolution and exceptional-time energy pass.")
