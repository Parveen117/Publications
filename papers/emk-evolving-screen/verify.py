"""Replay algebraic identities and counterexamples. No network or floats."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path

import sympy as sp

HOME = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("emk_screen", HOME / "screen.py")
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
M, R, I = sp.Matrix, sp.Rational, sp.eye
counts = Counter()


def test(name, flag):
    if not flag:
        raise ArithmeticError(name)
    counts[name] += 1


def eq(name, actual, expected):
    diff = actual - expected
    vals = list(diff) if isinstance(diff, sp.MatrixBase) else [diff]
    for expr in vals:
        if sp.sympify(expr).has(sp.Float) or sp.factor(expr) != 0:
            raise ArithmeticError((name, actual, expected, expr))
    counts[name] += 1  # each vector or matrix identity counts once


def rejected(name, fn):
    try:
        fn()
    except ValueError:
        counts[name] += 1
        return
    raise ArithmeticError("admitted " + name)


def square(v):
    return v.dot(v)


def price(p, q):
    return sp.trace((p - q).T * (p - q)) / 2


def cut_and_memory():
    k = sp.diag(1, -1)
    r = M([[0, -1], [1, 0]])
    l = r * k
    for u, v in [(k*k,I(2)), (r*r,-I(2)), (k*r,-r*k),
                 (l*l,I(2)), (k*l,-l*k)]:
        eq("EMK", u, v)
    cut = I(3).row_join(sp.zeros(3))
    eq("EMK", cut.T * cut, sp.kronecker_product((I(2)+k)/2, I(3)))
    e = M([[1, 0, 0]])
    visible = M([[1, 2, 0], [3, 4, 0]]) * cut
    hidden = M([[0, 1, 1]]) * cut
    erased = M([[0, 0, 0, 0, 1, 0]])
    w = sc.extend_record(cut, e, erased)["lost"]
    eq("cut_loss", cut * w, sp.zeros(3, 1))
    test("cut_loss", (erased * w)[0] != 0)
    for source in (sp.zeros(6, 1), M([3, 1, -4, 2, 0, 9])):
        for op in (e, I(3), M([[3, 1, 2], [1, 0, 3]])):
            eq("cut_loss", op*cut*source, op*cut*(source+w))
    cases = [(e, visible), (e, hidden), (e, e*cut),
             (e.col_join(2*e), visible.col_join(hidden)), (sp.zeros(0,3), I(3)*cut)]
    for rows, target in cases:
        update = sc.extend_record(cut, rows, target)
        add, p1 = update["extra"], update["next"]
        p0 = sc.projector(rows)
        d = (rows*cut).col_join(target).rank() - (rows*cut).rank()
        eq("record", update["factor"]*cut, target)
        eq("record", add.rows, d)
        eq("record", rows*add.T, sp.zeros(rows.rows, add.rows))
        eq("record", p1*p1, p1)
        eq("record", p1, sc.projector(rows.col_join(add)))
        eq("record", p1*p0, p0)
        eq("record", update["factor"] * p1, update["factor"])
        eq("record", 2*price(p0,p1), d)
        eq("record", sc.extend_record(cut, rows.col_join(add), target)["extra"].rows, 0)
    def append_order(first, second):
        rows = e.col_join(sc.extend_record(cut, e, first)["extra"])
        return sc.extend_record(cut, rows, second)["next"]
    eq("record_order", append_order(visible, hidden), append_order(hidden, visible))
    eq("record_order", append_order(visible, hidden), I(3))
    # The same cut, a different output basis and the transformed screen.
    frame = M([[1,1,0], [0,1,2], [0,0,1]])
    a = sc.extend_record(frame*cut, e*frame.inv(), visible)
    eq("basis", a["extra"].rows, 1)
    eq("basis", a["factor"]*frame*cut, visible)
    rejected("domain", lambda: sc.extend_record(cut, e, I(3)))
    rejected("domain", lambda: sc.extend_record(sp.zeros(3,6), e, visible))
    rejected("domain", lambda: sc.extend_record(cut, e, 0.5*visible))
    # A scaled exact response is arbitrarily cheap without a noise floor.
    t = sp.Symbol("t", positive=True)
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    q = M([a, b])
    plane = q*q.T
    eq("EMK", plane, (I(2)+(1-2*b*b)*k+2*a*b*l)/2)
    eq("EMK", price(sp.diag(1,0), plane), b*b)
    eq("infimum", sp.limit(b*b, t, 0), 0)
    return {"cut": "[I3 0]", "lost_direction": list(map(int,w)),
            "additions": [1,1,0,2,3], "cumulative_order_defect": 0}


def minimax():
    # Algebraic inversion of tau*b = d1 + d0*a.
    d0, d1, tau = sp.symbols("d0 d1 tau", positive=True)
    h = sp.sqrt(tau**2 + d0**2 - d1**2)
    a = (tau*h - d0*d1)/(tau**2 + d0**2)
    b = (tau*d1 + d0*h)/(tau**2 + d0**2)
    eq("inverse", a*a + b*b, 1)
    eq("inverse", tau*b, d1 + d0*a)
    delta = R(1,100)
    for x,y,z in [(0,1,1),(1,1,1),(0,1,7),(1,2,5),(2,3,4),
                  (delta,delta,3*delta)]:
        a,b = sc.optimal_pair(x,y,z)
        eq("gain", a*a+b*b, 1)
        eq("gain", z*b-x*a, y)
        test("gain", a >= 0 and 0 < b <= 1)
    for args in [(-1,1,2),(1,0,1),(1,2,1),(0.1,1,2)]:
        rejected("domain", lambda args=args: sc.optimal_pair(*args))
    tau = 3*delta
    a,b = sc.optimal_pair(delta,delta,tau)
    eq("threshold", a, R(4,5))
    eq("threshold", b, R(3,5))
    # Orthogonal paired tilts, including multiple hidden directions and nuisance.
    for k, d in [(1,1), (2,1), (2,2), (4,3), (4,4)]:
        n = k + d + 1
        g, z = I(n)[:,:d], I(n)[:,k:k+d]
        spare = I(n)[:,d:k]
        q = a*g+b*z
        screen = q.row_join(spare)
        p = I(n)[:,:k] * I(n)[:,:k].T
        nxt = screen*screen.T
        eq("paired", screen.T*screen, I(k))
        eq("paired", price(p,nxt), d*b*b)
        eq("paired", (q.T*nxt-a*g.T*p)/b, z.T)
        eq("paired", (I(n)-p)*nxt*(I(n)-p), b*b*z*z.T)
        eq("paired", nxt*I(n)[:,-1], sp.zeros(n,1))
        # Construct indistinguishable opposite histories, with full vector errors.
        v = M([1]+[0]*(d-1)) if d == 1 else M([R(3,5),R(4,5)]+[0]*(d-2))
        w = tau*z*v - delta*g*v
        eq("opposite", square(p*w), delta**2)
        eq("opposite", square(nxt*w), delta**2)
        eq("opposite", square(z.T*(w-(-w))), 4*tau**2)
    # Strictly smaller cost per residual, same noise budget, impossible tolerance.
    a2,b2 = R(12,13), R(5,13)
    q2 = M([a2,b2])
    w2 = M([-delta,5*delta])
    eq("underbid", q2.dot(w2), delta)
    test("underbid", b2*b2 < b*b and abs(w2[1]) > tau)
    # Weak-mode lower bound when D is not aligned with the screen axes.
    # k=3, d=2, D=span(3z1+4z2,z3); two small eigenvalues with one large.
    gains = [R(5,13),R(8,17),R(4,5)]
    cosines = [R(12,13),R(15,17),R(3,5)]
    cols = sp.diag(*cosines).col_join(sp.diag(*gains))
    weak = M([R(3,5),R(4,5),0])
    b0 = gains[1]
    size = (delta+delta*cosines[1])/b0
    old = M([-weak[i]*min(delta, size*gains[i]/cosines[i]) for i in range(3)])
    w = old.col_join(size*weak)
    test("weak_mode", square(old) <= delta**2)
    test("weak_mode", square(cols.T*w) <= delta**2)
    test("weak_mode", price(sp.diag(1,1,1,0,0,0), cols*cols.T) < 2*R(4,5)**2)
    eq("weak_mode", square(w[3:,:]), size**2)
    return {"first_and_second_error":"1/100", "tolerance":"3/100",
            "minimum_gain":str(b), "cost_per_direction":str(b*b),
            "cheaper_tilt_ambiguous_half_gap":str(w2[1])}


def feedback():
    delta, tau = R(1,100), R(3,100)
    z = M([0,0,1])
    p = sp.diag(1,1,0)
    cut = I(3).row_join(sp.zeros(3))
    for u,v in [(3,4), (4,-3), (-4,-3), (1,1), (0,0)]:
        seen = M([u,v,0])
        design = sc.follow([u,v],delta,delta,tau)
        rows = design["rows"]
        q = rows[1,:].T
        g = (q - R(3,5)*z)*R(5,4)
        nxt = rows.T*rows
        eq("feedback", rows*rows.T, I(2))
        eq("feedback", nxt*seen, seen)
        eq("feedback", g.dot(seen), 0)
        eq("feedback", price(p,nxt), R(9,25))
        test("feedback", design["fixed_fallback"] == (u == v == 0))
        # The screen is selected from a common noisy record, before z is read.
        for sign in (-1,1):
            source = (seen+sign*(tau*z-delta*g)).col_join(M([7,8,9]))
            w = cut*source
            eq("adaptive_pair", square(p*w-seen), delta**2)
            eq("adaptive_pair", square(nxt*w-seen), delta**2)
            eq("adaptive_pair", design["decoder"].dot(seen), 0)
            eq("adaptive_pair", z.dot(w), sign*tau)
        # A noiseless target reading and both extremal noise signs.
        for j in [-1,0,1]:
            w = seen + j*delta*g + R(7,3)*z
            y1 = nxt*w + j*delta*q
            eq("signed_decode", design["decoder"].dot(y1), R(7,3)+j*tau)
    rejected("domain", lambda: sc.follow([1],1,1,3))
    # Switching to a new source between exposures invalidates subtraction.
    q = M([R(4,5),0,R(3,5)])
    eq("mismatch", q.dot(M([0,0,4])), q.dot(M([3,0,0])))
    # A retained R11 loop. The hidden coordinate becomes inaccessible if C drops it.
    n = M([[0,0,0],[0,0,0],[2,-3,0]])
    h = sp.diag(0,0,1)
    x, y = I(3)+2*h, I(3)+R(1,2)*n
    loop = x*y*x.inv()*y.inv()
    eq("R11", h*n-n*h, n)
    eq("R11", loop, I(3)+n)
    eq("R11", p*loop,p)
    for probe in [I(3)[:,0], I(3)[:,1]]:
        eq("R11", (q.dot(loop*probe)-R(4,5)*probe[0])/R(3,5), z.dot(n*probe))
    return {"bright_pinned":True, "zero_branch":"declared fallback",
            "same_transcript_target_pair":["-3/100","3/100"],
            "R11_probe_results":[2,-3]}


def geometry():
    # A rational chart in t=delta/tau and w=tan(psi/2).
    t, w = sp.symbols("t w",real=True)
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    p = sp.diag(1,1,0)
    z = M([0,0,1])
    r = M([[0,-1,0],[1,0,0],[0,0,0]])
    om = 8*t/((1+t*t)**2*(1+w*w))
    for sign in [0,1,-1]:
        v = sign*w
        g = M([(1-v*v)/(1+v*v),2*v/(1+v*v),0])
        h = r*g
        q = a*g + b*z
        n = a*z - b*g
        frame = q.row_join(h)
        s = I(3) - n*n.T
        eq("moving_frame", s, frame*frame.T)
        eq("moving_frame", frame.T*frame, I(2))
        eq("moving_frame", price(p,s), b*b)
        eq("moving_frame", s*h,h)
        eq("moving_frame", q.cross(h),n)
        eq("moving_frame", frame.T*frame.diff(t), sp.zeros(2))
        eq("moving_frame", frame.T*frame.diff(w), sign*2*a*r[:2,:2]/(1+w*w))
        # Direct compressed commutator versus the independently differentiated frame.
        f = sc.curvature(s,t,w)
        eq("curvature", f, sign*om*(q*h.T-h*q.T))
        eq("curvature", f.T, -f)
        eq("curvature", (frame.T*frame.diff(w)).diff(t), frame.T*f*frame)
        eq("curvature", s*f*s,f)
        eq("density", (q.T*f*h)[0].subs({t:R(1,3),w:0})/2, sign*R(27,25))
        eq("curvature", f[0,1].subs({t:R(1,3),w:0}), sign*R(216,125))
    eq("cost_area", sp.diff(b*b,t)/(2*a), -sp.diff(a,t))
    eq("cost_area", -sp.diff(a,t)*2/(1+w*w), om)
    eq("cost_area", sp.integrate(2/(1+w*w),(w,-sp.oo,sp.oo)), 2*sp.pi)
    eq("cost_area", (1-a).subs(t,R(1,3)), R(1,5))
    eq("cost_area", sp.integrate(-sp.diff(a,t),(t,0,R(1,3))), R(1,5))
    eq("cost_area", (1-a.subs(t,R(1,3))**2),R(9,25))
    # Cartesian control chart (u,v)=(t cos psi,t sin psi).
    u,v = sp.symbols("u v",real=True)
    den = 1+u*u+v*v
    n = M([-2*u,-2*v,1-u*u-v*v])/den
    eq("cartesian", n.dot(n),1)
    eq("cartesian", n.dot(n.diff(u).cross(n.diff(v))),4/den**2)
    eq("cartesian", (I(3)-n*n.T).subs({u:0,v:0}),p)
    # An annulus bounded away from the gain-zero singularity of the decoder.
    eq("flux", sp.integrate(-sp.diff(a,t),(t,R(1,3),R(1,2))), R(1,5))
    # Both choices of sign in the bright-preserving law give positive winding.
    a0,b0 = R(4,5),R(3,5)
    for gx,gy in [(R(3,5),R(4,5)),(0,1),(1,0)]:
        g = M([gx,gy,0])
        h = r*g
        for direction in (g,-g):
            q = a0*direction + b0*z
            plane = q*q.T+h*h.T
            eq("preserve", plane*h,h)
            eq("preserve", price(p,plane),R(9,25))
            eq("preserve", q.dot(h),0)
        # A repeatable target must also decode when the bright row is not preserved.
        for partner in (M([1,0,0]),g,M([gx,-gy,0])):
            q = a0*partner + b0*z
            eq("matched_decode",(q.T - a0*partner.T*p)/b0,z.T)
    # No same-direction defect even for a moving plane.
    eq("one_control", sc.curvature(I(3)-n*n.T,u,u), sp.zeros(3))
    return {"cost":"9/25","optimal_signed_density_dt_dpsi_at_t=1/3":
            ["0","27/25","-27/25"],"positive_return_turns":"1/5",
            "positive_return_degrees":72,"negative_return_degrees":-72}


def generate():
    counts.clear()
    results = {"cut":cut_and_memory(), "minimax":minimax(),
               "feedback":feedback(), "geometry":geometry()}
    hashes = {name:hashlib.sha256((HOME/name).read_text(
        encoding="utf-8").encode("utf-8")).hexdigest()
        for name in ["screen.py","verify.py","THEOREM.md","CURVATURE.md"]}
    return {"scope":"Symbolic identities and finite controls, no measured data",
            "sha256_utf8_lf":hashes, "results":results, "groups":dict(counts),
            "checks":sum(counts.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a fresh reference file")
    parser.add_argument("--reference",type=Path,default=HOME/"certificate.json")
    args = parser.parse_args()
    record = generate()
    data = json.dumps(record,sort_keys=True,indent=2,allow_nan=False)+"\n"
    if args.write:
        with args.write.open("x",encoding="utf-8") as out:
            out.write(data)
        print("Wrote",args.write)
    elif args.reference.read_text(encoding="utf-8") != data:
        raise SystemExit("FAIL changed result, source, theorem or reference")
    else:
        print("PASS exact replay")
    print(record["checks"], "checks in",len(record["groups"]),"groups")


if __name__ == "__main__":
    main()
