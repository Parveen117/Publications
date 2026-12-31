#!/usr/bin/env python3
"""NPR-1--8: exact rational algebra controls, not actual zero data."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import argparse
import json

HERE = Path(__file__).resolve().parent
counts = Counter()
stats = Counter()
def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1

def c(a=0,b=0): return (F(a),F(b))
def ca(a,b): return (a[0]+b[0],a[1]+b[1])
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cs(t,a): return (t*a[0],t*a[1])
def abs2(a): return a[0]**2+a[1]**2
def cd(a,b): return cs(1/abs2(b),cm(a,(b[0],-b[1])))
def mob(z,t): return cd(ca(z,c(t)),ca(c(1),cs(t,z)))
def cut(mu,eta): return cd(ca(c(eta),cs(-1,mu)),ca(c(eta),mu))
def orbit(z,w):
    x=abs2(z); y=abs2(mob(z,F(1,3)))
    L=9*y+x*y-9*x-1
    k=6*(1-y)*z[1]
    D=36*x*(1-y)**2-L**2
    check("NPR1.cleared_real",L==6*(1-y)*z[0])
    check("NPR1.square",D==k*k==256*x*y-(1-9*x-9*y+x*y)**2)
    check("NPR1.admitted",0<=x<1 and 0<=y<1 and w>0)
    return (x,y,L,k,D,F(w),z)

def transpose(A): return tuple(zip(*A))
def zeros(n,m): return tuple(tuple(F(0) for _ in range(m)) for _ in range(n))
def eye(n): return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def diag(v): return tuple(tuple(a if i==j else F(0) for j in range(len(v))) for i,a in enumerate(v))
def mm(A,B):
    bt=transpose(B)
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in bt) for row in A)
def add(A,B): return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def scale(t,A): return tuple(tuple(t*x for x in row) for row in A)
def sub(A,B): return add(A,scale(-1,B))
def trace(A): return sum(row[i] for i,row in enumerate(A))
def rank(A):
    a=[list(map(F,row)) for row in A]
    if not a: return 0
    r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None: continue
        a[r],a[k]=a[k],a[r]
        pivot=a[r][j]; a[r]=[v/pivot for v in a[r]]
        for i in range(r+1,len(a)):
            if a[i][j]:
                t=a[i][j]; a[i]=[u-t*v for u,v in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r
def inverse(A):
    n=len(A)
    a=[list(row)+list(e) for row,e in zip(A,eye(n))]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i][j])
        a[j],a[k]=a[k],a[j]
        v=a[j][j]; a[j]=[x/v for x in a[j]]
        for i in range(n):
            if i!=j:
                v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[j])]
    return tuple(tuple(row[n:]) for row in a)
def cols(vs): return tuple(tuple(x) for x in zip(*vs))
def adj(A,w):
    return mm(mm(diag(tuple(1/x for x in w)),transpose(A)),diag(w))
def project(vs,w):
    basis=[]
    for v in vs:
        if rank(cols(basis+[v]))>len(basis): basis.append(v)
    n=len(w)
    if not basis: return zeros(n,n)
    B=cols(basis); BtW=mm(transpose(B),diag(w))
    return mm(mm(B,inverse(mm(BtW,B))),BtW)
def block(A,B,C,D):
    return tuple(a+b for a,b in zip(A,B))+tuple(c+d for c,d in zip(C,D))
def graph(P):
    n=len(P); T=sub(eye(n),P)
    return block(T,P,P,scale(-1,T))
def words(n):
    return [(i,d-i) for d in range(n+1) for i in range(d+1)]

# Each synthetic orbit is represented by one real component and,
# when nonreal, one imaginary component. Its mass weights BOTH
# coordinates; no odd coordinate exists on a real orbit.
def case(points, masses):
    os=[orbit(z,F(w,sum(masses))) for z,w in zip(points,masses)]
    check("NPR3.separate",len({(o[0],o[1]) for o in os})==len(os))
    k=len(os); ph=[i for i,o in enumerate(os) if o[4]]
    cphase=len(ph); N=k+cphase
    weights=tuple(o[5] for o in os)+tuple(os[i][5] for i in ph)
    xs=tuple(o[0] for o in os)+tuple(os[i][0] for i in ph)
    ys=tuple(o[1] for o in os)+tuple(os[i][1] for i in ph)
    ds=tuple(o[4] for o in os)+tuple(os[i][4] for i in ph)
    ls=tuple(o[2] for o in os)+tuple(os[i][2] for i in ph)
    I=eye(N); Z=zeros(N,N); X=diag(xs); Y=diag(ys); D=diag(ds)
    A=[list(r) for r in Z]
    for j,i in enumerate(ph):
        kap=os[i][3]; A[k+j][i]=kap; A[i][k+j]=-kap
    K=tuple(tuple(r) for r in A)
    check("NPR1.skew",adj(K,weights)==scale(-1,K))
    check("NPR1.operator_square",mm(K,K)==scale(-1,D))
    check("NPR1.commute",mm(X,K)==mm(K,X) and mm(Y,K)==mm(K,Y))
    check("NPR7.operator_rank",rank(K)==2*cphase)
    M=mm(diag(tuple(1/(6*(1-y)) for y in ys)),add(diag(ls),K))
    check("NPR3.squared_norm",mm(adj(M,weights),M)==X)
    for j,o in enumerate(os):
        check("NPR3.native_real",M[j][j]==o[6][0])
        if j in ph:
            l=k+ph.index(j)
            check("NPR3.native_odd",M[l][j]==o[6][1] and M[j][l]==-o[6][1])
    for t in (F(-1,2),F(0),F(1,3),F(4,5)):
        Mt=mm(add(M,scale(t,I)),inverse(add(I,scale(t,M))))
        for j,o in enumerate(os):
            z=mob(o[6],t)
            check("NPR3.label_real",Mt[j][j]==z[0])
            if j in ph:
                l=k+ph.index(j)
                check("NPR3.label_odd",Mt[l][j]==z[1] and Mt[j][l]==-z[1])
    # Normal form p+Kq in actual coordinates, including nontrivial
    # real/phase mixtures and the weighted quotient on real orbits.
    p=tuple(F(i+2,3) for i in range(k))
    q=tuple(F(2*i+1,5) for i in range(k))
    f=p+tuple(os[i][3]*q[i] for i in ph)
    norm=sum(w*a*a for w,a in zip(weights,f))
    check("NPR2.isometry",norm==sum(o[5]*(p[i]**2+o[4]*q[i]**2) for i,o in enumerate(os)))
    result=tuple(row[0] for row in mm(K,cols([f])))
    check("NPR2.action",result==tuple(-o[4]*q[i] for i,o in enumerate(os))+tuple(os[i][3]*p[i] for i in ph))
    check("NPR2.inverse",tuple(f[k+j]/os[i][3] for j,i in enumerate(ph))==tuple(q[i] for i in ph))

    moment=lambda i,j:sum(o[5]*o[0]**i*o[1]**j for o in os)
    coeffs={(2,2):-1,(2,1):18,(1,2):18,(2,0):-81,(0,2):-81,(1,1):92,(1,0):18,(0,1):18,(0,0):-1}
    prevP=prevB=Z; prevQ=Z; prevh=prevr=0
    plateau=None; ranks=[]
    for n in range(k+1):
        mons=words(n)
        ev=[tuple(o[0]**i*o[1]**j for o in os)+(F(0),)*cphase for i,j in mons]
        od=[tuple(row[0] for row in mm(K,cols([v]))) for v in ev]
        def gram(vs):
            V=cols(vs); return mm(mm(transpose(V),diag(weights)),V)
        Hg=gram(ev); Sg=gram(od)
        Hm=tuple(tuple(moment(i+u,j+v) for u,v in mons) for i,j in mons)
        Sm=tuple(tuple(sum(a*moment(i+u+b,j+v+d) for (b,d),a in coeffs.items()) for u,v in mons) for i,j in mons)
        check("NPR4.moment_gram",Hg==Hm and Sg==Sm)
        check("NPR3.cross_zero",mm(mm(transpose(cols(ev)),diag(weights)),cols(od))==zeros(len(ev),len(od)))
        h=rank(Hg); r=rank(Sg); ranks.append(r)
        check("NPR5.rank_bounds",r<=min(cphase,h) and r>=min(n+1,cphase))
        check("NPR5.plateau",n==0 or ((r==prevr)==(prevr==cphase)))
        if n and r==prevr and plateau is None: plateau=n-1
        P=project(ev,weights); B=project(od,weights); Q=add(P,B)
        check("NPR4.dimension",trace(P)==h and trace(B)==r and trace(Q)==h+r)
        check("NPR4.projections",all(mm(T,T)==T and adj(T,weights)==T for T in (P,B,Q)))
        check("NPR4.orthogonal",mm(P,B)==Z and mm(B,P)==Z)
        E=mm(sub(I,P),mm(K,P))
        check("NPR4.outgoing",E==mm(K,P) and mm(B,E)==E and rank(E)==r)
        check("NPR4.amplitude",mm(adj(E,weights),E)==mm(P,mm(D,P)))
        C=sub(mm(K,P),mm(P,K))
        Eadj=adj(E,weights)
        check("NPR4.skew_commutator",C==add(E,Eadj) and adj(C,weights)==C)
        check("NPR4.commutator_square",mm(C,C)==add(mm(E,Eadj),mm(Eadj,E)))
        check("NPR6.nesting",mm(prevP,P)==prevP and mm(prevB,B)==prevB and mm(prevQ,Q)==prevQ)
        dP=sub(P,prevP); dB=sub(B,prevB); dQ=sub(Q,prevQ)
        check("NPR6.separate_increment",dQ==add(dP,dB) and mm(dP,dB)==Z)
        # Weighted graph norm. Adjoints use doubled positive orbit pairing.
        for old,new,inc in ((P,Q,r),(prevQ,Q,h-prevh+r-prevr)):
            d=sub(new,old); dz=zeros(N,N)
            graphA=block(dz,scale(-1,d),d,dz)
            graphW=weights+weights
            check("NPR6.graph_square",mm(graphA,graphA)==scale(-1,block(d,dz,dz,d)))
            check("NPR6.graph_budget",trace(mm(adj(graphA,graphW),graphA))==2*inc)
            diff=sub(graph(new),graph(old))
            check("NPR6.chord_budget",trace(mm(adj(diff,graphW),diff))/4==inc)
        # Explicit phase closure criterion: V_n stable exactly when full
        # phase rank attained (certified using complete synthetic orbit set).
        check("NPR5.invariance",((mm(sub(I,B),mm(X,B))==Z) and (mm(sub(I,B),mm(Y,B))==Z))==(r==cphase))
        prevP,prevB,prevQ,prevh,prevr=P,B,Q,h,r
    check("NPR5.complete_rank",prevr==cphase and prevh==k and prevQ==I)
    check("NPR5.first_plateau",plateau is not None and plateau<=max(cphase-1,0))
    for i in ph:
        xi,yi=os[i][:2]
        for j in ph:
            x,y=os[j][:2]; val=F(1)
            for l in ph:
                if l==i: continue
                xl,yl=os[l][:2]
                val*=((x-xl)*(xi-xl)+(y-yl)*(yi-yl))/((xi-xl)**2+(yi-yl)**2)
            check("NPR5.interpolation",val==F(i==j))
    stats["synthetic_orbit_sets"]+=1
    stats["finite_depths"]+=k+1
    stats["distinct_phase_orbits_tested"]+=cphase
    return ranks

def controls():
    a=[c(-F(1,2)),c(F(1,2)),c(F(1,4)),c(0),c(-F(1,3))]
    b=[c(-F(12,25),F(7,50)),c(F(1,4),F(1,3)),c(F(1,5),F(1,7)),c(-F(1,3),F(1,4))]
    spectra=[]
    for zs in (a, a[:2]+b[:1], a[:1]+b[:2], b, a[:3]+b[:3], [c(-F(1,2),F(1,10**9))], [c(-F(1,2),F(1,10**18))]):
        masses=list(range(1,len(zs)+1))
        ranks=case(zs,masses)
        spectra.append({"orbits":len(zs),"phase_rank_sequence":ranks})
    tiny1=orbit(c(-F(1,2),F(1,10**9)),1)
    tiny2=orbit(c(-F(1,2),F(1,10**18)),1)
    check("NPR8.tiny_nonzero_phase",0<tiny2[4]<tiny1[4] and spectra[-1]["phase_rank_sequence"][0]==1)
    # Equal orbit mass changes do not change the phase rank.
    check("NPR8.mass_independence",case(b,[1,1,1,1])==case(b,[9,1,17,3]))
    return spectra

def tail():
    T=3*10**12; r=F(1,16)
    check("NPR7.dyadic",2*(2-r)/(1-r)**2==F(992,225)<5)
    check("NPR7.log",sum(F(3**n,factorial(n)) for n in range(9))>20 and 20**10>T)
    op=F(162,T**5); tr=F(24300,T**4)
    check("NPR7.bound",0<op<F(1,10**60) and 0<tr<F(1,10**45))
    for g in (T,T+1,2*T,100*T):
        for d in (F(0),F(1,4),F(-1,2),F(1,10**10)):
            mu=c(g*g-d*d,-2*g*d); z=cut(mu,F(1))
            o=orbit(z,1); kap=o[3]
            check("NPR7.synthetic_high",abs(kap)<=F(162,g**5) and kap**2<=F(26244,g**10))
            check("NPR7.synthetic_activation",(kap==0)==(d==0))
    return {"verified_height_inherited":T,"operator_norm_exact_upper":str(op),
            "trace_norm_strict_rational_upper":str(tr),
            "simple_operator_bound":"10^-60","simple_trace_bound":"10^-45",
            "scope":"conditional only on JCR's inherited actual analytic estimates, not new xi evaluations or a vanishing proof"}

def run():
    spectra=controls(); bounds=tail()
    return {"theorems":"NPR-1--8","antecedents":{"RCG":"c6d441444e28c83c5060cc1a952d15d643199ab4",
          "IRH":"c49cc18e168a3de17c3ca28e579a1fd946e0c630","ORDC":"f0a5716d78d15ab781eacee055ed09e8fb12a2a7",
          "JCR":"7b83f249e9c6717b93f24c0febd99f2e01f67141"},
          "arithmetic":"exact fractions.Fraction; rational complex pairs and weighted matrices; no floats, asserts or external packages",
          "synthetic_spectra":spectra,"actual_tail_bounds":bounds,
          "scope":"finite rational controls and inherited analytic bound arithmetic; not actual joint moments, actual phase ranks, formal proof-assistant proof, or RH",
          "statistics":dict(sorted(stats.items())),"checks":dict(sorted(counts.items())),"total_checks":sum(counts.values())}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--write",action="store_true")
    mode.add_argument("--check",action="store_true")
    args=parser.parse_args()
    out=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    path=HERE/"CERTIFICATE.json"
    if args.write: path.write_text(out,encoding="utf-8")
    if args.check and path.read_text(encoding="utf-8")!=out:
        raise SystemExit("frozen certificate mismatch")
    print(out,end="")
