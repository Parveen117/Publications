"""Exact replay of the transition and finite seam tests in CALCULUS.md."""
from collections import Counter
from itertools import product

import sympy as s


def _weights(levels):
    """Weights multiplying (A(v_j)-1, A'(v_j)) for K(0)."""
    if any(type(x) is not int and not isinstance(x, s.Rational) for x in levels):
        raise ValueError("exact rational inputs required")
    v = tuple(map(s.sympify, levels))
    if not v or not all(x.is_Rational and x > 0 for x in v) or len(set(v)) != len(v):
        raise ValueError("distinct positive rational levels required")
    z = [x**2 for x in v]
    out = []
    for j, a in enumerate(z):
        rest = z[:j]+z[j+1:]
        w = s.prod(-b/(a-b) for b in rest)**2
        d = sum(1/(a-b) for b in rest)
        out.append((-4*w*(1+a*d)/a, w/v[j]))
    return out


def run():
    counts = Counter()

    def check(group, claim):
        if not claim:
            raise ArithmeticError(f"EFE-3 failed: {group} #{counts[group]+1}")
        counts[group] += 1

    I = s.eye(4)
    Q = s.diag(1, 0, 0, 0)
    P = I-Q
    eta = P-Q
    u = s.Matrix([[5, 3, 0, 0], [3, 5, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]])/4
    Z = [I, s.diag(2, 1, 3, 1), I+s.eye(4)[:, 1]*s.eye(4)[0, :]]
    A = Z[1].inv()*u*Z[0]
    D = Z[2].inv()*u.inv()*Z[1]
    g = [z.T*eta*z for z in Z]
    check("signed_cut", u.T*eta*u == eta and u.T*u != I)
    check("signed_cut", Z[1]*A == u*Z[0] and Z[2]*D == u.inv()*Z[1])
    check("signed_cut", A.T*g[1]*A == g[0] and D.T*g[2]*D == g[1])
    check("signed_cut", P*u-u*P == P*u*Q-Q*u*P)
    one = P*u.inv()*P*u*P
    repair = P*u.inv()*Q*u*P
    check("signed_cut", one+repair == P and one != P and repair[1, 1] == -s.Rational(9, 16))
    H = [I, 2*I, s.diag(1, 2, 3, 4)]
    left = (D*A).T*H[2]*(D*A)-H[0]
    right = A.T*H[1]*A-H[0]+A.T*(D.T*H[2]*D-H[1])*A
    check("signed_cut", left == right and left != s.zeros(4))

    # Truncated coefficients in R[h,k]/(h²,k²).
    h, k, x, y = s.symbols("h k x y", real=True)

    def coef(L, i, j):
        return L.applyfunc(lambda f: s.expand(f).coeff(h, i).coeff(k, j))

    def cut(L):
        return sum((h**i*k**j*coef(L, i, j) for i, j in product((0, 1), repeat=2)),
                   s.zeros(L.rows, L.cols))

    a = s.zeros(4)
    b = s.zeros(4)
    a[1, 2], a[2, 1] = 1, -1
    b[0, 1] = b[1, 0] = 1
    M = (1+y)*a
    N = (2-x)*b
    f = s.Matrix([x**2, y, x*y, 3])
    T = I-h*M
    check("jet", -coef(T, 1, 0) == M)
    check("jet", cut((I+h*M)*T) == I)
    check("jet", cut(T.T*eta*T) == eta)
    check("jet", coef((I+h*M)*f.subs(x, x+h)-f, 1, 0) == (f.diff(x)+M*f).applyfunc(s.expand))
    W = s.diag(x, y, 1+x, 2)
    check("jet", coef(T.T*W.subs(x, x+h)*T-W, 1, 0) == (W.diff(x)-M.T*W-W*M).applyfunc(s.expand))
    check("jet", coef(P*T-T*P, 1, 0) == M*P-P*M)
    check("jet", coef(P*(I-k*N)-(I-k*N)*P, 0, 1) == N*P-P*N != s.zeros(4))
    F = (N.diff(x)-M.diff(y)+M*N-N*M).applyfunc(s.expand)
    forward = cut((I-k*N.subs(x, x+h))*T)
    reverse = cut((I-h*M.subs(y, y+k))*(I-k*N))
    loop = cut((I+k*N)*(I+h*M.subs(y, y+k))*forward)
    check("area", F != s.zeros(4) and F != (M*N-N*M).applyfunc(s.expand))
    check("area", loop == cut(I-h*k*F))
    check("area", cut((I+h*M)*(I+k*N.subs(x, x+h))*reverse) == cut(I+h*k*F))
    check("area", cut(forward-reverse) == cut(-h*k*F))

    z = s.Symbol("z")
    v = s.Symbol("v")
    c = s.Symbol("c")
    cases = []
    for levels in ((1,), (1, 2), (s.Rational(1, 2), 1, 3), (1, 2, 3, 4)):
        weights = _weights(levels)
        # Full monomial basis of polynomials B-1 of degree <= 2n.
        for power in range(1, 2*len(levels)+1):
            warp = 1+v**(2*power)
            estimate = sum(a*(warp.subs(v, t)-1)+b*warp.diff(v).subs(v, t)
                           for t, (a, b) in zip(levels, weights))
            check("finite_recovery", estimate == -warp.diff(v, 2).subs(v, 0))
            # W=A² representation, dW/dv=2A*dA/dv.
            W = warp
            W_slope = 2*s.sqrt(W)*s.sqrt(W).diff(v)
            estimate_sq = sum(a*(W.subs(v, t)-1)+b*W_slope.subs(v, t)
                              for t, (a, b) in zip(levels, weights))/2
            check("squared_warp", estimate_sq == -s.sqrt(W).diff(v, 2).subs(v, 0))
        Fblind = 1+c*z*s.prod((1-z/s.sympify(t)**2)**2 for t in levels)
        blind = Fblind.subs(z, v**2)
        check("finite_obstruction", s.degree(Fblind, z) == 2*len(levels)+1)
        for t in (0, *levels):
            check("finite_obstruction", blind.subs(v, t) == 1 and blind.diff(v).subs(v, t) == 0)
        check("finite_obstruction", -blind.diff(v, 2).subs(v, 0) == -2*c)
        check("squared_warp", -s.sqrt(blind).diff(v, 2).subs(v, 0) == -c)
        amps = [w for pair in weights for w in pair]
        bound = sum(abs(w) for w in amps)
        extreme = max(abs(sum(w*q for w, q in zip(amps, signs)))
                      for signs in product((-1, 1), repeat=len(amps)))
        check("box_norm", bound == extreme)
        cases.append({"levels": list(map(str, levels)), "unit_box_gain": str(bound)})
    for bad in ((), (0,), (1, 1), (s.Float(1.5),), (-1,)):
        try:
            _weights(bad)
        except ValueError:
            check("invalid_levels", True)
        else:
            raise ArithmeticError("invalid levels accepted")

    # n=1, L=2*pi. Identical group transports through v=0 and v=1.
    wrapped = 1+v**2*(v**2-1)/2
    angle = 2*s.pi*wrapped.diff(v).subs(v, 1)
    check("winding", wrapped.subs(v, 1) == 1 and wrapped.diff(v).subs(v, 0) == 0)
    check("winding", angle == 2*s.pi and s.cos(angle) == 1 and s.sin(angle) == 0)
    check("winding", -wrapped.diff(v, 2).subs(v, 0) == 1)
    return {"checks": sum(counts.values()), "groups": dict(counts), "seam_cases": cases,
            "wrapped_K0_pair": [0, 1], "hidden_return_entry": str(repair[1, 1])}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
