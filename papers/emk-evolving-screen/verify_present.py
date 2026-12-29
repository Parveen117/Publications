"""Read-only replay by default. Exact tests for ES-8 through ES-12."""
import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


live = module("present")
old = module("screen")
M, I, R = sp.Matrix, sp.eye, sp.Rational
TALLY = Counter()
A, B, D = R(4, 5), R(3, 5), R(1, 100)


def check(group, condition):
    if not condition:
        raise ArithmeticError(group)
    TALLY[group] += 1


def equal(group, actual, expected):
    diff = actual - expected
    entries = list(diff) if isinstance(diff, sp.MatrixBase) else [diff]
    for entry in entries:
        if sp.sympify(entry).has(sp.Float) or sp.simplify(entry) != 0:
            raise ArithmeticError((group, actual, expected))
    TALLY[group] += 1


def rejects(fn):
    try:
        fn()
    except ValueError:
        TALLY["invalid_inputs"] += 1
        return
    raise ArithmeticError("invalid input was accepted")


def turns():
    k, r = sp.diag(1,-1), M([[0,-1],[1,0]])
    p = (I(2)+k)/2
    equal("native", k*r, -r*k)
    equal("native", p*r*p, sp.zeros(2))
    equal("native", p*r*(I(2)-p)*r*p, -p)
    # Rational parametrization of all rotations except -I, tested separately.
    t = sp.symbols("t", real=True)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    u = c*I(2)+s*r
    equal("elimination", u.T*u, I(2))
    equal("elimination", u**2-2*c*u, -I(2))
    equal("elimination", p*u*u*p-(p*u*p)**2, -s*s*p)
    equal("elimination", p*(p*u-u*p)**2*p, s*s*p)
    # A same-endpoint history that no current receiver can distinguish.
    l = r*k
    e = I(2)[:,0]
    equal("erasure", k*k*e, l*l*e)
    check("erasure", p*k*e != p*l*e)
    for co, si in [(1,0),(-1,0),(0,1),(0,-1),(A,B),(-B,A)]:
        obs = M([[1,0],[co,-si]])
        equal("minimal_rank", obs.rank(), 1+int(si != 0))
        for x, y, z in [(0,0,0),(2,-3,4),(-1,5,8),(R(1,3),6,R(-5,4))]:
            w = M([x,y,z])
            w1 = live.propagate(w,co,si)
            w2 = live.propagate(w1,co,si)
            equal("recurrence", w2[0], 2*co*w1[0]-x)
            equal("inverse", live.propagate(w1,co,-si), w)
            equal("spectator", w2[1], y)
    a0 = live.propagate((1,4,-2))
    b0 = live.propagate((-1,4,-2))
    equal("visible_alias", a0[:2,:], b0[:2,:])
    equal("visible_alias", live.propagate(a0)[0], -1)
    equal("visible_alias", live.propagate(b0)[0], 1)
    return {"same_current_visible":[2,4], "next_first_coordinates":[-1,1],
            "quarter_turn_additional_visible_delays":1}


def receiver():
    # Test ordinary, zero, antipodal and non-Pythagorean directions.
    for x, y in [(3,4),(-3,-4),(0,0),(1,0),(0,-2),(1,1),(R(2,3),R(-1,2))]:
        for b in [B,A,R(5,13)]:
            rows = live.ports(x,y,b)
            plane = rows.T*rows
            p = M([x,y,0])
            equal("preservation", plane*p, p)
            equal("ports", rows*rows.T, I(2))
            equal("ports", plane[2,2], b*b)
            for z in (-2,5):
                w = M([x,y,z])
                past = live.propagate(w,0,-1)
                obs = live.observe(w,b)
                equal("past_from_present", live.decode(obs,b), past[0])
                equal("past_from_present", obs[0], sp.sqrt(x*x+y*y))
                equal("noise_extremum", live.decode(obs+M([0,D]),b)-z, D/b)
    # A current vector is preserved geometrically but its azimuth is not logged.
    equal("angle_alias", live.observe((3,4,2),B), live.observe((-4,3,2),B))
    check("angle_alias", live.ports(3,4,B) != live.ports(-4,3,B))
    # Perfect noiseless decoding without preserving the vector.
    for x,y in [(3,4),(0,2),(-4,3)]:
        rows = live.ports(x,y,B,B,A)
        p = M([x,y,0])
        check("oblique", rows.T*rows*p != p)
        out = rows*M([x,y,-7])
        equal("oblique", out[1]/B-out[0], -7)
    equal("oblique", 1/B**2+1, R(34,9))
    # Fixed receiving rows cannot separate a displacement along the normal.
    fixed = live.ports(1,0,B)
    equal("fixed_blind", fixed*M([0,-B,A]), sp.zeros(2,1))
    # Fixed receiver plus side information can subtract the baseline.
    for x,y,z in [(2,-5,3),(-3,7,8)]:
        out = fixed*M([x,y,z])
        equal("baseline_control", (out[1]-A*y)/B, z)
    rejects(lambda: live.propagate([1,2,3],1,1))
    rejects(lambda: live.ports(0,0,B,1,1))
    rejects(lambda: live.ports(1,2,1))
    rejects(lambda: live.decode([0,1],0))
    rejects(lambda: live.observe([1,0.5,1],B))
    rejects(lambda: live.pair_radius(0,0,-1,B))
    return {"gain":str(B), "error_bound":str(D), "optimal_radius":str(D/B),
            "noiseless_oblique_noise_gain_squared":"34/9"}


