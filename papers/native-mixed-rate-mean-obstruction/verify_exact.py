"""Exact H171 mixed-family canonical and Fourier-jet control."""

import sympy as sp


def canonical():
    k, A, B, Pi, R, E = sp.symbols("k A B Pi R E", positive=True)
    g, Ax, Bx, Bxx, Bxxx = sp.symbols("g Ax Bx Bxx Bxxx", real=True)
    N, Nx, Nxx = sp.symbols("N Nx Nxx", real=True)

    def dx(expr):
        jets = ((A, Ax), (B, Bx), (Bx, Bxx), (Bxx, Bxxx),
                (N, Nx), (Nx, Nxx))
        return sum(sp.diff(expr, z) * zp for z, zp in jets)

    kinetic = k*(A**sp.Rational(3, 2)*Pi**2/B-4*sp.sqrt(A)*Pi*R)
    curvature = (Bxx/sp.sqrt(A)-Bx**2/(4*sp.sqrt(A)*B)
                 -Ax*Bx/(2*A**sp.Rational(3, 2)))/k
    H = N*(kinetic+curvature+E/sp.sqrt(A))
    Gamma = kinetic.diff(Pi)
    flow = {
        A: H.diff(Pi),
        B: H.diff(R)/2,
        Pi: -H.diff(A)+dx(H.diff(Ax)),
        R: (-H.diff(B)+dx(H.diff(Bx))-dx(dx(H.diff(Bxx))))/2,
    }
    qflow = sum((Gamma/A).diff(z)*dz for z, dz in flow.items())
    Rdata = (2*Pi/B-g/k)/4
    Edata = Pi*(k*Pi/B-g)-Bxx/k+Bx**2/(4*k*B)
    datum = {A: 1, Ax: 0, R: Rdata, E: Edata}
    assert sp.simplify(H.subs(datum)) == 0
    assert sp.simplify(Gamma.subs(datum)-g) == 0
    d = 2*k*k*Pi*Pi/B**2-Bx**2/(2*B**2)
    assert sp.simplify(qflow.subs(datum)-(2*Nxx+N*(d-g*g/2))) == 0
    delta_pi = sp.simplify(flow[Pi].subs(datum))
    assert sp.simplify(delta_pi+N*g*Pi+(Nx*Bx+N*Bxx)/(2*k)) == 0
    delta_b = sp.simplify(flow[B].subs(datum))
    delta_a = sp.simplify(flow[A].subs(datum))

    # At A=1: t=-2k Pi/B, z=B'/B. Retain the full normal
    # variation of z, including the longitudinal metric rate.
    Pi_x = (Pi/(2*B)-g/(4*k))*Bx
    t = -2*k*Pi/B
    z = Bx/B
    delta_t = sp.simplify(
        t*(delta_a/2+delta_pi/Pi-delta_b/B)
    )
    delta_bx = -2*k*(Nx*Pi+N*Pi_x)
    delta_z = delta_bx/B-Bx*delta_b/B**2-delta_a*z/2
    delta_d = sp.factor(t*delta_t-z*delta_z)
    expected = -k*Pi*N*(2*B*Bxx+2*B*Pi*g*k+Bx**2-8*Pi**2*k**2)/B**3
    assert sp.simplify(delta_d-expected) == 0
    assert sp.simplify(sp.diff(delta_d, Nx)) == 0


def mixed_fourier():
    x, eps, eta = sp.symbols("x eps eta", real=True)
    w = 1+eta*sp.cos(2*x)
    gamma = 1+eps*sp.cos(3*x)
    Pi = w*(3-eta*sp.cos(2*x)/2
            +eps*eta*(sp.cos(x)-sp.cos(5*x)/5)/2)
    assert sp.trigsimp(sp.diff(Pi/w, x)+gamma*sp.diff(w, x)/2) == 0
    B = w*w
    d = 2*Pi**2/B**2-sp.diff(B, x)**2/(2*B**2)
    slope = sp.trigsimp(sp.diff(d, eta).subs({eps: 0, eta: 0}))
    assert sp.simplify(slope+42*sp.cos(2*x)) == 0

    N, M = sp.cos(3*x), sp.cos(2*x)
    mean_gamma_n = sp.integrate(N*(gamma-1), (x, 0, 2*sp.pi))/(2*sp.pi)
    mean_gamma_m = sp.integrate(M*(gamma-1), (x, 0, 2*sp.pi))/(2*sp.pi)
    assert mean_gamma_n == eps/2 and mean_gamma_m == 0
    int_md_slope = sp.integrate(M*slope, (x, 0, 2*sp.pi))
    assert int_md_slope == -42*sp.pi
    b = -sp.Rational(2, 3)
    c0 = sp.Rational(35, 2)
    mixed = sp.simplify(-b/(4*c0)*sp.Rational(1, 2)*int_md_slope)
    assert mixed == -sp.pi/5
    print("Canonical H86/H87 flow, lapse derivative cancellation: passed")
    print("Exactly constrained mixed Fourier coefficient: -pi/5")


if __name__ == "__main__":
    canonical()
    mixed_fourier()
