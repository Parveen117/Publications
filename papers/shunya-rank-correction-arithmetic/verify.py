"""SRCA: exact rational fresh prime arithmetic and synthetic rank/memory controls.
No unknown zero count, new height, or historical certificate replay.
"""
from fractions import Fraction as F
from hashlib import sha1, sha256
from math import isqrt
from pathlib import Path
from itertools import product
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
T=3*10**12
S_ANCHOR=39
A_ANCHOR=F(5929,4)
GRID=2**160
COUNTS={}

def ck(ok,name):
    if not ok:
        raise AssertionError(name)
    COUNTS[name]=COUNTS.get(name,0)+1

def lo(x):
    return F((x.numerator*GRID)//x.denominator,GRID)

def hi(x):
    return -lo(-x)

def out(iv):
    return lo(iv[0]),hi(iv[1])

def add_iv(a,b):
    return out((a[0]+b[0],a[1]+b[1]))

def neg_iv(a):
    return -a[1],-a[0]

def scale_iv(a,k):
    k=F(k)
    if k<0:
        return scale_iv(neg_iv(a),-k)
    return out((a[0]*k,a[1]*k))

def logunit(y):
    if not 1<=y<=2:
        raise ValueError("log unit interval")
    t=(y-1)/(y+1)
    n=56
    p=t; value=F(0)
    for j in range(n):
        value+=2*p/(2*j+1)
        p*=t*t
    tail=2*p/((2*n+1)*(1-t*t))
    return out((value,value+tail))

LOG2=logunit(F(2))

def logq(x):
    x=F(x)
    if x<=0:
        raise ValueError("positive logarithm")
    k=0
    while x>2:
        x/=2;k+=1
    while x<1:
        x*=2;k-=1
    return add_iv(logunit(x),scale_iv(LOG2,k))

def atanq(t,n):
    t=F(t)
    p=t;v=F(0)
    for j in range(n):
        v+=(-1)**j*p/(2*j+1)
        p*=t*t
    term=(-1)**n*p/(2*n+1)
    return min(v,v+term),max(v,v+term)

def pi_bound():
    return add_iv(scale_iv(atanq(F(1,5),40),16),scale_iv(atanq(F(1,239),18),-4))

def psi_bound(x,N):
    x=F(x)
    sm=(F(0),F(0))
    for j in range(N):
        term=1/(x+j)
        sm=add_iv(sm,(term,term))
    v=add_iv(logq(x+N),neg_iv(sm))
    return out((v[0]-1/(x+N),v[1]))

def primes(M):
    return [p for p in range(2,M+1) if all(p%d for d in range(2,isqrt(p)+1))]

def actual_prime_q(M,N):
    s=S_ANCHOR;x=F(s,2)
    ps=primes(M)
    euler=(F(0),F(0))
    for p in ps:
        euler=add_iv(euler,scale_iv(logq(F(p)),F(1,p**s-1)))
    tail=F(2,(s-2)*M**(s-2))
    complete_euler=out((euler[0],euler[1]+tail))
    pil,pih=pi_bound()
    ck(F(3)<pil<=pih<F(4),"pi_enclosure")
    logpi=(logq(pil)[0],logq(pih)[1])
    psi=psi_bound(x,N)
    constant=F(1,s)+F(1,s-1)
    v=add_iv((constant,constant),scale_iv(neg_iv(logpi),F(1,2)))
    v=add_iv(v,scale_iv(psi,F(1,2)))
    v=add_iv(v,neg_iv(complete_euler))
    q=scale_iv(v,F(1,2*s-1))
    ck(q[0]>0 and q[1]>=q[0],"positive_actual_q")
    ck(complete_euler[1]>=complete_euler[0]>0,"actual_prime_interval")
    return {"cutoff":M,"digamma_terms":N,"prime_count":len(ps),"last_prime":ps[-1],
            "prime_list_sha256":sha256(",".join(map(str,ps)).encode()).hexdigest(),
            "complete_prime_sum_interval":list(map(str,complete_euler)),
            "prime_tail_upper":str(tail),"q_interval":list(map(str,q))}

def actual():
    data=[actual_prime_q(128,128),actual_prime_q(256,256)]
    ck([d["prime_count"] for d in data]==[31,54],"actual_prime_counts")
    ck([d["last_prime"] for d in data]==[127,251],"actual_prime_last")
    q0=max(F(d["q_interval"][0]) for d in data)
    q1=min(F(d["q_interval"][1]) for d in data)
    ck(F(0)<q0<=q1,"actual_independent_interval_overlap")
    ck(A_ANCHOR==(F(S_ANCHOR)-F(1,2))**2,"actual_anchor")
    A0,A1=A_ANCHOR*q0,A_ANCHOR*q1
    B6=F(6,T**5)*(F(30,5)+F(1,25))
    Vbound=A_ANCHOR*B6/q0
    ck(0<Vbound<F(18,10**57),"actual_old_variance_bound")
    cT=1-F(1,2*T*T)
    ck(cT>0 and 1/cT<2,"actual_retained_mass_bound")
    R0=1+(T*T-F(1,4))/A_ANCHOR
    ck(A_ANCHOR*(R0-1)==T*T-F(1,4),"inherited_exact_window_coordinate")
    # Actual-derived *upper* envelopes, not measurements of unknown layers.
    samples=[]
    for m,n,t in [(1,0,F(1,2)),(3,2,F(9,10)),(10,4,F(99,100))]:
        joint=(m*m+(m+1)**2)*Vbound
        fb=joint/F(4)**n
        abel=4*t*Vbound/(1-t)**2
        ck(fb<=joint and abel>=0,"actual_quantitative_envelope")
        samples.append({"m":m,"feedback_depth":n,"t":str(t),
                        "joint_energy_upper":str(joint),
                        "feedback_energy_upper":str(fb),"Abel_upper":str(min(abel,1/cT))})
    return {"anchor_s":S_ANCHOR,"a":str(A_ANCHOR),
            "fresh_prime_arithmetic":data,"q_interval":list(map(str,(q0,q1))),
            "A_interval":list(map(str,(A0,A1))),"V_upper":str(Vbound),
            "inherited_height":T,"inherited_exact_R_window":str(R0),
            "mass_upper":str(1/cT),"derived_envelopes":samples,
            "actual_unknown_V_Z_H":"NOT EVALUATED","RH":"OPEN"}

def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def power(a,n):
    out=(F(1),F(0))
    while n:
        if n%2:
            out=mul(out,a)
        a=mul(a,a);n//=2
    return out

def unit(h):
    return (1-h*h)/(1+h*h),2*h/(1+h*h)

def conj(a):
    return a[0],-a[1]

def normsq(v):
    return sum(x*x for x in v)

def kernel(t,s2):
    return 4*t*s2/((1-t)**2+4*t*s2)

def shifted_vector(v):
    b2=normsq(v)
    return tuple(x*b2/(1+2*b2) for x in v)

def contents(rows):
    # (radius r, unit u/r, multiplicity), with admitted/synthetic marks.
    return sum(n*r*u[0] for r,u,n in rows)

def layer(rows,m):
    A=contents(rows)
    return sum(n*r*r*power(u,m)[1]**2 for r,u,n in rows)/A

def zcount(rows):
    A=contents(rows)
    return sum(n*r*r for r,u,n in rows if u[1]!=0)/A

def abel(rows,t):
    A=contents(rows)
    return sum(n*r*r*kernel(t,u[1]**2) for r,u,n in rows)/A

def geometry():
    # Same-radius collisions, conjugate marks and a real double mark.
    c=unit(F(1,3)); d=unit(F(-1,5))
    rows=[(F(1,3),c,2),(F(1,3),conj(c),2),
          (F(1,3),(F(1),F(0)),2),
          (F(1,5),d,1),(F(1,5),conj(d),1)]
    A=contents(rows); V=layer(rows,1)
    J=sum(n*r*r*(1-u[0]) for r,u,n in rows)/A
    ck(0<V/2<=J<=V,"adjacent_lower_from_original")
    for r,u,n in rows:
        ck(normsq(u)==1 and u[0]>0 and 0<r<1,"synthetic_unit_mark")
    count=sum(n for r,u,n in rows if u[1]!=0)
    ck(count==6,"synthetic_nonreal_multiplicity")
    for m in range(1,14):
        v,w=layer(rows,m),layer(rows,m+1)
        ck(v<=m*m*V and w<=(m+1)**2*V,"layer_upper")
        ck(v+w>=J>=V/2,"adjacent_lower")
        rank=0;energy=F(0)
        for r,u,n in rows:
            um,un=power(u,m),power(u,m+1)
            ck(um[1]**2+un[1]**2==1-u[0]*power(u,2*m+1)[0],"adjacent_identity")
            col=(r*um[1],r*un[1]);b2=normsq(col)
            ck((b2>0)==(u[1]!=0),"joint_rank_alias")
            rank+=n*(b2>0);energy+=n*b2
            vnext=shifted_vector(col)
            ck((normsq(vnext)>0)==(b2>0),"feedback_preserves_rank")
            ck(4*normsq(vnext)<=b2,"feedback_energy_decay")
        ck(rank==count and energy/A==v+w,"joint_rank_energy")
    # On a power collision use multiplicity-weighted marginal sums (no pairing).
    m=5
    grouped={}
    for r,u,n in rows:
        key=(r**m,power(u,m))
        grouped[key]=grouped.get(key,0)+n
    radial_inverse={r**m:r for r,_,_ in rows}
    collapsed=sum(n*radial_inverse[rad]**2*phase[1]**2 for (rad,phase),n in grouped.items())/A
    ck(collapsed==layer(rows,m) and sum(grouped.values())==sum(n for _,_,n in rows),"powered_multiplicity")
    # Contour Stieltjes identity: sum residue weights per original radial atom.
    for m in [1,2,5,9]:
        N={};C={}
        for r,u,n in rows:
            rho=1/r
            N[rho]=N.get(rho,0)+n
            C[rho]=C.get(rho,0)+n*r**(2*m)*power(u,2*m)[0]
        integral=sum(rho**(-2)*count for rho,count in N.items())-sum(rho**(2*m-2)*val for rho,val in C.items())
        ck(integral/(2*A)==layer(rows,m),"contour_weighted_residue")
    # Abel kernel and controlled tail from real source weights.
    prev=F(0); target=zcount(rows)
    total=sum(n*r*r for r,u,n in rows)/A
    R=F(6)
    ck(target>=F(count,1)/(A*R*R),"integer_threshold")
    for t in [F(1,4),F(1,2),F(4,5),F(9,10),F(99,100)]:
        q=abel(rows,t)
        ck(prev<=q<=target,"Abel_monotonicity")
        ck(q<=4*t*V/(1-t)**2,"Abel_old_variance_upper")
        partial=4*t*(1-t)/(1+t)*sum(t**(m-1)*layer(rows,m) for m in range(1,17))
        ck(0<=q-partial<=4*t/(1+t)*t**16*total,"Abel_truncation")
        for r,u,n in rows:
            e=u[1]**2
            C=power(u,2)[0]
            analytic=4*t/(1+t)*(F(1,2)-F(1,2)*(1-t)*(C-t)/(1-2*t*C+t*t))
            ck(analytic==kernel(t,e),"Abel_closed_form")
        prev=q
    # Exact phase labels at very deep alias: alpha=2 pi/N with small alpha.
    N=100*T
    m=N//2
    ck(N>8*T and (2*m)%N==0 and (2*(m+1))%N!=0,"deep_phase_alias_negative")
    return {"synthetic_nonreal_multiplicity":count,"synthetic_skew_rank":2*count}

def tiny_controls():
    r=F(1,10**26)
    A=A_ANCHOR
    last=None
    for h in [F(1,10**25),F(1,10**35),F(1,10**45)]:
        u=unit(h)
        c=A*u[0]/r-A;d=-A*u[1]/r
        ck(c>T*T and 0<d*d<c,"tiny_admitted_geometry")
        bank=[(r,u,1),(r,conj(u),1)]
        real=[(r,(F(1),F(0)),2)]
        V=layer(bank,1)
        ck(V>0 and layer(real,1)==0,"tiny_original_variance")
        ck(zcount(bank)==r/u[0] and zcount(real)==0,"Abel_limit_rank")
        if last is not None:
            ck(V<last,"tiny_variance_decreases")
        last=V
        for m in [1,2,4]:
            v=(r*power(u,m)[1],r*power(u,m+1)[1])
            ck(normsq(v)>0 and normsq(shifted_vector(v))>0,"tiny_finite_rank_survives")
            E=layer(bank,m)+layer(bank,m+1)
            ck(E>=V/2 and E< F(1,10**60),"tiny_integer_nonzero_small_energy")
        for t in [F(1,2),F(9,10)]:
            ck(0<abel(bank,t)<=4*t*V/(1-t)**2,"tiny_Abel_finite_silent")
        # Exact relative weight threshold with same full winding.
        ck(zcount(bank)==2*r*r/contents(bank),"tiny_weighted_nonreal_count")
    # A concrete 3x3 graph correction memory on one conjugate-mark column.
    # Matrix routines local and independent of any previous verifier.
    def M(xs):return tuple(tuple(F(y) for y in x) for x in xs)
    def I(n):return M([[int(i==j) for j in range(n)] for i in range(n)])
    def tr(x):return tuple(zip(*x))
    def mm(x,y):return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in tr(y)) for row in x)
    def add(x,y):return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(x,y))
    def sc(k,x):return tuple(tuple(k*a for a in u) for u in x)
    def inv(x):
        n=len(x);a=[list(row+row2) for row,row2 in zip(x,I(n))]
        for j in range(n):
            i=next(i for i in range(j,n) if a[i][j]);a[i],a[j]=a[j],a[i]
            t=a[j][j];a[j]=[v/t for v in a[j]]
            for i in range(n):
                if i!=j:
                    t=a[i][j];a[i]=[v-t*w for v,w in zip(a[i],a[j])]
        return M([row[n:] for row in a])
    def cay(x):
        return mm(add(I(len(x)),x),inv(add(I(len(x)),sc(-1,x))))
    def skew(v):
        x,y=v
        return M([[0,-x,-y],[x,0,0],[y,0,0]])
    u=unit(F(1,3));r=F(1,3)
    v=(r*u[1],r*power(u,2)[1])
    U0=cay(skew(v));U=U0;L=I(3)
    for _ in range(3):
        B=sc(F(1,4),add(U,sc(-1,tr(U))))
        Q=cay(B)
        U=mm(tr(Q),U)
        L=mm(L,Q)
        v=shifted_vector(v)
        ck(U==cay(skew(v)) and normsq(v)>0,"correction_exact_graph")
        ck(mm(L,U)==U0,"correction_source_retained")

def main():
    raw=(ROOT/"emk-recognition-geometry"/"INTRINSIC_RANK_PRESERVATION.md").read_bytes()
    sha=sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    ck(sha=="c5b6e74b8f753d48167aae11771d483f89d6187f","frozen_IRPS_git_blob")
    a=actual()
    g=geometry()
    tiny_controls()
    result={"schema":"SRCA-1–8/v1","status":"PASS","RH":"OPEN",
            "checks":sum(COUNTS.values()),"by_category":dict(sorted(COUNTS.items())),
            "actual_arithmetic":a,"synthetic_controls":g,
            "scope":"Fresh actual s39 prime-Gamma anchor bounds and synthetic exact algebraic controls. No actual unknown off-line count, winding, V, or Abel limit evaluated; inherited height only."}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
