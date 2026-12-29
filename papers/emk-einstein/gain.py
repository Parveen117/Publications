"""IF-8. Direct contact calibration, sign and exact meeting intervals."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schedule import I, K, X, R, E, PLUS, ZERO

HALF = s.Rational(1, 2)


def line(a):
    if a.dot(a) == 0:
        raise ValueError("no marked line at zero")
    return 2*a*a.T/a.dot(a)-I


def compatible(w, y, error):
    if error < 0:
        raise ValueError("negative report radius")
    norm = w.dot(w)
    if norm == 0:
        return (-s.oo, s.oo) if y.dot(y) <= error**2 else None
    center = w.dot(y)/norm
    r = y-center*w
    d = error**2-r.dot(r)
    if d < 0:
        return None
    radius = s.sqrt(d/norm)
    return center-radius, center+radius


def trajectories(gain, count):
    q = E[:, 0]
    prev, now = ZERO, I
    out = [prev, now]
    for _ in range(count):
        new = PLUS*q
        delta = line(q[:2, :])-line(new[:2, :])
        prev, now = now, (2*I+gain*delta)*now-prev
        out.append(now)
        q = new
    return out


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    alpha, beta = s.symbols("alpha beta", real=True)
    p = alpha*I+beta*K
    coeffs = s.solve(list(p*p-p), (alpha, beta))
    check("projection", set(coeffs) == {(0, 0), (1, 0), (HALF, HALF), (HALF, -HALF)})
    e = I[:, 0]
    m, n = s.symbols("m n", positive=True)
    metric = s.diag(m, m, n, n)
    for L in [K, X, -K, -X, (3*K+4*X)/5]:
        U = I.row_join(ZERO).col_join(ZERO.row_join(I))
        S = U - ((n*(I-L)).row_join(-n*(I-L))).col_join(
            (-m*(I-L)).row_join(m*(I-L)))/(m+n)
        check("weighted", (S.T*metric*S-metric).applyfunc(s.cancel) == s.zeros(4))
        check("agreement", S*I.col_join(I) == I.col_join(I))
        check("port", S[2:, :2] == m*(I-L)/(m+n))
        check("match", ((I-L)/2)*((I+L)/2) == ZERO)
    w = (K-X)*e
    check("reading", (I-X)*e/2 == w/2 and (I-K)*e == ZERO[:, 0])
    check("reading", compatible(w, w/2, 0) == (HALF, HALF))
    check("reading", compatible(w, -w/2, 0) == (-HALF, -HALF))
    check("shared", compatible(w, 0*e, s.sqrt(HALF)) == (-HALF, HALF))
    check("shared", compatible(w, w/2, HALF)[0] > 0)
    check("noise", compatible(w, w/2+R*w, 1) is None)
    check("blind", compatible(0*e, 0*e, 0) == (-s.oo, s.oo))
    check("blind", compatible(0*e, e, 0) is None)
    try:
        line(0*e)
    except ValueError:
        check("zero", True)
    else:
        raise ArithmeticError("admitted a zero axis")
    t = s.Symbol("t")
    coeff = {}
    for gain, last, lo, hi in [(HALF, 6, s.Rational(1, 19), s.Rational(1, 18)),
                               (s.Integer(1), 3, HALF, s.Rational(3, 4))]:
        plus, minus = trajectories(gain, last), trajectories(-gain, last)
        coeff[str(gain)] = []
        for j in range(1, last+1):
            check("blind_sign", R*plus[j+1]*R.T == minus[j+1])
            H = plus[j]+t*(plus[j+1]-plus[j])
            J = minus[j]+t*(minus[j+1]-minus[j])
            f = s.Poly(H.det(), t)
            coeff[str(gain)].append([str(v) for v in f.all_coeffs()])
            check("even", f == s.Poly(J.det(), t))
            check("count", f.count_roots(0, 1) == int(j == last))
            if j < last:
                a, b, _ = f.all_coeffs()
                candidates = [0, 1]
                if a > 0 and 0 < -b/(2*a) < 1:
                    candidates.append(-b/(2*a))
                check("minimum", min(f.eval(z) for z in candidates) > 0)
            else:
                check("bracket", f.eval(0) > 0 and f.eval(lo) > 0 > f.eval(hi) and f.eval(1) < 0)
    check("zero_gain", trajectories(0, 6) == [j*I for j in range(8)])
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "receiver": "1/2", "sender": "-1/2", "drift_polynomials": coeff,
            "first_unit_drift_meetings": {"1/2": [6, "1/19", "1/18"], "1": [3, "1/2", "3/4"]}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
