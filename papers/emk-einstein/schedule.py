"""IF-7. Two-way detection at a shared role, with no assumed spacetime."""
from collections import Counter
from itertools import product
import sympy as s

I = s.eye(2)
R = s.Matrix([[0, -1], [1, 0]])
K = s.diag(1, -1)
X = R*K
Z = (I-R)/2
E = s.eye(6)
ZERO = s.zeros(2)
SWAP = s.Matrix.vstack(E[4:, :], E[2:4, :], E[:2, :])


def visit(q, letter):
    if letter not in "UV" or len(letter) != 1:
        raise ValueError("choose U or V")
    i = 0 if letter == "U" else 2
    result = q.copy()
    delta = Z*(q[i:i+2, :]-q[i+2:i+4, :])
    result[i:i+2, :] -= delta
    result[i+2:i+4, :] += delta
    return result


def word(w):
    q = E
    for letter in w:
        q = visit(q, letter)
    return q


PLUS = word("UVUV")
MINUS = word("VUVU")


def branch(sign):
    if sign not in (-1, 1):
        raise ValueError("need a marked phase")
    return PLUS if sign == 1 else MINUS


def contrasts(q):
    return q[:2, :]-q[2:4, :], q[4:, :]-q[2:4, :]


def score(q):
    u, v = contrasts(q)
    return s.expand(u.dot(u)-v.dot(v))


def gains(w):
    T = word(w)
    blocks = T[4:, :2], T[:2, 4:]
    if any(m.T*m != m.det()*I for m in blocks):
        raise ArithmeticError("gain depends on the perturbation axis")
    return tuple(m.det() for m in blocks)


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    census = {}
    for n in range(1, 5):
        census[n] = {}
        for raw in product("UV", repeat=n):
            w = "".join(raw)
            T = word(w)
            check("isometry", T.T*T == E)
            f, b = gains(w)
            minimum = min(min(gains(w[j:]+w[:j])) for j in range(n))
            census[n][w] = (f, b, minimum)
            check("interventions", (T*E[:, :2])[4:, :].rank() == 2*int(f != 0)
                  and (T*E[:, 4:])[:2, :].rank() == 2*int(b != 0))
    for n, expected in [(1, []), (2, []), (3, ["UVU", "VUV"])]:
        check("earliest", [w for w, m in census[n].items() if min(m[:2]) > 0] == expected)
    check("three", all(gains(w) == (s.Rational(1, 4),)*2 for w in ["UVU", "VUV"]))
    check("phase", [w for w, m in census[4].items() if m[-1] > 0] == ["UVUV", "VUVU"])
    check("fixed", [w for w, m in census[4].items() if min(m[:2]) >= s.Rational(1, 2)]
          == ["UVVU", "VUUV"] and max(min(m[:2]) for m in census[4].values()) == s.Rational(1, 2))
    check("gain", PLUS[4:, :2] == (3*I-2*R)/4 and PLUS[:2, 4:] == -R/2)
    check("exchange", SWAP*PLUS*SWAP == MINUS and MINUS != PLUS)
    # Test overlapping windows independent of the cyclic condition.
    for n in range(3, 12):
        valid = ["".join(a) for a in product("UV", repeat=n)
                 if all(min(census[3]["".join(a[i:i+3])][:2]) > 0 for i in range(n-2))]
        check("stream", valid == [("UV"*n)[:n], ("VU"*n)[:n]])
    # All symmetric forms on two relative records, including the mixed block.
    coeffs = s.symbols("c:10")
    Q = s.zeros(4)
    for t, (i, j) in zip(coeffs, ((i, j) for i in range(4) for j in range(i, 4))):
        Q[i, j] = Q[j, i] = t
    exchange = s.kronecker_product(X, I)
    eq = list(exchange.T*Q*exchange+Q)
    for g in (K, R):
        G = s.diag(g, g)
        eq += list(G.T*Q*G-Q)
    space = s.linear_eq_to_matrix(eq, coeffs)[0].nullspace()
    check("score", len(space) == 1)
    q = Q.subs(dict(zip(coeffs, space[0])))
    check("score", q/q[0, 0] == s.diag(I, -I))
    y = s.Matrix([-2, -2, 0, 0, 2, -1])
    a, b = PLUS.T*y, MINUS.T*y
    check("collision", score(a) == s.Rational(21, 16) and score(b) == -s.Rational(21, 8))
    check("collision", a != b and PLUS*a == MINUS*b == y)
    check("tie", score(E[:, 2]) == 0 and SWAP*E[:, 2] == E[:, 2])
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "four_visits_A_to_C_C_to_A_worst": {w: list(map(str, row)) for w, row in census[4].items()},
            "erased_branch_scores": [str(score(a)), str(score(b))]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
