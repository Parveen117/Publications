"""Exact replay for ES-19–24. No simulation, downloads or floating tolerances."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

import sympy as s

HOME = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HOME / (name+".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


emk, meter = load("autonomous"), load("residue")
I, A, B, T = emk.I, emk.A, emk.B, emk.T
M, Q = s.Matrix, s.Rational
counts = Counter()


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    counts[key] += 1


def equal(key, lhs, rhs):
    diff = lhs-rhs
    entries = list(diff) if isinstance(diff, s.MatrixBase) else [diff]
    for e in entries:
        if s.sympify(e).has(s.Float) or (s.factor(e) != 0 and s.simplify(e) != 0):
            raise ArithmeticError((key, lhs, rhs))
    counts[key] += 1


def reject(fn):
    try:
        fn()
    except ValueError:
        counts["invalid"] += 1
        return
    raise ArithmeticError("expected rejection")


def loop(a,b):
    return (I+b*B)*(I+a*A)*(I-b*B)*(I-a*A)


def words():
    a,b = s.symbols("a b",real=True)
    z = a*b
    c = loop(a,b)
    equal("exponential",(a*A).exp(), I+a*A)
    equal("exponential",(b*B).exp(), I+b*B)
    equal("loop",c,M([[1+z,a*z],[b*z,1-z+z*z]]))
    equal("loop",c.det(),1)
    equal("loop",s.trace(c),2+z**2)
    equal("loop",c**2-(2+z*z)*c+I,s.zeros(2))
    equal("loop",(c[0,0]-c.inv()[0,0])/2,z-z*z/2)
    equal("loop",(c[0,0]+c.inv()[0,0])/2-1,z*z/2)
    check("blind",loop(1,2)!=I and loop(1,2)[0,0]==loop(1,2).inv()[0,0])
    equal("control", (I+a*A)*(I+b*A),I+(a+b)*A)
    check("control",(I+A)*I[:,1]!=I[:,1])
    equal("control",((I+A)*(I+B))**3,-I)
    check("control",(I+A)*(I+B)!=(I+B)*(I+A))
    equal("control", c*c.inv(),I)
    # Full factorial matrix from the sign labels in the acquisition file.
    table = M([[1,o,i,j,o*i,o*j,i*j,o*i*j] for o,i,j in meter.SIGNS])
    equal("contrast",table.T*table,8*s.eye(8))
    values = M([(loop(i*a,j*b)**o)[0,0] for o,i,j in meter.SIGNS])
    equal("contrast",(table.T*values)[7]/8,z)
    equal("contrast",values-table[:,7]*z,
          table[:,0]*(1+z*z/2)-table[:,1]*z*z/2)
    t = s.symbols("t", positive=True)
    p = t-1/t
    d = (t+1)/(t*t+1)
    equal("spectral", t*t+1/t**2, 2+p*p)
    equal("spectral", d*t**2+(1-d)/t**2,1+p)
    equal("spectral",(loop(1,Q(3,2))-4*I).det(),0)
    # Exact finite repetitions; no extrapolated data in this replay.
    for n in [1,2,3,4,5,8,12]:
        N = n*n
        a0,b0 = Q(1,n),Q(2*N+1,n*(N+1))
        t0 = 1+Q(1,N)
        coef = (t0+1)/(t0*t0+1)
        c0 = loop(a0,b0)
        equal("repetition",a0*b0,t0-1/t0)
        check("repetition",0<a0*b0<Q(2,N))
        equal("repetition",(c0-t0**2*I).det(),0)
        obs = (c0**N)[0,0]
        equal("repetition", obs, coef*t0**(2*N)+(1-coef)/t0**(2*N))
        check("repetition", Q(5,2) <= (1+a0*b0)**N <= obs < 9)
        equal("horizon",s.Rational(meter.accumulated(str(a0*b0),N)),obs-1)
    small = F(201,10100)
    hundred = meter.accumulated(small,100)+1
    equal("horizon",s.Rational(hundred),(loop(Q(1,10),Q(201,1010))**100)[0,0])
    check("horizon", F(72,10) < hundred < F(73,10))
    check("horizon", meter.repeat_decision((small,small),1,"1/50")=="within_tolerance")
    check("horizon", meter.repeat_decision((small,small),100,"1/50")=="exceeds_tolerance")
    check("horizon", meter.repeat_decision((0,small),100,"1/50")=="unresolved")
    check("horizon", meter.repeat_decision((0,1),0,0)=="within_tolerance")
    reject(lambda: meter.repeat_decision((-1,1),1,1))
    reject(lambda: meter.accumulated(1,-1))
    return {"small_loop":"201/10100","hundred_loop_reading_open_bounds":["36/5","73/10"],
            "one_loop_blind_z":2,"fourfold_one_loop_threshold":"3/2",
            "verified_loop_counts":[1,4,9,16,25,64,144]}


def measurement():
    raw = json.loads((HOME/"synthetic_loop.json").read_text())
    rows = raw["samples"]
    for row in rows:
        actual = loop(Q(row["first"],2),Q(row["second"],2))**row["order"]
        equal("fixture",actual[0,0],Q(row["reading"]))
    expected = {"observed":"1/4","error_budget":"3/200",
                "signed_interval":["47/204","53/196"],
                "minimum_undiscardable":"47/204","maximum_possible":"53/196",
                "sign":"+","decision":"unresolved"}
    check("assessment",meter.assess(**raw)==expected)
    check("assessment",meter.assess(**dict(raw,samples=rows[::-1]))==expected)
    for tol, decision in [("1/5","exceeds_tolerance"),("3/10","within_tolerance"),
                          ("53/196","within_tolerance"),("47/204","unresolved")]:
        got = meter.assess(**dict(raw,tolerance=tol))
        check("decision",got["decision"]==decision)
    for sign in [-1,1]:
        altered = []
        for row in rows:
            o,i,j = (row[k] for k in ("order","first","second"))
            offset = 5+o-3*i+9*j+o*i+3*o*j+4*i*j
            altered.append(dict(row,reading=str(offset+sign*F(row["reading"]))))
        out = meter.assess(**dict(raw,samples=altered))
        check("bias",F(out["observed"])==sign*F(1,4))
        check("bias",out["sign"]==("+" if sign==1 else "-"))
    aligned = [dict(r,reading=str(r["order"]*r["first"]*r["second"]*F(1,4)))
               for r in rows]
    check("alias",meter.assess(**dict(raw,samples=aligned))==expected)
    zero = [dict(r,reading="0") for r in rows]
    check("zero_control",meter.assess(**dict(raw,samples=zero))["sign"]=="unresolved")
    for kw in [dict(samples=rows[:-1]),dict(samples=rows+[rows[0]]),
               dict(gain=[0,1]),dict(gain=[2,1]),dict(tolerance=-1),
               dict(drift_bound=-1),dict(samples=[dict(rows[0],error_bound=-1)]+rows[1:]),
               dict(tolerance=0.25),dict(drift_bound=True)]:
        reject(lambda: meter.assess(**dict(raw,**kw)))
    return expected


def finite_screen():
    r,h = s.symbols("r h",positive=True)
    f = r*r*h*h/(r*r+h*h)**2
    u,v,w = [s.eye(3)[:,k] for k in range(3)]
    # Derive from the actual rotated screen, then compare with its exact API.
    def proj(vec):
        n = T*vec
        return s.eye(3)-n*n.T/n.dot(n)
    base = proj(r*w)
    raw = {}
    for o,i,j in meter.SIGNS:
        x,y = r*w+i*h*u,r*w+j*h*v
        q1,q2 = (proj(x),proj(y)) if o==1 else (proj(y),proj(x))
        value = 2*((T*u).T*base*q1*q2*base*(T*v))[0]
        equal("signed_planes",value,(1+o)*i*j*f)
        raw[o,i,j] = value
    contrast = sum(o*i*j*val for (o,i,j),val in raw.items())/8
    equal("signed_planes",contrast,f)
    equal("signed_planes",f.subs(r,h*h/r),f)
    equal("signed_planes",s.limit(f/h**2,h,0),1/r**2)
    for step,predicted in [(1,Q(16,289)),(2,Q(4,25)),(3,Q(144,625))]:
        p0 = emk.screen([0,0,4])
        first = emk.screen([step,0,4])
        second = emk.screen([0,step,4])
        comm = p0*(first*second-second*first)*p0
        equal("actual_planes",((T*u).T*comm*(T*v))[0],predicted)
        equal("actual_planes",s.Rational(meter.response(4,step)),predicted)
        equal("step_prediction",step/s.sqrt(predicted),4+Q(step*step,4))
    x,nu,g = s.symbols("x nu g",positive=True)
    error = 1-1/(1+x)**2+nu/x
    opt = 2*x**2/(1+x)**3
    equal("raw_minimum",s.diff(error,x),(opt-nu)/(x*x))
    equal("raw_minimum",s.diff(opt,x),2*x*(2-x)/(1+x)**4)
    equal("raw_minimum",error.subs(nu,opt),1+(x-1)/(1+x)**3)
    equal("raw_minimum",opt.subs(x,Q(1,16)),Q(32,4913))
    check("raw_minimum",meter.raw_relative_error(4,1,F(32,4913))==F(1073,4913))
    check("raw_minimum",meter.raw_relative_error(4,2,0)==F(9,25))
    equal("step_prediction",h/s.sqrt(g*f),r/s.sqrt(g)+h*h/(r*s.sqrt(g)))
    bands = [(1,"33/8","35/8"),(2,"39/8","41/8"),(3,"49/8","51/8")]
    fit = meter.line_region(bands)
    check("interval_fit",fit["r_squared"]==["41/3","19"])
    check("interval_fit",meter.line_region(bands[:2]+[(3,"55/8","57/8")])
          =={"status":"inconsistent"})
    check("interval_fit",meter.line_region([(1,1,2),(2,1,2)])["status"]=="touches_axis")
    check("interval_fit",meter.line_region([(1,1,1),(2,1,1)])["status"]=="inconsistent")
    check("interval_fit",meter.line_region([(1,"17/4","17/4"),(2,5,5)])["r_squared"]
          ==["16","16"])
    reject(lambda: meter.line_region([(1,0,2),(2,1,3)]))
    reject(lambda: meter.line_region([(1,2,3),(1,3,5)]))
    reject(lambda: meter.response(0,1))
    reject(lambda: meter.raw_relative_error(1,1,-1))
    return fit


def two_body():
    x,y,z,mu = s.symbols("x y z mu",real=True)
    d = M([x,y,z])
    r2 = d.dot(d)
    # Pull back the area two-form with an arbitrary positive radial scale.
    alpha = s.symbols("alpha",positive=True)
    grad = s.symbols("alpha_x alpha_y alpha_z",real=True)
    for j in [s.eye(3),s.diag(2,1,1)]:
        jd = j*d
        for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]:
            da = alpha*j[:,a]+grad[a]*jd
            db = alpha*j[:,b]+grad[b]*jd
            equal("pullback",(alpha*jd).dot(da.cross(db)),alpha**3*j.det()*d[c])
            equal("pullback",(alpha*jd).dot(alpha*jd),alpha**2*jd.dot(jd))
    v = -mu/s.sqrt(r2)
    f1 = -M([s.diff(v,u) for u in d])
    equal("central",f1,-mu*d/r2**Q(3,2))
    f2 = f1.subs({x:-x,y:-y,z:-z},simultaneous=True)
    equal("central",f1+f2,s.zeros(3,1))
    equal("central",d.cross(f1),s.zeros(3,1))
    va,vb = M(s.symbols("a:3")),M(s.symbols("b:3"))
    dv = sum(s.diff(v,u)*speed for u,speed in zip(d,va-vb))
    equal("power",f1.dot(va)+f2.dot(vb)+dv,0)
    equal("power",(va-vb).cross(d).dot(va-vb),0)
    subs = {x:3,y:4,z:0,mu:6}
    equal("two_sources",v.subs(subs),-Q(6,5))
    equal("two_sources",f1.subs(subs),M([-18,-24,0])/125)
    equal("two_sources",(f1/2-f2/3).subs(subs),M([-3,-4,0])/25)
    # Angular control keeps flux fixed but gives non-zero circulation.
    t = s.Symbol("t",positive=True)
    h = 2*d/(4*x*x+y*y+z*z)**Q(3,2)
    first = h[0].subs({x:t,y:0,z:0})
    second = h[1].subs({x:0,y:t,z:0})
    equal("anisotropy",first,1/(4*t**2))
    equal("anisotropy",second,2/t**2)
    equal("anisotropy",s.integrate(first-second,(t,1,2)),-Q(7,8))
    u = s.Symbol("u",real=True)
    equal("anisotropy",s.diff(2*u/s.sqrt(1+3*u**2),u),2/(1+3*u**2)**Q(3,2))
    flux_primitive = 2*u/s.sqrt(1+3*u**2)
    equal("anisotropy",2*s.pi*(flux_primitive.subs(u,1)-flux_primitive.subs(u,-1)),4*s.pi)
    return {"potential":"-6/5","relative_acceleration":["-3/25","-4/25","0"],
            "anisotropic_sector_integral":"-7/8","sphere_flux":"4*pi"}


def record():
    counts.clear()
    results = {"loops":words(),"decision":measurement(),"squared_radius_fit":finite_screen(),
               "two_body":two_body()}
    files = ["RESIDUE.md","TWO_SOURCES.md","autonomous.py","residue.py",
             "synthetic_loop.json","verify_residue.py"]
    hashes = {p:sha256((HOME/p).read_text(encoding="utf-8").encode()).hexdigest()
              for p in files}
    return {"scope":"ES-19 to ES-24, exact model and synthetic controls, no observations",
            "results":results,"groups":dict(counts),"checks":sum(counts.values()),
            "sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a new reference")
    parser.add_argument("--reference",type=Path,default=HOME/"residue.json")
    args = parser.parse_args()
    r = record()
    text = json.dumps(r,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if args.write is not None:
        with args.write.open("x",encoding="utf-8") as stream:
            stream.write(text)
        print("Created",args.write)
    elif args.reference.read_text(encoding="utf-8") != text:
        raise SystemExit("FAIL changed model, calculation or reference")
    else:
        print("PASS ES-19 to ES-24 exact replay")
    print(r["checks"],"checks in",len(r["groups"]),"groups")


if __name__ == "__main__":
    main()
