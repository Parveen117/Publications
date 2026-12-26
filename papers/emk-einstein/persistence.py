"""EFE-16C. Exact local identities and controls for the future seam theorem."""
from collections import Counter
import sympy as s


def run():
    counts = Counter()

    def check(group, value):
        if not value:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    def zero(group, value):
        check(group, s.cancel(value) == 0)

    t, T, K = s.symbols("t T K", positive=True)
    z, v, q, a, b = s.symbols("z v q a b", real=True)
    d = 1-v**2
    # Obtain the acceleration from the base conformal metric on a zero track.
    lt, lz = t*(1+v**2)*q**2, -2*t*v*q**2
    acc = -d*(lz+v*(lt-1/t))/4
    zero("geodesic", 4*acc-v*d*(1/t+t*d*q**2))
    zero("geodesic", s.diff(s.log(v**2/d), v)*acc-(1/t+t*d*q**2)/2)
    zero("geodesic", acc.subs(v, 0))
    zero("reflection", acc.subs(v, -v)+acc)
    # Homogeneous zero field admits genuine motion.
    u = s.sqrt(K*s.sqrt(t)/(1+K*s.sqrt(t)))
    for sign in (1, -1):
        zero("homogeneous", sign*u.diff(t)-acc.subs({v: sign*u, q: 0}))
    zero("homogeneous", u**2/(1-u**2)-K*s.sqrt(t))

    V = s.Function("V")(t, z)
    wave = lambda h: h.diff(t, 2)+h.diff(t)/t-h.diff(z, 2)
    residual = V.diff(t, 2)-V.diff(z, 2)+V/(4*t**2)
    field = a+b*s.log(t)+V/s.sqrt(t)
    zero("mean", wave(a+b*s.log(t)))
    zero("rescale", s.sqrt(t)*wave(field)-residual)
    local_energy = (V.diff(t)**2+V.diff(z)**2+V**2/(4*t**2))/2
    flux = V.diff(t)*V.diff(z)
    zero("energy", local_energy.diff(t)-flux.diff(z)+V**2/(4*t**3)-V.diff(t)*residual)
    # The extra terms in t s_t s_z integrate to zero on the circle.
    potential = b*V/s.sqrt(t)-V**2/(4*t)
    zero("momentum", t*field.diff(t)*field.diff(z)-flux-potential.diff(z))
    zero("momentum", s.diff(flux, t)
         -s.diff(local_energy-V**2/(4*t**2), z)-V.diff(z)*residual)
    zero("energy", s.integrate(1/(2*t**3), (t, T, s.oo))-1/(4*T**2))
    zero("tail", s.integrate(1/(4*t**2), (t, T, s.oo))-1/(4*T))
    zero("tail", s.integrate(1/(4*t**2), (t, T, T+s.pi))-s.pi/(4*T*(T+s.pi)))

    # Classical free-wave identities and the stationary reflection inverse.
    F, B = s.Function("F"), s.Function("B")
    U = F(z-t)+B(z+t)
    zero("free", U.diff(t, 2)-U.diff(z, 2))
    zero("free", U.diff(t)*U.diff(z)-B(z+t).diff(z)**2+F(z-t).diff(z)**2)
    zero("free", (U.diff(z)-U.diff(t))/2-F(z-t).diff(z))
    zero("free", (U.diff(z)+U.diff(t))/2-B(z+t).diff(z))
    center = s.Symbol("z0", real=True)
    odd = F(z-t)-F(2*center-z-t)
    zero("reflection", odd.subs(z, center))
    zero("reflection", odd+odd.subs(z, 2*center-z))
    zero("reflection", odd.diff(t).subs(z, center))

    # An exact stationary seam, even across zeros of the Fourier amplitude.
    j0, j1 = s.besselj(0, t), s.besselj(1, t)
    field = j0*s.sin(z)
    lam = t**2*(j0**2+j1**2)/2-t*j0*j1*s.sin(z)**2
    def bessel_zero(value):
        zero("odd_solution", s.expand_func(value).expand().subs(s.cos(z)**2, 1-s.sin(z)**2))
    bessel_zero(wave(field))
    bessel_zero(lam.diff(z)-2*t*field.diff(t)*field.diff(z))
    bessel_zero(lam.diff(t)-t*(field.diff(t)**2+field.diff(z)**2))
    for center in (0, s.pi):
        zero("odd_solution", field.subs(z, center))
        zero("odd_solution", lam.diff(z).subs(z, center))

    # Finite T=16 test. Replace pi by the strict upper bound 4 in positive terms.
    norm2 = s.integrate(s.cos(z)**2, (z, 0, 2*s.pi))
    check("finite", norm2 == s.pi)
    M2 = (norm2+s.integrate(s.sin(z)**2, (z, 0, 2*s.pi))/(4*T**2)).subs(T, 16)
    zero("finite", M2-s.pi*(1+s.Rational(1, 1024)))
    check("finite", M2.subs(s.pi, 4) < 9 and 2*4 < 9)
    zero("finite", norm2.subs(s.pi, 4)/4-1)
    zero("finite", (s.sin(z)/2).subs(z, s.pi/2)-(s.sin(z)/2).subs(z, 3*s.pi/2)-1)
    lag = s.Rational(1, 64)
    tail_upper = s.Rational(3*3*4, 4*16*16)
    bound = s.Rational(1, 2)-s.sqrt(lag)-tail_upper
    check("finite", bound == s.Rational(87, 256) and bound > s.Rational(1, 3))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "finite_scaled_deviation_strict_lower_bound": str(bound),
            "max_phase_lag": str(lag),
            "scope": "Identities and controls. The energy and persistence proofs are analytic."}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
