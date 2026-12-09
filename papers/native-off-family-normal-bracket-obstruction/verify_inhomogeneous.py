"""Exact H157 inhomogeneous transverse metric check. Run with Python and SymPy."""

import sympy as sp


def main():
    kappa, b_metric, a_metric, p_star = sp.symbols("k B A P_star", positive=True)
    g = sp.symbols("g", nonzero=True, real=True)
    pi, transverse_momentum, energy = sp.symbols("Pi R E", real=True)
    ax, axx, bx, bxx, bxxx = sp.symbols("A_x A_xx B_x B_xx B_xxx", real=True)
    lapse, nx, nxx = sp.symbols("N N_x N_xx", real=True)

    def dx(expr):
        jets = ((a_metric, ax), (ax, axx), (b_metric, bx), (bx, bxx),
                (bxx, bxxx), (lapse, nx), (nx, nxx))
        return sum(sp.diff(expr, var) * next_var for var, next_var in jets)

    # Vary H86.5 + H87.3 before imposing any datum; E = e²π_em²/2
    # stays fixed in the metric variation and is substituted afterwards.
    kinetic = kappa * (
        a_metric**sp.Rational(3, 2) * pi**2 / b_metric
        - 4 * sp.sqrt(a_metric) * pi * transverse_momentum
    )
    curvature = (
        bxx / sp.sqrt(a_metric) - bx**2 / (4 * sp.sqrt(a_metric) * b_metric)
        - ax * bx / (2 * a_metric**sp.Rational(3, 2))
    ) / kappa
    hn = lapse * (kinetic + curvature + energy / sp.sqrt(a_metric))
    flow_a = hn.diff(pi)
    flow_b = hn.diff(transverse_momentum) / 2
    flow_pi = -hn.diff(a_metric) + dx(hn.diff(ax))
    flow_r = (-hn.diff(b_metric) + dx(hn.diff(bx)) - dx(dx(hn.diff(bxx)))) / 2
    gamma = kinetic.diff(pi)
    normal_flow = {a_metric: flow_a, b_metric: flow_b, pi: flow_pi,
                   transverse_momentum: flow_r}
    flow_q = sum((gamma / a_metric).diff(var) * rate for var, rate in normal_flow.items())

    r_data = (2 * pi / b_metric - g / kappa) / 4
    e_data = pi * (kappa * pi / b_metric - g) - bxx / kappa + bx**2 / (4 * kappa * b_metric)
    datum = {a_metric: 1, ax: 0, axx: 0, transverse_momentum: r_data, energy: e_data}
    assert sp.simplify(hn.subs(datum)) == 0
    assert sp.simplify(gamma.subs(datum) - g) == 0
    expected_flow = 2 * nxx + lapse * (
        2 * kappa**2 * pi**2 / b_metric**2 - bx**2 / (2 * b_metric**2) - g**2 / 2
    )
    assert sp.simplify(flow_q.subs(datum) - expected_flow) == 0
    assert sp.simplify(flow_pi.subs(datum) + lapse * g * pi
                       + (nx * bx + lapse * bxx) / (2 * kappa)) == 0

    c = p_star + g / (2 * kappa)
    pi_data = c * sp.sqrt(b_metric) - g * b_metric / (2 * kappa)
    assert sp.simplify(pi_data.diff(b_metric) - r_data.subs(pi, pi_data)) == 0
    # D = 2(R B' − Π') thus vanishes pointwise for this complete profile.
    # q = Γ = g and A = 1 also imply S = W₁ = T₃ = G = J = 0 pointwise.

    x, eta = sp.symbols("x eta", real=True)
    cos2 = sp.cos(2 * x)
    scale = 1 + eta * cos2
    ratio = c / scale - g / (2 * kappa)  # Π/B
    value = 2 * kappa**2 * ratio**2 - 2 * scale.diff(x)**2 / scale**2
    # At Γ=g, CΓ[N]=bL[N] and CA[N]=−(1+bg)L[N]. For the ordered
    # pair (1,cos2x), L[1]=0, bL[cos2x]=cos2x/g and ∫CA[cos2x]=0.
    mixed = sp.integrate((-cos2 * value / g).diff(eta).subs(eta, 0), (x, 0, 2 * sp.pi))
    assert sp.simplify(mixed - 4 * sp.pi * kappa**2 * p_star * c / g) == 0
    example = {kappa: 1, g: 1, p_star: 3}
    assert mixed.subs(example) == 42 * sp.pi

    # Independently integrate the coefficient at a finite nonzero η.
    # ⟨(1+ηcos2x)^−1⟩ = 1/sqrt(1−η²) for |η|<1; its derivative and
    # the identity cos2x/scale=(1−1/scale)/η give both required moments.
    root = sp.sqrt(1 - eta**2)
    inverse = 1 / root
    i1 = (1 - inverse) / eta
    i2 = -inverse.diff(eta)
    v2 = 2 * kappa**2 * c**2 + 8 * (1 - eta**2)
    v1 = -2 * kappa * g * c - 16
    v0 = g**2 / 2 + 8
    assert sp.trigsimp(value - (v2 / scale**2 + v1 / scale + v0)) == 0
    first_over_pi = -2 * (v2 * i2 + v1 * i1) / g
    assert sp.simplify(sp.limit(first_over_pi / eta, eta, 0) - mixed / sp.pi) == 0
    eta_value = sp.Rational(40, 401)
    finite = sp.factor(first_over_pi.subs(example).subs(eta, eta_value))
    assert finite == sp.Rational(55148473, 12963510)

    # Convert E to a polynomial in y=cos2x for this finite example;
    # its constant coefficient bounds the absolute sum of the rest.
    y = sp.symbols("y", real=True)
    scale_y = 1 + eta_value * y
    e_finite = ((sp.Rational(7, 2) - scale_y / 2) * (sp.Rational(7, 2) - 3 * scale_y / 2)
                + 8 * eta_value * scale_y * y - 4 * eta_value**2 * (1 - y**2))
    e_from_adm = e_data.subs(example).subs({
        b_metric: scale_y**2,
        pi: sp.Rational(7, 2) * scale_y - scale_y**2 / 2,
        bx**2: 16 * eta_value**2 * scale_y**2 * (1 - y**2),
        bxx: 8 * eta_value**2 * (1 - y**2) - 8 * eta_value * scale_y * y,
    }, simultaneous=True)
    assert sp.simplify(e_from_adm - e_finite) == 0
    poly = sp.Poly(e_finite, y)
    assert poly.nth(0) > sum(abs(poly.nth(i)) for i in range(1, poly.degree() + 1))
    print("Canonical flow and constraints passed. Mixed derivative = 42π.")
    print(f"At η=40/401 the order-a coefficient is ({finite})π, with positive electric energy.")


if __name__ == "__main__":
    main()
