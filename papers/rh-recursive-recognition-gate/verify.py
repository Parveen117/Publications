#!/usr/bin/env python3
"""Deterministic exact rational replay of RRG controls; no zeta evaluation."""
import argparse
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path

def require(ok, label):
    if not ok:
        raise ArithmeticError(label)

def sub(a,b):
    return [x-y for x,y in zip(a,b)]

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def solve(a,b):
    n=len(b)
    t=[[F(x) for x in row]+[F(v)] for row,v in zip(a,b)]
    for i in range(n):
        k=next((k for k in range(i,n) if t[k][i]),None)
        require(k is not None,"singular Gram")
        t[i],t[k]=t[k],t[i]
        c=t[i][i]
        t[i]=[x/c for x in t[i]]
        for k in range(n):
            if k!=i:
                c=t[k][i]
                t[k]=sub(t[k],[c*x for x in t[i]])
    return [row[-1] for row in t]

def rank(a):
    a=[[F(x) for x in row] for row in a]
    r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]),None)
        if k is None:
            continue
        a[r],a[k]=a[k],a[r]
        c=a[r][j]
        a[r]=[x/c for x in a[r]]
        for k in range(r+1,len(a)):
            a[k]=sub(a[k],[a[k][j]*x for x in a[r]])
        r+=1
        if r==len(a):
            break
    return r

def jet_matrix(nodes,h):
    # Columns: z^k h(z); entries are Taylor coefficients at each node.
    size=sum(m for _,m in nodes)
    return [[sum(F(c)*comb(k+j,d)*z**(k+j-d)
                 for j,c in enumerate(h) if k+j>=d)
             for k in range(size)]
            for z,m in nodes for d in range(m)]

