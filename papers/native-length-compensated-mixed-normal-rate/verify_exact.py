"""Exact proper-length mean response and mixed all-smear controls.

Run with Python 3.12 and SymPy. H171/verify_exact.py separately
derives the underlying ADM–Maxwell canonical normal jets.
"""

import sympy as sp


def main():
    x = sp.symbols("x", real=True)
    eps, u, v, w = sp.symbols("eps u v w", real=True)
    g = sp.Integer(1)
    P = sp.Integer(3)
    b = -sp.Rational(2, 3)
    d0 = 2*P**2
    c0 = d0-g**2/2
    gamma = g+eps*sp.cos(3*x)
    d = d0+u*sp.cos(2*x)+v*sp.sin(4*x)+w*sp.cos(5*x)
    delta = d-d0

    def integral(f):
        return sp.integrate(sp.expand_trig(sp.expand(f)), (x, 0, 2*sp.pi))

    def mean(f):
        return integral(f)/(2*sp.pi)

    def L(f):
        return (sp.diff(f, x, 2)+f-mean(f))/2

    def delta_z(f):
        # Directly differentiate Q/L with Q=∫sqrt(A)q and
        # L=∫sqrt(A) at A=1, q=gamma, mean(q)=g.
        da = f*gamma
        dq = 2*sp.diff(f, x, 2)+f*(d-gamma**2/2)
        dbar_q = mean(dq+gamma*da/2)-g*mean(da)/2
        dlength = mean(da)/2
        return sp.simplify(dbar_q+g*dlength)

    pairs = (
        (sp.cos(3*x), sp.cos(2*x)),
        (sp.Integer(1), sp.cos(2*x)),
        (sp.cos(x), sp.cos(5*x)),
        (1+sp.sin(x), sp.cos(2*x)+sp.sin(4*x)),
    )
    for n, m in pairs:
        assert sp.simplify(delta_z(n)-mean(n*d)) == 0
        assert sp.simplify(delta_z(m)-mean(m*d)) == 0
        w2 = n*sp.diff(m, x, 2)-m*sp.diff(n, x, 2)
        old = -b*integral(delta*(n*L(m)-m*L(n)))
        local = b*integral(delta*w2)/2
        # Ordered bracket from global j'=-b/(2*d0).
        global_term = b/(2*d0)*(
            delta_z(n)*integral(m*delta)
            -delta_z(m)*integral(n*delta))
        assert sp.simplify(old+local+global_term) == 0, (n, m)

    # H171 exact mixed jet. The H165 coefficient is -pi/5.
    n, m = pairs[0]
    h165_global = b/(2*c0)*(
        (c0*mean(n)+mean(n*delta)-g*mean(n*(gamma-g))/2)
        *integral(m*delta)
        -(c0*mean(m)+mean(m*delta)-g*mean(m*(gamma-g))/2)
        *integral(n*delta))
    h173_global = b/(2*d0)*(
        delta_z(n)*integral(m*delta)
        -delta_z(m)*integral(n*delta))
    mixed_u = sp.simplify(sp.diff(h165_global-h173_global, eps, u))
    # In H171 d_eta|0=-42 cos(2x): substitute u=-42 eta.
    assert sp.simplify(mixed_u*(-42)+sp.pi/5) == 0
    print("Length-compensated mean response and four mixed smear pairs: passed")
    print("H171 mixed residual -pi/5 is exactly removed")


if __name__ == "__main__":
    main()
