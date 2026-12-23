"""IF-11. State-selected schedule with a reversible one-bit update."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reciprocal import I, J, E, K, PLUS, MINUS, SWAP, COMMON, contrasts, step, undo, impulse
from schedule import score


def reading(q):
    u, v = contrasts(q)
    return s.expand(u.dot(v))


def toggle(q):
    return -1 if reading(q) < 0 else 1


def update(q, p, sign, h=1):
    r, k = step(q, p, sign, h)
    return r, k, sign*toggle(r)


def reverse(r, k, new_sign, h=1):
    old = new_sign*toggle(r)
    q, p = undo(r, k, old, h)
    return q, p, old


def coordinates(q):
    u, v = contrasts(q)
    return ((u+v)/s.sqrt(6), (u-v)/s.sqrt(2), COMMON.T*q/s.sqrt(3))


def clearance(q):
    z, w, _ = coordinates(q)
    return s.simplify(abs(s.sqrt(3)*z.norm()-w.norm())/2)


def nearest_tie(q):
    z, w, center = coordinates(q)
    e = I[:, 0]
    n = (z.norm()+s.sqrt(3)*w.norm())/4
    z1 = n*(z/z.norm() if z.norm() else e)
    w1 = s.sqrt(3)*n*(w/w.norm() if w.norm() else e)
    cols = s.Matrix([[1, 1, 1], [-2, 0, 1], [1, -1, 1]])
    O = cols*s.diag(1/s.sqrt(6), 1/s.sqrt(2), 1/s.sqrt(3))
    return (s.kronecker_product(O, I)*s.Matrix.vstack(z1, w1, center)).applyfunc(s.simplify)


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    q = s.Matrix([1, 1, 0, 0, 1, 0])
    p = s.zeros(6, 1)
    raw = PLUS*q
    r, k, flag = update(q, p, 1)
    check("start", score(q) == 1)
    check("counterfactual", reading(raw) == -s.Rational(1, 2) and toggle(raw) == -1)
    check("counterfactual", reading(r) == s.Rational(29, 8) and flag == 1)
    check("counterfactual", raw != r and k == impulse(q, PLUS))
    check("counterfactual", score(raw) == -s.Rational(1, 2) and score(r) == s.Rational(11, 8))
    check("counterfactual", (PLUS*r)[:2, :] != (MINUS*r)[:2, :])
    check("counterfactual", ((PLUS-MINUS)*r)[4:, :] == s.Matrix([21, -15])/16)
    # Changing the sign of transfer in a fixed frame is distinguishable.
    check("signed", reading(raw-k) == -s.Rational(19, 8))
    rho, h, gamma, t = s.symbols("rho h gamma t", real=True)
    def polynomial(x):
        return 9*x**2+24*x-4
    trial = rho*raw+gamma*h*impulse(rho*q, PLUS)
    check("threshold", s.expand(8*reading(trial)-rho**2*polynomial(gamma*h*rho**2)) == 0)
    threshold = (2*s.sqrt(5)-4)/3
    check("threshold", s.expand(polynomial(threshold)) == 0 and
          s.Rational(1, 10) < threshold < s.Rational(1, 5))
    check("threshold", s.expand(8*score(raw+t*k)-(3*t-2)*(9*t+2)) == 0)
    check("threshold", update(q, p, 1, s.Rational(1, 10))[2] == -1 and
          update(q, p, 1, s.Rational(1, 5))[2] == 1)
    check("threshold", update(q/4, p, 1)[2] == -1)
    check("threshold", toggle((raw+threshold*k).applyfunc(s.expand)) == 1)
    check("margin", s.simplify(clearance(raw)-(s.sqrt(5)-1)/4) == 0)
    check("margin", s.simplify(clearance(r)-(11-s.sqrt(5))/8) == 0)
    # A radius in the three original records. Perturbations at B are shared.
    for x in [q, raw, r, E[:, 0], E[:, 2], E[:, 0]-E[:, 4], COMMON*I[:, 0], raw-k]:
        z, w, center = coordinates(x)
        check("orthogonal", x.dot(x) == z.dot(z)+w.dot(w)+center.dot(center))
        check("contrast", 2*reading(x) == 3*z.dot(z)-w.dot(w))
        y = nearest_tie(x)
        check("attainment", s.simplify(reading(y)) == 0)
        check("distance", s.simplify((x-y).dot(x-y)-clearance(x)**2) == 0)
    # Both exchange and reversal include the discrete phase.
    for j, sign in product(range(6), [1, -1]):
        x = q-E[:, j]
        y = E[:, (j+2) % 6]/3
        state = update(x, y, sign)
        out, mom, tag = state
        check("reverse", reverse(*state) == (x, y, sign))
        check("exchange", update(SWAP*x, SWAP*y, -sign) == (SWAP*out, SWAP*mom, -tag))
        check("common", COMMON.T*(mom-y) == s.zeros(2, 1))
        check("angular", (J*out).dot(mom) == (J*x).dot(y))
    # Several steps using only the current state, no schedule list on inversion.
    stream = []
    state = q, p, 1
    for _ in range(4):
        state = update(*state, s.Rational(1, 10))
        stream.append(state[2])
    for _ in range(4):
        state = reverse(*state, s.Rational(1, 10))
    check("history", stream == [-1, 1, 1, -1] and state == (q, p, 1))
    # Untagged output can have two predecessors even after adding feedback.
    target = q, E[:, 1]
    alternatives = [undo(*target, sign) for sign in (1, -1)]
    check("tag", alternatives[0] != alternatives[1])
    for sign, before in zip((1, -1), alternatives):
        check("tag", update(*before, sign)[:2] == target)
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "next_selector_no_kick": str(reading(raw)), "next_selector_with_kick": str(reading(r)),
            "threshold": str(threshold), "next_start_signs_at_h_1_10": stream,
            "raw_clearance": str(clearance(raw)), "coupled_clearance": str(clearance(r))}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