def main():
    counts={}
    def check(group,ok,label):
        require(ok,label)
        counts[group]=counts.get(group,0)+1
    # Direct arithmetic checks on the whole tested cells; infinite bounds
    # are derived by the written proof, not by this truncation.
    for m in range(1,4097):
        b=m%2
        h=m
        u=0
        for n in range(1,14):
            # Recursion evaluated independently by digit-word loop.
            old=u
            u=b+(1-b)*int((m//2)%(2**(n-1))!=0)
            check("digit_recursion",u==int(m%(2**n)!=0),f"digit {m},{n}")
            check("increment_indicator",u-old==int(m%(2**n)==2**(n-1)),
                  f"increment {m},{n}")
        for q in (2,3,5,7,11,16,31):
            check("dilation_identity",2*((m//2)%q)==m%(2*q)-m%2,
                  f"D {m},{q}")
    bounds=[]
    for n in range(14):
        N=2**n
        for K in (8,32,128):
            lo=sum((F(1,N*k*(N*k+1)) for k in range(1,K+1)),F(0))
            hi=lo+F(1,N*N*K)
            # Independent deeper prefix must be contained.
            deeper=sum((F(1,N*k*(N*k+1)) for k in range(1,2*K+1)),F(0))
            check("tail_enclosures",F(1,N*(N+1))<=lo<deeper<hi<F(2,N*N),
                  f"tail {N},{K}")
            if K==8:
                bounds.append({"N":N,"K":K,"lower":str(lo),"upper":str(hi)})
        for m in range(1,257):
            ratio=F(m+1,N*(N*m+1))
            direct=F(1,N*m*(N*m+1))/F(1,m*(m+1))
            check("discrete_norm_ratios",ratio==direct<=F(2,N*(N+1)),
                  f"ratio {N},{m}")
    finite=[]
    for L in range(2,8):
        size=2**L-1
        w=[F(1,m*(m+1)) for m in range(1,size+1)]
        e=[F(1)]*size
        basis=[[F((m>>j)&1) for m in range(1,size+1)] for j in range(L)]
        b=basis[0]
        def dot(a,c):
            return sum((wi*x*y for wi,x,y in zip(w,a,c)),F(0))
        def D(a):
            return [a[m//2-1] if m>=2 else F(0) for m in range(1,size+1)]
        def M(a):
            return [x*y for x,y in zip(b,a)]
        def A(a):
            v=D(a)
            return sub(v,M(v))
        gram=[[dot(x,y) for y in basis] for x in basis]
        def P(a):
            c=solve(gram,[dot(x,a) for x in basis])
            return [sum((s*x[i] for s,x in zip(c,basis)),F(0))
                    for i in range(size)]
        def Q(a):
            return sub(a,P(a))
        def CQ(a):
            return Q(A(a))
        p=P(e)
        q=Q(e)
        ell=Q(M(D(p)))
        check("finite_projection",dot(q,q)>0 and all(dot(q,x)==0 for x in basis),
              "finite blind residue nonzero")
        check("finite_projection",add(p,q)==e and P(p)==p and Q(q)==q,"projection")
        for x in basis:
            check("finite_projection",Q(D(x))==[F(0)]*size,"D invariant")
        check("finite_forcing",sub(q,CQ(q))==neg(ell),"forcing sign")
        check("negative_controls",sub(q,CQ(q))!=ell,"wrong sign must fail")
        u=[F(0)]*size
        for _ in range(L):
            u=add(b,A(u))
        check("negative_controls",u==e and Q(u)!=[F(0)]*size,
              "enlarged recursion closes while old module does not")
        # Full-space projection is zero-leak without artificial defect.
        def P_full(a):
            return list(a)
        def Q_full(a):
            return sub(a,P_full(a))
        check("full_space_control",e==add(b,A(e)) and Q_full(M(D(P_full(e))))==Q_full(e)==[F(0)]*size,
              "full-space zero-leak")
        partial=[F(0)]*size
        term=ell
        remainder=q
        for j in range(1,2*L+1):
            partial=add(partial,term)
            term=CQ(term)
            remainder=CQ(remainder)
            error=add(q,partial)
            check("finite_neumann",error==remainder and dot(error,error)<=F(1,3)**j*dot(q,q),
                  f"Neumann residual {L},{j}")
        finite.append({"bits":L,"cells":size,"gap_squared":str(dot(q,q)),
                       "forcing_squared":str(dot(ell,ell))})
    # Exact rational jet interpolation fixtures (not actual zeta zeros).
    for a in (F(0),F(1,3),F(1,2)):
        for m in (1,2,3):
            nodes=[(a,m),(F(-1,2),2)]
            check("jet_controls",rank(jet_matrix(nodes,[1,1]))==m+2,"jet full rank")
            check("negative_controls",rank(jet_matrix(nodes,[-a,1]))==m+1,
                  "vanishing multiplier loses one jet")
    for R in (1,14,100,1000,10**6,3*10**12):
        N=1
        while N**3<=36*R**2:
            N*=2
        check("head_bound",N**3>36*R**2 and (N//2)**3<=36*R**2,"head threshold")
    check("analytic_cutoff_control",F(1)-F(28,64)==F(9,16),"one-seed lower eval")
    check("analytic_cutoff_control",F(9,16)/14==F(9,224),"one-seed norm lower")
    result={
        "schema":"rrg-exact-v1",
        "arithmetic":"Fraction/integer, no floats, no random, no actual zeta zero search",
        "counts":counts,"total":sum(counts.values()),
        "actual_dyadic_tail_enclosures":bounds,
        "finite_weighted_model_controls":finite,
        "analytic_cutoff_control":"strict dist(u_3,V_2)>9/224 follows from written proof",
        "scope":"finite checks of identities and bounds; no estimate of actual Q M D P e; RH OPEN"
    }
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    file=Path(__file__).with_name("CERTIFICATE.json")
    result=main()
    if args.check:
        require(json.loads(file.read_text())==result,"certificate mismatch")
        print(json.dumps({"status":"PASS","counts":result["counts"],"total":result["total"]},sort_keys=True))
    else:
        file.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        print(json.dumps({"status":"GENERATED","total":result["total"]}))
