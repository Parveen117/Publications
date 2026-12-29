"""Exact ES-37–42 algebra, finite inputs and adverse controls."""
import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

import sympy as s


HOME = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("geodesic", HOME/"geodesic.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
o = g.source
M,Q,I,eye,pi = s.Matrix,s.Rational,s.I,s.eye,s.pi
counts = Counter()


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    counts[key] += 1


def equal(key,a,b):
    if any(s.sympify(v).has(s.Float) for v in (a,b)):
        raise ArithmeticError("floating-point witness")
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


def strings(xs):
    return [str(x) for x in xs]


def comm(a,b):
    return a*b-b*a


def inner(x,y):
    return (x.H*y)[0]


def symmetry():
    a = eye(2)[:,0]
    b = M([1,s.sqrt(3)])/2
    A,B = (eye(2)+(I-1)*v*v.H for v in (a,b))
    prod = B*A
    f = prod**2
    equal("IF2",s.trace(prod),3*I/2)
    equal("IF2",prod.det(),-1)
    equal("IF2",s.trace(f),-Q(1,4))
    equal("IF2",f.det(),1)
    equal("IF2",f,3*I*prod/2+eye(2))
    x = (8*f+eye(2)).applyfunc(s.simplify)
    y = A*x*A.H
    z = comm(x,y)
    equal("two_axes",x,4*(f-f.H))
    equal("two_axes",x*x,-63*eye(2))
    gram = M(3,3,lambda j,k:-s.trace([x,y,z][j]*[x,y,z][k])/2)
    equal("two_axes",gram,M([[63,9,0],[9,63,0],[0,0,15552]]))
    equal("two_axes",gram[:2,:2].det(),3888)

    # Embedded two-edge axes generate all eight traceless directions on
    # centered four-role space, both for a path and a star.
    for edges in [[(0,1),(1,2),(2,3)],[(0,1),(0,2),(0,3)]]:
        gates = [eye(4)+(I-1)*o.edge(4,*edge) for edge in edges]
        axes = []
        for u,v in zip(gates,gates[1:]):
            block = ((v*u)**2).applyfunc(s.expand)
            x = 4*(block-block.H)
            y = (u*x*u.H).applyfunc(s.expand)
            for a in (x,y,comm(x,y).applyfunc(s.expand)):
                equal("tree",a+a.H,s.zeros(4))
                equal("tree",a*s.ones(4,1),s.zeros(4,1))
                equal("tree",s.trace(a),0)
                axes.append(a)
        probes = axes+[comm(a,b) for a in axes[:3] for b in axes[3:]]
        def flatten(t):
            return M([s.re(z) for z in t]+[s.im(z) for z in t])
        equal("tree_rank",M.hstack(*(flatten(t) for t in probes)).rank(),8)

    # Point symmetry with minus identity on the ray tangent.
    n = M([1,I,1])/s.sqrt(3)
    reflection = 2*n*n.H-eye(3)
    equal("isotropy",reflection*n,n)
    equal("isotropy",reflection*(eye(3)-n*n.H),-(eye(3)-n*n.H))
    equal("isotropy",reflection.H*reflection,eye(3))
    return {"relative_trace":"-1/4","two_axis_gram_det":"3888","path_star_ranks":[8,8]}


def chart():
    p,t,lam = s.symbols("p theta lambda",real=True)
    f = p*(1-p)
    metric = s.diag(1/(4*f),f)
    inv = metric.inv()
    coord = [p,t]
    def deriv(i,a):
        return s.diff(a,coord[i])
    def gamma(i,j,k):
        return s.factor(sum(inv[i,l]*(deriv(j,metric[k,l])+deriv(k,metric[j,l])
                         -deriv(l,metric[j,k]))/2 for l in range(2)))
    equal("Christoffel",gamma(0,1,1),2*f*(2*p-1))
    equal("Christoffel",gamma(1,0,1),(1-2*p)/(2*f))
    equal("Christoffel",gamma(0,0,0),(2*p-1)/(2*f))
    # Independently form R(partial_p,partial_theta)partial_theta.
    r = deriv(0,gamma(0,1,1))-deriv(1,gamma(0,0,1))
    r += sum(gamma(j,1,1)*gamma(0,0,j)-gamma(j,0,1)*gamma(0,1,j) for j in range(2))
    equal("metric_curvature",r*metric[0,0]/metric.det(),4)
    equal("metric_curvature",r.subs(p,Q(1,2)),1)
    equal("cancellation",gamma(0,1,1).subs(p,Q(1,2)),0)
    equal("cancellation",s.diff(gamma(0,1,1),p).subs(p,Q(1,2)),1)
    equal("cancellation",gamma(1,0,1).subs(p,Q(1,2)),0)
    for k,v in [(0,1),(2,0),(4,-1)]:
        equal("marker_control",s.diff(p+lam*f,p).subs({p:Q(3,4),lam:k}),v)
    equal("marker_control",s.integrate(s.diff(p+lam*f,p),(p,0,1)),1)

    # Compare the ambient commutator expression with the contact-free operator.
    a,b,c = (eye(3)[:,i] for i in range(3))
    normal = a*a.H
    tangent = eye(3)-normal
    def proj_d(x):
        return a*x.H+x*a.H
    for w,k in [(I*b,4),(c,1),((3*I*b+4*c)/5,Q(52,25))]:
        h = comm(proj_d(w),proj_d(b))
        phase = 2*s.im(inner(w,b))
        equal("curvature_split",normal*h*normal,I*phase*normal)
        total = (tangent*h*tangent-I*phase*eye(3))*b
        equal("curvature_split",total,-g.deviation(a,b,w))
        equal("curvature_split",g.section(a,b,w)["K"],k)
    equal("longitudinal",g.deviation(a,b,b),s.zeros(3,1))
    return {"chart_K":"4","marker_densities":["1","0","-1"],"drive_gradient":"1"}


def size_control():
    # Form the size-retaining connection directly from its three-coordinate metric.
    rho = s.Symbol("rho",positive=True)
    p,t,x = s.symbols("p theta x",real=True)
    coord = [rho,p,t]
    f = p*(1-p)
    metric = s.diag(1,rho**2/(4*f),rho**2*f)
    def derivative(i,v):
        return s.diff(v,coord[i])
    def gamma(i,j,k):
        return s.factor((derivative(j,metric[k,i])+derivative(k,metric[j,i])
                         -derivative(i,metric[j,k]))/(2*metric[i,i]))
    def curvature(i,j):
        top = derivative(i,gamma(i,j,j))-derivative(j,gamma(i,i,j))
        top += sum(gamma(l,j,j)*gamma(i,i,l)-gamma(l,i,j)*gamma(i,j,l)
                   for l in range(3))
        return s.factor(top/metric[j,j])
    equal("size_connection",gamma(0,2,2),-rho*f)
    equal("size_connection",gamma(0,2,2).subs(p,Q(1,2)),-rho/4)
    equal("size_connection",gamma(1,0,1),1/rho)
    equal("size_connection",gamma(2,0,2),1/rho)
    equal("size_curvature",curvature(0,1),0)
    equal("size_curvature",curvature(0,2),0)
    equal("size_curvature",curvature(1,2),3/rho**2)
    # Unit straight line (1,x) in carrier coordinates, size sqrt(1+x^2).
    r = s.sqrt(1+x*x)
    speed = 1/(1+x*x)
    equal("size_path",r.diff(x,2),r*speed**2)
    equal("size_path",speed.diff(x),-2*r.diff(x)*speed/r)
    return {"angular_K":"3/rho**2","radial_K":"0","balanced_radial_drive":"-rho/4"}


def arcs():
    n,u,v = (eye(3)[:,i] for i in range(3))
    b = (3*n+4*u)/5
    for phase in (1,I,-1,(3+4*I)/5):
        length,direction = g.arc(n,phase*b)
        equal("short_arc",length,s.acos(Q(3,5)))
        equal("short_arc",direction,u)
        equal("short_arc",g.free(n,direction,length),b)
        equal("phase_free",g.overlap2(n,phase*b),Q(9,25))
    equal("short_arc",g.free(n,s.zeros(3,1),pi/2),n)
    check("short_arc",g.arc(n,-I*n)==(0,None))
    for direction in (u,I*u):
        equal("orthogonal_arcs",g.overlap2(g.free(n,direction,pi/2),u),1)
    t = s.Symbol("t",real=True)
    path = n*s.cos(t)+u*s.sin(t)
    velocity = path.diff(t)
    proj = path*path.H
    equal("free_equation",inner(path,velocity),0)
    equal("free_equation",inner(velocity,velocity),1)
    equal("free_equation",path.diff(t,2),-path)
    equal("free_equation",(eye(3)-proj)*velocity.diff(t),s.zeros(3,1))
    equal("free_equation",s.trace(proj.diff(t)**2)/2,1)
    freq = [0,2,1]
    a,b = s.symbols("a b",real=True)
    for w,l in zip([u,I*u,v],freq):
        equal("Jacobi",g.deviation(n,u,w),-l*l*w)
        coeff = a+b*t if not l else a*s.cos(l*t)+b*s.sin(l*t)/l
        equal("Jacobi",coeff.diff(t,2)+l*l*coeff,0)
        equal("Jacobi",coeff.subs(t,0),a)
        equal("Jacobi",coeff.diff(t).subs(t,0),b)

    # Vary initial velocity by a finite angle and differentiate at zero.
    eps = s.Symbol("epsilon",real=True)
    for beta,other in [(1,0),(0,1),(Q(3,5),Q(4,5))]:
        j = I*beta*u+other*v
        varied = n*s.cos(t)+(s.cos(eps)*u+s.sin(eps)*j)*s.sin(t)
        expected = s.cos(t)**2+s.sin(t)**2*(s.cos(eps)+I*beta*s.sin(eps))
        equal("fan",inner(path,varied),expected)
        field = (eye(3)-proj)*varied.diff(eps).subs(eps,0)
        equal("fan",field,I*beta*s.sin(t)*s.cos(t)*velocity+other*s.sin(t)*v)
        probe = g.free(n,(4*u+3*j)/5,pi/2)
        equal("fan",g.overlap2(probe,u),Q(16,25)+Q(9,25)*beta**2)
    return {"transverse_squared_frequencies":[4,1],"end_overlap_squared":["1","16/25"]}


def contact_law():
    p = s.Symbol("p",real=True)
    f = p*(1-p)
    f1,f2 = 1-2*f,(1-2*p)**2
    equal("drive",f2,2*f1-1)
    equal("drive",f2-(2*f1-1)**2,4*f*(1-2*p)**2)
    for eigenvalue in (0,1):
        h = eigenvalue-p
        equal("drive",-h**2+f,-(1-2*p)*h)

    z = M([[1,0],[0,0],[-1,0]])
    origin,v,a,share = g.driven(z,0,1)
    equal("finite_contact",share,Q(1,4))
    equal("finite_contact",inner(a,a),Q(3,64))
    equal("finite_contact",s.re(inner(a,v)),0)
    y = z
    for f in (Q(5,8),Q(1,4)):
        y = o.contact(y,0,1)
        equal("finite_contact",g.overlap2(origin,g.lift(y)),f)
    for x in [M([[1,0],[0,0],[Q(1,2),s.sqrt(3)/2]]),
              M([[1,0],[1,0],[-2,0]]),M([[1,0],[-1,0],[0,0]])]:
        n,v,a,p = g.driven(x,0,1)
        equal("stationary_balanced",a,s.zeros(3,1))
        equal("stationary_balanced",inner(v,v),p*(1-p))
        next_ray = g.lift(o.contact(x,0,1))
        equal("stationary_balanced",g.overlap2(next_ray,g.free(n,v,pi/2)),1)
    equal("bounds",M(g.acceleration_bounds(Q(5,8),Q(1,4))),M([3,3])/64)
    bounds = g.acceleration_bounds(Q(5,8),Q(1,4),Q(1,32),Q(1,16))
    equal("bounds",M(bounds),M([39,55])/1024)
    equal("bounds",M(g.acceleration_bounds(Q(3,4),Q(1,2),1,1)),M([0,Q(1,16)]))
    return {"share":"1/4","acceleration_squared":"3/64",
            "noisy_range":strings(bounds)}


def inverse():
    p,q,r = s.symbols("p q r",real=True)
    c2 = p*q-(p+q-r)**2/4
    b = (p+q-r)/4-p*q
    outside = 1-2*(p+q+r)/3
    delta = p*(1-p)*q*(1-q)-b**2
    equal("section_identity",4*delta,c2+3*p*q*outside)
    equal("section_identity",delta+3*c2/4,c2+3*p*q*outside/4)
    ax,ay,bx,by = s.symbols("ax ay bx by",real=True)
    u,v = M([ax,ay]),M([bx,by])
    rotated = M([-ay,ax])
    plus,minus = (v-u/2+sign*rotated/2 for sign in (1,-1))
    equal("sum_difference",plus.dot(plus)+minus.dot(minus),v.dot(v)+(v-u).dot(v-u))
    equal("sum_difference",plus.dot(plus)-minus.dot(minus),2*rotated.dot(v))
    first = M([[2,-1],[-1,-1],[2,2],[-3,0]])/3
    second = M([[3,-1],[0,-1],[-3,2],[0,0]])/3
    examples = [
        ("first",first,Q(7,4),Q(63,1024)),
        ("second",second,4,Q(9,256)),
        ("real_independent",M([[1,0],[0,0],[-1,0],[2,0]]),1,None),
        ("real_dependent",M([[1,0],[0,0],[-1,0]]),None,0),
        ("no_AB",M([[1,1],[1,1],[2,0]]),None,0),
        ("outside_only",M([[0,1],[0,1],[0,1],[1,0]]),None,0),
        ("five",M([[1,2],[-1,0],[0,1],[0,-1],[1,1]]),"compute",None)]
    result = {}
    for name,z,k,contraction in examples:
        data = g.acquire(z)
        n,x,_,p = g.driven(z,0,1)
        _,y,_,q = g.driven(z,1,2)
        rec = g.infer(z.rows,*data)
        direct = g.section(n,x,y)
        if k != "compute":
            check("expected_section",rec["K"]==k)
        if contraction is not None:
            equal("expected_contraction",rec["contraction"],contraction)
        for key in ("C","delta","K","contraction"):
            if rec[key] is None:
                check("rank_abstention",direct[key] is None)
            else:
                equal("tangent_vs_reading",rec[key],direct[key])
        recreated = g.prepare(z.rows,*data)
        equal("inverse",M(g.acquire(recreated)),M(data))
        equal("inverse",o.center(recreated)[1],1)
        area = M.vstack(z[0,:]-z[1,:],z[2,:]-z[1,:]).det()
        mass = o.center(z)[1]
        equal("IF10",rec["contraction"],rec["delta"]+3*area**2/(16*mass**2))
        equal("size_IF10",mass*(rec["contraction"]-rec["delta"]),3*area**2/(16*mass))
        result[name] = {"readings":strings(data),
                        **{a:(None if v is None else str(v)) for a,v in rec.items()}}
    for z in (first,second):
        equal("matched",o.center(z)[1],Q(8,3))
        p,q,qp,qm = g.acquire(z)
        equal("matched",M([p,q,(qp-qm)/2]),M([3,6,3])/16)
    equal("match_break",M(g.acquire(first)[2:]),M([15,3])/32)
    equal("match_break",M(g.acquire(second)[2:]),M([27,15])/32)
    return result


def histories():
    a = M([2,1])/s.sqrt(5)
    b = M([1,2])/s.sqrt(5)
    va = I*M([-1,2])/s.sqrt(5)
    vb = I*M([-2,1])/s.sqrt(5)
    c = Q(2,5)
    t = s.Symbol("t",real=True)
    d = s.diag(0,1)
    paths = []
    for u,v in [(a,va),(b,vb)]:
        share = inner(u,d*u)
        equal("initial_velocity",I*(d-share*eye(2))*u,c*v)
        equal("initial_velocity",inner(u,v),0)
        equal("initial_velocity",inner(v,v),1)
        paths.append(u*s.cos(c*t)+v*s.sin(c*t))
    det = M.hstack(*paths).det()
    equal("matched_separation",s.expand(det),Q(3,5)*s.cos(2*c*t))
    equal("matched_separation",det.subs(t,pi/2),3*(s.sqrt(5)-1)/20)
    equal("matched_separation",det.subs(t,5*pi/8),0)
    equal("matched_separation",g.overlap2(a,b),Q(16,25))
    # Direct endpoints on the free paths.
    equal("free_meeting",g.overlap2(g.free(a,c*va,5*pi/8),g.free(b,c*vb,5*pi/8)),1)
    common = s.diag(1,s.exp(I*t))
    equal("same_drive",inner(common*a,common*b),inner(a,b))

    # An unequal, noncommuting word is still applied to both inputs identically.
    z,w = M([[1,0],[0,0],[0,1]]),M([[1,0],[0,0],[0,-1]])
    overlap = g.overlap2(g.lift(z),g.lift(w))
    for i,j in [(0,1),(1,2),(0,1),(1,2)]:
        z,w = o.contact(z,i,j),o.contact(w,i,j)
        equal("same_drive",g.overlap2(g.lift(z),g.lift(w)),overlap)

    # Two protocols indistinguishable on p and q for the entire path.
    n1 = M([1,s.exp(I*t)])/s.sqrt(2)
    n2 = M([1,-s.exp(I*t)])/s.sqrt(2)
    n3 = M([1,-s.exp(-I*t)])/s.sqrt(2)
    bc = M([-s.sqrt(3),1])/2
    def share(n):
        return s.expand_complex(inner(n,bc*bc.H*n))
    q1,q2,q3 = map(share,(n1,n2,n3))
    equal("blind_display",q1,Q(1,2)-s.sqrt(3)*s.cos(t)/4)
    equal("blind_display",q2,Q(1,2)+s.sqrt(3)*s.cos(t)/4)
    equal("blind_display",q2,q3)
    equal("blind_display",s.diff(q2-q1,t,2)+q2-q1,0)
    equal("blind_display",inner(n1,n2),0)
    equal("blind_display",s.expand_complex(inner(n1,n3)*inner(n3,n1)),s.sin(t)**2)
    for n,expected in [(n1,1),(n2,-1),(n3,1)]:
        at_cut = n.subs(t,pi/2)
        c = -I*inner(at_cut,comm(d,bc*bc.H)*at_cut)
        equal("signed_repair",c,expected*s.sqrt(3)/4)
    return {"common_chord":"3/5","free_at_pi_over_two":"3*(sqrt(5)-1)/20",
            "meeting_parameter":"5*pi/8","apparent_meeting_overlap_squared":["0","1"]}


def invalid():
    a,b = eye(2)[:,0],eye(2)[:,1]
    reject(lambda:g.arc(a,b))
    reject(lambda:g.arc(2*a,a))
    reject(lambda:g.free(a,a,0))
    reject(lambda:g.free(a,b,0.1))
    reject(lambda:g.free(a,b,s.oo))
    reject(lambda:g.deviation(a,b,M([0,1,0])))
    reject(lambda:g.deviation(a,b,I*a))
    reject(lambda:g.section(a,b,b.evalf()))
    reject(lambda:g.acquire(s.ones(4,2)))
    reject(lambda:g.acquire(eye(2),0,1,1))
    reject(lambda:g.infer(2,0,0,0,0))
    reject(lambda:g.infer(3,0,0,0,0))
    reject(lambda:g.infer(4,Q(1,4),Q(1,4),Q(1,4),Q(1,4)))
    reject(lambda:g.infer(4,-1,0,0,0))
    reject(lambda:g.infer(4,0.5,0,0,0))
    reject(lambda:g.infer(4,1,1,1,1))
    reject(lambda:g.prepare(3,Q(3,16),Q(3,8),Q(15,32),Q(3,32)))
    reject(lambda:g.acceleration_bounds(Q(1,2),1))
    reject(lambda:g.acceleration_bounds(1,1,-1,0))
    reject(lambda:g.acceleration_bounds(0.5,0))


def record():
    counts.clear()
    results = {"symmetry":symmetry(),"curvature":chart(),"paths":arcs(),
               "size":size_control(),"contact":contact_law(),"inverse":inverse(),"histories":histories()}
    invalid()
    files = ["RELATION_METRIC.md","RELATIVE_ACCELERATION.md","orientation.py",
             "geodesic.py","verify_geodesic.py"]
    hashes = {name:sha256((HOME/name).read_text(encoding="utf-8").encode()).hexdigest()
              for name in files}
    return {"scope":"ES-37 to ES-42. Exact symbolic identities and synthetic controls. "
                    "The general geometry and symmetry proofs are in the notes.",
            "results":results,"groups":dict(counts),"checks":sum(counts.values()),
            "sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a new reference")
    parser.add_argument("--reference",type=Path,default=HOME/"geodesic.json")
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
        print("PASS ES-37 to ES-42 exact replay")
    print(r["checks"],"checks in",len(r["groups"]),"groups")


if __name__ == "__main__":
    main()
