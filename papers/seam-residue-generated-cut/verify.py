"""SRC: exact integer/Fraction controls, no random sampling or prior replay."""
import argparse
import hashlib
import itertools as it
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path

BASE=Path(__file__).resolve().parent
checks=Counter()

def check(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name]+=1

def canon(blocks):
    return tuple(sorted(tuple(sorted(b)) for b in blocks if b))

def partitions(n):
    parts=[((0,),)]
    for v in range(1,n):
        new=[]
        for p in parts:
            new.append(p+((v,),))
            for i in range(len(p)):
                new.append(p[:i]+(p[i]+(v,),)+p[i+1:])
        parts=new
    return tuple(canon(p) for p in parts)

def refines(p,q):
    """p <= q: q refines p."""
    labels={v:i for i,b in enumerate(p) for v in b}
    return all(all(labels[v]==labels[b[0]] for v in b) for b in q)

def profile(A,p,v):
    return tuple(sum(A[v][u] for u in b) for b in p)

def by_profile(A,p):
    result=[]
    for b in p:
        groups=defaultdict(list)
        for v in b: groups[profile(A,p,v)].append(v)
        result.extend(groups.values())
    return canon(result)

def residual_rows(A,p):
    """One integer-scaled residual vector for each role, for its own cell."""
    r={}
    for b in p:
        # independent computation by subtracting within-cell sums, working
        # from raw matrix entries rather than from profile() or by_profile().
        totals=[sum(A[v][u] for v in b for u in c) for c in p]
        for v in b:
            r[v]=tuple(sum(len(b)*A[v][u] for u in c)-s
                       for c,s in zip(p,totals))
    return r

def by_residue(A,p):
    r=residual_rows(A,p)
    groups=defaultdict(list)
    for i,b in enumerate(p):
        for v in b: groups[(i,r[v])].append(v)
    return canon(groups.values())

def absorbs(A,p,q):
    # Pairwise equality of each old indicator response within each
    # candidate cell, checked directly, without calculating F first.
    for cell in q:
        v=cell[0]
        for w in cell[1:]:
            for b in p:
                if sum(A[v][u]-A[w][u] for u in b)!=0:
                    return False
    return True

def seq(A,p):
    out=[p]
    while True:
        q=by_profile(A,p)
        if p==q:return out
        check("strict-sequence",refines(p,q) and len(q)>len(p))
        out.append(q)
        p=q

def transform(A,p,sigma):
    n=len(A);B=[[0]*n for _ in range(n)]
    for v in range(n):
        for u in range(n): B[sigma[v]][sigma[u]]=A[v][u]
    return tuple(map(tuple,B)),canon(tuple(sigma[v] for v in b) for b in p)

def graph(n,edges,weights=None):
    A=[[0]*n for _ in range(n)]
    if weights is None: weights=it.repeat(1)
    for (u,v),w in zip(edges,weights):
        A[u][v]=A[v][u]=w
    return tuple(map(tuple,A))

def all_relations(n,alphabet):
    edges=list(it.combinations(range(n),2))
    for w in it.product(alphabet,repeat=len(edges)):
        yield graph(n,edges,w)

def all_cases(n,alphabet,tag):
    ps=partitions(n); N=len(ps)
    idx={p:i for i,p in enumerate(ps)}
    order=[[refines(p,q) for q in ps] for p in ps]
    finer=[tuple(j for j in range(N) if order[i][j]) for i in range(N)]
    count=Counter()
    for A in all_relations(n,alphabet):
        count["relations"]+=1
        f=[idx[by_profile(A,p)] for p in ps]
        stable=set(i for i,j in enumerate(f) if i==j)
        ends={}
        # Compute actual terminal sets independently from *all* permitted
        # strict local repairs, in descending order of partition rank.
        for i in sorted(range(N),key=lambda i:-len(ps[i])):
            p=ps[i];j=f[i];q=ps[j]
            count["relation_cuts"]+=1
            check("residue-generates-same-cut",by_residue(A,p)==q)
            r=residual_rows(A,p)
            check("zero-iff-fixed", all(not any(v) for v in r.values())==(i==j))
            check("inflationary",order[i][j])
            check("adequate",absorbs(A,p,q))
            # Directly exhaust all candidate refinements; all adequate
            # refinements must contain the computed cut.
            for k in finer[i]:
                check("universal-minimality",absorbs(A,p,ps[k])==order[j][k])
                check("isotone",order[f[i]][f[k]])
            moves=[k for k in finer[i] if k!=i and order[k][j]]
            count["local_edges"]+=len(moves)
            if not moves: ends[i]={i}
            else: ends[i]=set.union(*(ends[k] for k in moves))
            check("local-endpoint-confluence",len(ends[i])==1)
            e=next(iter(ends[i]))
            check("least-stable",e in stable and order[i][e] and
                  all(order[e][k] for k in finer[i] if k in stable))
            # Independently follow simultaneous successor and test the
            # terminal, strict rank bound, and the last-predecessor collision.
            chain=[i]
            while f[chain[-1]]!=chain[-1]:
                k=f[chain[-1]]
                check("active-rank-increases",len(ps[k])>len(ps[chain[-1]]))
                chain.append(k)
            check("simultaneous-vs-local",chain[-1]==e)
            check("sharp-upper-round-bound",len(chain)-1<=n-len(p))
            if len(chain)>1:
                count["active_initial_cuts"]+=1
                check("last-predecessor-collision",
                      chain[-2]!=e and f[chain[-2]]==f[e]==e)
            # Relabel by a nontrivial reversal, carrying both relation
            # and current cut together; full gauge controls below.
            B,p2=transform(A,p,tuple(reversed(range(n))))
            _,q2=transform(A,q,tuple(reversed(range(n))))
            check("equivariance",by_profile(B,p2)==q2)
    return dict(count)

