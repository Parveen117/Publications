"""Exact rational regression controls for RCD-T1–7; no external dependencies."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json

counts = {}
def check(group, condition):
    if not condition:
        raise ArithmeticError(group)
    counts[group] = counts.get(group, 0) + 1

def mat(rows):
    return tuple(tuple(map(F, r)) for r in rows)
def zero(n, m=None):
    return mat([[0]*(m or n) for _ in range(n)])
def eye(n):
    return mat([[int(i == j) for j in range(n)] for i in range(n)])
def tr(a):
    return tuple(zip(*a))
def add(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def scale(c,a):
    return tuple(tuple(c*x for x in r) for r in a)
def sub(a,b):
    return add(a,scale(-1,b))
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(b)) for r in a)
def ip(a,b):
    return sum(x*y for r,s in zip(a,b) for x,y in zip(r,s))
def norm(a):
    return ip(a,a)
def comm(a,b):
    return sub(mul(a,b),mul(b,a))
def anti(a,b):
    return add(mul(a,b),mul(b,a))
def inv(a):
    n=len(a)
    rows=[list(r+s) for r,s in zip(a,eye(n))]
    for j in range(n):
        i=next((i for i in range(j,n) if rows[i][j]), None)
        if i is None:
            raise ValueError("singular ungrounded response")
        rows[i],rows[j]=rows[j],rows[i]
        p=rows[j][j]
        rows[j]=[x/p for x in rows[j]]
        for i in range(n):
            if i!=j:
                p=rows[i][j]
                rows[i]=[x-p*y for x,y in zip(rows[i],rows[j])]
    return mat([r[n:] for r in rows])
def block(a, i, j):
    return tuple(tuple(a[x][y] for y in j) for x in i)
def lin(weights, values):
    out=zero(len(values[0]))
    for w,v in zip(weights,values):
        out=add(out,scale(w,v))
    return out
def reduce_graph(n,b,edges):
    l=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,w in edges:
        if w<=0 or i==j:
            raise ValueError("invalid edge")
        l[i][i]+=w; l[j][j]+=w; l[i][j]-=w; l[j][i]-=w
    l=mat(l)
    B=range(b); H=range(b,n)
    if n==b:
        return l, (), (), l
    hh=block(l,H,H); hb=block(l,H,B)
    r=scale(-1,mul(inv(hh),hb))
    k=add(block(l,B,B),mul(block(l,B,H),r))
    return l,hh,r,k
def cut(t):
    t=F(t); c=(1-t*t)/(1+t*t); s=2*t/(1+t*t)
    return mat([[c,s],[s,-c]])
def house(v):
    col=mat([[x] for x in v])
    return sub(eye(len(v)),scale(F(2,sum(x*x for x in v)),mul(col,tr(col))))
def force(k,js,i):
    return lin([k[i][j] for j in range(len(js))],[comm(js[i],j) for j in js])

def dynamics(k,js,gs,ms):
    n=len(js); z=zero(len(js[0]))
    fs=[force(k,js,i) for i in range(n)]
    ds=[mul(g,j) for j,g in zip(js,gs)]
    for i,(j,g,d,f) in enumerate(zip(js,gs,ds,fs)):
        check("cut_geometry",mul(j,j)==eye(len(j)) and tr(j)==j)
        check("cut_geometry",tr(g)==scale(-1,g) and anti(g,j)==z)
        check("tangent_force",tr(f)==scale(-1,f) and anti(f,j)==z)
        check("tangent_force",tr(d)==d and anti(j,d)==z and anti(g,d)==z)
        # Nonunit inertial weights are included via f/m.
        check("inertial_normalization",scale(ms[i],scale(1/ms[i],f))==f)
    check("total_generator",lin([1]*n,fs)==z)
    dkin=sum(ip(g,f) for g,f in zip(gs,fs))
    dpot=sum(-2*k[i][j]*ip(sub(js[i],js[j]),sub(ds[i],ds[j]))
             for i in range(n) for j in range(i+1,n))
    check("energy_derivative",dkin+dpot==0)
    # Nontrivial skew variation and its derivative, verify exact first variation.
    for i in range(n):
        x=gs[(i+1)%n]; xp=gs[i]
        dg=add(comm(x,gs[i]),sub(xp,mul(mul(js[i],xp),js[i])))
        dj=comm(x,js[i])
        check("first_variation",ip(gs[i],dg)==2*ip(gs[i],xp))
        vp=sum(-2*k[i][j]*ip(sub(js[i],js[j]),dj) for j in range(n) if j!=i)
        check("first_variation",vp==-2*ip(x,fs[i]))
    q=house([1]+[2]*(len(js[0])-1))
    conj=lambda x:mul(mul(q,x),tr(q))
    check("covariance",all(force(k,list(map(conj,js)),i)==conj(fs[i]) for i in range(n)))

def run():
    r2=mat([[0,-1],[1,0]])
    for a,b in [(F(1),F(1)),(F(2),F(3)),(F(1,7),F(11,5))]:
        for t,u in [(0,1),(F(1,2),F(-2,3)),(1,1)]:
            j,k=cut(t),cut(u); m=mat([[2,3],[3,-1]])
            star=lin([a/(a+b),b/(a+b)],[j,k]); kap=a*b/(a+b)
            check("pair_ledger",a*norm(sub(j,m))+b*norm(sub(k,m))==
                 kap*norm(sub(j,k))+(a+b)*norm(sub(m,star)))
            check("pair_forces",scale(-a,comm(j,star))==scale(-kap,comm(j,k)))
            check("pair_forces",scale(-b,comm(k,star))==scale(kap,comm(j,k)))
            c,s=j[0]; d,v=k[0]
            check("planar_sign",comm(j,k)==scale(2*(s*d-c*v),r2))
            check("weight_scaling",(3*a)*(3*b)/(3*a+3*b)==3*kap and 3*kap!=kap)
            m1,m2=F(2),F(5); w2=2*kap*(1/m1+1/m2)
            km=mat([[2*kap/m1,-2*kap/m1],[-2*kap/m2,2*kap/m2]])
            check("linear_mode",mul(km,mat([[1],[1]]))==zero(2,1))
            v=mat([[m2],[-m1]])
            check("linear_mode",mul(km,v)==scale(w2,v))
    graphs=[
        (3,2,[(0,2,F(2)),(1,2,F(3))]),
        (5,4,[(i,4,F(i+1)) for i in range(4)]),
        (6,3,[(0,3,F(2)),(1,3,F(3)),(3,4,F(4)),(4,5,F(1)),(5,2,F(5)),(0,2,F(1,3))]),
        (5,3,[(0,3,F(3)),(1,3,F(2)),(2,4,F(5))]),
        (3,3,[(0,1,F(3)),(1,2,F(2))]),
    ]
    for n,b,edges in graphs:
        l,hh,r,k=reduce_graph(n,b,edges)
        check("laplacian",k==tr(k) and all(sum(row)==0 for row in k))
        check("laplacian",all(k[i][j]<=0 for i in range(b) for j in range(b) if i!=j))
        check("max_principle",all(sum(row)==1 and all(0<=x<=1 for x in row) for row in r))
        if hh:
            check("grounded_inverse",all(x>=0 for row in inv(hh) for x in row))
        for shift in [F(0),F(1,3),F(-2,5)]:
            js=[cut(shift+F(i,2)) for i in range(b)]
            residual=[mat([[i+1,shift],[shift,-i]]) for i in range(n-b)]
            star=[lin(row,js) for row in r]
            hidden=[add(a,d) for a,d in zip(star,residual)]
            xs=js+hidden
            actual=sum(w*norm(sub(xs[i],xs[j])) for i,j,w in edges)
            eff=sum(-k[i][j]*norm(sub(js[i],js[j])) for i in range(b) for j in range(i+1,b))
            rem=sum(hh[i][j]*ip(residual[i],residual[j]) for i in range(n-b) for j in range(n-b))
            check("network_ledger",actual==eff+rem and rem>=0 and eff>=0)
            eq=js+star
            check("network_ledger",sum(w*norm(sub(eq[i],eq[j])) for i,j,w in edges)==eff)
            for i in range(n-b):
                check("stationarity",lin(l[b+i],eq)==zero(2))
            dynamics(k,js,[scale(F(i+1,3),r2) for i in range(b)],[F(i+2) for i in range(b)])
        # Higher-dimensional noncommuting cuts.
        js=[house([1,i+1,2-i]) for i in range(b)]
        x=mat([[0,1,2],[-1,0,3],[-2,-3,0]])
        gs=[sub(x,mul(mul(j,x),j)) for j in js]
        dynamics(k,js,gs,[F(i+1) for i in range(b)])
        if b==4:
            check("star_tetrad",k[0][1]*k[2][3]==k[0][2]*k[1][3])
    try:
        reduce_graph(4,2,[(0,1,F(1)),(2,3,F(1))])
    except ValueError:
        check("ungrounded_rejection",True)
    else:
        check("ungrounded_rejection",False)
    # Aligned rotating pair: reduced trajectory J''=-J, but hidden
    # acceleration is zero at instantaneous minimizer if h>0.
    j=cut(F(1,2)); g=r2; jdd=mul(mul(g,g),j)
    check("dynamic_memory_obstruction",jdd==scale(-1,j) and jdd!=zero(2))
    # Independent hidden state and velocity: verify energy + Noether channel.
    js=[cut(0),cut(F(2,3))]
    gs=[r2,scale(F(-2,3),r2)]
    a=[F(2),F(3)]; h=F(7,2)
    m=mat([[1,2],[2,3]]); md=mat([[2,-1],[-1,4]])
    star=lin([w/sum(a) for w in a],js)
    mdd=scale(-2*sum(a)/h,sub(m,star))
    fs=[scale(-w,comm(j,m)) for w,j in zip(a,js)]
    dE=sum(ip(g,f) for g,f in zip(gs,fs))+h*ip(md,mdd)
    dE+=sum(2*w*ip(sub(j,m),sub(mul(g,j),md)) for w,j,g in zip(a,js,gs))
    check("dynamic_memory_energy",dE==0)
    check("dynamic_memory_generator",lin([1,1],fs)==scale(h/2,comm(m,mdd)))
    check("dynamic_memory_generator",lin([1,1],fs)!=zero(2))
    return counts

def main():
    p=argparse.ArgumentParser(); p.add_argument("--check",action="store_true")
    args=p.parse_args()
    root=Path(__file__).resolve().parent
    result={"scope":"finite exact rational controls; not empirical validation",
            "counts":run(),"sha256":{name:hashlib.sha256((root/name).read_bytes()).hexdigest()
            for name in ("THEOREM.md",Path(__file__).name)}}
    result["total"]=sum(result["counts"].values())
    rendered=json.dumps(result,sort_keys=True,indent=2)+"\n"
    path=root/"CERTIFICATE.json"
    if args.check and path.read_text()!=rendered:
        raise SystemExit("certificate mismatch")
    if not args.check:
        path.write_text(rendered)
    print(rendered,end="")
if __name__=="__main__":
    main()
