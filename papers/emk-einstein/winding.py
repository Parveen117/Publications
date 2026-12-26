"""IF-2. Exact compass holonomy, full finite schedule census and angle decoder."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interaction import R, I, K, X, interaction, parity

E = s.eye(6)
MEAN = s.kronecker_product(s.ones(3)/3, I)
P = E-MEAN
PAIRS = [(0, 1), (1, 2), (2, 0)]
GATES = [interaction(R, *p) for p in PAIRS]
A, B, _ = GATES
F = (B*A)**2


def cycle(word):
    q = E
    for j in word:
        q = GATES[j]*q
    return q


def cosine(k):
    if type(k) is not int:
        raise ValueError("signed whole turns required")
    a, b = s.Integer(1), -s.Rational(1, 8)
    for _ in range(abs(k)):
        a, b = b, -b/4-a
    return a


def decode(x, y):
    """Decode an exact calibrated pair. Reject the constant mode and off-orbit data."""
    norm = x.dot(P*x)
    if not norm:
        raise ValueError("a nonconstant calibration is necessary")
    c = s.cancel(x.dot(P*y)/norm)
    if not c.is_Rational or not -1 <= c <= 1:
        raise ValueError("not an exact rational orbit cosine")
    if c == 1 and x == y:
        return 0
    e = int(c.q).bit_length()-1
    if e < 3 or e % 2 != 1 or 2**e != c.q:
        raise ValueError("bad denominator")
    n = (e-1)//2
    for k in [n, -n]:
        if F**k*x == y:
            return k
    raise ValueError("wrong orientation, mean or magnitude")


def uniform_radius_squared(span):
    """Sharp squared error radius for unit relative calibration and exact input."""
    if type(span) is not int or span <= 0:
        raise ValueError("positive integer span required")
    return min(((1-cosine(k))/2, k) for k in range(1, span+1))


def run():
    groups = Counter()

    def test(label, ok):
        if not ok:
            raise ArithmeticError((label, groups[label]))
        groups[label] += 1

    test("structure", R**4 == I and A**4 == B**4 == E and F.T*F == E)
    test("structure", P*P == P and F*MEAN == MEAN and P*F == F*P)
    test("structure", (F+F.T)/2 == MEAN-P/8)
    test("structure", (F-E).T*(F-E) == 9*P/4)
    test("structure", (F-F.T).T*(F-F.T)/4 == 63*P/64)
    # Independent complex three-role computation in the identified planes.
    i = s.I
    a = s.Matrix([1, -1, 0])
    b = s.Matrix([0, 1, -1])
    Y = ((s.eye(3)+(i-1)*b*b.T/2)*(s.eye(3)+(i-1)*a*a.T/2)).expand()
    test("complex", s.trace(Y)-1 == 3*i/2 and Y.det() == -1)
    T = (Y**2).expand()
    test("complex", s.trace(T)-1 == -s.Rational(1, 4) and T.det() == 1)
    real = s.kronecker_product(T.applyfunc(s.re), I)+s.kronecker_product(T.applyfunc(s.im), R)
    test("complex", real == F)
    hist = Counter()
    for word in product(range(3), repeat=4):
        H = cycle(word)
        c = (s.trace(H)-2)/4
        hist[c] += 1
        test("all_schedules", H+H.T == 2*MEAN+2*c*P and H.T*H == E)
        if c == -s.Rational(1, 2):
            test("period_three", H**3 == E and H != E)
    test("histogram", hist == {s.Integer(1): 3, s.Rational(1, 4): 24, -s.Rational(1, 2): 36,
                               -s.Rational(1, 8): 6, -s.Rational(7, 8): 12})
    x = E[:, 0]
    test("input", F*x == s.Matrix([1, 1, 0, 1, 3, -2])/4)
    test("next_parity", parity((F*x)[:2, :]) == X and parity(x[:2, :]) == K)
    test("next_parity", parity((F*x)[2:4, :]) == -K)
    test("next_parity", parity((F.T*x)[2:4, :]) == (4*K-3*X)/5)
    for k in range(-32, 33):
        G = F**k
        c = cosine(k)
        test("denominator", c.q == (2**(2*abs(k)+1) if k else 1))
        test("calibrated", decode(x, G*x) == k)
        test("response", (G+G.T)/2 == MEAN+c*P)
        test("separation", (G-E).T*(G-E) == 2*(1-c)*P)
    for a, b in [(x, -x), (x, MEAN*x), (x, F*x+MEAN*x), (MEAN*x, MEAN*x)]:
        try:
            decode(a, b)
        except ValueError:
            test("reject", True)
        else:
            raise ArithmeticError("invalid observation accepted")
    radii = {}
    for h in (1, 2, 4, 10, 11, 20, 26, 37):
        r, k = uniform_radius_squared(h)
        z = (x+F**k*x)/2
        test("midpoint", (z-x).dot(z-x) == (z-F**k*x).dot(z-F**k*x) == r*x.dot(P*x))
        radii[str(h)] = {"gap": k, "squared_radius": str(r)}
    test("noise", uniform_radius_squared(4) == (s.Rational(63, 1024), 4))
    test("noise", uniform_radius_squared(11) == (s.Rational(154449, 16777216), 11))
    C = (F+F.T)/2
    test("pool", C**2 == MEAN+P/64 and (F**2+(F.T)**2)/2 == MEAN-31*P/32)
    test("pool", C*(MEAN-8*P) == E)
    return {"groups": dict(groups), "checks": sum(groups.values()),
            "census": {str(k): v for k, v in hist.items()}, "spans": radii,
            "one_turn": [str(z) for z in F*x], "two_turn_cosine": str(cosine(2))}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