def project_matrix(n,p):
    return tuple(tuple(Q(1,len(b)) if u in b else Q(0) for u in range(n))
                 for v in range(n) for b in p if v in b)

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B))
                 for row in A)

def minus(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))

def seam(A,p):
    n=len(A);P=project_matrix(n,p);I=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    return mm(mm(minus(I,P),A),P)

def transpose(A):return tuple(zip(*A))

def witness_checks():
    # Full operator (not just the compressed residual profile): exact
    # matrix projectors and their complementary corners in the witnesses.
    A=graph(5,[(0,1),(0,3),(0,4),(1,2),(1,4),(2,3)])
    B=graph(5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)])
    p=((0,1,2,3,4),)
    PA=project_matrix(5,p)
    check("operator-projector",mm(PA,PA)==PA and PA==transpose(PA))
    r=seam(A,p)
    check("full-residue-identical",r==seam(B,p) and any(x for row in r for x in row))
    a=seq(A,p);b=seq(B,p)
    check("second-cut-not-identified",a[1]==b[1]==((0,1),(2,3,4)) and
          len(a[-1])==3 and len(b[-1])==2)
    # Exact operator absorption on the generated cut at every stage.
    for M,L in ((A,a),(B,b)):
        for p0,p1 in zip(L,L[1:]):
            R=seam(M,p0);P=project_matrix(5,p1)
            check("projector-absorbs-old-seam",mm(P,R)==R)
    # Equal Frobenius norm, different first cut alignment.
    C=graph(4,[(0,1)]);D=graph(4,[(0,2)]);single=((0,1,2,3),)
    r1,r2=seam(C,single),seam(D,single)
    norm=lambda R:sum(x*x for row in R for x in row)
    check("scalar-residue-blind",norm(r1)==norm(r2) and by_profile(C,single)!=by_profile(D,single))
    # Exact same residue, different admissibility contract: globally
    # equal profiles without retaining the old cell produce a 2-cycle.
    E=graph(3,[(0,1)])
    p=((0,1,2),);q=((0,1),(2,))
    def forgetful(A,P):
        R=seam(A,P)
        groups=defaultdict(list)
        for v,row in enumerate(R):groups[row].append(v)
        return canon(groups.values())
    check("retention-not-forced-by-residue",forgetful(E,p)==q and forgetful(E,q)==p
          and by_profile(E,p)==q and by_profile(E,q)==q and p!=q)
    # Two active predecessors, and local paths with different schedules.
    path=graph(4,[(0,1),(1,2),(2,3)])
    start=((0,1),(2,3));x=((0,),(1,),(2,3));y=((0,1),(2,),(3,));z=((0,),(1,),(2,),(3,))
    check("active-predecessor-collision",x!=y and by_profile(path,x)==by_profile(path,y)==z
          and x!=z and y!=z)
    check("local-schedule-ambiguity",refines(start,x) and refines(start,y) and
          by_profile(path,start)==z and refines(x,z) and refines(y,z))
    # Symmetric next cut, no equivariant selection of a single child.
    line=graph(4,[(2,0),(0,1),(1,3)])
    p=((0,1),(2,),(3,));sigma=(1,0,3,2)
    M,p2=transform(line,p,sigma)
    q=by_profile(line,p);children=[cell for cell in q if set(cell)<=set(p[0])]
    check("invariant-complete-input",M==line and p2==p)
    check("symmetric-single-child-obstruction",q==z and len(children)==2 and
          all(tuple(sorted(sigma[v] for v in c))!=c for c in children))
    # Sharp bound using the endpoint self-loop path. Each relation is reciprocal.
    sharp=[]
    for n in range(2,26):
        M=graph(n,[(i,i+1) for i in range(n-1)]+[(0,0),(n-1,n-1)])
        start=((0,),tuple(range(1,n)))
        L=seq(M,start)
        check("sharp-round-witness",len(L)-1==n-2 and len(L[-1])==n)
        sharp.append([n,len(L)-1])
    # Linear closure dimension 2, nonlinear partition rank 4.
    t=(0,1,2,3);M=tuple(tuple(v+w for w in t) for v in t)
    mv=lambda v:tuple(sum(a*b for a,b in zip(row,v)) for row in M)
    u=(1,1,1,1)
    check("linear-closure-two",mv(u)==tuple(6+4*x for x in t) and
          mv(t)==tuple(14+6*x for x in t) and len(set(mv(u)))==4)
    check("nonlinear-cut-rank-four",len(by_profile(M,single))==4)
    # Check the reversible finite horizon construction on several strict
    # orbits and all tested horizons. No actual clock is read by permutation.
    dilations=[]
    for n in range(3,10):
        M=graph(n,[(i,i+1) for i in range(n-1)]+[(0,0),(n-1,n-1)])
        L=seq(M,((0,),tuple(range(1,n))))
        d=len(L)-1
        for h in range(d,d+13):
            obs=[L[min(i,d)] for i in range(h+1)]
            T=tuple((i+1)%(h+1) for i in range(h+1))
            check("dilation-permutation",set(T)==set(range(h+1)))
            states=[0]
            for i in range(h):states.append(T[states[-1]])
            check("dilation-prefix",len(set(states))==h+1 and
                  [obs[j] for j in states]==[L[min(i,d)] for i in range(h+1)])
            check("sharp-terminal-fiber",sum(obs[j]==L[-1] for j in states)==h-d+1)
            dilations.append([n,d,h,h-d+1])
    # Exhaust complete finite permutation/observation pairs on <=5 states
    # for the two-cut noninjective law 0->1, 1->1.
    for n in range(2,6):
        for T in it.permutations(range(n)):
            for obs in it.product((0,1),repeat=n):
                if set(obs)!={0,1}:continue
                check("global-reversible-quotient-impossible",
                      any(obs[T[x]]!=1 for x in range(n)))
    return {"degree_pair_terminal_ranks":[len(a[-1]),len(b[-1])],
            "scalar_norm_squared":str(norm(r1)),
            "sharp_paths_n_rounds":sharp,"finite_dilation_cases":len(dilations)}

