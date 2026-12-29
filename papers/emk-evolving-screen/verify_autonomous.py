"""Offline exact verification of ES-13 to ES-18. No floating point assertions."""
import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def load(filename):
    spec = importlib.util.spec_from_file_location(filename, HERE / (filename + ".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


model = load("autonomous")
prior = load("present")
screen_geometry = load("screen")
I, K, R, L, P, N = model.I, model.K, model.R, model.L, model.P, model.N
A, B, T, U, M = model.A, model.B, model.T, model.U, model.M
mat, eye, rat = sp.Matrix, sp.eye, sp.Rational
counts = Counter()


def check(group, ok):
    if not ok:
        raise ArithmeticError(group)
    counts[group] += 1


def eq(group, lhs, rhs):
    delta = lhs - rhs
    vals = list(delta) if isinstance(delta, sp.MatrixBase) else [delta]
    for val in vals:
        if sp.sympify(val).has(sp.Float) or sp.factor(val) != 0 and sp.simplify(val) != 0:
            raise ArithmeticError((group, lhs, rhs, val))
    counts[group] += 1


def reject(fn):
    try:
        fn()
    except ValueError:
        counts["invalid"] += 1
        return
    raise ArithmeticError("expected rejection")


def closure():
    eq("completion", P-R*P*R, I)
    eq("completion", P.T*P+(P*R).T*P*R,I)
    eq("completion", P.col_join(P*R).rank(),2)
    eq("completion", P.col_join(P*K).rank(),1)
    # The common invariant symmetric forms constitute a one-dimensional space.
    d,e,f = sp.symbols("d e f", real=True)
    h = mat([[d,e],[e,f]])
    invariants = list(K.T*h*K-h) + list(R.T*h*R-h)
    check("calibration", sp.linsolve(invariants, (d,e,f)) == sp.FiniteSet((f,0,f)))
    gain = sp.Symbol("gain",positive=True)
    scale = sp.diag(1,gain)
    rel = scale*R*scale.inv()
    metric = scale.inv().T*scale.inv()
    eq("calibration", rel**2,-I)
    eq("calibration", rel.T*metric*rel,metric)
    eq("calibration", rel.T*rel, sp.diag(gain**2,1/gain**2))
    # All turns in the rational chart, plus the missing half-turn.
    t = sp.Symbol("t",real=True)
    for c,s in [((1-t*t)/(1+t*t), 2*t/(1+t*t)),(-1,0)]:
        rot = c*I+s*R
        eq("turns",(P*rot*N).T*(P*rot*N),s*s*N)
        eq("turns", P*(P*rot-rot*P)**2*P,s*s*P)
        eq("turns", P*rot*P*rot*P-P*rot**2*P,s*s*P)
    for x,z in [(3,4),(-3,4),(0,5),(5,0)]:
        for c,s in [(1,0),(0,1),(rat(4,5),rat(3,5)),(rat(5,13),rat(-12,13))]:
            lo,hi = model.next_interval(x,5,c,s)
            vals = [(P*(c*I+s*R)*mat([x,v]))[0] for v in [z,-z]]
            eq("radius",lo,min(vals))
            eq("radius",hi,max(vals))
            eq("radius",((hi-lo)/2)**2,s*s*(25-x*x))
    reject(lambda: model.next_interval(4,3,1,0))
    reject(lambda: model.next_interval(0,1,1,1))
    pair = model.next_interval(3,5,rat(4,5),rat(3,5))
    return {"visible_futures":list(map(str,pair)),
            "minimum_worst_case_error":str((pair[1]-pair[0])/2)}


def orbit_margin():
    # Generate the word orbit without supplying an alphabet of state labels.
    states = {(1,0)}
    while True:
        after = states | {tuple(step*mat(w)) for step in (K,R) for w in states}
        if after == states:
            break
        states = after
    eq("finite_orbit",len(states),4)
    proj = (I+rat(4,5)*K+rat(3,5)*L)/2
    eq("finite_orbit",proj, mat([[9,3],[3,1]])/10)
    eq("finite_orbit",proj*proj,proj)
    gaps = []
    for row,cost in [(proj,rat(1,10)),(L*proj*L,rat(9,10))]:
        eq("finite_orbit",sp.trace((row-P)**2)/2,cost)
        ds = [v.dot(v) for v in (row*(mat(i)-mat(j))
                                  for i,j in combinations(sorted(states),2))]
        eq("finite_orbit",min(ds),rat(2,5))
        gaps.append(str(min(ds)/4))
    # Strictly suboptimal normalized directions and midpoint ambiguity.
    for row in [mat([1,0]), mat([3,4])/5,mat([1,1])/sp.sqrt(2)]:
        outputs = sorted(row.dot(mat(v)) for v in states)
        check("finite_controls",min((j-i)**2/4 for i,j in combinations(outputs,2)) < rat(1,10))
    eq("finite_controls",(3/sp.sqrt(10)-1/sp.sqrt(10))/2,1/sp.sqrt(10))
    return {"states":len(states),"squared_unit_margins":gaps}


def order():
    eq("branches",A,(R-L)/2)
    eq("branches",B,(R+L)/2)
    for actual, expected in [(A*A,sp.zeros(2)),(B*B,sp.zeros(2)),(A*B,-P),
                             (B*A,-N),(A*B-B*A,-K)]:
        eq("branches",actual,expected)
    x,y = sp.symbols("x0:4"),sp.symbols("y0:4")
    def element(c):
        return sum((v*m for v,m in zip(c,(I,K,A,B))),sp.zeros(2))
    X,Y = element(x),element(y)
    eq("signed_order",P*X*Y*P-P*X*P*Y*P,-x[2]*y[3]*P)
    eq("signed_order",P*(X*Y-Y*X)*P,(x[3]*y[2]-x[2]*y[3])*P)
    u,v = sp.symbols("u v",real=True)
    h,g = I+u*A,I+v*B
    eq("shears",h.T*R*h,R)
    eq("shears",g.T*R*g,R)
    eq("shears",P*(g*h*g.inv()*h.inv()-I)*P,u*v*P)
    eq("shears",P*(h*g-g*h)*P,-u*v*P)
    eq("controls",(u*R)*(v*R)-(v*R)*(u*R),sp.zeros(2))
    check("controls", (I+A).T*(I+A) != I)
    return {"AB_visible":-1,"BA_visible":0,"loop_coefficient":1}


def geometry():
    x,y,z = sp.symbols("x y z",real=True)
    w = mat([x,y,z])
    r2 = w.dot(w)
    # Differentiate an orthoprojector directly, independent of the determinant derivation.
    for transform in (T,eye(3)):
        v = transform*w
        q = eye(3)-v*v.T/r2
        eq("reference",q*v,sp.zeros(3,1))
        eq("reference",q*q,q)
        eq("reference",q.T,q)
        # The skew matrix [v]_cross maps a column to v cross that column.
        cross = mat([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
        for i,j,k in [(x,y,z),(y,z,x),(z,x,y)]:
            comm = screen_geometry.curvature(q,i,j)
            eq("projector_field",comm,-k*cross/r2**2)
        eq("reference",q*w,sp.zeros(3,1) if transform==eye(3) else w-v*z*z/r2)
    rho = sp.Symbol("rho",positive=True)
    r = sp.sqrt(rho**2+z**2)
    v = rho*z/r
    eq("sensitivity",v.diff(z), (rho/r)**3)
    eq("sensitivity",v.diff(z)*z/rho**3,z/r**3)
    eq("sensitivity",rho**2-v**2,rho**4/r**2)
    u = sp.Symbol("u",positive=True)
    s = sp.Symbol("s",real=True)
    inv = u*s/sp.sqrt(u*u-s*s)
    eq("sensitivity",inv.diff(s),u**3/(u*u-s*s)**rat(3,2))
    # A scale-free steering rule using only the visible ray.
    v = mat([3*y,-3*x,4*sp.sqrt(x*x+y*y)])
    ray = eye(3)-v*v.T/(25*(x*x+y*y))
    eq("ray_flat",x*ray.diff(x)+y*ray.diff(y),sp.zeros(3))
    eq("ray_flat",screen_geometry.curvature(ray,x,y),sp.zeros(3))
    eq("propagation",M,mat([[1,0,0],[0,0,1],[0,-1,0]]))
    eq("propagation",M**4,eye(3))
    eq("propagation",M*T,T*U)
    eq("propagation",U.det(),1)
    eq("propagation",U.T*U,eye(3))
    eq("propagation",U*w/(U*w).dot(U*w)**rat(3,2),U*(w/r2**rat(3,2)))
    # Transport the full operator and compare in a common coordinate frame.
    parent = eye(3)-(T*w)*(T*w).T/r2
    child = parent.subs({x:-z, z:x}, simultaneous=True)
    eq("operator_transport",child,M*parent*M.T)
    for i,j in ((x,y),(y,z),(z,x)):
        def comm(frame):
            left,right = frame.diff(i),frame.diff(j)
            return frame*(left*right-right*left)*frame
        result = comm(child)-M*comm(parent)*M.T
        eq("operator_transport",result.applyfunc(sp.cancel), sp.zeros(3))
    return {"curvature_components":"(x,y,z)/norm(w)^3", "orbit_period_divides":4}


def trial():
    start = mat([3,4,12])
    path = []
    for seed in [start, mat([1,1,0]),mat([-3,4,-12]),mat([0,5,-7])]:
        state = seed
        q = model.screen(seed)
        for _ in range(4):
            test = model.read(state)
            ports = test["ports"]
            u,v = test["reading"]
            eq("ports",ports*ports.T,eye(2))
            eq("ports",ports.T*ports,q)
            eq("ports",q*state,ports.T*test["reading"])
            eq("inverse",model.inverse_z(u,v),state[2])
            eq("inverse",model.inverse_z(u,v),prior_coordinate(state))
            eq("gain",test["frozen_gain"]**3,test["total_gain"])
            eq("gain",ports[1,2],test["frozen_gain"])
            eq("gain",test["curvature_xy"],state[2]*test["total_gain"]/u**3)
            eq("closed_screen",model.screen(state),q)
            eq("closed_screen",prior.propagate(state),U*state)
            eq("closed_screen",model.screen(2*state),q)
            scaled = model.read(2*state)
            eq("scaling",scaled["radius"],2*test["radius"])
            eq("scaling",4*scaled["curvature_xy"],test["curvature_xy"])
            eq("scaling",scaled["total_gain"],test["total_gain"])
            # The perpendicular, unturned reference has no output.
            blind = eye(3)-state*state.T/state.dot(state)
            eq("blind_control",blind*state,sp.zeros(3,1))
            if seed == start:
                path.append(str(test["curvature_xy"]))
            q = model.next_screen(q)
            state = U*state
        eq("return",state,seed)
        eq("return",q,model.screen(seed))
    example = model.read(start)
    u,v = example["reading"]
    eq("example", u, 5)
    eq("example", v, rat(60,13))
    eq("example", example["radius"],5/(13*sp.sqrt(2)))
    eq("example", example["total_gain"],rat(125,2197))
    # Foot on the two boundary lines, and approach from the interior.
    for sign in (-1,1):
        foot = mat([(u+v)/2,sign*(u+v)/2])
        delta = foot-mat([u,sign*v])
        eq("wedge",delta.dot(delta),example["radius"]**2)
        for k in [2,10,100]:
            point = foot-delta/k
            recovered = model.inverse_z(*point)
            check("wedge",sign*recovered>12)
        reject(lambda: model.inverse_z(*foot))
    lo,hi = model.inverse_bounds(u,v,rat(1,13))
    eq("interval",lo,295/sp.sqrt(744))
    eq("interval",hi,305/sp.sqrt(504))
    reject(lambda: model.inverse_bounds(u,v,rat(5,13)))
    reject(lambda: model.inverse_bounds(u,v,-1))
    reject(lambda: model.screen([0,0,0]))
    reject(lambda: model.read([0,0,3]))
    reject(lambda: model.read([1.5,2,3]))
    eq("axis",model.screen([0,0,3]),sp.diag(1,1,0))
    return {"input":[3,4,12], "outputs":list(map(str,example["reading"])),
            "frozen_gain":str(example["frozen_gain"]),"total_gain":str(example["total_gain"]),
            "stability_radius":str(example["radius"]),"xy_orbit":path}


def prior_coordinate(state):
    return prior.propagate(state,0,-1)[0]


def record():
    counts.clear()
    results = {"closure":closure(), "orbit_margin":orbit_margin(),
               "branch_order":order(), "geometry":geometry(), "trial":trial()}
    sources = ["autonomous.py","verify_autonomous.py","AUTONOMY.md",
               "SELF_RESPONSE.md","screen.py","present.py"]
    hashes = {p:sha256((HERE/p).read_text(encoding="utf-8").encode()).hexdigest()
              for p in sources}
    return {"scope":"ES-13 to ES-18, exact algebra and finite controls only",
            "checks":sum(counts.values()),"groups":dict(counts),
            "results":results,"sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a new reference file")
    parser.add_argument("--reference",type=Path,default=HERE/"autonomous.json")
    args = parser.parse_args()
    r = record()
    data = json.dumps(r,sort_keys=True,indent=2,allow_nan=False)+"\n"
    if args.write is not None:
        with args.write.open("x",encoding="utf-8") as stream:
            stream.write(data)
        print("Wrote",args.write)
    elif args.reference.read_text(encoding="utf-8") != data:
        raise SystemExit("FAIL changed proof, implementation or reference")
    else:
        print("PASS exact ES-13 to ES-18 replay")
    print(r["checks"], "checks in",len(r["groups"]),"groups")


if __name__=="__main__":
    main()