def ambiguity():
    # Pairs actually touching at their common midpoint, in both offset orders.
    for du in (0,D,2*D,-2*D,R(3,5)*2*D):
        for df in (0,R(3,10),R(-1,5)):
            radius = live.pair_radius(du,df,D,B)
            dz = (-1 if df >= 0 else 1)*2*radius
            diff = M([du,df+B*dz])
            equal("touching_disks", diff.dot(diff),4*D**2)
            equal("touching_disks", abs(dz)/2, radius)
            equal("touching_disks", live.pair_radius(-du,-df,D,B),radius)
    check("strip_gap", live.pair_radius(3*D,0,D,B) is None)
    equal("noise_floor", live.pair_radius(0,0,D,B), R(1,60))
    equal("noise_floor", live.pair_radius(0,A*2,D,B), R(27,20))
    # Sharp oblique control, realized by two actual inputs and one observation.
    # Change visible radius by (2D * 3/sqrt(34))/A and use opposite signs
    # for the vertical and horizontal output differences.
    du = 6*D/sp.sqrt(34)
    dz = -2*D*sp.sqrt(34)/3
    offset = R(3,5)*du
    diff = live.ports(1,0,B,B,A)*M([du/A,0,dz])
    equal("oblique_extremum", diff, M([du,offset+B*dz]))
    equal("oblique_extremum", diff.dot(diff), 4*D**2)
    equal("oblique_extremum", abs(dz)/2, D*sp.sqrt(34)/3)
    # Algebra behind the quadratic modulus and the finite subdivision bound.
    s, delta = sp.symbols("s delta",positive=True)
    root = sp.sqrt(4*delta**2-s*s)
    equal("modulus",(2*delta-root)*(2*delta+root),s*s)
    n = sp.symbols("n",positive=True)
    equal("modulus", n*(s/n)**2/(2*delta),s**2/(2*delta*n))
    equal("modulus", sp.limit(s**2/(2*delta*n),n,sp.oo),0)
    for turns in (1,2,5,8):
        du = D/R(turns)
        upper = 2*D-sp.sqrt(4*D**2-du**2)
        check("subdivision", 0 < turns*upper <= D/(2*turns))
    # The threshold radius can occur as an aligned pair at the origin.
    tau = R(1,30)
    boundary_r = 2*(B*tau-D)/A
    equal("alignment_threshold", boundary_r,R(1,40))
    equal("alignment_threshold", live.pair_radius(0,A*boundary_r,D,B),tau)
    check("alignment_threshold", live.pair_radius(0,A*(boundary_r+D),D,B)>tau)
    return {"aligned_radius_at_length_2":"27/20",
            "oblique_attained_radius":"sqrt(34)/300"}


