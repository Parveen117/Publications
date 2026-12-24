"""Exact ES-31–36 witnesses. The proofs for arbitrary transports are in the notes."""
import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path

import sympy as s


HOME = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HOME/(name+".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


m, emk = load("orientation"), load("autonomous")
Q, M, I, eye = s.Rational, s.Matrix, s.I, s.eye
counts = Counter()
ab, bc = m.edge(3,0,1), m.edge(3,1,2)


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    counts[key] += 1


def equal(key,a,b):
    for value in (a,b):
        if s.sympify(value).has(s.Float):
            raise ArithmeticError("float in "+key)
    diff = a-b
    for term in list(diff) if isinstance(diff,s.MatrixBase) else [diff]:
        if s.factor(term) != 0 and s.simplify(term) != 0:
            raise ArithmeticError((key,a,b))
    counts[key] += 1


def reject(fn):
    try:
        fn()
    except ValueError:
        counts["invalid"] += 1
        return
    raise ArithmeticError("expected ValueError")


def bracket(a,b):
    return a*b-b*a


def text_row(row):
    return [str(x) for x in row]


def contacts():
    k,l,r = emk.K,emk.L,emk.R
    equal("primitive",l*k,r)
    equal("primitive",r,-r.T)
    equal("primitive",r*r,-eye(2))
    one = s.ones(3,1)
    e = eye(3)
    for d in (ab,bc):
        t = e+(I-1)*d
        equal("contact",d*d,d)
        equal("contact",t.H*t,e)
        equal("contact",t*one,one)
        equal("contact",t**2,e-2*d)
        equal("contact",t**4,e)
        real = eye(6)+s.kronecker_product(d,r-eye(2))
        equal("real_contact",real.T*real,eye(6))
        equal("real_contact",real**4,eye(6))
    a,b = e+(I-1)*ab,e+(I-1)*bc
    # IF-2 closed compass, with the shared B updated at every visit.
    block = b*a*b*a
    common = one*one.T/3
    equal("IF2",(block+block.H)/2,common-(e-common)/8)
    equal("IF2",block*e[:,0],M([1+I,I,3-2*I])/4)
    equal("disjoint",bracket(m.edge(4,0,1),m.edge(4,2,3)),s.zeros(4))
    check("noncommuting",bracket(ab,bc) != s.zeros(3))
    p = s.Symbol("p",real=True)
    equal("overlap_floor",(1-p)**2+p**2-Q(1,2),2*(p-Q(1,2))**2)
    # Full operator equality of the derivative and the two finite probes.
    equal("finite_response",(a.H*bc*a-a*bc*a.H)/2,-I*bracket(ab,bc))
    tt = s.Symbol("t",real=True)
    turn = e+(s.exp(I*tt)-1)*ab
    response = turn.H*bc*turn
    equal("finite_response",response.diff(tt).subs(tt,0),-I*bracket(ab,bc))
    equal("finite_response",(response-response.subs(tt,-tt)).applyfunc(lambda v:v.rewrite(s.sin)),
          -2*I*s.sin(tt)*bracket(ab,bc))
    return {"relative_cosine":"-1/8","primitive_min_squared_overlap":"1/2"}


def bridge():
    # Independent unnormalized calculation on six real symbols.
    variables = s.symbols("ax ay bx by cx cy", real=True)
    z = M(3,2,variables)
    u,v = (z[0,:]-z[1,:]).T,(z[2,:]-z[1,:]).T
    det = M.hstack(u,v).det()
    col = z[:,0]+I*z[:,1]
    w = (eye(3)-s.ones(3)/3)*col
    equal("shared_role",(-I*w.H*bracket(ab,bc)*w)[0],det/2)
    equal("shared_role",(-I*w.H*bracket(bc,ab)*w)[0],-det/2)
    grad = M([s.diff(det**2/2,t) for t in variables])
    r = emk.R
    equal("IF10",grad,M.vstack(-det*r*v,det*r*(v-u),det*r*u))
    equal("IF10",grad[:2,:]+grad[2:4,:]+grad[4:,:],s.zeros(2,1))
    signed = []
    for sign in (1,-1):
        y = z+ab*z*(sign*r.T-eye(2))
        gap = y[2,:]-y[1,:]
        signed.append(gap.dot(gap))
    equal("two_gaps",signed[0]-signed[1],2*det)
    equal("two_gaps",(signed[0]-signed[1])**2/8,det**2/2)
    equal("two_gaps",M([s.diff((signed[0]-signed[1])**2/8,t) for t in variables]),grad)
    intervals = m.gap_bounds(Q(5,2),Q(1,2),Q(1,10),Q(1,10))
    equal("gap_bounds",M(intervals),M([[Q(9,10),Q(11,10)],[Q(81,200),Q(121,200)]]))
    equal("gap_bounds",M(m.gap_bounds(Q(9,2),Q(5,2))),M([[1,1],[Q(1,2)]*2]))
    equal("gap_bounds",M(m.gap_bounds(1,0,Q(1,2),Q(1,2))),M([[0,1],[0,Q(1,2)]]))
    for i,j in [(1,-1),(-1,1),(-1,-1),(1,1)]:
        d = (Q(5,2)+i*Q(1,10)-(Q(1,2)+j*Q(1,10)))/2
        check("interval_corners",intervals[0][0] <= d <= intervals[0][1]
              and intervals[1][0] <= d*d/2 <= intervals[1][1])
    return {"area_interval":text_row(intervals[0]),"potential_interval":text_row(intervals[1])}


def recurrences():
    p,q,c = s.symbols("p q c",real=True)
    def base(x):
        return (3-2*x)/4
    def surface(x,y,z):
        return (base(x)-y)**2+z*z-3*x*(1-x)/4
    def step(a,b,t,first):
        if first:
            return a,base(a)+t,base(a)-b
        return base(b)-t,b,a-base(b)
    for direction in [True,False]:
        new = step(p,q,c,direction)
        equal("surface",surface(*new),surface(p,q,c))
        for _ in range(3):
            new = step(*new,direction)
        equal("order_four",M(new),M([p,q,c]))
    # Symbolic conjugation without a choice of representative or a square root of p.
    basis = M.hstack(M([1,1,-2])/s.sqrt(6),M([1,-1,0])/s.sqrt(2))
    def screen(x,y,t):
        h = 2*(base(x)-y+I*t)/s.sqrt(3)
        return basis*M([[1-x,s.conjugate(h)],[h,x]])*basis.T
    proj = screen(p,q,c)
    equal("reconstruct",s.trace(proj*ab),p)
    equal("reconstruct",s.trace(proj*bc),q)
    equal("reconstruct",-I*s.trace(proj*bracket(ab,bc)),c)
    equal("reconstruct",proj**2-proj,4*surface(p,q,c)*(eye(3)-s.ones(3)/3)/3)
    for d in (ab,bc):
        t = eye(3)+(I-1)*d
        equal("symbolic_update",t*proj*t.H,screen(*step(p,q,c,d==ab)))
    a = Q(3,8)
    examples = [
        ("positive",M([[1,0],[0,0],[0,1]]),(a,a,a)),
        ("mirror",M([[1,0],[0,0],[0,-1]]),(a,a,-a)),
        ("line",M([[1,0],[0,0],[-1,0]]),(Q(1,4),Q(1,4),0)),
        ("agreement_AB",M([[1,0],[1,0],[-2,0]]),(0,Q(3,4),0)),
        ("opposition_AB",M([[1,0],[-1,0],[0,0]]),(1,Q(1,4),0)),
        ("equilateral",M([[1,0],[0,0],[Q(1,2),s.sqrt(3)/2]]),
         (Q(1,2),Q(1,2),s.sqrt(3)/4))]
    report = {}
    for name,z,expected in examples:
        row = m.observe(z)
        equal("observe",M(row),M(expected))
        equal("reconstruct",m.recover_plane(row),m.plane(z))
        equal("quotient",m.plane(3*z*emk.R.T+s.ones(3,1)*M([[7,-9]])),m.plane(z))
        for pair,i,j in [("AB",0,1),("BC",1,2)]:
            for sign in (-1,1):
                dest = m.advance(row,pair,sign)
                raw = m.contact(z,i,j,sign)
                equal("compare_raw",M(dest),M(m.observe(raw)))
                equal("reverse",M(m.advance(dest,pair,-sign)),M(row))
                equal("pair_mass",m.center(z)[1],m.center(raw)[1])
        report[name] = {"initial":text_row(row),"AB":text_row(m.advance(row,"AB"))}
    z = examples[0][1]
    row = m.observe(z)
    for pair,i,j in [("AB",0,1),("BC",1,2)]*2:
        row = m.advance(row,pair)
        z = m.contact(z,i,j)
    equal("alternation",m.recover_plane(row),m.plane(z))
    check("alternation",row != examples[0][2])
    return report


def many_roles():
    examples = {
        "square":M([[1,0],[0,1],[-1,0],[0,-1]]),
        "line":M([[0,2],[1,5],[2,8],[3,11],[6,20]]),
        "sparse":M([[1,0],[0,0],[0,0],[0,1]]),
        "six":M([[1,4],[-3,2],[0,0],[5,2],[-1,-1],[1,-4]])}
    result = {}
    for name,z in examples.items():
        total,gram = m.collective(z)
        equal("Cauchy_Binet",total,gram)
        check("collective_bound",0<=total<=Q(z.rows,16))
        # Sum signed two-intervention responses using the full collective norm.
        _,mass = m.center(z)
        def response(i,j,k):
            def gap(sign):
                x = m.contact(z,i,j,sign)
                return (x[j,:]-x[k,:]).norm()**2
            return (gap(1)-gap(-1))/(4*mass)
        measured = sum(response(i,j,k)**2 for i,j,k in combinations(range(z.rows),3))
        equal("collective_gaps",measured,gram)
        if name == "square":
            equal("collective_bound",total,Q(1,4))
        elif name == "line":
            equal("collective_bound",total,0)
        elif name == "sparse":
            equal("sparse",response(0,1,2),0)
            equal("sparse",response(1,2,3),0)
            check("sparse",total>0)
        result[name] = str(total)
    return result


def finite_return():
    p = s.Symbol("p",real=True)
    den = (1-p)**2+p*p
    h = (1-p-I*p)**4/den**2
    equal("winding",h*s.conjugate(h),1)
    equal("winding",s.diff(h,p)/h,-4*I/den)
    equal("winding",s.integrate(-4/den,(p,0,1)),-2*s.pi)
    x = s.Symbol("x",real=True)
    equal("contraction",(1-p+p*s.cos(x))**2+(p*s.sin(x))**2,
          1-2*p*(1-p)*(1-s.cos(x)))
    equal("contraction",den-Q(1,2),2*(p-Q(1,2))**2)
    result = {}
    cases = [(0,1,0),(Q(1,5),Q(161,289),-Q(240,289)),
             (Q(1,4),Q(7,25),-Q(24,25)),(Q(1,2),-1,0),
             (Q(3,4),Q(7,25),Q(24,25)),(1,1,0)]
    frame = M.hstack(M([1,1,-2])/s.sqrt(6),M([1,-1,0])/s.sqrt(2))
    gate = s.diag(1,I)
    equal("mode_basis",frame.H*frame,eye(2))
    equal("mode_basis",(eye(3)+(I-1)*ab)*frame,frame*gate)
    b,d = eye(2)[:,0],eye(2)[:,1]
    for share,a,c in cases:
        u0 = s.sqrt(1-share)*b+s.sqrt(share)*d
        expected = a+I*c
        equal("closed_form",h.subs(p,share),expected)
        equal("closed_form",M(m.four_cut(share)),M([a,c]))
        equal("reverse_loop",M(m.four_cut(share,-1)),M([a,-c]))
        source = marker = u0
        for _ in range(4):
            source = (gate*source).applyfunc(s.simplify)
            marker = m.align(marker,source*source.H)
        equal("source_return",source,u0)
        equal("projected_return",marker,expected*u0)
        # Reverse on the actual visited screens.
        for _ in range(4):
            source = (gate.H*source).applyfunc(s.simplify)
            marker = m.align(marker,source*source.H)
        equal("reverse_loop",marker,u0)
        result[str(share)] = text_row((a,c))
    # Feed the measured state alone to carry(), then compare with the source.
    z0 = M([[1,0],[0,0],[-1,0]])
    first = M([1,0,-1])/s.sqrt(2)
    z, row, axis = z0,m.observe(z0),first
    for _ in range(4):
        row,axis = m.carry(row,axis,"AB")
        z = m.contact(z,0,1)
        equal("measured_carry",m.recover_plane(row),m.plane(z))
        equal("measured_carry",m.plane(z)*axis,axis)
    equal("measured_carry",z,z0)
    equal("measured_carry",axis,(7-24*I)*first/25)
    equal("stationary_axis",gate*d,I*d)
    equal("stationary_axis",m.align(d,d*d.H),d)
    equal("stationary_axis",m.align(I*d,d*d.H),I*d)
    # Bound on nearest-neighbor increments plus two half-radian errors.
    check("unwrap",8*Q(1,4)+2*Q(1,2)<s.pi)
    # In the sampled polygon, one negative crossing of the negative-real seam.
    rise = Q(24,25)
    arc = s.atan(Q(24,7))
    check("unwrap",0<arc<s.pi/2)
    angles = [0,-arc,-s.pi,-2*s.pi+arc,-2*s.pi]
    for a,x0 in zip(angles,[0,Q(1,4),Q(1,2),Q(3,4),1]):
        equal("unwrap",M([s.cos(a),s.sin(a)]),M(m.four_cut(x0)))
    equal("unwrap",s.sin(arc),rise)
    return result


def smooth():
    x,y = s.symbols("x y",real=True)
    den = 1+x*x+y*y
    n = M([1,x+I*y])/s.sqrt(den)
    p = n*n.H
    a,b = [(n.H*n.diff(t))[0]/I for t in (x,y)]
    equal("smooth_chart",a,-y/den)
    equal("smooth_chart",b,x/den)
    equal("smooth_chart",s.diff(b,x)-s.diff(a,y),2/den**2)
    equal("projector_curvature",p*bracket(p.diff(x),p.diff(y))*p,
          I*2*p/den**2)
    # Relative-angle chart. Verify the marker ODE in the role eigenbasis.
    v = s.Symbol("v",positive=True)
    t = s.Symbol("t",real=True)
    mode = M([s.sqrt(1-v),s.sqrt(v)*s.exp(I*t)])
    adjoint = M([[s.sqrt(1-v),s.sqrt(v)*s.exp(-I*t)]])
    equal("sphere", (adjoint*mode)[0],1)
    equal("sphere", (adjoint*mode.diff(t))[0],I*v)
    equal("sphere", (adjoint*mode.diff(v))[0],0)
    marker = s.exp(-I*v*t)*mode
    equal("horizontal",(adjoint*marker.diff(t))[0],0)
    equal("horizontal",marker.diff(t),I*(s.diag(0,1)-v*eye(2))*marker)
    equal("sphere",marker.subs(t,2*s.pi),s.exp(-2*s.pi*I*v)*mode.subs(t,0))
    equal("sphere",s.exp(-2*s.pi*I/4),-I)
    equal("transition", (s.exp(I*t)*adjoint*(s.exp(-I*t)*mode).diff(t))[0],I*(v-1))
    lam = s.Symbol("lambda",real=True)
    north = v+lam*v*(1-v)
    south = north-1
    equal("flux",north.subs(v,0),0)
    equal("flux",south.subs(v,1),0)
    equal("flux",s.diff(north,v),1+lam*(1-2*v))
    equal("flux",s.integrate(s.diff(north,v),(v,0,1))*2*s.pi,2*s.pi)
    # The independently chosen rule can change local density or its sign.
    equal("flux",s.diff(north,v).subs({v:Q(3,4),lam:4}),-1)
    a = s.Symbol("a",real=True)
    equal("sampling",s.diff(s.atan(a*s.tan(t))-a*t,t),
          a*(1-a*a)*s.sin(t)**2/(s.cos(t)**2+a*a*s.sin(t)**2))
    equal("sampling",s.expand_complex(s.exp(I*t)*(s.cos(t)+I*(2*v-1)*s.sin(t))),
          s.expand_complex(1-v+v*s.exp(2*I*t)))
    equal("sampling",1-Q(1,2)+Q(1,2)*s.exp(I*s.pi),0)
    return {"connection_flux":"2*pi","parallel_winding":"-1",
            "smooth_quarter_share":["0","-1"]}


def invalid():
    z = M([[1,0],[0,0],[0,1]])
    row = m.observe(z)
    reject(lambda:m.observe(s.zeros(3,2)))
    reject(lambda:m.observe(z.evalf()))
    reject(lambda:m.observe(z[:2,:]))
    reject(lambda:m.observe(I*z))
    reject(lambda:m.observe(s.ones(4,1)))
    reject(lambda:m.plane(s.ones(2,2)))
    reject(lambda:m.contact(z,1,1))
    reject(lambda:m.contact(z,0,3))
    reject(lambda:m.contact(z,0,1,0))
    reject(lambda:m.contact(z,0,1,True))
    reject(lambda:m.advance(row,"AC"))
    reject(lambda:m.advance(row,"AB",-2))
    reject(lambda:m.advance((0,0,0),"AB"))
    reject(lambda:m.recover_plane((1,0,1)))
    reject(lambda:m.four_cut(-1))
    reject(lambda:m.four_cut(2))
    reject(lambda:m.four_cut(0.5))
    reject(lambda:m.align(M([1,0]),s.diag(0,1)))
    reject(lambda:m.align(M([2,0]),s.diag(1,0)))
    reject(lambda:m.align(M([1,0]),eye(2)))
    reject(lambda:m.align(M([1,0]),M([[1,1],[0,0]])))
    reject(lambda:m.carry(row,M([1,0,0]),"AB"))
    reject(lambda:m.carry(row,M([1,0]),"AB"))
    reject(lambda:m.gap_bounds(1,1,-1,1))
    reject(lambda:m.gap_bounds(1,-2,1,1))


def record():
    counts.clear()
    results = {"contact":contacts(),"bridge":bridge(),"readings":recurrences(),
               "collective":many_roles(),"return":finite_return(),"smooth":smooth()}
    invalid()
    files = ["COLLECTIVE_SCREEN.md","RETURN_WINDING.md","autonomous.py",
             "orientation.py","verify_orientation.py"]
    hashes = {name:sha256((HOME/name).read_text(encoding="utf-8").encode()).hexdigest()
              for name in files}
    return {"scope":"ES-31 to ES-36, symbolic identities and exact synthetic witnesses. "
                    "Universal transport arguments are in the notes.",
            "results":results,"groups":dict(counts),"checks":sum(counts.values()),
            "sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a new reference")
    parser.add_argument("--reference",type=Path,default=HOME/"orientation.json")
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
        print("PASS ES-31 to ES-36 exact replay")
    print(r["checks"],"checks in",len(r["groups"]),"groups")


if __name__ == "__main__":
    main()
