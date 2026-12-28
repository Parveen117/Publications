"""ES-25–30. Exact witnesses and controls. General proofs are in the notes."""
import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

import sympy as s

HOME = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HOME/(name+".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p, old = load("parity"), load("autonomous")
counts = Counter()
Q, M, eye, pi = s.Rational, s.Matrix, s.eye, s.pi
t = s.Symbol("t", real=True)
C, S = (1-t*t)/(1+t*t), 2*t/(1+t*t)


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    counts[key] += 1


def equal(key, a, b):
    # Check each operand before subtraction to catch cancellation of floats.
    for value in (a, b):
        if s.sympify(value).has(s.Float):
            raise ArithmeticError("float in "+key)
    diff = a-b
    entries = list(diff) if isinstance(diff, s.MatrixBase) else [diff]
    if any(s.factor(x) != 0 and s.simplify(x) != 0 for x in entries):
        raise ArithmeticError((key, a, b))
    counts[key] += 1


def reject(fn):
    try:
        fn()
    except ValueError:
        counts["invalid"] += 1
        return
    raise ArithmeticError("expected ValueError")


def sq(x):
    return s.trace(x.T*x)


def core():
    k, l, r = p.operators(1)
    for a, b in zip((k, l, r), (old.K, old.L, old.R)):
        equal("ES13", a, b)
    equal("algebra", l*k-k*l, 2*r)
    equal("algebra", l*k+k*l, s.zeros(2))
    equal("algebra", (C*k+S*l)**2, eye(2))
    equal("algebra", (C*eye(2)+S*r)*k, C*k+S*l)
    b = s.Symbol("b", real=True)
    v = M([s.cos(b), s.sin(b)])
    equal("line", v.dot(k*v), s.cos(2*b))
    equal("line", v.dot(l*v), s.sin(2*b))
    a = M([3, 1])/s.sqrt(10)
    x = M([s.cos(pi/8), s.sin(pi/8)])
    for z, expected in [(a, (Q(9,25), Q(16,25))), (x, (Q(1,2), Q(1,2)))]:
        for u, loss in zip((k, l), expected):
            cut = z*z.T
            block = (eye(2)-cut)*u*cut
            equal("echo", block.T*block, cut-cut*u.T*cut*u*cut)
            equal("line", sq(block), loss)
            equal("aperture", sq((eye(2)-cut)*(eye(2)+u)*cut/2), loss/4)
    equal("blind_pencil", a.dot((-3*k+4*l)*a/5), 0)
    equal("blind_pencil", x.dot((l-k)*x/s.sqrt(2)), 0)
    equal("commuting_control", (eye(2)-old.P)*k*old.P, s.zeros(2))
    equal("spectator", s.diag(k, 1)*eye(3)[:,2], eye(3)[:,2])
    equal("spectator", s.diag(l, 1)*eye(3)[:,2], eye(3)[:,2])
    return {"rational_line":["9/25","16/25"],"balanced_line":["1/2","1/2"]}


def stability():
    e = eye(4)
    a = M([4,3,0,0])/5
    b = M([0,0,4,-3])/5
    closed = e[:, [0,2]]
    sharp = M.hstack(a,b)
    complex_line = M.hstack(M([1,0,0,1])/s.sqrt(2), M([0,-1,1,0])/s.sqrt(2))
    # A plane invariant under R need not be invariant under K or L.
    for x, d in [(closed,0),(e[:,:2],2),(sharp,Q(1152,625)),(complex_line,4),
                 (e[:,[0,2,1]],1),(a,1)]:
        k,l,r = p.operators(x.rows//2)
        cut = x*x.T
        lk,ll,lr,q,w = p.losses(x)
        equal("summed_loss", lk+ll, d)
        equal("twirl", q*k-k*q, s.zeros(4))
        equal("twirl", q*l-l*q, s.zeros(4))
        equal("twirl", 2*sq(cut-q)+2*sq(w), d)
        equal("twirl", 4*s.trace(q[:2,:2]-q[:2,:2]**2)+2*sq(w), d)
        equal("twirl", lr+4*sq(w), d)
    equal("product_blind", p.losses(complex_line)[2], 0)
    d2 = sq(sharp*sharp.T-closed*closed.T)
    equal("even_rounding", p.losses(sharp)[3][:2,:2], s.diag(16,9)/25)
    equal("even_rounding", d2, Q(36,25))
    equal("even_rounding", d2, 2*(1-s.sqrt(1-Q(1152,1250))))
    # An odd perturbation of one doublet plus a line.
    h = eye(6)
    y = M.hstack((12*h[:,0]+5*h[:,2])/13, h[:,3], h[:,1])
    base = h[:,[0,3,1]]
    lk,ll,_,q,_ = p.losses(y)
    delta = sq(y*y.T-base*base.T)
    equal("odd_rounding", delta, Q(50,169))
    check("odd_rounding", 0 < delta <= 2*(lk+ll-1))
    equal("odd_rounding", s.trace(q), 3)
    a,b = s.symbols("a b",real=True)
    z = Q(1,2)+a-b
    equal("odd_rounding", z*a+(1-z)*b+z*(1-z), Q(1,4)+(a+b)/2)
    return {"even_distance_squared":str(d2),"odd_distance_squared":str(delta),
            "odd_excess":str(lk+ll-1),"product_blind_joint_loss":"4"}


def insertion():
    k,l,r = p.operators(3)
    x = eye(6)[:,[0,3,1]]
    cut = x*x.T
    u = x[:,2]
    equal("insertion", cut*r*u, s.zeros(6,1))
    equal("insertion", sq((eye(6)-cut)*(C*eye(6)+S*r)*u), S**2)
    equal("insertion", ((C*eye(6)+S*r)*u).dot(r*u), S)
    results = {}
    for n, gain2 in enumerate([0,Q(1,4),Q(27,64),(2+s.sqrt(2))**4/256],1):
        z = pi/(2*n)
        step = s.cos(z)*eye(6)+s.sin(z)*r
        output = (cut*step*cut)**n*u
        equal("stepped", output, s.cos(z)**n*u)
        equal("stepped", sq(output), gain2)
        equal("passive", step**n*u, r*u)
        results[str(n)] = str(gain2)
    return results


def collision():
    k,l,r = p.operators(2)
    x = eye(4)[:,[0,2,1]]
    u = x[:,2]
    # The hidden coordinate appears quadratically. The reading is nonzero.
    def nonlinear(v):
        a,b,c,d = v
        return M([a+d*d, c**3+d**2, b+a*c+2*d*d])
    equal("nonlinear", nonlinear(l*u), nonlinear(-l*u))
    equal("nonlinear", nonlinear(l*u), M([1,1,2]))
    check("nonlinear", nonlinear(k*u) != nonlinear(-k*u))
    v = M(s.symbols("v:4", real=True))
    w = C*k+S*l
    h = lambda z: (nonlinear(w*z)-nonlinear(-w*z))/2
    equal("nonlinear", h(-v), -h(v))
    equal("angle_metric", (w-k).T*(w-k), 2*(1-C)*eye(4))
    equal("angle_metric", (-w*x).T*(-w*x), eye(3))
    gain, radius = s.symbols("gain radius",positive=True)
    encoder = gain*x.T*w.T
    z = radius*w*u
    equal("moving", encoder*w*x, gain*eye(3))
    equal("moving", sq((-encoder)*z-encoder*z), 4*radius**2*gain**2)
    equal("moving", (-encoder)*(-w)*x, gain*eye(3))
    equal("moving", (w*x)*(w*x).T, (-w*x)*(-w*x).T)
    for rho,eps,err in [(0,0,1),(Q(1,10),Q(1,100),Q(1,10)),
                        (Q(1,100),Q(1,100),1),(1,Q(1,100),Q(1,100))]:
        # Opposite inputs with admissible disturbances give the same record.
        response = rho*x.T*w.T
        y = (response*w*(err*u)).applyfunc(s.simplify)
        equal("return_budget", sq(2*response*z), 4*rho**2*radius**2)
        check("return_budget", sq(y) <= eps**2)
        if rho and err < 1:
            equal("return_decoder", sq(y/rho), err**2)
            equal("return_decoder", eps/rho, err)
    return {"collision_reading":["1","1","2"],"return_change_squared":"4*radius**2*gain**2"}


def finite():
    rows = []
    for turns,gap,sigma in [
        ([0],1,1), ([0,Q(1,2)],Q(1,2),s.sqrt(2)/2),
        ([0,Q(1,3),Q(2,3)],Q(1,3),Q(1,2)),
        ([0,Q(1,6),Q(1,2)],Q(1,2),s.sqrt(2)/2),
        ([Q(-1,6),Q(1,6),Q(5,6)],Q(2,3),s.sqrt(3)/2),
        ([0,Q(1,4),Q(1,2),Q(3,4)],Q(1,4),s.sin(pi/8))]:
        eps = Q(1,100)
        delta,b,g,err = p.menu(turns,eps)
        equal("gap", delta,gap)
        equal("gap", g,sigma)
        equal("noise", err,eps/g)
        equal("noise", p.menu(turns,0)[3],0)
        equal("noise", p.menu(turns,1)[3],1)
        v = M([s.cos(b*pi),s.sin(b*pi)])
        coeffs = []
        for a in turns:
            w = s.cos(a*pi)*old.K+s.sin(a*pi)*old.L
            coeff = s.simplify(v.dot(w*v))
            equal("design", coeff,s.cos((a-2*b)*pi))
            coeffs.append(abs(coeff))
        weakest = min(coeffs)
        equal("design", weakest,g)
        # Two inputs +/- err reach exactly the same reading at the noise bound.
        equal("midpoint", weakest*err-eps, -weakest*err+eps)
        rows.append({"menu_pi":list(map(str,turns)),"line_pi":str(b),
                     "gain":str(g),"error_at_1_over_100":str(err)})
    return rows


def repair():
    k,l,r = p.operators(3)
    e = eye(6)
    mixed = M.hstack(e[:,0],(3*e[:,3]+4*e[:,1])/5,e[:,2])
    rotate = M([[1,2,2],[2,1,-2],[-2,2,-1]])/3
    h = eye(10)
    two = M.hstack(h[:,0],(3*h[:,5]+4*h[:,1])/5,
                   h[:,2],(5*h[:,7]+12*h[:,3])/13,h[:,4])
    results = {}
    for name,x,expected in [
        ("line", e[:,:1],[1]),
        ("positive_three", e[:,:3],[Q(1,2)]*2+[1]),
        ("whole_plus_line", e[:,[0,3,1]],[1]*3),
        ("mixed", k*mixed,[Q(4,5)]*2+[1]),
        ("relabelled", k*mixed*rotate,[Q(4,5)]*2+[1]),
        ("positive_five", h[:,:5],[Q(1,2)]*4+[1]),
        ("two_mixed_pairs", p.operators(5)[0]*two,[Q(9,13)]*2+[Q(4,5)]*2+[1])]:
        k1,l1,r1 = p.operators(x.rows//2)
        f = p.receiver(x)
        equal("receiver", f*f.T,eye(x.cols+1))
        equal("receiver", r1*f.T*f,f.T*f*r1)
        m = f*(C*k1+S*l1)*x
        base = f*k1*x
        equal("all_angles", m.T*m,base.T*base)
        equal("half_turn", (-base).T*(-base),base.T*base)
        z = s.Symbol("z")
        equal("spectrum",(base.T*base).charpoly(z).as_expr(),s.prod(z-a for a in expected))
        dec = p.decoder(x,f,C,S)
        equal("decoder", dec*m,eye(x.cols))
        equal("decoder", dec*dec.T,(base.T*base).inv())
        results[name] = list(map(str,expected))
    x = e[:,:3]
    f = p.receiver(x)
    equal("append_fails", x.T*l*x,s.zeros(3))
    check("append_fails", M.vstack(x.T, e[:,3].T)*l*x != s.zeros(4,3))
    equal("append_fails", (M.vstack(x.T,e[:,3].T)*l*x).rank(),1)
    equal("linear_sharpness", (f*k*x).rank()+(f*l*x).rank()
          - M.hstack(f*k*x,f*l*x).rank(),2)
    equal("linear_sharpness", sq(p.decoder(x,f,1,0)*eye(4)[:,0]),2)
    return results


def invalid():
    x = eye(6)[:,:3]
    f = p.receiver(x)
    reject(lambda: p.operators(0))
    reject(lambda: p.receiver(eye(3)))
    reject(lambda: p.receiver(eye(4)[:,:2]))
    reject(lambda: p.receiver(2*x))
    reject(lambda: p.receiver(x.evalf()))
    reject(lambda: p.receiver(s.I*x))
    reject(lambda: p.receiver(M.hstack(x[:,0],x[:,0],x[:,2])))
    reject(lambda: p.menu([],0))
    reject(lambda: p.menu([0,0.5],0))
    reject(lambda: p.menu([0],Q(-1,10)))
    reject(lambda: p.menu([0],0.1))
    reject(lambda: p.decoder(x,f,1,1))
    reject(lambda: p.decoder(x,f,1.0,0))
    reject(lambda: p.decoder(x,x.T,0,1))
    reject(lambda: p.decoder(x,eye(2),1,0))


def record():
    counts.clear()
    results = {"settings":core(),"rounding":stability(),"retained_squared":insertion(),
               "orientation":collision(),"menus":finite(),"squared_gains":repair()}
    invalid()
    files = ["PARITY.md","EXTRA_CHANNEL.md","autonomous.py","parity.py","verify_parity.py"]
    hashes = {name:sha256((HOME/name).read_text(encoding="utf-8").encode()).hexdigest()
              for name in files}
    return {"scope":"ES-25 to ES-30, exact examples and identities. General proofs in notes.",
            "results":results,"groups":dict(counts),"checks":sum(counts.values()),
            "sha256_utf8_lf":hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path,help="create a new reference")
    parser.add_argument("--reference",type=Path,default=HOME/"parity.json")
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
        print("PASS ES-25 to ES-30 exact replay")
    print(r["checks"],"checks in",len(r["groups"]),"groups")


if __name__ == "__main__":
    main()
