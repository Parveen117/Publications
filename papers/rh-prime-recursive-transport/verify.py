#!/usr/bin/env python3
"""Exact finite controls for PRT; no numerical zeta or L evaluations."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def req(ok,label):
    if not ok:
        raise ArithmeticError(label)

def primitive(j):
    result=[0]*len(j)
    for m in range(1,len(j)):
        result[m]=result[m-1]+j[m]
    req(sum(j)==0 and result[-1]+j[0]==0,"period closure")
    return result

def jump(f):
    return [f[m]-f[m-1] for m in range(len(f))]

def transport(j,a):
    N=len(j)
    out=[0]*N
    for m,v in enumerate(j):
        out[(a*m)%N]=v
    return out

def unit_words(N):
    if N==4:
        return [1,3]
    L=N//4
    return [(a*pow(5,k,N))%N for a in (1,3) for k in range(L)]

def u(N,m):
    return int(m%N!=0)

def w(N,m):
    return int(1<=m%N<=N//2)

def b(d,m):
    return m%d

def factors(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        out[n]=out.get(n,0)+1
    return out

def mu(n):
    f=factors(n)
    return 0 if any(k>1 for k in f.values()) else (-1)**len(f)

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def log_basis(n):
    if n==1:
        return None
    f=factors(n)
    return next(iter(f)) if len(f)==1 else None

def root_add(v,exponent,coeff=1):
    # Primitive L-th root with L=2^k, cyclotomic X^(L/2)+1.
    L=2*len(v)
    exponent%=L
    if exponent>=len(v):
        v[exponent-len(v)]-=coeff
    else:
        v[exponent]+=coeff

def coords(N):
    L=N//4
    return {(((-1)**e)*pow(5,j,N))%N:(e,j)
            for e in (0,1) for j in range(L)}

def exponent(N,coord,a,b,m):
    if m%2==0:
        return None
    L=N//4
    e,j=coord[m%N]
    return (a*e*(L//2)+b*j)%L

def main():
    counts=Counter()
    def ck(group,ok,label):
        req(ok,label)
        counts[group]+=1
    records=[]
    for n in range(2,11):
        N=2**n
        words=unit_words(N)
        ck("unit_closure",len(words)==len(set(words))==N//2 and
           set(words)==set(range(1,N,2)),f"unit words {N}")
        U=[u(N,m) for m in range(N)]
        W=[w(N,m) for m in range(N)]
        uj=jump(U)
        wj=jump(W)
        # Exact averaging of the two nonzero actual jump classes.
        acc=[0]*N
        for a in words:
            acc[a]+=1
            acc[0]-=1
        gj=[F(v,len(words)) for v in acc]
        G=primitive(gj)
        for m in range(N):
            BN=F(2,N)*(b(N,m)-b(N//2,m))
            ck("principal_decomposition",G[m]==F(b(N,m)+b(2,m),N),f"principal {N},{m}")
            ck("primitive_decomposition",W[m]==2*U[m]-u(N//2,m)-BN,f"primitive {N},{m}")
            ck("primitive_jumps",wj[m]==int(m==1)-int(m==1+N//2),f"jump {N},{m}")
            # Signed pulse whose norm bounds the old-Q difference.
            pulse=2*(U[m]-1)-(u(N//2,m)-1)
            ck("signed_pulse",pulse*pulse==int(m%(N//2)==0),f"pulse {N},{m}")
        # Genuine modular transport for fixed odd prime words.
        for a in (1,3,5,9,15,25,27,125):
            if a<N//2:
                R=primitive(transport(wj,a))
                for m in range(1,a+N//2):
                    ck("fixed_word_prefix",R[m]==w(N,m//a),f"fixed {N},{a},{m}")
                ck("fixed_word_tail",F(1,a+N//2)<F(2,N),"analytic tail constant")
        if n>=3:
            L=N//4
            J=L//2
            a=pow(5,J,N)
            ck("half_turn",a==1+N//2,"half turn")
            ck("half_turn",transport(wj,a)==[-x for x in wj],"jump flip")
            ck("half_turn",primitive(transport(wj,a))==[-x for x in W],"marked flip")
            # Weighted by the common actual Lambda(5^k)=log 5;
            # coefficients of the formal log(5) are replayed exactly.
            acc=Counter()
            for k in range(1,L+1):
                r=pow(5,k,N)
                acc[r]+=1
                acc[(r*(1+N//2))%N]-=1
            ck("prime_power_balance",all(v==0 for v in acc.values()),"actual power sum")
            a0=pow(5,J-1,N)
            r=a0%(N//2)
            Fj=transport(wj,a0)
            FN=primitive(Fj)
            ck("moving_word",5*r>=1+N//2 and (5*r-1)%(N//2)==0,
               "inverse prime residue")
            ck("moving_word",all(v==0 for v in FN[:r]) and max(map(abs,FN))==1,
               "penultimate prefix")
            ck("moving_word",primitive(transport(Fj,5))==[-x for x in W],
               "fixed prime amplification")
            ck("moving_word",F(1,r)<=F(10,N),"penultimate tail")
            ck("negative_controls",primitive(transport(Fj,1))!=[-x for x in W],
               "dropping actual prime must fail")
            ck("negative_controls",primitive(transport(wj,1+N//2))!=W,
               "erasing orientation must fail")
            if n>=4:
                # Multiplication by 5 moves jump labels, not dilation:
                # exact mismatch at m=1 for the penultimate source.
                ck("negative_controls",FN[1//5]==0 and primitive(transport(Fj,5))[1]==-1,
                   "dilation substitution must fail")
            K=16
            E_lower=sum((F(1,(N//2)*k*((N//2)*k+1)) for k in range(1,K+1)),F(0))
            E_upper=E_lower+F(1,(N//2)**2*K)
            ck("tail_enclosures",F(1,(N//2)*(N//2+1))<=E_lower<E_upper<F(8,N*N),
               "pulse infinite-tail bound")
            t=(5*r-1)//(N//2)
            ck("amplification_scale",1<=t<=4 and F(r,N)==F(t,10)+F(1,5*N),"phase slope")
            a_frac=F(r,N)
            lo=sum((F(1,k+a_frac)-F(1,k+a_frac+F(1,2)) for k in range(17)),F(0))
            hi=lo+F(1,32)
            ck("amplification_scale",lo<hi and lo>0,"actual partial scale enclosure")
            records.append({"N":N,"phase_t":t,"scaled_input_norm_squared_lower":str(lo),"scaled_input_norm_squared_upper":str(hi),"half_turn_word_length":J,"preceding_unit":a0,
                            "first_possible_nonzero_cell":r,"penultimate_norm_squared_upper":str(F(1,r)),
                            "endpoint_norm_squared_lower":str(1-F(1,N//2+1)),
                            "Q_endpoint_squared_error_upper":str(E_upper)})
        # General unit-average projection for nontrivial periodic probes.
        if N<=128:
            for seed in range(1,5):
                probe=[((seed*m*m+3*m+seed)%11)-5 for m in range(N)]
                probe[0]-=sum(probe)
                av=[F(0)]*N
                for a in words:
                    ra=transport(probe,a)
                    av=[x+F(y,len(words)) for x,y in zip(av,ra)]
                ds=[2**i for i in range(n+1)]
                alpha={}
                for d in ds:
                    alpha[d]=av[d%N]-sum(alpha[c] for c in alpha if d%c==0)
                ck("general_average",sum(F(alpha[c],c) for c in ds)==0,
                   "mean zero")
                projected=primitive(av)
                for m in range(N):
                    ck("general_average",av[m]==sum(alpha[c] for c in ds if m%c==0),
                       "gcd inversion")
                    ck("general_average",projected[m]==-sum((F(alpha[c],c)*b(c,m) for c in ds[1:]),F(0)),
                       "old principal module")
    limit_constants=[]
    for t in range(1,5):
        a=F(t,10)
        K=32
        lo=sum((F(1,k+a)-F(1,k+a+F(1,2)) for k in range(K+1)),F(0))
        hi=lo+F(1,2*K)
        deeper=sum((F(1,k+a)-F(1,k+a+F(1,2)) for k in range(2*K+1)),F(0))
        ck("amplification_scale",0<lo<deeper<hi,"subsequence constant enclosure")
        limit_constants.append(dict(t=t,lower=str(lo),upper=str(hi)))
    # Character sums: exact reduction modulo X^(L/2)+1; no floats.
    for n in range(3,9):
        N=2**n
        L=N//4
        coord=coords(N)
        ck("character_coordinates",len(coord)==N//2,"unit coords")
        for m in range(N):
            vec=[0]*(L//2)
            for a in (0,1):
                for b0 in range(1,L,2):  # precisely primitive characters
                    exp=exponent(N,coord,a,b0,m)
                    if exp is not None:
                        root_add(vec,exp)
            expected=[0]*(L//2)
            expected[0]=(N//4)*(int(m==1)-int(m==1+N//2))
            ck("primitive_characters",vec==expected,"primitive orthogonality")
    # All-prime finite divisor identity, formal independent log-p basis.
    # Also check the exact twist phase factor for every divisor term in
    # several complete small dyadic character families.
    for m in range(1,513):
        ds=divisors(m)
        coeff=Counter()
        untwisted=0
        for d in ds:
            I=-mu(d)
            k=m//d
            untwisted+=I
            p0=log_basis(k)
            if p0 is not None:
                coeff[p0]+=I
        expected={p0:mu(m)*v for p0,v in factors(m).items()}
        ck("actual_mobius",untwisted==-int(m==1),"I*1")
        ck("actual_prime_convolution",{k:v for k,v in coeff.items() if v}==
           {k:v for k,v in expected.items() if v},"I*Lambda")
        if m<=256:
            for N in (8,16,32):
                L=N//4
                coord=coords(N)
                for a in (0,1):
                    for b0 in range(L):
                        target=exponent(N,coord,a,b0,m)
                        for d in ds:
                            x=exponent(N,coord,a,b0,d)
                            y=exponent(N,coord,a,b0,m//d)
                            actual=None if x is None or y is None else (x+y)%L
                            ck("twisted_prime_terms",actual==target,"complete multiplicative phase")
    ck("analytic_cutoff_control",1-F(168,32**2)==F(107,128),"cutoff eval lower")
    ck("analytic_cutoff_control",F(107,128)/14==F(107,1792),"cutoff norm lower")
    ck("forcing_bound",F(5)>2+F(20,7),"5 exceeds 2+2sqrt2")
    for R in (1,14,100,10**6,3*10**12):
        N=4
        while N**3<=900*R**2:
            N*=2
        ck("finite_head_bound",N**3>900*R**2 and (N==4 or (N//2)**3<=900*R**2),
           "primitive head threshold")
    return {"schema":"prt-exact-v1","counts":dict(counts),"total":sum(counts.values()),
            "actual_prime_word_records":records,"subsequence_scale_constants":limit_constants,
            "analytic_negative_control":"dist(w_32,V_2)>107/1792 by written TPR evaluation bound",
            "scope":"Exact finite integer/Fraction checks and symbolic log-prime coefficients. No numerical zeta or Dirichlet L values, actual Q evaluations, or RH proof."}

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--check",action="store_true")
    args=ap.parse_args()
    file=Path(__file__).with_name("CERTIFICATE.json")
    result=main()
    if args.check:
        req(json.loads(file.read_text())==result,"certificate mismatch")
        print(json.dumps({"status":"PASS","counts":result["counts"],"total":result["total"]},sort_keys=True))
    else:
        file.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        print(json.dumps({"status":"GENERATED","total":result["total"]}))
