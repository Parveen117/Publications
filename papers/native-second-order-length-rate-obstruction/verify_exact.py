"""Exact H177 canonical-gradient and Fourier bracket replay.

Python 3.12 + SymPy. Laurent coefficient extraction makes circle
integrals exact. H157's published independent verifier supplies
the already closed unmodified second-order baseline.
"""

import sympy as s

z = s.symbols("z")
eps, g, kappa, P = s.symbols("eps g kappa P", real=True, nonzero=True)
b = -s.Rational(2, 3)/g
d0 = 2*kappa**2*P**2


def derivative(f):
    return s.expand(s.I*z*s.diff(f, z))


def mean(f):
    return s.expand(f).coeff(z, 0)


def integral(f):
    return 2*s.pi*mean(f)


def mode(m):
    return (z**m+z**(-m))/2


def L(f):
    return s.expand((derivative(derivative(f))+f-mean(f))/2)


gamma = g+eps*mode(2)
F = (gamma-g)**3/(24*g)
Fp = (gamma-g)**2/(8*g)


def Bstar(N):
    return s.expand(
        -gamma*derivative(derivative(N))/2
        +derivative(gamma)*derivative(N)/4
        +derivative(derivative(gamma))*N/4
        +gamma*mean(N)/4+3*g*mean(N)/4
        -g*N/2-mean(N*gamma)/2
    )


def C_A(N):
    return s.expand(-L(N)+b*Bstar(N)
                    +N*(F/2-gamma*Fp-b*L(gamma)/2))


def C_G(N):
    return s.expand(b*L(N)+N*Fp)


def new_gradient(N):
    local = b*N*(gamma-g)/4
    return {
        "A": s.expand(local*d0),
        "B": s.expand(local*(-2*d0)),
        "Pi": s.expand(local*(4*kappa**2*P)),
        "R": s.Integer(0),
    }


def canonical_cross(N, M):
    def one(n, m):
        gg = new_gradient(m)
        CA = C_A(n)+(2*kappa*P+gamma/2)*C_G(n)
        CB = -2*kappa*P*C_G(n)
        CP = 2*kappa*C_G(n)
        CR = -4*kappa*C_G(n)
        return integral(CA*gg["Pi"]-CP*gg["A"]
                        +(CB*gg["R"]-CR*gg["B"])/2)
    return s.factor(one(N, M)-one(M, N))


def compact_cross(N, M):
    return s.factor(b*kappa**2*P*integral(
        (gamma-g)*(
            M*(C_A(N)+(gamma/2-kappa*P)*C_G(N))
            -N*(C_A(M)+(gamma/2-kappa*P)*C_G(M))
        )
    ))


def main():
    # Directly differentiate the scalar d at the marked flat datum.
    A, B, Pi, Bx = s.symbols("A B Pi Bx", real=True, positive=True)
    d = 2*kappa**2*A*Pi**2/B**2-Bx**2/(2*A*B**2)
    datum = {A: 1, B: 1, Pi: P, Bx: 0}
    assert s.simplify(d.subs(datum)-d0) == 0
    assert s.simplify(d.diff(A).subs(datum)-d0) == 0
    assert s.simplify(d.diff(B).subs(datum)+2*d0) == 0
    assert s.simplify(d.diff(Pi).subs(datum)-4*kappa**2*P) == 0
    assert d.diff(Bx).subs(datum) == 0

    pairs = ((mode(1), mode(3)), (mode(3), mode(5)),
             (s.Integer(1), mode(2)), (mode(2), mode(4)))
    for n, m in pairs:
        assert s.simplify(canonical_cross(n, m)-compact_cross(n, m)) == 0
    n, m = pairs[0]
    expected = s.pi*kappa**2*P*eps*(-8*kappa*P-3*eps+8*g)/(9*g**2)
    assert s.simplify(canonical_cross(n, m)-expected) == 0
    expected2 = 16*s.pi*kappa**2*P*eps*(g-kappa*P)/(9*g**2)
    assert s.simplify(canonical_cross(*pairs[1])-expected2) == 0
    assert s.simplify(expected.subs({
        g: 1, kappa: 1, P: 3, eps: s.Rational(1, 10)
    })+s.Rational(163, 300)*s.pi) == 0

    # E_a-E_0=-a C0 shifts delta_N Pi by -a N C0/2.
    # Hence delta_N d changes by -2 a k² P N C0, a
    # multiplication operator whose antisymmetric lapse curl is zero.
    N, M, C0 = s.symbols("N M C0", commutative=True)
    delta_d_n = -2*kappa**2*P*N*C0
    delta_d_m = -2*kappa**2*P*M*C0
    assert s.simplify(M*delta_d_n-N*delta_d_m) == 0
    print("Canonical gradient and four Fourier cross pairs: passed")
    print("Electric-adjusted order-a² witness: -163*pi/300")


if __name__ == "__main__":
    main()
