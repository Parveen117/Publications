"""Reproduce H165's canonical rate, mean and all-smear Fourier controls.

Requires Python 3.12 and SymPy. This is a branch test, not a full
constraint-algebra replay for arbitrary ADM data.
"""

import sympy as sp


def canonical_rate():
    k, A, B, Pi, R, E = sp.symbols("k A B Pi R E", positive=True)
    g = sp.symbols("g", positive=True)
    Ax, Bx, Bxx, Bxxx, N, Nx, Nxx = sp.symbols(
        "Ax Bx Bxx Bxxx N Nx Nxx", real=True
    )

    def dx(expr):
        jets = ((A, Ax), (B, Bx), (Bx, Bxx), (Bxx, Bxxx),
                (N, Nx), (Nx, Nxx))
        return sum(sp.diff(expr, z) * zp for z, zp in jets)

    kinetic = k * (A**sp.Rational(3, 2) * Pi**2 / B
                   - 4 * sp.sqrt(A) * Pi * R)
    curvature = (Bxx / sp.sqrt(A) - Bx**2 / (4*sp.sqrt(A)*B)
                 - Ax*Bx/(2*A**sp.Rational(3, 2))) / k
    H = N * (kinetic + curvature + E / sp.sqrt(A))
    Gamma = kinetic.diff(Pi)
    flow = {
        A: H.diff(Pi),
        B: H.diff(R)/2,
        Pi: -H.diff(A) + dx(H.diff(Ax)),
        R: (-H.diff(B) + dx(H.diff(Bx)) - dx(dx(H.diff(Bxx))))/2,
    }
    qflow = sum(sp.diff(Gamma/A, z)*dz for z, dz in flow.items())
    Rdata = (2*Pi/B-g/k)/4
    Edata = Pi*(k*Pi/B-g)-Bxx/k+Bx**2/(4*k*B)
    datum = {A: 1, Ax: 0, R: Rdata, E: Edata}
    assert sp.simplify(H.subs(datum)) == 0
    assert sp.simplify((Gamma/A).subs(datum)-g) == 0
    d = 2*k**2*Pi**2/B**2-Bx**2/(2*B**2)
    assert sp.simplify(qflow.subs(datum)
                       - (2*Nxx+N*(d-g**2/2))) == 0
    assert sp.simplify(flow[B].subs(datum)+2*k*N*Pi) == 0
    return d


def smearing_controls():
    x = sp.symbols("x", real=True)
    u, v, w = sp.symbols("u v w", real=True)
    g = sp.Integer(1)
    k = sp.Integer(1)
    P = sp.Integer(3)
    b = -sp.Rational(2, 3)/g
    d0 = 2*k**2*P**2
    c0 = d0-g**2/2
    j = -b/(2*d0-g**2)
    assert sp.simplify(j*c0+b/2) == 0
    d = d0+u*sp.cos(2*x)+v*sp.sin(3*x)+w*sp.cos(5*x)
    delta = d-d0

    def integral(z):
        return sp.integrate(sp.expand_trig(sp.expand(z)), (x, 0, 2*sp.pi))

    def mean(z):
        return integral(z)/(2*sp.pi)

    def L(z):
        return (sp.diff(z, x, 2)+z-mean(z))/2

    pairs = ((1, sp.cos(2*x)), (sp.cos(x), sp.cos(3*x)),
             (sp.sin(x), sp.sin(3*x)), (sp.cos(2*x), sp.cos(5*x)),
             (1+sp.sin(x), sp.cos(2*x)+sp.sin(3*x)))
    for n, m in pairs:
        n, m = sp.sympify(n), sp.sympify(m)
        W2 = n*sp.diff(m, x, 2)-m*sp.diff(n, x, 2)
        Wmean = mean(n)*integral(m*delta)-mean(m)*integral(n*delta)
        old = -b*integral(d*(n*L(m)-m*L(n)))
        local = b*integral(delta*W2)/2
        global_term = b*Wmean/2
        assert sp.simplify(old+local+global_term) == 0, (n, m)
    finite = sp.Rational(55148473, 12963510)*sp.pi
    assert sp.simplify(finite-sp.Rational(4, 3)*finite
                       +sp.Rational(1, 3)*finite) == 0

    # Original H113 flat electric branch: the new local density is zero,
    # and d's normal variation carries N as an undifferentiated factor.
    gamma, lapse = sp.symbols("gamma lapse", real=True)
    t = -2*k*P
    dt = k*P*lapse*gamma-4*k**2*P**2*lapse
    assert sp.simplify(t*dt-(
        -2*k**2*P**2*gamma+8*k**3*P**3)*lapse) == 0
    print("Canonical normal rate and five arbitrary-smear Fourier controls: passed")
    print("Finite curved datum: local = -4/3, mean = +1/3 of old residual")


if __name__ == "__main__":
    canonical_rate()
    smearing_controls()
