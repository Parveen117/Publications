"""IF-1. Passive shared-role continuation on real two-mode EMK records."""
from collections import Counter
from itertools import product
import sympy as s

I = s.eye(2)
R = s.Matrix([[0, -1], [1, 0]])
K = s.diag(1, -1)
X = R*K
ZERO = s.zeros(2)
WORDS = [sign*z for z in (I, R, K, X) for sign in (1, -1)]


def weight(W):
    return (I-W)/2


def interaction(W, a, b, n=3):
    if W.shape != (2, 2) or a == b or not (0 <= a < n and 0 <= b < n):
        raise ValueError("two distinct roles and a two-mode operation required")
    e = s.eye(n)
    h = e[:, a]-e[:, b]
    return s.eye(2*n)+s.kronecker_product(h*h.T/2, W-I)


def parity(b):
    norm = b.dot(b)
    if norm == 0:
        raise ValueError("no marked line")
    return 2*b*b.T/norm-I


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    # Any faithful orthogonal action of C4 on a real plane sends R to
    # one of these two words. Check both extensions and all four choices
    # for the marked image of the reflection.
    for Y in WORDS:
        check("faithful", (Y**4 == I and Y**2 != I) == (Y in (R, -R)))
    for y in (R, -R):
        choices = [q for q in WORDS if q**2 == I and q*K == K*q and q*y*q == -y]
        check("reflection", choices == [K, -K])
    for a, b in product((-1, 1), repeat=2):
        phi = {tuple(g): img for g, img in
               [(R**j*K**k, (a*R)**j*(b*K)**k) for j in range(4) for k in (0, 1)]}
        for g, h in product(WORDS, repeat=2):
            check("representations", phi[tuple(g*h)] == phi[tuple(g)]*phi[tuple(h)] and
                  phi[tuple(g*h*g.T)] == g*phi[tuple(h)]*g.T)
    common = s.Matrix.vstack(I, I, I)
    source = s.Matrix.vstack(I, ZERO, ZERO)
    for W in WORDS:
        A = interaction(W, 0, 1)
        check("passive", A.T*A == s.eye(6) and A*common == common)
        check("reversal", A.T == interaction(W.T, 1, 0))
        check("contrast", A*s.Matrix.vstack(I, -I, ZERO) == s.Matrix.vstack(W, -W, ZERO))
        Z = weight(W)
        check("strength", 4*Z.T*Z == 2*I-W-W.T)
        for L in WORDS:
            B = interaction(L, 1, 2)
            check("composition", interaction(L, 0, 1)*A == interaction(L*W, 0, 1))
            D = weight(L)*Z
            check("next", (B*A*source)[4:, :] == D)
            check("order", (B*A-A*B)*source == s.Matrix.vstack(ZERO, -D, D))
            check("joint_kernel", (B*A == A*B) == (D == ZERO))
    # Symbolic two-leg transfer on the rational rotation chart.
    u, v = s.symbols("u v", real=True)

    def rot(t):
        return ((1-t*t)*I+2*t*R)/(1+t*t)

    L, W = rot(v), rot(u)
    result = (interaction(L, 1, 2)*interaction(W, 0, 1)*source)[4:, :]
    goal = u*u*v*v/((1+u*u)*(1+v*v))
    check("rotation_chart", (result.T*result-goal*I).applyfunc(s.cancel) == ZERO)
    check("two_turns", weight(R)*weight(R) == -R/2)
    check("opposite", weight(-R)*weight(R) == I/2)
    check("blocked", weight(-K)*weight(K) == ZERO and weight(K)**2 != ZERO)
    check("sign", weight(-I) == I and weight(I) == ZERO)
    # The third record depends on the previous mismatch even with identical
    # initial scalar strengths. An oriented follow-up separates the outputs.
    e1 = I[:, 0]
    check("future", weight(K)*weight(R)**2*e1 == -R*e1/2 and
          weight(K)*weight(-R)*weight(R)*e1 == s.zeros(2, 1))
    # The next parity is reconstructed on the updated line, then
    # tested on an independent probe. Exact zero must be rejected.
    for W, L in [(I, K), (R, X), (-R, -X)]:
        b = e1-weight(W)*e1
        check("next_operator", parity(b) == L and parity(b)*e1 == L*e1)
    try:
        parity(e1-weight(-I)*e1)
    except ValueError:
        check("next_operator", True)
    else:
        raise ArithmeticError("zero line accepted")
    x = s.Matrix([u, v])
    y = s.Matrix([v+1, 2*u-1])
    delta = parity(y)-parity(x)
    expected = 4*x.row_join(y-x).det()**2/(x.dot(x)*y.dot(y))
    check("parity_change", (delta**2-expected*I).applyfunc(s.cancel) == ZERO)
    for g in WORDS:
        check("line_frame", (parity(g*x)-g*parity(x)*g.T).applyfunc(s.cancel) == ZERO)
    # A fixed arbitrary middle frame must also be carried to the next port.
    Q = rot(s.Rational(1, 2))
    U = s.diag(K, Q, R)
    A, B = interaction(R, 0, 1), interaction(K, 1, 2)
    check("covariance", ((U*B*U.T)*(U*A*U.T))[4:, :2] == R*weight(K)*weight(R)*K.T)
    for a, b in [(-1, 1), (1, 1), (2, 3)]:
        try:
            interaction(R, a, b)
        except ValueError:
            check("domain", True)
        else:
            raise ArithmeticError((a, b))
    return {"groups": dict(groups), "checks": sum(groups.values()),
            "quarter_turn_transmitted_squared": str((weight(R).T*weight(R))[0, 0]),
            "two_turns_to_C": [[str(x) for x in row] for row in (weight(R)**2).tolist()],
            "two_turns_transmitted_squared": str(((weight(R)**2).T*weight(R)**2)[0, 0])}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
