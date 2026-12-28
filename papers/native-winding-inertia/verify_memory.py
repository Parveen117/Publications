"""H270. Exact reduced inverse, mirror counterexample and intermediate bit."""
from fractions import Fraction as Q

import sympy as s
from certificate import replay, zero, require, rejects


def flow():
    u, a, p, z, lam, v = s.symbols("u a p z lam v", real=True)
    # a denotes r times the source A_s here.
    for sign in (1, -1):
        Z = 1+sign*p
        D = a+p*p
        def du(expr):
            return s.diff(expr, a)*Z*a-s.diff(expr, p)*sign*a/2
        zero(du(a+Z*Z), "first integral")
        zero(du(Z)+a/2, "Riccati")
        zero(du(D)-a, "response derivative")
        zero(a+Z*Z+1-2*Z-D, "local reading")
        zero(D-2*v*p+v*v-a-(p-v)**2, "excess integrand")
        zero(1+D+2*sign*v-(1+sign*v)**2-D+v*v, "mean parameter")
    G = s.cosh(lam*u/2)-z/lam*s.sinh(lam*u/2)
    zero(G.diff(u, 2)-lam*lam*G/4, "linearization")
    W = -2*G.diff(u)/G
    zero(W.diff(u)-(W*W-lam*lam)/2, "integrated slope")
    zero(4*(-lam**2/4-G.diff(u)/G)+lam**2-2*W, "inverse scale")


def endpoint_algebra():
    x, y, lam = s.symbols("x y lam", positive=True)
    c, b = (x+1/x)/2, (x-1/x)/2
    left = lam*(c-1/y)/b
    right = lam*(y-c)/b
    zero(c-left*b/lam-1/y, "target exponential")
    zero((left*c-lam*b)/(c-left*b/lam)-right, "final slope")
    zero((right*c+lam*b)/(c+right*b/lam)-left, "reverse transport")
    zero((lam*lam-left*left)*y**2-(lam*lam-right*right), "source transport")


def branch(q, n, sign, lam, z):
    """h=n log(q). The selected examples have integral exponential powers."""
    if sign not in (-1, 1) or not q > 1 or lam <= abs(z):
        raise ValueError("not a positive-source branch")

    def power(exponent):
        if exponent.denominator != 1:
            raise ValueError("rational test grid requires integer exponents")
        return q**int(exponent)

    x = power(n*lam/2)
    y = power(n*z/2)
    c, b = (x+1/x)/2, (x-1/x)/2
    left, right = lam*(c-1/y)/b, lam*(y-c)/b
    require(abs(left) < lam and abs(right) < lam, "positive energy")
    full = c-left*b/lam
    half_squared = (1+full)**2/(2*(1+c))
    require(full == 1/y and half_squared > 0, "endpoint")
    # X_mid^2/(X_A X_B) = (G_full/G_half^2)^(2 sigma).
    bit_ratio = (full/half_squared)**(2*sign)
    require(sign*(bit_ratio-1) > 0, "interior comparison")
    next_factor = c-right*b/lam
    pB = sign*(right-1)
    return {"pB": pB, "tide": 1-pB**2, "bit_ratio": bit_ratio,
            "shape_ratio": (full**(-2)/q**n)**sign,
            "mass_AB_fourth": power(-n*lam*lam)/full**4,
            "mass_BC_fourth": power(-n*lam*lam)/next_factor**4}


def mirror_pair():
    return [branch(Q(5, 4), 4, sign, Q(4+sign, 2), Q(1+sign))
            for sign in (1, -1)]


def opposite():
    a, b = mirror_pair()
    for row in (a, b):
        require(row["shape_ratio"] == Q(5, 4)**4, "same initial and final shape")
        require(row["mass_AB_fourth"] == Q(5, 4)**(-9), "same mass record")
    require(a["pB"] == Q(6619897, 17434098) and b["pB"] == Q(187, 126),
            "endpoint slopes")
    require(a["tide"] > 0 > b["tide"], "opposite signs")
    for row, tide, mass in ((a, 85582, 26430), (b, -120263, 41312)):
        require(abs(row["tide"]-Q(tide, 100000)) < Q(1, 200000), "tidal rounding")
        require(Q(2*mass-1, 200000)**4 < row["mass_BC_fourth"]
                < Q(2*mass+1, 200000)**4, "next inertia rounding")


def grid():
    count = 0
    for i in range(1, 17):
        for j in range(1, 17):
            plus, minus = Q(i, 2), Q(j, 2)
            v = (plus**2-minus**2)/4
            d = (plus**2+minus**2)/2-1
            if d <= v*v:
                continue
            for q in (Q(65, 64), Q(9, 8), Q(5, 4)):
                a = branch(q, 32, 1, plus, 1+v)
                b = branch(q, 32, -1, minus, 1-v)
                require(a["shape_ratio"] == b["shape_ratio"] == q**int(32*v),
                        "same shapes")
                require(a["mass_AB_fourth"] == b["mass_AB_fourth"] == q**int(32*(1-d)),
                        "same inertia")
                require(a["pB"] < v < b["pB"], "two distinct slopes")
                count += 1
    require(count > 0, "empty grid")
    return count


def decision(deviation, error):
    if error < 0:
        raise ValueError("error must be nonnegative")
    if abs(deviation) <= 2*error:
        return None
    return 1 if deviation > 0 else -1


def resolution():
    for sign in (-1, 1):
        require(decision(sign*Q(1, 10), Q(1, 20)) is None, "closed uncertainty")
        require(decision(sign*Q(1, 10), Q(1, 21)) == sign, "resolved sign")
    require(decision(0, 0) is None, "vacuum bit")


def controls():
    a, b = mirror_pair()
    return [
        rejects(lambda: branch(Q(5, 4), 4, 1, Q(1), Q(2)), ValueError, "negative excess"),
        rejects(lambda: branch(Q(5, 4), 4, 1, Q(2), Q(2)), ValueError, "vacuum split"),
        rejects(lambda: decision(0, -1), ValueError, "negative uncertainty"),
        rejects(lambda: require(a["pB"] == 1, "slope"), ArithmeticError, "mean is local"),
        rejects(lambda: require(a["tide"]*b["tide"] >= 0, "sign"),
                ArithmeticError, "endpoints determine sign"),
        rejects(lambda: require(a["mass_BC_fourth"] == b["mass_BC_fourth"], "continuation"),
                ArithmeticError, "endpoints determine next ratio"),
    ]


def samples():
    return {"rational_pairs": grid(), "mirror": [
        {key: str(value) for key, value in row.items()} for row in mirror_pair()]}


if __name__ == "__main__":
    replay("H270", ("H267.md", "H270.md", "verify_memory.py", "winding.tex"),
           (flow, endpoint_algebra, opposite, grid, resolution), controls, samples)
