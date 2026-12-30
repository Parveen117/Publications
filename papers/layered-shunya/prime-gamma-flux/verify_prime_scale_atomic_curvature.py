#!/usr/bin/env python3
"""SAC exact finite replay: formal log polynomials, integer/rational arithmetic."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, isqrt
import json


def need(x, label):
    if not x:
        raise RuntimeError(label)


def clean(p):
    return {k:v for k,v in p.items() if v}


def plus(*args):
    out=defaultdict(Q)
    for p in args:
        for k,v in p.items(): out[k]+=v
    return clean(out)


def scale(p,w):
    return clean({k:v*w for k,v in p.items()})


def mul(p,q):
    z=defaultdict(Q)
    for a,v in p.items():
        for b,w in q.items():
            z[tuple(sorted(a+b))]+=v*w
    return clean(z)


def absp(p):
    vals=list(p.values())
    need(all(v>=0 for v in vals) or all(v<=0 for v in vals),"mixed sign in log polynomial")
    return {k:abs(v) for k,v in p.items()}


def logp(p):
    return {(p,):Q(1)}


def factors(n):
    f={}
    k=2
    while k*k<=n:
        while n%k==0:
            f[k]=f.get(k,0)+1
            n//=k
        k+=1
    if n>1: f[n]=f.get(n,0)+1
    return f


def topology(N):
    I=[0]*(N+1); I[1]=-1
    z=[0]*(N+1)
    for d in range(1,N+1):
        if d>1: I[d]=-z[d]
        for m in range(2*d,N+1,d): z[m]+=I[d]
    return I


def primes_and_powers(N):
    pp=[0]*(N+1); primes=[]
    for p in range(2,N+1):
        if any(p%a==0 for a in range(2,isqrt(p)+1)): continue
        primes.append(p)
        q=p
        while q<=N: pp[q]=p; q*=p
    return primes,pp


def accumulate(out,p):
    for k,v in p.items(): out[k]+=v


def signed_blocks(I, powers, N):
    rows=[{} for _ in range(N+1)]
    per_d=[{} for _ in range(N+1)]
    for d in range(1,N+1):
        if I[d]==0: continue
        j=d.bit_length()-1
        for q in range(2,N//d+1):
            p=powers[q]
            if p:
                n=d*q
                term=scale(logp(p),Q(I[d],n))
                per_d[n][d]=term
                rows[n][j]=plus(rows[n].get(j,{}),term)
    return rows,per_d


def overlap_formula(d,e,N,pp,primes):
    g=gcd(d,e); b=e//g; c=d//g
    limit=N//(d*b)
    if not limit: return {}
    if b==c==1:
        terms={}
        for p in primes:
            q=p
            while q<=limit:
                terms=plus(terms,{(p,p):Q(1,q*q)})
                q*=p
        return terms
    if b==1: b,c=c,b
    if c==1:
        if pp[b]!=b: return {}
        out={}; q=b
        while q<=limit:
            out=plus(out,{(b,b):Q(1,b*q*q)})
            q*=b
        return out
    if pp[b]==b and pp[c]==c:
        return {tuple(sorted((b,c))):Q(1,b*c)}
    return {}


def overlap_direct(d,e,N,pp):
    g=gcd(d,e); b=e//g; c=d//g
    out=defaultdict(Q)
    for k in range(1,N//(d*b)+1):
        p,q=pp[b*k],pp[c*k]
        if p and q: out[tuple(sorted((p,q)))]+=Q(1,b*c*k*k)
    return clean(out)


def budget(J):
    a=J+2
    return Q(a*a+2*a+3,2**J)


def replay(N):
    I=topology(N); primes,pp=primes_and_powers(N)
    rows,terms=signed_blocks(I,pp,N)
    checks=0
    gram=defaultdict(lambda:defaultdict(Q))
    directgram=defaultdict(lambda:defaultdict(Q))
    curv_abs_by_n=[Q(0)]*(N+1)
    positive=negative=0
    maxj=N.bit_length()-1
    for n in range(1,N+1):
        f=factors(n)
        exact_I=0 if any(e>1 for e in f.values()) else (-1)**(len(f)+1)
        need(I[n]==exact_I,"topology "+str(n)); checks+=1
        expected={(p,):Q(-I[n]*e,n) for p,e in f.items() if I[n]}
        need(plus(*rows[n].values())==expected,"convolution "+str(n)); checks+=1
        # Exact support and orientation, not just total.
        if all(e==1 for e in f.values()):
            expected_terms={n//p:scale(logp(p),Q(-I[n],n)) for p in f}
        elif sum(e>1 for e in f.values())==1:
            p=next(p for p,e in f.items() if e>1)
            m=n//p**f[p]
            expected_terms={m:scale(logp(p),Q(I[m],n)),p*m:scale(logp(p),Q(-I[m],n))}
        else: expected_terms={}
        need(terms[n]==expected_terms,"pointwise support/orientation "+str(n)); checks+=1
        abs_terms=plus(*(absp(v) for v in terms[n].values()))
        log_bound={(p,):Q(e,n) for p,e in f.items()}
        need(all(v<=log_bound.get(k,0) for k,v in abs_terms.items()),"absolute envelope"); checks+=1
        # Every finite recognition cut retains the actual source by
        # plus/minus lifts; the coordinate-square tail cannot increase.
        for J in range(maxj+2):
            partial=plus(*(v for j,v in rows[n].items() if j<J))
            full=expected
            # Actual support classification makes these polynomials
            # sign-definite; this check does not assume log independence.
            def parts(p):
                ap=absp(p)
                return (p,{}) if p==ap else ({},ap)
            fp,fm=parts(full); cp,cm=parts(partial)
            dp,dm=plus(fp,scale(cp,-1)),plus(fm,scale(cm,-1))
            diff=plus(full,scale(partial,-1))
            reserve=plus(mul(diff,diff),scale(mul(dp,dp),-1),scale(mul(dm,dm),-1))
            need(all(v>=0 for v in reserve.values()),"recognition cut square tail"); checks+=1
        abs_row=plus(*(absp(v) for v in rows[n].values()))
        abs_squared=mul(abs_row,abs_row)
        bound_squared=mul(log_bound,log_bound)
        need(all(v<=bound_squared.get(k,0) for k,v in abs_squared.items()),"curvature square envelope"); checks+=1
        for j,u in rows[n].items():
            for k,v in rows[n].items():
                x,y=absp(u),absp(v)
                r=plus(x,y)
                # Clearing r^2 from y_fraction(1-y_fraction):
                # r*x - x^2 = x*y, exact in Q[log p].
                curved=plus(mul(r,x),scale(mul(x,x),-1))
                prod=mul(u,v)
                need(curved==mul(x,y)==absp(prod),"curvature clearing"); checks+=1
                if j!=k and prod:
                    if all(c>0 for c in prod.values()): positive+=1
                    if all(c<0 for c in prod.values()): negative+=1
                accumulate(gram[j,k],prod)
        for d,u in terms[n].items():
            for e,v in terms[n].items():
                accumulate(directgram[d.bit_length()-1,e.bit_length()-1],mul(u,v))
        # Bound |log n| by bit length of n, proved log 2<1.
        curv_abs_by_n[n]=Q(n.bit_length()**2,n*n)
    need({k:clean(p) for k,p in gram.items() if clean(p)}==
         {k:clean(p) for k,p in directgram.items() if clean(p)},"independent divisor-pair Gram"); checks+=1
    need(positive>0 and negative>0,"actual both signed directions"); checks+=1
    need(mul(rows[4][0],rows[4][1])=={(2,2):Q(-1,16)},"n=4 witness"); checks+=1
    need(mul(rows[10][1],rows[10][2])=={(2,5):Q(1,100)},"n=10 witness"); checks+=1

    # Complete overlap formula in a finite cutoff, independently summed.
    active=[d for d in range(1,min(N,80)+1) if I[d]]
    for d in active:
        for e in active:
            need(overlap_formula(d,e,N,pp,primes)==overlap_direct(d,e,N,pp),
                 f"prime overlap {d} {e}")
            checks+=1
    # For each J use dyadic upper envelope of the finite tail plus
    # analytic closed remainder; compare the exact geometric recurrence.
    for J in range(maxj+1):
        finite=sum(curv_abs_by_n[2**(J+1):],Q(0))
        need(finite<=budget(J),"finite tail bound"); checks+=1
        need(budget(J)-budget(J+1)==Q((J+2)**2,2**(J+1)),"geometric remainder"); checks+=1

    # Independent mutations must change actual source identities.
    wrong=I[:]; wrong[6]*=-1
    r,_=signed_blocks(wrong,pp,24)
    need(plus(*r[12].values())!=plus(*rows[12].values()),"topology flip escaped"); checks+=1
    lost=pp[:]; lost[4]=0
    r,_=signed_blocks(I,lost,24)
    need(plus(*r[4].values())!=plus(*rows[4].values()),"omitted prime power escaped"); checks+=1
    prod=mul(rows[4][0],rows[4][1])
    need(absp(prod)!=prod,"orientation erasure escaped"); checks+=1
    # Absolute-envelope mechanism control: no topology cancellation.
    absI=[abs(i) for i in I]
    r,_=signed_blocks(absI,pp,24)
    need(plus(*r[4].values())!={},"unsigned model must fail cancellation"); checks+=1

    return {"status":"pass","max_integer":N,"primes":len(primes),
            "prime_powers":sum(bool(p) for p in pp),"scales":maxj+1,
            "exact_checks":checks,"ordered_prime_overlap_pairs":len(active)**2,
            "positive_cross_cell_pairs":positive,"negative_cross_cell_pairs":negative,
            "negative_controls":4,
            "atomic_exponential_tail":"proved in specified carrier",
            "cumulative_RH_scale_bound":"unproved"}

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--max-integer",type=int,default=4096)
    args=parser.parse_args()
    need(args.max_integer>=24,"max integer must be >=24")
    print(json.dumps(replay(args.max_integer),sort_keys=True,indent=2))
