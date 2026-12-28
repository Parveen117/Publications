"""Independent floating-point check via the metric lift and Maxwell graph.

This does not bound integration error. The integer interval code in enclose.py
is responsible for that. This solver never evolves E, A or the reduced B ODE.
"""
from mpmath import mp


def direct(nu, e0):
    # Columns of b are normalized to b_tilde = nu sqrt(2) b.
    # f = sqrt(r) J C^(-T) b_tilde. det C = r is checked separately.
    if not nu:
        raise ValueError("nonzero graph required")
    weights = [(1 + e0)/2, (1 - e0)/2]

    def rhs(r, z):
        u, v, a, b, c, d, j, k, l, m, _ = z
        det = a*d-b*c
        scale = mp.sqrt(r)/det
        s11, s12, s22 = [r*t/det**2 for t in
                         (b*b+d*d, -a*b-c*d, a*a+c*c)]
        db = []
        du = dv = intensity = 0
        for weight, y, w in zip(weights, (j, l), (k, m), strict=True):
            x1, x2 = scale*(b*y-a*w), scale*(d*y-c*w)
            intensity += weight*(x1*x1 + x2*x2)
            du -= weight*(x1*x1 - x2*x2)/2
            dv -= weight*x1*x2
            db.extend((-nu*(s12*y+s22*w), nu*(s11*y+s12*w)))
        return [du, dv, ((1+u)*a+v*c)/(2*r), ((1+u)*b+v*d)/(2*r),
                (v*a+(1-u)*c)/(2*r), (v*b+(1-u)*d)/(2*r), *db,
                (intensity+(u*u+v*v-1)/r)/4]

    initial = [0, 0, 1, 0, 0, 1, 0, -1, 1, 0, 0]
    return mp.odefun(rhs, mp.mpf(1), list(map(mp.mpf, initial)),
                     tol=mp.mpf("1e-35"), degree=30)


if __name__ == "__main__":
    from enclose import trajectory, Q
    mp.dps = 55
    for nu in (1, -2):
        for e0 in (Q(1), Q(4, 5), Q(0)):
            f = direct(nu, mp.mpf(e0.numerator)/e0.denominator)
            r = 1 + Q(1, 2*abs(nu))
            state = f(mp.mpf(r.numerator)/r.denominator)
            _, _, a, b, c, d, *_ = state
            if abs((a*d-b*c) - mp.mpf(r.numerator)/r.denominator) > mp.mpf("1e-31"):
                raise ArithmeticError("area drift")
            y = trajectory(nu, e0, r)[-1][-1]
            lo, hi = map(mp.mpf, y.decimals(22))
            if not lo <= state[-1] <= hi:
                raise ArithmeticError("Maxwell lift outside printed interval")
            print(nu, e0, "log circumference ratio", mp.nstr(state[-1], 30))
