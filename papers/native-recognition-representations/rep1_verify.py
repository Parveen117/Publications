"""REP-1 exact finite regression controls; no RH numerical replay."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json
import random

CERT = Path(__file__).with_name("REP1_CERTIFICATE.json")

def ck(test, message="REP-1 certificate mismatch"):
    if not test:
        raise RuntimeError(message)

def mat(a):
    return tuple(tuple(r) for r in a)

def zero(m,n):
    return mat([[0]*n for _ in range(m)])

def I(n):
    return mat([[int(i==j) for j in range(n)] for i in range(n)])

def tr(A):
    return mat(zip(*A))

def mm(A,B):
    ck(len(A[0])==len(B),"matrix width")
    return mat([[sum(a*b for a,b in zip(r,c,strict=True)) for c in zip(*B)] for r in A])

def add(A,B):
    return mat([[a+b for a,b in zip(r,s,strict=True)] for r,s in zip(A,B,strict=True)])

def neg(A):
    return mat([[-a for a in r] for r in A])

def rank(A):
    """Independent rational Gaussian row-rank oracle."""
    rows=[list(map(Fraction,r)) for r in A]
    if not rows:
        return 0
    k=0
    for j in range(len(rows[0])):
        p=next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if p is None:
            continue
        rows[k],rows[p]=rows[p],rows[k]
        v=rows[k][j]
        rows[k]=[x/v for x in rows[k]]
        for i in range(k+1,len(rows)):
            v=rows[i][j]
            if v:
                rows[i]=[a-v*b for a,b in zip(rows[i],rows[k])]
        k+=1
        if k==len(rows):
            break
    return k

def independent(rows):
    out=[]
    for r in rows:
        if rank(out+[r])>len(out):
            out.append(tuple(r))
    return tuple(out)

def closure(gens, rows):
    """Dual row closure under right multiplication."""
    rows=independent(rows)
    while True:
        grown=independent(list(rows)+[r for a in gens for r in (mm(rows,a) if rows else ())])
        if len(grown)==len(rows):
            return grown
        rows=grown

def reach(gens,B):
    # Store column span as rows of transposed vectors.
    return closure(tuple(map(tr,gens)),tr(B))

def obs(gens,O):
    return closure(gens,O)

def h_rank(gens,B,O):
    C=reach(gens,B);R=obs(gens,O)
    if not C or not R:
        return 0
    return rank(mm(R,tr(C)))

def blockdiag(A,B):
    return mat([list(a)+[0]*len(B[0]) for a in A]+[[0]*len(A[0])+list(b) for b in B])

def parts(A,p):
    return (mat([r[:p] for r in A[:p]]),mat([r[p:] for r in A[:p]]),
            mat([r[:p] for r in A[p:]]),mat([r[p:] for r in A[p:]]))

def words(g,L):
    for n in range(L+1):
        yield from product(range(g),repeat=n)

def product_word(gens,w):
    A=I(len(gens[0]))
    for j in w:
        A=mm(gens[j],A)
    return A

def randmat(rng,n,m):
    return mat([[rng.randrange(-1,2) for j in range(m)] for i in range(n)])

def memory_case(gens,p,depth):
    n=len(gens[0]);d=n-p;g=len(gens)
    cs=tuple(parts(A,p) for A in gens)
    D=tuple(a[0] for a in cs);Bs=tuple(a[1] for a in cs)
    Ls=tuple(a[2] for a in cs);Ts=tuple(a[3] for a in cs)
    L=mat([sum((a[j] for a in Ls),()) for j in range(d)])
    B=mat(sum(Bs,()))
    l=rank(L)
    prep=mat([r[:p] for r in I(n)])
    read=tr(prep)
    h=h_rank(Ts,L,B);full=h_rank(gens,prep,read)
    ck(full==p+h,"minimum hidden+visible rank")
    gate_depth=d-l+2 if l else 1
    no_return=True
    for w in words(g,max(0,d-l)):
        for s,t in product(range(g),repeat=2):
            if any(any(r) for r in mm(mm(Bs[s],product_word(Ts,w)),Ls[t])):
                no_return=False
    ck(no_return==(h==0),"return rank zero")
    gate=True;deep=True;checks=0
    for w in words(g,depth):
        full_read=mm(mm(read,product_word(gens,w)),prep)
        compressed=product_word(D,w)
        if full_read!=compressed:
            deep=False
            if len(w)<=gate_depth:
                gate=False
        # Explicit independent ordered-memory reconstruction without
        # applying the full generator. Sum all retained-history terms.
        x=[I(p)]
        for k,s in enumerate(w):
            y=mm(D[s],x[k])
            for j in range(k):
                y=add(y,mm(mm(mm(Bs[s],product_word(Ts,w[j+1:k])),Ls[w[j]]),x[j]))
            x.append(y)
        ck(x[-1]==full_read,"word memory recurrence")
        checks+=1
    ck(gate==no_return and deep==no_return,"finite compression gate")
    return full,h,gate_depth,checks

def test_feedback(rng):
    stats={"cases":0,"subspace_controls":0,"rank_controls":0}
    for _ in range(160):
        n1,n2=rng.choice((1,2,3)),rng.choice((1,2,3))
        gs1=tuple(randmat(rng,n1,n1) for _ in range(2))
        gs2=tuple(randmat(rng,n2,n2) for _ in range(2))
        B1,B2=randmat(rng,n1,1),randmat(rng,n2,1)
        O1,O2=randmat(rng,1,n1),randmat(rng,1,n2)
        D=tuple(blockdiag(a,b) for a,b in zip(gs1,gs2))
        B,O=blockdiag(B1,B2),blockdiag(O1,O2)
        M=tuple(add(A,mm(mm(B,randmat(rng,2,2)),O)) for A in D)
        RD,RM=reach(D,B),reach(M,B)
        OD,OM=obs(D,O),obs(M,O)
        ck(rank(RD+RM)==len(RD)==len(RM))
        ck(rank(OD+OM)==len(OD)==len(OM))
        stats["subspace_controls"]+=2
        local=h_rank(gs1,B1,O1)+h_rank(gs2,B2,O2)
        ck(h_rank(M,B,O)==h_rank(D,B,O)==local)
        stats["rank_controls"]+=1
        stats["cases"]+=1
    # Explicit nonlinear port-substitution: hidden reachable e2 is invisible.
    # x+ = A*x + B*(u + (O*x)^2), quotient z follows the identical rule.
    full=(1,0); z=1
    for u in (0,1,-2,0,1,-1):
        visible,memory=full
        f=u+visible**2
        full=(visible+f,memory+visible)
        z=z+u+z*z
        ck(full[0]==z)
    # Undeclared raw seam swap exposes old invisible direction.
    A=((1,0),(1,1));B=((1,),(0,));O=((1,0),);K=((0,1),(1,0))
    ck(h_rank((A,),B,O)==1)
    ck(h_rank((A,K),B,O)==2)
    ck(mm(O,K)!=((0,0),) and mm(O,K)==((0,1),))
    stats["nonlinear_port_steps"]=6
    stats["raw_cross_witness_rank"]=[1,2]
    return stats

def hierarchy():
    n=4
    A=mat([[int(i==j)+int(i==j+1) for j in range(n)] for i in range(n)])
    G=mat([[int(i==j)*(i+1)+int(i==j+1) for j in range(n)] for i in range(n)])
    P=mat([r[:1] for r in I(n)])
    O=tr(P)
    ck(len(reach((A,G),P))==4 and h_rank((A,G),P,O)==1)
    checks=0
    for m in (1,2,3):
        q=I(n)[:m];pb=P[:m];ob=mat([O[0][:m]])
        a=mat([r[:m] for r in A[:m]]);g=mat([r[:m] for r in G[:m]])
        ck(mm(q,A)==mm(a,q) and mm(q,G)==mm(g,q) and mm(q,P)==pb and mm(ob,q)==O)
        for w in words(2,5):
            orig=mm(mm(O,product_word((A,G),w)),P)
            reduced=mm(mm(ob,product_word((a,g),w)),pb)
            ck(orig==reduced)
            checks+=1
        if m>1:
            r=I(m)[:m-1]
            ck(mm(r,q)==I(n)[:m-1])
    # Exact invertible shear; the transformed actions need not preserve
    # extra structure such as a fixed inner product.
    E=mat([[int(i==0 and j==1) for j in range(n)] for i in range(n)])
    T=add(I(n),E);Ti=add(I(n),neg(E))
    ck(mm(T,Ti)==I(n)==mm(Ti,T))
    gs=(mm(mm(T,A),Ti),mm(mm(T,G),Ti));b=mm(T,P);o=mm(O,Ti)
    for w in words(2,5):
        ck(mm(mm(o,product_word(gs,w)),b)==mm(mm(O,product_word((A,G),w)),P))
        checks+=1
    # Without the prepared-visible assumption L=0 doesn't authorize
    # discarding an independently initialized complementary state.
    A=((1,1),(0,1));B=((1,),(0,));O=((1,0),)
    ck(h_rank((A,),B,O)==1 and h_rank((A,),I(2),O)==2)
    ck(mm(mm(O,A),((0,),(1,)))==((1,),))
    return {"nested_dimensions":[4,3,2,1],"word_equivalence_checks":checks,
            "hidden_initial_preparation_rank":[1,2]}


def controls():
    rng=random.Random(20270101)
    result={"schema":"REP-1","scope":"integer/rational finite algebra; no arithmetic source replay",
            "feedback":test_feedback(rng),"hierarchy":hierarchy(),"word_memory":{"cases":0,"word_checks":0,"rank_checks":0,"gate_checks":0}}
    stats=result["word_memory"]
    # Every pair of binary 2x2 matrices (256 multi-label cases).
    binary=tuple(mat([a[:2],a[2:]]) for a in product((0,1),repeat=4))
    for gs in product(binary,repeat=2):
        p,h,b,count=memory_case(gs,1,4)
        stats["cases"]+=1;stats["word_checks"]+=count
        stats["rank_checks"]+=1;stats["gate_checks"]+=1
    # Signed noncommuting carriers with two choices of visible rank.
    for _ in range(96):
        n=rng.choice((3,4,5));p=rng.randrange(1,n)
        gs=tuple(randmat(rng,n,n) for _ in range(2))
        p,h,b,count=memory_case(gs,p,5)
        stats["cases"]+=1;stats["word_checks"]+=count
        stats["rank_checks"]+=1;stats["gate_checks"]+=1
    R=((0,-1),(1,0));K=((0,1),(1,0))
    e=memory_case((R,K),1,5)
    ck(e[:3]==(2,1,2))
    ck(mm(R,R)==neg(I(2)) and mm(K,K)==I(2) and mm(R,K)==neg(mm(K,R)))
    result["emk"]={"full_rank":e[0],"hidden_rank":e[1],"gate_depth":e[2],"word_checks":e[3]}
    result["sharp_late_returns"]=[]
    for d in range(1,6):
        n=d+1
        A=mat([[int(i==(j+1)%n) for j in range(n)] for i in range(n)])
        a=memory_case((A,),1,d+2)
        ck(a[:3]==(n,d,n))
        ck(all(product_word((A,),(0,)*k)[0][0]==0 for k in range(1,n)))
        ck(product_word((A,),(0,)*n)[0][0]==1)
        result["sharp_late_returns"].append({"hidden_dim":d,"first_nonzero_word_length":n,"rank":a[0],"word_checks":a[3]})
    # Finite horizon checks are NOT evidence of RH or infinite LTN radical.
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    value=controls()
    s=json.dumps(value,indent=2,sort_keys=True)+"\n"
    if args.write:
        CERT.write_text(s)
    else:
        ck(CERT.read_text()==s,"frozen JSON differs")
    print(s,end="")
    print("REP-1 exact replay PASS",hashlib.sha256(s.encode()).hexdigest())
if __name__=="__main__":
    main()
