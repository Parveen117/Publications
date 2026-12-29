"""EFE-9B. Symbolic identities for the smooth longitudinal warp theorem."""
from collections import Counter
from functools import cache
from itertools import product

import sympy as s


def run():
    counts = Counter()

    def same(group, lhs, rhs=0):
        if s.simplify(lhs - rhs) != 0:
            raise ArithmeticError(f"{group} failed at index {counts[group]}")
        counts[group] += 1

    def check(group, condition):
        if not condition:
            raise ArithmeticError(f"{group} failed at index {counts[group]}")
        counts[group] += 1

    t, z, u, v = coords = s.symbols("t z u v", real=True)
    A = s.Function("A", positive=True)(v)
    B = s.Function("B", positive=True)(z)
    F = s.Function("F", real=True)(v)
    Y = s.exp(2*F)
    b, mu, p, kappa = s.symbols("b mu p kappa", positive=True)
    f, h = F.diff(v), A.diff(v)/A
    K, kL = -A.diff(v, 2)/A, -B.diff(z, 2)/B
    W = A**2
    diag = [-B**2*Y, Y, W, s.Integer(1)]
    I = range(4)

    @cache
    def gamma(i, j, k):
        value = s.Integer(0)
        if i == k:
            value += diag[i].diff(coords[j])
        if i == j:
            value += diag[i].diff(coords[k])
        if j == k:
            value -= diag[j].diff(coords[i])
        return value/(2*diag[i])

    def ric(i, j):
        value = s.Integer(0)
        for a in I:
            value += gamma(a, i, j).diff(coords[a]) - gamma(a, i, a).diff(coords[j])
            for c in I:
                value += gamma(a, a, c)*gamma(c, i, j) - gamma(a, j, c)*gamma(c, i, a)
        return s.simplify(value)

    rL = kL/Y - f.diff(v) - h*f - 2*f**2
    ru = K - 2*h*f
    rv = K - 2*f.diff(v) - 2*f**2
    values = [rL, rL, ru, rv]
    for i, j in product(I, repeat=2):
        same("coordinate_ricci", ric(i, j), diag[i]*values[i] if i == j else 0)

    C, P = W*(ru+mu), rv+mu
    residual = -rL - mu
    same("longitudinal_linearization",
         Y.diff(v, 2)+h*Y.diff(v)-2*mu*Y-2*kL, 2*Y*residual)
    same("scalar_consistency", P.diff(v)+2*(2*f+h)*P-C.diff(v)/W,
         -2*(residual.diff(v)+2*f*residual))
    phi = s.Function("psi")(v)
    D = s.Function("D")(phi)
    scalar = 2*D*(phi.diff(v, 2)+(2*f+h)*phi.diff(v)) + D.diff(phi)*(phi.diff(v)**2-p*p/W)
    Pm, Cm = 2*kappa*D*phi.diff(v)**2, 2*kappa*p*p*D
    same("scalar_consistency", Pm.diff(v)+2*(2*f+h)*Pm-Cm.diff(v)/W,
         2*kappa*phi.diff(v)*scalar)
    n_v, n_u = rv-rL, ru-rL
    same("null_energy", n_v, K-A*(f/A).diff(v)-kL/Y)
    same("null_energy", n_u+n_v, 2*(K+f*f-kL/Y))
    for term, target in ((rL, kL), (C, W*(K+mu)), (P, K+mu)):
        same("direct_product", term.subs(F, 0).doit(), target)

    # A general even seam, with no reflection condition on F.
    j4, f0, f1 = s.symbols("j4 f0 f1", real=True)
    ajet = 1+b*v**2/2+j4*v**4/24
    fjet = f0+f1*v
    cjet = mu*ajet**2-ajet*ajet.diff(v, 2)-2*ajet*ajet.diff(v)*fjet
    p0 = mu-b-2*(f1+f0*f0)
    c1 = cjet.diff(v).subs(v, 0)
    same("seam_jet", cjet.subs(v, 0), mu-b)
    same("seam_jet", c1, -2*b*f0)
    same("seam_jet", cjet.diff(v, 2).subs(v, 0),
         b**2-j4+2*b*p0+c1**2/b)

    # R12. Solve the u component with constant positive kinetic law.
    w = 1+b*v**2
    a = s.sqrt(w)
    c0 = s.symbols("c0", nonnegative=True)
    fixed = v*(b+c0+b/w)/2
    same("R12_obstruction", a.diff(v, 4).subs(v, 0), -3*b**2)
    same("R12_obstruction", -a.diff(v, 2)/a, -b/w**2)
    same("R12_obstruction", (C.subs(A, a).subs(f, fixed).subs(mu, b+c0)).doit(), c0)
    demand = b+c0-b/w**2-2*(fixed.diff(v)+fixed**2)
    same("R12_obstruction", demand.subs(v, 0), -2*b)
    check("R12_obstruction", demand.subs(v, 0) < 0)
    same("R12_tail", C.subs(A, a).doit(), mu*w-b/w-2*b*v*f)
    same("R12_tail", P.subs(A, a).doit(), mu-b/w**2-2*(f.diff(v)+f*f))
    s0 = s.sqrt(mu/2)
    same("R12_tail", s.limit((mu*w-b/w-2*b*v*s0)/w, v, s.oo), mu)
    same("R12_tail", s.limit((mu*w-b/w+2*b*v*s0)/w, v, s.oo), mu)

    # Exact product with variable D, and a local nonconstant warp seed.
    prod = mu*w-b/w
    same("variable_coupling", prod.diff(v, 2).subs(v, 0), 4*b*b+2*b*(mu-b))
    same("variable_coupling", prod/w, mu-b/w**2)
    delta = s.symbols("delta", positive=True)
    mu0, k0 = b+delta, -b-3*delta/4
    fprime = mu0+k0
    same("variable_coupling", fprime, delta/4)
    same("variable_coupling", mu0-b-2*fprime, delta/2)
    check("variable_coupling", fprime > 0)
    return {
        "checks": sum(counts.values()), "groups": dict(counts),
        "canonical_R12": "P(0)=-2*b, impossible for b>0",
        "whole_line": "C/(1+b*v**2) tends to mu=-Lambda",
        "variable_seed": "mu=b+delta, F''(0)=delta/4, P(0)=delta/2",
        "scope": "Symbolic identities. ODE existence and global comparison use the written proofs.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