def geometry():
    # Coordinate-free coefficient from projections, in an orthonormal frame
    # at a general point g=e1, with beta=b varying and dpsi/dphi=m.
    a,b,m = sp.symbols("a b m",real=True)
    e,g,j = I(3)[:,2], I(3)[:,0], I(3)[:,1]
    normal = a*e-b*g
    q = a*g+b*e
    plane = I(3)-normal*normal.T
    db = -b*e/a-g
    dphi = -b*m*j
    deriv_b = -db*normal.T-normal*db.T
    deriv_phi = -dphi*normal.T-normal*dphi.T
    curvature = plane*(deriv_b*deriv_phi-deriv_phi*deriv_b)*plane
    poly = sp.cancel(a*((q.T*curvature*j)[0]-m*b/a))
    equal("compressed_commutator", sp.rem(poly, a*a+b*b-1,a), 0)
    # Independent Cartesian differentiation of the old ES-6 projector routine.
    t,w = sp.symbols("t w",real=True)
    g0 = M([(1-w*w)/(1+w*w),2*w/(1+w*w),0])
    a0,b0 = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    n = a0*e-b0*g0
    surface = I(3)-n*n.T
    f = old.curvature(surface,t,w)
    for val,den in [(R(1,3),R(27,25)),(R(1,2),R(32,25))]:
        f0 = f.subs({t:val,w:0})
        row = (a0*g+b0*e).subs(t,val)
        equal("independent chart", (row.T*f0*j)[0]/2, den)
        equal("independent chart", f0.T,-f0)
    equal("flux", sp.integrate(4*t/(1+t*t)**2,
                              (t,R(1,3),R(1,2))), R(1,5))
    # A finite commutator of three current screen settings, with no loop register.
    def project(x,y,gain):
        rows = live.ports(x,y,gain)
        return rows.T*rows
    p0 = project(0,-1,B)
    p1 = project(0,-1,A)
    p2 = project(1,0,B)
    area = p0*(p1*p2-p2*p1)*p0
    equal("finite_order", area, R(252,3125)*((A*g+B*e)*j.T-j*(A*g+B*e).T))
    equal("finite_order", area.T,-area)
    same_meridian = project(0,-1,R(5,13))
    equal("finite_order", p0*(p1*same_meridian-same_meridian*p1)*p0, sp.zeros(3))
    # Exactly check the quarter-turn degrees and the modulo-one alias.
    rot = M([[0,-1],[1,0]])
    ray = M([A,B])
    def multiply(u,v):
        return M([u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]])
    def power(u,k):
        out = M([1,0])
        if k < 0:
            u = M([u[0],-u[1]])
        for _ in range(abs(k)):
            out = multiply(out,u)
        return out
    for k in [1,-3,5]:
        equal("quarter_covariance", power(rot*ray,k),rot*power(ray,k))
        equal("quarter_covariance", power(ray,k).dot(power(ray,k)),1)
    check("quarter_covariance", power(rot*ray,2) != rot*power(ray,2))
    equal("whole_turn_alias", 5*(1-A), 1)
    equal("whole_turn_alias", 5*(1-B), 2)
    equal("whole_turn_alias", 5*(A-B), 1)
    # A diagonal non-recovering rule g=p/|p| has the same winding as
    # g=Rp/|p|, yet its terminal records can coincide for different targets.
    along = live.ports(1,0,B,1,0)
    equal("winding_insufficient", along*M([3,0,-4]), sp.zeros(2,1))
    return {"flux_in_turns":"1/5", "finite_order_coefficient":"252/3125",
            "quarter_equivariant_degrees":[1,-3,5]}


def record():
    TALLY.clear()
    results = {"dynamics":turns(), "receiver":receiver(),
               "ambiguity":ambiguity(), "geometry":geometry()}
    names = ["present.py","verify_present.py","screen.py","PRESENT.md","WINDING.md"]
    hashes = {p:sha256((HERE/p).read_text(encoding="utf-8").encode()).hexdigest()
              for p in names}
    return {"scope":"ES-8 to ES-12, mathematical checks and synthetic controls",
            "checks":sum(TALLY.values()),"groups":dict(TALLY),
            "results":results,"sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="create a fresh reference")
    parser.add_argument("--reference", type=Path, default=HERE/"present.json")
    args = parser.parse_args()
    r = record()
    data = json.dumps(r, sort_keys=True, indent=2, allow_nan=False)+"\n"
    if args.write is not None:
        with args.write.open("x",encoding="utf-8") as out:
            out.write(data)
        print("Created",args.write)
    elif args.reference.read_text(encoding="utf-8") != data:
        raise SystemExit("FAIL changed source, calculation or reference")
    else:
        print("PASS exact ES-8 to ES-12 replay")
    print(r["checks"],"checks in",len(r["groups"]),"groups")


if __name__ == "__main__":
    main()