def lift(signs):
    es=((0,1),(1,3),(3,2),(2,0));edges=[]
    for (v,w),flip in zip(es,signs):
        for p in (0,1):edges.append((2*v+p,2*w+(p^flip)))
    return graph(8,edges)

def lift_checks():
    anchor=((0,),tuple(range(1,8)));one=(tuple(range(8)),)
    negative=lift((0,1,1,1));flat=lift((0,0,0,0))
    a,b=seq(negative,anchor),seq(flat,anchor)
    ar,br=[len(p) for p in a],[len(p) for p in b]
    check("negative-lift-ranks",ar==[2,3,4,5] and sorted(map(len,a[-1]))==[1,1,2,2,2])
    check("flat-lift-ranks",br==[2,3,4] and sorted(map(len,b[-1]))==[1,1,2,4])
    check("unmarked-lift-stationary",by_profile(negative,one)==one==by_profile(flat,one))
    edges=((0,1),(1,3),(3,2),(2,0))
    for signs in it.product((0,1),repeat=4):
        A=lift(signs);L=seq(A,anchor)
        for gs in it.product((0,1),repeat=4):
            sigma=tuple(2*v+(p^gs[v]) for v in range(4) for p in (0,1))
            new_signs=tuple(s^gs[v]^gs[w] for (v,w),s in zip(edges,signs))
            B,p=transform(A,anchor,sigma)
            check("lift-switching-is-relabeling",B==lift(new_signs))
            expected=[transform(A,c,sigma)[1] for c in L]
            check("lift-whole-history-gauge-covariant",seq(B,p)==expected)
    return {"negative_lift_ranks":ar,"flat_lift_ranks":br,
            "vertex_gauge_cases":16*16}

def main():
    census={}
    for n in range(1,6):census[f"binary_n{n}"]=all_cases(n,(0,1),"binary")
    for n in range(1,5):census[f"signed_n{n}"]=all_cases(n,(-1,0,1),"signed")
    witnesses=witness_checks();witnesses.update(lift_checks())
    sources=("THEOREM.md","SOURCE_AUDIT.md","verify.py")
    return {"schema":"SRC-exact-v1","finite_census":census,
            "checks":dict(sorted(checks.items())),"exact_checks":sum(checks.values()),
            "witnesses":witnesses,
            "source_sha256":{p:hashlib.sha256((BASE/p).read_bytes()).hexdigest() for p in sources},
            "scope":"exact finite combinatorial and rational checks; general proofs written; no physical validation"}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    record=json.dumps(main(),sort_keys=True,indent=2)+"\n"
    if args.check:
        if record!=(BASE/"certificate.json").read_text():
            raise SystemExit("certificate mismatch")
        print("PASS: "+str(json.loads(record)["exact_checks"])+" exact checks")
    else:
        print(record,end="")
