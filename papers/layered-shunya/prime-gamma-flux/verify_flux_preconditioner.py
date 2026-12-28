#!/usr/bin/env python3
"""Exact rational congruence repair of interval-LDL overestimation.

The point midpoint calculation proposes a triangular basis only. Every claimed
sign is independently enclosed in the original complete-source interval data.
"""
from fractions import Fraction as F
import json, hashlib, argparse
from pathlib import Path
from verify_prime_gamma_flux import I,S,strict_pow10,pair_bounds,floor_power10

def dot_int(a,b):
    return sum(x*y for x,y in zip(a,b))//S

def propose(g):
    # Fixed grid midpoint arithmetic is NOT used for positivity claims.
    m=len(g); t=[(x.lo+x.hi)//2 for x in g]
    L=[[0]*m for _ in range(m)]; d=[]
    for i in range(m):
        for j in range(i):
            w=t[i-j]-sum(L[i][k]*L[j][k]*d[k] for k in range(j))//(S*S)
            if d[j]==0:raise ValueError("zero midpoint pivot")
            L[i][j]=w*S//d[j]
        di=t[0]-sum(L[i][k]**2*d[k] for k in range(i))//(S*S)
        if di==0:raise ValueError("zero midpoint pivot")
        L[i][i]=S;d.append(di)
    R=[[0]*m for _ in range(m)]
    for i in range(m):
        R[i][i]=S
        for j in range(i-1,-1,-1):
            R[i][j]=-sum(R[i][k]*L[k][j] for k in range(j+1,i+1))//S
    return R

def exact_congruence(g,R):
    # Interval G is Toeplitz. R is exact unit lower triangular rational.
    m=len(R); assert all(R[i][i]==S and all(R[i][j]==0 for j in range(i+1,m)) for i in range(m))
    # Retain each occurrence of g[k] as one shared source coefficient.
    # For R G R^T, collect exact coefficients before interval multiplication.
    H=[[I(0) for j in range(m)] for i in range(m)]
    for i in range(m):
        for j in range(i+1):
            c=[0]*m
            for r in range(i+1):
                for t in range(j+1):
                    c[abs(r-t)]+=R[i][r]*R[j][t]
            low=0;high=0
            for k,v in enumerate(c):
                a,b=v*g[k].lo,v*g[k].hi
                low+=min(a,b);high+=max(a,b)
            H[i][j]=H[j][i]=I(low//(S*S),-((-high)//(S*S)),raw=True)
    return H

def ldl(H):
    m=len(H); L=[[I(0) for j in range(m)] for i in range(m)]; piv=[];lo=F(1);hi=F(1);dets=[]
    for i in range(m):
        for j in range(i):
            L[i][j]=(H[i][j]-sum((L[i][k]*L[j][k]*piv[k] for k in range(j)),I(0)))/piv[j]
        p=H[i][i]-sum((L[i][k]*L[i][k]*piv[k] for k in range(i)),I(0))
        if not p.positive():break
        L[i][i]=I(1);piv.append(p);lo*=F(p.lo,S);hi*=F(p.hi,S);dets.append((lo,hi))
    return piv,dets
def certify(record):
    g=[I(*map(F,x)) for x in record['raw_wave']]
    R=propose(g); H=exact_congruence(g,R)
    piv,det=ldl(H)
    # Independently check overlap with directly certified determinants.
    old=[tuple(map(F,x)) for x in record['determinants']]
    for i in range(min(len(det),len(old))):
        assert max(det[i][0],old[i][0])<=min(det[i][1],old[i][1]),i
    print(record['s'],len(piv),len(g),'preconditioned pivots; strict last determinant power',strict_pow10(det[-1][0]) if det else None,flush=True)
    return {'s':record['s'],'size':len(g),'positive':len(piv),
            'direct_positive':record['positive_pivots'],'old_overlap_count':min(len(det),len(old)),
            'pivots':[v.bounds() for v in piv],'determinants':[pair_bounds(v) for v in det],
            'strict_det_power10':[strict_pow10(v[0]) for v in det],
            'strict_pivot_power10':[floor_power10(v) for v in piv],
            'basis_sha256':hashlib.sha256(json.dumps(R,separators=(',',':')).encode()).hexdigest()}

def run(source):
    payload=json.loads(source.read_text())
    assert payload['decimal_grid']==185
    records=[certify(r) for r in payload['records']]
    margins=[]
    if len(records)>=2:
        a,b=records[:2]
        q=tuple(map(F,payload['records'][0]['Q0']))
        for k in range(1,min(a['positive'],b['positive'])+1):
            d0=tuple(map(F,a['determinants'][k-1]));d1=tuple(map(F,b['determinants'][k-1]))
            gap=(d0[0]/q[1]**k,d0[1]/q[0]**k)
            ratio=(1-d0[1]/d1[0],1-d0[0]/d1[1])
            margins.append({'order':k,'strict_normalized_margin_power10':strict_pow10(gap[0]),'ratio':pair_bounds(ratio)})
    return {'schema':'PGF_EXACT_CONGRUENCE_V1','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'records':records,'short_interval_flux':margins,'all_order_RH':False}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--output',default='PRECONDITIONED_CERTIFICATE.json');a=p.parse_args()
    r=run(Path(a.source));Path(a.output).write_text(json.dumps(r,indent=2)+'\n')
