"""Exact full H2 finite-mode bracket check for the H74 nested-band fixture.

Uses pinned SymPy 1.14.0 in CI; k and kappa remain symbolic.
"""
import sympy as sp

k, kap = sp.symbols("k kap", positive=True, real=True)
I = sp.I
names = ("u", "t", "p", "r")


def add(*polys):
    out = {}
    for poly in polys:
        for n, value in poly.items():
            out[n] = out.get(n, 0) + value
    return out


def mul(*polys):
    out = {0: 1}
    for poly in polys:
        nxt = {}
        for n, value in out.items():
            for m, other in poly.items():
                nxt[n + m] = nxt.get(n + m, 0) + value * other
        out = nxt
    return out


def der(poly):
    return {n: I * n * k * value for n, value in poly.items()}


def bracket_at_fixture(J):
    # Unnormalized real Fourier modes: f_n = f_cn cos(nkx)+f_sn sin(nkx).
    coords = {name: {"0": sp.Symbol(name + "0", real=True)} for name in names}
    for name in names:
        for n in range(1, J + 1):
            for typ in ("c", "s"):
                coords[name][f"{typ}{n}"] = sp.Symbol(f"{name}{typ}{n}", real=True)

    def wave(name):
        out = {0: coords[name]["0"]}
        for n in range(1, J + 1):
            c, s = coords[name][f"c{n}"], coords[name][f"s{n}"]
            out[n], out[-n] = (c - I * s) / 2, (c + I * s) / 2
        return out

    u, t, p, r = [wave(name) for name in names]
    N = {1: sp.Rational(1, 2), -1: sp.Rational(1, 2)}
    M = {1: -I / 2, -1: I / 2}

    def h2(lapse):
        kinetic = add(mul(p, p), {n: -4 * x for n, x in mul(p, r).items()})
        return sp.expand(
            kap * mul(lapse, kinetic).get(0, 0)
            + mul(der(lapse), u, der(t)).get(0, 0) / (2 * kap)
            - mul(lapse, der(t), der(t)).get(0, 0) / (4 * kap)
        )

    hn, hm = h2(N), h2(M)
    pb = 0
    for n in range(J + 1):
        for typ in (("0",) if n == 0 else ("c", "s")):
            idx = typ if n == 0 else f"{typ}{n}"
            ua, ta, pa, ra = [coords[name][idx] for name in names]
            # Theta = <P du + 2R dt>. Cos/sin average 1/2.
            u_factor = 1 if n == 0 else 2
            t_factor = sp.Rational(1, 2) if n == 0 else 1
            pb += u_factor * (sp.diff(hn, ua) * sp.diff(hm, pa)
                              - sp.diff(hn, pa) * sp.diff(hm, ua))
            pb += t_factor * (sp.diff(hn, ta) * sp.diff(hm, ra)
                              - sp.diff(hn, ra) * sp.diff(hm, ta))

    a, b = sp.symbols("a b", real=True)
    selected = {x: 0 for block in coords.values() for x in block.values()}
    selected[coords["u"]["c1"]] = a
    selected[coords["p"]["c1"]] = b
    for name in names:
        for typ in ("c2", "s2"):
            selected.pop(coords[name][typ])
    return sp.expand(pb).subs(selected), coords


if __name__ == "__main__":
    b2, q = bracket_at_fixture(2)
    b3, _ = bracket_at_fixture(3)
    uc, us = q["u"]["c2"], q["u"]["s2"]
    tc, ts = q["t"]["c2"], q["t"]["s2"]
    pc, ps = q["p"]["c2"], q["p"]["s2"]
    rc, rs = q["r"]["c2"], q["r"]["s2"]
    B = ps * uc - pc * us
    C = rc * ts - rs * tc
    A = ps * tc - pc * ts
    expected_2 = k**2 * (A + B / 4 + C)
    expected_3 = k**2 * (B + 2 * C)
    assert sp.simplify(b2 - expected_2) == 0
    assert sp.simplify(b3 - expected_3) == 0
    top_control = {q["u"][typ]: 0 for typ in ("c2", "s2")}
    top_control.update({q["t"]["s2"]: 0, q["p"]["c2"]: 0})
    top_control.update({q["r"][typ]: 0 for typ in ("c2", "s2")})
    assert sp.simplify(b2.subs(top_control) - k**2 * tc * ps) == 0
    assert sp.simplify(b3.subs(top_control)) == 0
    print("PASS_EXACT_H2_NESTED_BAND: J2=k^2*t_c*p_s; J3=0 at top control")
