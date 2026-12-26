"""Exact Kerr and Kerr-Newman identities in a rational Boyer-Lindquist chart."""
from collections import Counter
from functools import cache
from itertools import combinations, product

from sympy.polys.domains import QQ
from sympy.polys.fields import field


def run():
    """Return a deterministic record. All equality tests are field identities."""
    K, r, x, M, a, Q = field("r,x,M,a,Q", QQ)
    zero, one = K.zero, K.one
    I = range(4)  # t, r, x=cos(theta), phi
    counts = Counter()

    def check(group, assertion):
        if not assertion:
            raise ArithmeticError(f"Kerr {group} failed at index {counts[group]}")
        counts[group] += 1

    def matrix(entry):
        return [[entry(i, j) for j in I] for i in I]

    def d(i, f):
        if i in (0, 3) or not f:
            return zero
        return f.diff(r if i == 1 else x)

    def restrict(f, *params):
        return f.as_expr().subs({p.as_expr(): 0 for p in params})

    S, B, w = r*r + a*a*x*x, r*r + a*a, 1 - x*x
    H = 2*M*r - Q*Q
    D = B - H
    # Rows of the coframe before the diagonal square-root factors.
    e = [[one, zero, zero, -a*w], [zero, one, zero, zero],
         [zero, zero, one, zero], [-a, zero, zero, B]]
    weights = [-D/S, S/D, S/w, w/S]
    g = matrix(lambda i, j: sum(weights[b]*e[b][i]*e[b][j] for b in I))
    # Independent metric in expanded coordinate form.
    expanded = matrix(lambda i, j: zero)
    expanded[0][0] = -1 + H/S
    expanded[0][3] = expanded[3][0] = -a*w*H/S
    expanded[1][1] = S/D
    expanded[2][2] = S/w
    expanded[3][3] = w*(B + a*a*w*H/S)
    ig = matrix(lambda i, j: zero)
    ig[0][0] = -(B*B-a*a*D*w)/(S*D)
    ig[0][3] = ig[3][0] = -a*H/(S*D)
    ig[1][1], ig[2][2], ig[3][3] = D/S, w/S, (D-a*a*w)/(S*D*w)
    block = g[0][0]*g[3][3] - g[0][3]*g[3][0]
    check("volume", block*g[1][1]*g[2][2] == -S*S)
    for i, j in product(I, repeat=2):
        check("coframe_pairing", g[i][j] == expanded[i][j])
        check("inverse", sum(g[i][k]*ig[k][j] for k in I) == int(i == j))

    # Reverse extraction uses the fixed chart and orientation on the open set H != 0.
    spin = -g[0][3]/(w*(one+g[0][0]))
    recovered_H = (one+g[0][0])*(r*r + spin*spin*x*x)
    mass = recovered_H.diff(r)/2
    check("reverse", spin == a)
    check("reverse", mass == M)
    check("reverse", 2*mass*r-recovered_H == Q*Q)
    for i, j in product(I, repeat=2):
        parity = -1 if (i == 3) != (j == 3) else 1
        check("spin_reversal", (g[i][j].as_expr().subs(a.as_expr(), -a.as_expr())
              - parity*g[i][j].as_expr()).cancel() == 0)
        check("charge_reversal", (g[i][j].as_expr().subs(Q.as_expr(), -Q.as_expr())
              - g[i][j].as_expr()).cancel() == 0)

    @cache
    def gamma(i, j, k):
        return sum((ig[i][l]*(d(j, g[l][k]) + d(k, g[l][j]) - d(l, g[j][k]))
                    for l in I if ig[i][l]), zero)/2

    @cache
    def curvature(i, j, k, l):
        # Component of [D_k, D_l] on the descended tangent basis.
        return (d(k, gamma(i, l, j)) - d(l, gamma(i, k, j))
                + sum(gamma(i, k, m)*gamma(m, l, j)
                      - gamma(i, l, m)*gamma(m, k, j) for m in I))

    ric = matrix(lambda j, l: sum(curvature(i, j, i, l) for i in I))
    scalar = sum(ig[i][j]*ric[i][j] for i, j in product(I, repeat=2))
    check("trace", scalar == zero)
    check("charged_vacuum_rejection", ric[1][1] == -Q*Q/(S*D) and ric[1][1] != zero)
    check("nonflat_kerr", restrict(curvature(1, 2, 1, 2), Q, x) == -M.as_expr()/r.as_expr())
    for i, j in product(I, repeat=2):
        check("vacuum_ricci", restrict(ric[i][j], Q) == 0)
        for k, l in combinations(I, 2):
            check("flat_oblate", restrict(curvature(i, j, k, l), Q, M) == 0)

    # Second route via the noncoordinate frame dual to e. Its diagonal
    # metric is variable. Keeping those derivatives avoids square roots.
    P = [[B/S, zero, zero, a*w/S], [zero, one, zero, zero],
         [zero, zero, one, zero], [a/S, zero, zero, one/S]]
    for i, j in product(I, repeat=2):
        check("frame_inverse", sum(P[i][b]*e[b][j] for b in I) == int(i == j))

    @cache
    def bracket(b, c, f):
        return -sum(P[i][c]*P[j][f]*(d(i, e[b][j])-d(j, e[b][i]))
                    for i, j in product(I, repeat=2))

    def dh(c, b, f):
        if b != f:
            return zero
        return sum(P[i][c]*d(i, weights[b]) for i in I)

    @cache
    def koszul(b, c, f):
        # Upper index b, vector c, differentiating direction f.
        return (dh(f, c, b)+dh(c, f, b)-dh(b, f, c)
                - weights[f]*bracket(f, c, b) + weights[c]*bracket(c, b, f)
                + weights[b]*bracket(b, f, c))/(2*weights[b])

    @cache
    def omega(i, b, c):
        return sum(e[f][i]*koszul(b, c, f) for f in I)

    @cache
    def frame_curvature(b, c, i, j):
        return (d(i, omega(j, b, c))-d(j, omega(i, b, c))
                + sum(omega(i, b, f)*omega(j, f, c)
                      - omega(j, b, f)*omega(i, f, c) for f in I))

    for b, n in product(I, repeat=2):
        for i, j in combinations(I, 2):
            lhs = sum(frame_curvature(b, c, i, j)*e[c][n] for c in I)
            rhs = sum(e[b][k]*curvature(k, n, i, j) for k in I)
            check("frame_curvature_return", lhs == rhs)

    # Stationary Maxwell potential, field and stress in geometrized units.
    potential = [-Q*r*c/S for c in e[0]]
    F = matrix(lambda i, j: d(i, potential[j])-d(j, potential[i]))
    mixed = matrix(lambda i, j: sum(F[i][k]*ig[k][j] for k in I))
    raised = matrix(lambda i, j: sum(ig[i][k]*mixed[k][j] for k in I))
    square = sum(F[i][j]*raised[i][j] for i, j in product(I, repeat=2))
    for i, j, k in combinations(I, 3):
        check("maxwell_closed", d(i, F[j][k])+d(j, F[k][i])+d(k, F[i][j]) == zero)
    for j in I:
        check("maxwell_divergence", sum(d(i, S*raised[i][j]) for i in I) == zero)
    for i, j in product(I, repeat=2):
        check("field_reversal", (F[i][j].as_expr().subs(Q.as_expr(), -Q.as_expr())
              + F[i][j].as_expr()).cancel() == 0)
        rhs = 2*sum(mixed[i][k]*F[j][k] for k in I) - g[i][j]*square/2
        check("einstein_maxwell", ric[i][j]-g[i][j]*scalar/2 == rhs)

    # Independently specified Schwarzschild limit, including angular chart.
    rr, xx, mm = (p.as_expr() for p in (r, x, M))
    lapse = 1 - 2*mm/rr
    angular = 1-xx*xx
    diagonal = [-lapse, 1/lapse, rr*rr/angular, rr*rr*angular]
    for i, j in product(I, repeat=2):
        check("schwarzschild", (restrict(g[i][j], Q, a)
                                - (diagonal[i] if i == j else 0)).cancel() == 0)
    return {
        "checks": sum(counts.values()),
        "groups": dict(counts),
        "field": "QQ(r,x,M,a,Q), x=cos(theta)",
        "kerr": "Q=0, Ricci=0, R^r_xrx=-M/r at x=0",
        "electrovac": "Lambda=0, R_rr=-Q^2/(Sigma Delta), scalar=0",
        "reverse": "M, oriented a, Q^2 in the fixed chart where 2Mr-Q^2 != 0",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
