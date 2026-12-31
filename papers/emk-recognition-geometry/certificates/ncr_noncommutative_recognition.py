"""Exact small-fixture verification for NCR-1–8. Not a universal proof or RH certificate."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from itertools import product
from math import lcm
import json

BASE = Path(__file__).resolve().parents[2]
counts = {}

def check(category, condition):
    if not condition:
        raise AssertionError(category)
    counts[category] = counts.get(category, 0) + 1

def mat(rows):
    return tuple(tuple(map(F, row)) for row in rows)

def v(*args):
    return tuple(map(F, args))

def eye(n):
    return mat([[int(i == j) for j in range(n)] for i in range(n)])

def trans(A):
    return tuple(zip(*A))

def mm(A, B):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in trans(B)) for a in A)

def mv(A, b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in A)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def scale(a,k):
    return tuple(k*x for x in a)

def sub(a,b):
    return add(a,scale(b,-1))

def zero(n):
    return v(*([0]*n))

def I(n):
    return eye(n), zero(n)

def T(b):
    return eye(len(b)), b

def comp(g,h):
    A,b=g
    B,c=h
    return mm(A,B), add(b,mv(A,c))

def inv(g):
    A,b=g
    At=trans(A)
    check("orthogonal_fixture", mm(A,At)==eye(len(A)))
    return At,scale(mv(At,b),-1)

def power(g,n):
    if n<0:
        return power(inv(g),-n)
    out=I(len(g[0]))
    for _ in range(n):
        out=comp(out,g)
    return out

def conjugate(g,h):
    return comp(comp(g,h),inv(g))

def section(cuts):
    n=len(cuts[0][0])
    reps={eye(n):I(n)}
    queue=[eye(n)]
    for A in queue:
        for cut in cuts:
            g=comp(reps[A],cut)
            B=g[0]
            if B not in reps:
                reps[B]=g
                queue.append(B)
                if len(queue)>32:
                    raise AssertionError("finite fixture bound")
    offsets=[]
    for A in queue:
        for cut in cuts:
            g=comp(reps[A],cut)
            delta=comp(g,inv(reps[g[0]]))
            check("schreier",delta[0]==eye(n))
            check("schreier", comp(delta,reps[g[0]])==g)
            offsets.append(delta[1])
    c={}
    for A,B in product(queue,repeat=2):
        AB=mm(A,B)
        g=comp(reps[A],reps[B])
        c[A,B]=sub(g[1],reps[AB][1])
        check("section_product",g==comp(T(c[A,B]),reps[AB]))
    for A,B,C in product(queue,repeat=3):
        check("cocycle",add(c[A,B],c[mm(A,B),C]) ==
              add(mv(A,c[B,C]),c[A,mm(B,C)]))
    S={A:tuple(sum(c[A,C][j] for C in queue) for j in range(n)) for A in queue}
    u={A:scale(S[A],-F(1,len(queue))) for A in queue}
    for A,B in product(queue,repeat=2):
        AB=mm(A,B)
        check("cocycle_average",scale(c[A,B],len(queue))==
              sub(add(S[A],mv(A,S[B])),S[AB]))
        check("rational_split",sub(add(add(c[A,B],u[A]),mv(A,u[B])),u[AB])==zero(n))
    return reps,offsets,c,u

def rank(A):
    M=[list(row) for row in A]
    if not M:
        return 0
    p=0
    for j in range(len(M[0])):
        i=next((i for i in range(p,len(M)) if M[i][j]), None)
        if i is None:
            continue
        M[p],M[i]=M[i],M[p]
        M[p]=[x/M[p][j] for x in M[p]]
        for i in range(len(M)):
            if i!=p:
                M[i]=[x-M[i][j]*y for x,y in zip(M[i],M[p])]
        p+=1
        if p==len(M):
            break
    return p

def basis(rows):
    out=[]
    for row in rows:
        if rank(out+[row])>len(out):
            out.append(row)
    return tuple(out)

def observable(P,cuts):
    W=basis(P)
    for _ in range(len(P[0])+1):
        new=basis(W+tuple(row for J,_ in cuts for row in mm(W,J)))
        if len(new)==len(W):
            return W
        W=new
    raise AssertionError("finite rank stabilization")

def ledger(P,O,D):
    return (rank(D)-rank(mm(P,D)),rank(mm(O,D))-rank(mm(P,D)))

def git_sha(path):
    raw=path.read_bytes()
    return sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()

def main():
    pins={
        "emk-recognition-geometry/CIRCULAR_RECOGNITION_DYNAMICS.md":"125468fde783b19ff8fddf871548c3fe48fa2a0e",
        "emk-ugd-algebra/README.md":"33c86acf1cbff1238df18d34aa62bedc78d74161",
    }
    for name,sha in pins.items():
        check("frozen_parent",git_sha(BASE/name)==sha)

    # Finite directions but translation drift; actual extension cannot split.
    J1=mat([[1,0,0],[0,-1,0],[0,0,-1]])
    J2=mat([[-1,0,0],[0,1,0],[0,0,-1]])
    e3=v(0,0,1)
    C1=(J1,e3)
    C2=(J2,zero(3))
    for g in [C1,C2]:
        check("involutions",power(g,2)==I(3))
    g=comp(C2,C1)
    A,b=g
    check("finite_linear_drift", mm(A,A)==eye(3))
    check("finite_linear_drift", b==scale(e3,-1))
    check("finite_linear_drift", power(g,2)==T(scale(e3,-2)))
    for t in range(-3,4):
        check("finite_linear_drift", power(g,2*t)==T(scale(e3,-2*t)))
        check("nonsplit",power(power(g,2*t+1),2)==T(scale(e3,-2*(2*t+1))))
    reps,offsets,c,u=section([C2,C1])
    check("nonsplit",len(reps)==4)
    def in_D(z):
        return z[:2]==(0,0) and z[2].denominator==1 and z[2]%2==0
    check("nonsplit",all(in_D(z) for z in offsets))
    check("nonsplit",any(z==scale(e3,2) or z==scale(e3,-2) for z in offsets))
    check("nonsplit",abs(c[A,A][2])==2)
    check("nonsplit",any(not in_D(z) for z in u.values()))
    for t in range(-4,5):
        lifted=comp(T(scale(e3,2*t)),reps[A])
        check("nonsplit",power(lifted,2)!=I(3))
    P3=mat([[1,0,0],[0,1,0]])
    O3=observable(P3,[C1,C2])
    check("future_rank",ledger(P3,O3,mat([[0],[0],[2]]))==(1,0))

    # Native frozen reflection and quarter turn; synthetic affine offset.
    K=mat([[1,0],[0,-1]])
    R=mat([[0,-1],[1,0]])
    J=mm(R,K)
    e1,e2=v(1,0),v(0,1)
    cuts=[(K,zero(2)),(J,zero(2)),(K,e2)]
    for C in cuts:
        check("involutions",power(C,2)==I(2))
    check("noncommuting",comp(cuts[1],cuts[0])==(R,zero(2)))
    check("noncommuting",comp(cuts[0],cuts[1])==(trans(R),zero(2)))
    check("noncommuting",comp(comp(cuts[0],cuts[1]),comp(cuts[0],cuts[1]))==
          (mat([[-1,0],[0,-1]]),zero(2)))
    check("native_translation", comp(cuts[2],cuts[0])==T(e2))
    check("native_translation",conjugate((R,zero(2)),T(e2))==T(scale(e1,-1)))
    reps,offsets,c,u=section(cuts)
    check("native_finite_group",len(reps)==8)
    check("native_finite_group",all(z==zero(2) for z in c.values()))
    check("native_finite_group",all(all(x.denominator==1 for x in z) for z in offsets))
    check("native_finite_group",any(z in (e1,scale(e1,-1)) for z in offsets))
    check("native_finite_group",any(z in (e2,scale(e2,-1)) for z in offsets))
    P=mat([[1,0]])
    O=observable(P,cuts)
    check("future_rank",rank(O)==2)
    check("future_rank",ledger(P,O,eye(2))==(1,1))
    check("negative_control",rank(observable(P,[cuts[0],cuts[2]]))==1)
    check("negative_control",ledger(P,observable(P,[cuts[0]]),eye(2))==(1,0))
    check("future_rank",mv(P,e2)==v(0) and mv(mm(P,J),e2)==v(1))
    check("ledger_rank",ledger(eye(2),eye(2),eye(2))==(0,0))

    # Infinite orientation and exact localization from three fixed rational cuts.
    r=mat([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
    localized=[(K,zero(2)),(mm(r,K),zero(2)),(K,e2)]
    for C in localized:
        check("involutions",power(C,2)==I(2))
    rg=comp(localized[1],localized[0])
    check("localized",rg==(r,zero(2)))
    check("localized",comp(localized[2],localized[0])==T(e2))
    check("localized",add(mv(r,e2),mv(trans(r),e2))==scale(e2,F(6,5)))
    for d in [e1,e2,v(F(4,25),F(3,5))]:
        check("localized",sub(add(mv(r,d),mv(trans(r),d)),d)==scale(d,F(1,5)))
        # Translation identity: constructive word, whenever T_d is reachable.
        check("localized",comp(comp(conjugate(rg,T(d)),conjugate(inv(rg),T(d))),T(scale(d,-1)))==
              T(scale(d,F(1,5))))
    x,y=1,0
    for n in range(1,11):
        x,y=3*x-4*y,4*x+3*y
        check("mod5", (x+2*y)%5==1)
        z=mv(power(rg,n)[0],e1)
        check("mod5",z==v(F(x,5**n),F(y,5**n)))
        check("mod5",lcm(*(q.denominator for q in z))==5**n)
        check("negative_control",power(rg,n)!=I(2))
    # Module 4 Z[1/5] + i Z[1/5]: rotation preserves proposed basis.
    four_e1=scale(e1,4)
    def in_local(z):
        for q in (z[0]/4,z[1]):
            den=q.denominator
            while den%5==0:
                den//=5
            if den!=1:
                return False
        return True
    for J,_ in localized:
        for d in (four_e1,e2):
            check("localized",in_local(mv(J,d)))
    check("localized",sub(mv(r,e2),scale(e2,F(3,5)))==scale(four_e1,-F(1,5)))
    check("negative_control",not in_local(e1))
    check("future_rank",rank(observable(P,localized))==2)

    result={
        "status":"PASS",
        "proof":"NCR-1–8",
        "scope":"Exact finite fixtures and provenance; universal claims are in the written proof. Neither actual prime transport nor RH certified.",
        "checks":sum(counts.values()),"by_category":dict(sorted(counts.items())),
        "parent_pins":pins,
        "finite_drift":["0","0","-2"],
        "non_split_orientation_order":4,
        "non_split_kernel":"2 Z e3",
        "native_orientation_order":8,
        "native_kernel":"Z^2",
        "localization_kernel":"4 Z[1/5] + i Z[1/5]",
        "max_checked_rotation_power":10,
        "future_visible_extra_rank":{"native":1,"diagonal":0,"localized_rational":1}
    }
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
