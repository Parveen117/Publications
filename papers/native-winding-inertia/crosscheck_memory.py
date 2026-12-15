"""Independent floating-point cross-check. Optional SciPy, outside exact replay."""
from math import log, exp, sqrt, cosh, sinh

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root


def integrate(initial, end, rhs):
    sol = solve_ivp(rhs, [1, end], initial, method="DOP853", dense_output=True,
                    rtol=5e-14, atol=1e-15, max_step=(end-1)/32)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.sol


def coherent():
    # Original H259 amplitude equations in area, independent of reduced Riccati flow.
    def rhs(r, state):
        p, f, s, m = state
        return [-f*f/2, p*f.conjugate()/(2*r), p/r,
                -(abs(f)**2+(abs(p)**2-1)/r)/4]

    q, h = 5/4, 4*log(5/4)
    for sign, expected_p, expected_m in ((1, 6619897/17434098, 0.26430),
                                         (-1, 187/126, 0.41312)):
        lam = (4+sign)/2
        Z = lam*(cosh(lam*h/2)-exp(-(1+sign)*h/2))/sinh(lam*h/2)
        f = sqrt(lam**2-Z**2)*(1 if sign == 1 else 1j)
        path = integrate(np.array([sign*(Z-1), f, -h, 0], complex), q**8, rhs)
        p, _, s, log_m = path(q**4).real
        ratio = exp(path(q**8)[3].real-log_m)
        deviation = path(q**2)[2].real+h/2
        error = max(abs(s), abs(p-expected_p), abs(log_m+9*h/16))
        if error >= 2e-11 or abs(ratio-expected_m) > 5e-6 or sign*deviation <= 0:
            raise ArithmeticError("coherent comparison")
        print(f"coherent {sign:+}: endpoint error {error:.3g}, "
              f"tide {1-p*p:+.9f}, next ratio {ratio:.9f}")


def mixed(h, E):
    def rhs(r, state):
        p, A, field, s, m = state
        return [-field/2, p*field/r, p*A/r, p/r, -(A+(p*p-1)/r)/4]

    v = 1+h/4

    def run(x):
        return integrate([x[0], x[1], E, -v*h, 0], exp(1.5*h), rhs)

    def residual(x):
        _, _, _, s, m = run(x)(exp(h))
        return [s/h, 1-4*m/h-3]

    result = root(residual, [1, 2], tol=1e-11)
    if np.linalg.norm(residual(result.x)) > 1e-10 or result.x[1] <= abs(E):
        raise ArithmeticError("endpoint match")
    path = run(result.x)
    p, _, _, _, _ = path(exp(h))
    midpoint = path(exp(h/2))[3]+v*h/2
    if midpoint <= 0 or (1-p*p)*(E-1) <= 0:
        raise ArithmeticError("mixed sign")
    return midpoint/h**2, (1-p*p)/h, result.x


if __name__ == "__main__":
    coherent()
    for h in (2*log(34/33), 1/32, 1/64, 1/128):
        for E in (0.5, 1.5):
            mid, tide, start = mixed(h, E)
            print(f"p0={start[0]:.15f} A0={start[1]:.15f} h={h}, E={E}, midpoint/h^2={mid:.8f}, tide/h={tide:+.8f}")
