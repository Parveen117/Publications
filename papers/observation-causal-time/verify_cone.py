#!/usr/bin/env python3
"""OCT-7 exact support cone; Python 3.12 stdlib and local fresh SRC routine."""
from itertools import product
from collections import Counter
import json
from certificate import refine, graph
C=Counter()
def check(label,v):
    if not v:
        raise AssertionError(label)
    C[label]+=1
def audit(A,B):
    n=len(A)
    # n+1 represents unreachable, not a clock value.
    d=[0 if i in B else n+1 for i in range(n)]
    # shortest distances, independent of cut iteration
    for _ in range(n):
        d=[min([d[i]]+[1+d[j] for j in range(n) if A[i][j]]) for i in range(n)]
    p=tuple(0 if i in B else 1 for i in range(n))
    labels={};p=tuple(labels.setdefault(v,len(labels)) for v in p)
    if len({sum(A[i]) for i in range(n) if i not in B})>1:
        return
    C['admitted cases']+=1
    positive=all(x>=0 for row in A for x in row)
    for k in range(n+1):
        check('outside cone one cell',len({p[i] for i in range(n) if d[i]>k})<=1)
        if positive:
            for i in range(n):
                for j in range(n):
                    if d[i]<d[j] and d[i]<=k:
                        check('sharp shell separation',p[i]!=p[j])
        p=refine(A,p)
def main():
    for n in (2,3,4):
        for vals in product((0,1),repeat=n*(n-1)//2):
            A=graph(n,vals)
            for b in range(1,(1<<n)-1):
                audit(A,{i for i in range(n) if b>>i&1})
    for n in (2,3):
        for vals in product((-1,0,1),repeat=n*(n-1)):
            A=graph(n,vals,True)
            for b in range(1,(1<<n)-1):
                audit(A,{i for i in range(n) if b>>i&1})
    A=((0,0,0,0),(0,0,0,0),(1,-1,0,0),(0,0,0,0))
    audit(A,{0,1})
    check('signed cancellation control',refine(A,(0,0,1,1))==(0,0,1,1))
    print(json.dumps({'counts':dict(sorted(C.items())),'finite_assertions':sum(v for k,v in C.items() if k!='admitted cases')},indent=2))
if __name__=='__main__':
    main()
