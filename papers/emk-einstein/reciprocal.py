"""IF-10. Exchange-symmetric response with exact common-role reaction."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schedule import I, E, K, R, X, ZERO, PLUS, MINUS, SWAP, branch, contrasts, word
from gain import line

J = s.diag(R, R, R)
COMMON = I.col_join(I).col_join(I)
O = s.zeros(6)


def area(q):
    u, v = contrasts(q)
    return (R*u).dot(v)


def response(q):
    """Gradient of det[a-b,c-b]^2/2 in the original three registers."""
    u, v = contrasts(q)
    d = (R*u).dot(v)
    return s.Matrix.vstack(-d*R*v, d*R*(v-u), d*R*u)


def impulse(q, U):
    return response(U*q)-U*response(q)


def contact(q, p, U):
    return U*q, U*p+impulse(q, U)


def step(q, p, sign, h=1):
    r, k = contact(q, p, branch(sign))
    return r+h*k, k


def undo(r, k, sign, h=1):
    return contact(r-h*k, k, branch(sign).T)


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    def vanish(m):
        return all(s.cancel(x) == 0 for x in m)

    q = s.Matrix(s.symbols("q:6"))
    u, v = contrasts(q)
    d = u[0]*v[1]-u[1]*v[0]
    cost = d**2/2
    grad = s.Matrix([cost.diff(a) for a in q])
    check("primitive", vanish(grad-response(q)))
    check("primitive", vanish(grad[:2, :]-(v.dot(v)*I-v*v.T)*u))
    check("primitive", vanish(grad[4:, :]-(u.dot(u)*I-u*u.T)*v))
    check("exchange", vanish(response(SWAP*q)-SWAP*grad))
    check("balance", vanish(COMMON.T*grad))
    check("torque", s.expand((J*q).dot(grad)) == 0)
    check("balance", s.expand(q.dot(grad)-4*cost) == 0)
    check("translation", vanish(response(q+COMMON*I[:, 0])-grad))
    check("zero", response(s.Matrix.vstack(I[:, 0], I[:, 0], I[:, 1])) == s.zeros(6, 1))
    for rot in [K, -X, R, (3*I+4*R)/5]:
        U = s.diag(rot, rot, rot)
        check("frame", vanish(response(U*q)-U*grad))
    # The two constant normalized projections fail mixed reciprocity.
    a = s.Matrix(s.symbols("a:2"))
    b = s.Matrix(s.symbols("b:2"))
    first = (I-line(b))*a/2
    last = (I-line(a))*b/2
    defect = first.jacobian(b)-last.jacobian(a).T
    witness = defect.subs(dict(zip([*a, *b], [1, 0, 0, 2])))
    check("obstruction", witness != ZERO)
    corrected = (b.dot(b)*first).jacobian(b)-(a.dot(a)*last).jacobian(a).T
    check("reciprocity", vanish(corrected))
    check("variable_gain", vanish(b.dot(b)*first-(R*b).dot(a)*R*b))
    # Any polynomial response in the two projectors, with radial weights
    # of degree <= 4 and no self term, must satisfy the linear weight law.
    r, t = s.symbols("r t")
    z = s.symbols("w:8")
    f = lambda x: sum(z[j]*x**(j+1) for j in range(4))
    g = lambda x: sum(z[j+4]*x**(j+1) for j in range(4))
    constraints = s.Poly(r*f(t)-t*g(r), r, t).coeffs()
    space = s.linear_eq_to_matrix(constraints, z)[0].nullspace()
    check("radial", space == [s.Matrix([1, 0, 0, 0, 1, 0, 0, 0])])
    # Independent symbolic differential test of each full contact.
    h = s.symbols("h", real=True)
    form = O.row_join(E).col_join((-E).row_join(O))
    drift = E.row_join(h*E).col_join(O.row_join(E))
    check("drift", drift.T*form*drift == form)
    for U in [PLUS, MINUS, word("U")]:
        H = impulse(q, U).jacobian(q)
        check("symplectic", vanish(U.T*H-H.T*U))
        check("translation", vanish(COMMON.T*impulse(q, U)))
        check("rotation", U*J == J*U)
        check("action", vanish(s.Matrix([(area(U*q)**2/2-cost).diff(t) for t in q])
                                -U.T*impulse(q, U)))
    # Two-way interventions at a common base, prior to adding the shared drift.
    one, two, nil = I[:, 0], I[:, 1], s.zeros(2, 1)
    for m in (s.Rational(1, 2), s.Integer(1), s.Integer(2), s.Integer(3)):
        x = s.Matrix.vstack(one, nil, m*two)
        check("cross_weight", response(x)[:2, :] == m**2*one)
        check("cross_weight", response(x)[4:, :] == m*two)
        check("parallel", response(s.Matrix.vstack(one, nil, m*one)) == s.zeros(6, 1))
    p = s.Matrix([1, 0, -1, 2, 3, -2])
    for x in [s.Matrix([1, 1, 0, 0, 1, 0]), E[:, 0], E[:, 1]+2*E[:, 4], COMMON*one]:
        for sign in (1, -1):
            U = branch(sign)
            r, k = step(x, p, sign, s.Rational(1, 3))
            check("undo", undo(r, k, sign, s.Rational(1, 3)) == (x, p))
            check("common", COMMON.T*(k-p) == nil and COMMON.T*(r-x-p/3) == nil)
            check("angular", (J*r).dot(k) == (J*x).dot(p))
            check("exchange", step(SWAP*x, SWAP*p, -sign, s.Rational(1, 3)) ==
                  (SWAP*r, SWAP*k))
            for V in (PLUS, MINUS, U.T):
                check("split", contact(*contact(x, p, U), V) == contact(x, p, V*U))
    x = s.Matrix([1, 1, 0, 0, 1, 0])
    k = impulse(x, PLUS)
    check("example", k == s.Matrix([6, 0, -3, 3, -3, -3])/4)
    check("momentum_size", k.dot(k) == s.Rational(9, 2))
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "mixed_derivative_failure": [[str(t) for t in row] for row in witness.tolist()],
            "example_impulse": list(map(str, k)), "example_squared_size": str(k.dot(k))}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
