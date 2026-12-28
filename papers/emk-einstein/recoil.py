"""IF-9. Canonical reciprocal completion of a fixed IF-6 readout."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schedule import I, R, X, E, PLUS, MINUS, word
from gain import line, HALF

T = s.diag(PLUS, I)
J = s.diag(R, R, R, R)


def shift(q):
    """Gradient of the half squared received norm at a nonzero marked record."""
    a, z = q[:2, :], q[6:, :]
    if a.dot(a) == 0:
        raise ValueError("the source line is unresolved")
    c = a.dot(z)/a.dot(a)
    d = z-c*a
    return s.Matrix.vstack(-c*d, s.zeros(4, 1), d)


def contact(q, p, U=T, gain=HALF):
    out = U*q
    return out, U*p+2*s.sympify(gain)*(shift(out)-U*shift(q))


def step(q, p, mu=1, h=1, gain=HALF):
    r, k = contact(q, p, gain=gain)
    return r+s.diag(mu*E, h*I)*k, k


def undo(r, k, mu=1, h=1, gain=HALF):
    return contact(r-s.diag(mu*E, h*I)*k, k, T.T, gain)


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    # Differentiate the scalar independently of the implemented gradient.
    q = s.Matrix(s.symbols("x:8"))
    a, z = q[:2, :], q[6:, :]
    energy = (z.dot(z)-a.dot(z)**2/a.dot(a))/2
    grad = s.Matrix([energy.diff(w) for w in q])
    check("gradient", (grad-shift(q)).applyfunc(s.cancel) == s.zeros(8, 1))
    check("rotation", s.cancel(grad.dot(J*q)) == 0)
    check("perpendicular", s.cancel(a.dot(grad[:2, :])) == 0)
    Hess = grad.jacobian(q)
    D = s.diag(s.Rational(2, 3)*E, 3*I)
    Id, O = s.eye(8), s.zeros(8)
    form = O.row_join(Id).col_join((-Id).row_join(O))
    drift = Id.row_join(D).col_join(O.row_join(Id))
    check("drift", drift.T*form*drift == form)
    x = E[:, 0]
    zero = s.zeros(8, 1)
    test = x.col_join(I[:, 0])
    for y in [I[:, 0], I[:, 1], s.Matrix([1, 1]), s.Matrix([-2, 3]), s.zeros(2, 1)]:
        u = x.col_join(y)
        old, new = line(x[:2, :]), line((PLUS*x)[:2, :])
        for gain in [HALF, -HALF, s.Integer(1)]:
            p = s.Matrix([1, -1, 2, 0, -2, 1, 3, 4])
            r, k = contact(u, p, T, gain)
            check("forward", k[6:, :]-p[6:, :] == gain*(old-new)*y)
            check("reverse", contact(r, k, T.T, gain) == (u, p))
            check("angular", k.dot(J*r) == p.dot(J*u))
            v, w = step(u, p, s.Rational(2, 3), 3, gain)
            check("angular", w.dot(J*v) == p.dot(J*u))
            check("undo", undo(v, w, s.Rational(2, 3), 3, gain) == (u, p))
            check("held", step(u, p, 0, 1, gain)[0][:6, :] == PLUS*x)
            # A quarter-rotated unmarked second source hides the gain sign.
            rot = s.diag(E, R)
            check("blind", contact(rot*u, rot*p, T, -gain) == (rot*r, rot*k))
        HH = Hess.subs(dict(zip(q, T*u)))*T-T*Hess.subs(dict(zip(q, u)))
        Jac = T.row_join(O).col_join(HH.row_join(T))
        check("canonical", Jac.T*form*Jac == form)
        bad = HH.copy()
        bad[:6, :] = s.zeros(6, 8)
        one = T.row_join(O).col_join(bad.row_join(T))
        if y != s.zeros(2, 1):
            check("one_way", one.T*form*one != form)
    r, k = contact(test, zero)
    check("fixture", k == s.Matrix([-1, 1, 0, 0, 0, 0, HALF, -HALF]))
    check("fixture", k[:6, :].dot(J[:6, :6]*r[:6, :]) == HALF)
    s1 = step(test, zero)[0][:2, :]
    s2 = step(x.col_join(I[:, 1]), zero)[0][:2, :]
    check("separation", line(s1) == s.Matrix([[-8, -15], [-15, 8]])/17)
    check("separation", line(s2) == s.Matrix([[8, -15], [-15, -8]])/17)
    check("separation", (line(s1)-line(s2))[0, 0] == -s.Rational(16, 17))
    # Contact composition requires resolved lines also at the intermediate point.
    for left, right in [(PLUS, MINUS), (word("UV"), word("UV")), (PLUS, PLUS.T)]:
        r, k = contact(test, zero, s.diag(left, I))
        check("subdivision", contact(r, k, s.diag(right, I)) ==
              contact(test, zero, s.diag(right*left, I)))
    for bad in [zero, T.T*E[:, 3].col_join(I[:, 0])]:
        try:
            contact(bad, zero)
        except ValueError:
            check("invalid_line", True)
        else:
            raise ArithmeticError("invalid contact")
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "impulse": list(map(str, contact(test, zero)[1])),
            "next_line_first_entries": [str(line(v)[0, 0]) for v in (s1, s2)]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
