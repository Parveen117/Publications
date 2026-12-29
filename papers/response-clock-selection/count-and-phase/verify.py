"""Exact, self-contained witnesses for the OCT / SGC comparison. CPython 3.12."""
import argparse
import itertools as it
import json
from fractions import Fraction as F
from pathlib import Path
from collections import Counter

def check(test, explanation):
    if not test:
        raise ArithmeticError(explanation)

roles = tuple(range(5))
pairs = tuple(it.combinations(roles, 2))
edges = {(0,4), (1,4), (2,3), (3,4)}
A = tuple(tuple(int((min(i,j),max(i,j)) in edges) for j in roles) for i in roles)

def partitions(v):
    if not v:
        yield ()
        return
    i = v[0]
    for p in partitions(v[1:]):
        yield ((i,),) + p
        for h,c in enumerate(p):
            yield p[:h] + ((i,)+c,) + p[h+1:]

def refine(p):
    out = []
    for c in p:
        cells = {}
        for i in c:
            b = tuple(sum(A[i][j] for j in d) for d in p)
            cells.setdefault(b,[]).append(i)
        out.extend(tuple(x) for x in cells.values())
    return tuple(out)

def D(p):
    return frozenset(str(i)+str(j) for i,j in pairs if not any(i in c and j in c for c in p))

def oct_graph():
    p = (roles,)
    levels = []
    while refine(p) != p:
        q = refine(p)
        levels.append(len(D(q)-D(p)))
        p = q
    E = D(p)
    check(levels == [7,2] and len(E)==9, "OCT layers")
    supports = {e:set() for e in E}
    bank = list(partitions(roles))
    check(len(set(bank))==52, "five-role partition census")
    for p in bank:
        if D(p)<=E:
            for e in D(refine(p))-D(p):
                supports[e].add(D(p))
    H = {e:{s for s in b if not any(t<s for t in b)} for e,b in supports.items()}
    alt = {frozenset(('03','13','23','34')),frozenset(('04','14','24','34'))}
    check(all(H[e]==(alt if e in ('02','12') else {frozenset()}) for e in E), "minimal supports")
    paths = Counter({frozenset():1})
    graph = {}
    for n in range(len(E)+1):
        for s in [s for s in paths if len(s)==n]:
            graph[s]=sorted(e for e in E-s if any(h<=s for h in H[e]))
            check(graph[s] or s==E,"maximal prefixes")
            for e in graph[s]:
                paths[s|{e}]+=paths[s]
    check(paths[E]==38304 and len(graph)==173 and sum(map(len,graph.values()))==580,"graph census")
    check(frozenset(('02','34')) not in graph,"poset-only false admission")
    return E,graph,paths[E]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))

def mix(z):
    # A linear instrument on the original response coordinates
    s = F(z[0]+z[1],2)
    return (z[4]-z[2], z[3]-s, z[2], s, F(z[0]-z[1],2))

def contrast(e):
    i,j = map(int,e)
    return sub(A[i],A[j])

def controls(E):
    w = {e:dot(contrast(e),contrast(e)) for e in sorted(E)}
    check(w==dict(zip('02 03 04 12 13 14 23 24 34'.split(),[2,1,4,2,1,4,3,2,5])),"raw weights")
    # The disjoint-support identity holds component by component.
    for c in roles:
        check(contrast('34')[c]**2 == sum(contrast(e)[c]**2 for e in ('03','02','24')),"port identity")
    best = [F(1,2),F(1,2),1,F(1,2),F(1,2)]
    diag = {e:dot(best,tuple(t*t for t in contrast(e))) for e in E}
    check(max(diag.values())==3*min(diag.values())>0,"sharp diagonal ratio")
    check(len(set(map(mix,A)))==4 and all(dot(mix(z),mix(z))==1 for z in A),"prototypes")
    # Check an exact left inverse of the full linear instrument.
    for j in roles:
        z = tuple(int(k==j) for k in roles)
        a,b,c,d,f=mix(z)
        check((d+f,d-f,c,b+d,a+c)==z,"invertible mixer")
    calibrated = {e:4*dot(mix(contrast(e)),mix(contrast(e))) for e in E}
    check(set(calibrated.values())=={8} and 3*sum(w.values())==sum(calibrated.values())==72,"matched endpoints")
    return w

def transpose(a): return tuple(zip(*a))
def mul(a,b): return tuple(tuple(dot(r,c) for c in transpose(b)) for r in a)
def mv(a,v): return tuple(dot(r,v) for r in a)
def scale(t,a): return tuple(tuple(t*x for x in row) for row in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
I = tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
X = ((0,1,0,0),(1,0,0,0),(0,0,0,-1),(0,0,-1,0))
Y = ((0,0,-1,0),(0,0,0,-1),(-1,0,0,0),(0,-1,0,0))
R = mul(X,Y)
v = (1,1,0,0)
rv = mv(R,v)

def observe(z):
    return (F(dot(v,z),2),F(dot(rv,z),2))

def rotation(c,s): return add(scale(c,I),scale(s,R))

def phase():
    check(mul(X,X)==mul(Y,Y)==I and mul(Y,X)==scale(-1,R),"EMK links")
    check(mul(R,R)==scale(-1,I) and transpose(R)==scale(-1,R),"oriented plane")
    check(mul(mul(X,R),X)==scale(-1,R) and mv(X,v)==v,"reflection reverses generator")
    check(mul(mul(R,R),transpose(R))==R,"centralizing loop")
    T = rotation(F(4095,4097),F(128,4097))
    check(mul(transpose(T),T)==I and 72*F(2,64)<3,"turn and short arc")
    # Lie-plane lookup, independently from a 4 by 4 process iteration
    lookup = {}
    a,b=F(1),F(0)
    for n in range(73):
        check((a,b) not in lookup and (n==0 or b>0),"phase injectivity")
        lookup[a,b]=n
        a,b=(4095*a-128*b)/4097,(128*a+4095*b)/4097
    U=[I]
    for _ in range(72):
        U.append(mul(T,U[-1]))
    for n,u in enumerate(U):
        c,s=observe(mv(u,v))
        J=mul(u,X)
        check(lookup[c,s]==n and rotation(c,s)==u,"signed quadratures")
        check(J==transpose(J) and mul(J,J)==I and mul(J,X)==u,"cut")
        if n:
            check(mul(J,mul(U[n-1],X))==T,"stationary successor")
    c,s=observe(mv(U[-1],v))
    y=(1+c)/2
    check(0<y<1 and 4*y*(1-y)==s*s and s>0,"strict SGC response")
    check(observe(mv(transpose(T),v))==(F(4095,4097),-F(128,4097)),"orientation loss")
    check(R!=transpose(R) and mul(R,R)==mul(transpose(R),transpose(R)),"winding alias")
    # Nearest quadrature decoder, minimum squared chord on the full code.
    dist=min(dot(sub(x,y),sub(x,y)) for x,y in it.combinations(lookup,2))
    check(dist==F(4,4097),"sharp separation")
    return U,lookup

def scan(e):
    # One independent ticket per changed binary channel, three primitive wraps per ticket.
    i,j=map(int,e)
    for a,b in zip(A[i],A[j],strict=True):
        if a!=b:
            yield from (1,1,1)

def graph_test(E,graph,w,U,lookup):
    record = {frozenset():v}
    mixed = {frozenset():v}
    summary = []
    diamonds=0
    for s,ready in graph.items():
        for e in ready:
            z=record[s]
            for _ in scan(e):
                z=mv(U[1],z)
            # A direct, tagged R41 process acting on the row pair, with no wrap count input.
            Ue=U[3*dot(contrast(e),contrast(e))]
            check(mv(Ue,record[s])==z and mv(transpose(Ue),z)==record[s],"direct and factored arrows")
            t=s|{e}
            check(record.setdefault(t,z)==z,"raw path independence")
            d=mix(contrast(e))
            z2=mv(U[int(4*dot(d,d))],mixed[s])
            check(mixed.setdefault(t,z2)==z2,"mixed path independence")
        for e,f in it.combinations(ready,2):
            check(f in graph[s|{e}] and e in graph[s|{f}],"diamond")
            diamonds+=1
    check(diamonds==819 and mixed[E]==record[E],"diamond count and shared return")
    # No count input enters either decoding of the two quadratures.
    L={s:lookup[observe(z)] for s,z in record.items()}
    M={s:lookup[observe(z)] for s,z in mixed.items()}
    for s in graph:
        check(L[s]==3*sum(w[e] for e in s) and M[s]==8*len(s),"independent decoding")
    for k in range(10):
        values=sorted({L[s]//3 for s in graph if len(s)==k})
        summary.append(dict(k=k,states=sum(len(s)==k for s in graph),units=values))
    check(summary[7]['units']==[16,18,19,20,21,22],"missing rank-seven value")
    check(L[frozenset(['34'])]==L[frozenset(['03','04'])]==15,"phase cannot recover count")
    check(max((max(r['units'])-min(r['units']) for r in summary))==9,"sharp rank width")
    check(max(abs(F(L[s],72)-F(len(s),9)) for s in graph)==F(2,9),"identity residual")
    # The optimal estimator with access to cardinality alone is a midrange.
    centers=[F(min(r['units'])+max(r['units']),48) for r in summary]
    check(all(x<y for x,y in it.pairwise(centers)),"strict fitted clock")
    check(max(abs(centers[len(s)]-F(L[s],72)) for s in graph)==F(3,16),"attained minimax")
    # The rank-four witnesses include neither dependent assertion.
    low=frozenset(['03','13','23','24'])
    high=frozenset(['04','14','23','34'])
    check(L[low]==21 and L[high]==48,"lower bound on any rank-only estimator")
    # For fixed event weights, ties between simultaneously ready events propagate.
    linked={'03'}
    while True:
        step=set(linked)
        for ready in graph.values():
            if linked.intersection(ready):
                step.update(ready)
        if step==linked:
            break
        linked=step
    check(linked==E,"co-ready connectivity")
    intervals=0
    for s,t in it.product(graph,repeat=2):
        if s<t:
            intervals+=1
            check(L[t]>L[s] and M[t]>M[s],"strict clock")
            check(mul(mul(U[L[t]],X),mul(U[L[s]],X))==U[L[t]-L[s]],"relative return")
    # Vary an edge at one context only, which spoils a commuting square.
    def defect(s,e): return 3*w[e]+int(e=='03' and not s)
    check(defect(set(),'03')+defect({'03'},'04')-defect(set(),'04')-defect({'04'},'03')==1,"diamond defect")
    return summary,diamonds,intervals

def controller():
    # R40 mark law only, no simulation of packet dynamics.
    q,Q=2*4**3+6,128
    j=m=0
    seen=set()
    for n in range(q*Q):
        check(j+q*m==n,"decoder before wrap")
        seen.add((j,m))
        j=(j+1)%q
        m=(m+int(j==0))%Q
    check((j,m)==(0,0) and len(seen)==q*Q,"finite capacity")
    check(0%64==64%64 and len(set(i%128 for i in range(73)))==73,"short counter")
    for r in range(Q):
        check((r+1)%Q-r == 1-Q*int(r==Q-1),"R41 wrap correction")
    # Ratio feasibility in a declared box, with a held-out failure.
    def compat(d,windows):
        lo=max(F(a,x) for x,(a,b) in zip(d,windows,strict=True))
        hi=min(F(b,x) for x,(a,b) in zip(d,windows,strict=True))
        return hi>0 and lo<=hi
    check(compat([1,5],[(2,3),(10,11)]) and not compat([1,1],[(2,3),(10,11)]),"reference rejection")
    check(not compat([1,5,2],[(2,3),(10,11),(6,7)]),"held-out reference failure")
    # Only the common order and endpoints are observed.
    linear=[F(i,9) for i in range(10)]
    square=[x*x for x in linear]
    check(linear[-1]==square[-1]==1 and linear[0]==square[0]==0,"endpoints")
    check([b-a for a,b in it.pairwise(square)]==[F(2*i+1,81) for i in range(9)],"OCT-5")
    check(all(a<b for a,b in it.pairwise(square)) and square[1]!=linear[1],"common warp")
    # Scalar and real-lifted composition differ at an unobserved full winding.
    check(1+1 != 1+5 and (1+1)%4==(1+5)%4, "hidden full turn")
    # On a unit interval, squared chart speed has derivative 2, even though
    # every normalized cut in that chart is still an involution.
    check(all(c-2*b+a==F(2,81) for a,b,c in zip(square,square[1:],square[2:])), "nonstationary speed")
    return q*Q

def refinement():
    out=[]
    for n in (2,4,8,16,32,64,128,256,512):
        x=[F(j,n) for j in range(n+1)]
        rows={}
        for name,z in [('linear',x),('square',[u*u for u in x]),
                       ('alternating',[u+F(j%2,2*n) for j,u in enumerate(x)])]:
            slope=[n*(b-a) for a,b in it.pairwise(z)]
            err=max(abs(a-b) for a,b in zip(x,z))
            gap=sum((r-1)**2 for r in slope)/n
            check(min(slope)>0 and z[0]==0 and z[-1]==1,"normalized refinement")
            check(gap==sum(r*r for r in slope)/n-1 and err*err<=gap,"energy")
            expected={'linear':(0,0),'square':(F(1,4),F(n*n-1,3*n*n)),
                      'alternating':(F(1,2*n),F(1,4))}
            check((err,gap)==expected[name],"refinement controls")
            rows[name]=[str(err),str(gap)]
        out.append(dict(n=n,uniform_error_and_energy=rows))
    return out

def products(g,w):
    # The copied systems have their own assertion sets, with no cross-copy premises.
    order=('04','14','23','34','03','13','24','02','12')
    out=[]
    for b in (1,2,3,4,8,16,32,64,128):
        def evaluate(sequence):
            S=[frozenset() for _ in range(b)]
            total=0
            peak=F(0)
            loss=F(0)
            for k,(j,e) in enumerate(sequence,1):
                check(e in g[S[j]],"illegal interleaving")
                S[j]=S[j]|{e}
                total+=w[e]
                peak=max(peak,abs(F(total,24*b)-F(k,9*b)))
                loss+=(F(9*w[e],24)-1)**2
            check(total==24*b and all(len(s)==9 for s in S),"incomplete product")
            return peak,loss/(9*b)
        serial=evaluate(it.product(range(b),order))
        grouped=evaluate((j,e) for e in order for j in range(b))
        check(serial==(F(2,9*b),F(1,4)) and grouped==(F(2,9),F(1,4)),"order effect")
        out.append(dict(copies=b,serial_D=str(serial[0]),grouped_D=str(grouped[0]),both_E=str(grouped[1])))
    return out

def run():
    E,g,count=oct_graph()
    w=controls(E)
    U,lookup=phase()
    levels,d,intervals=graph_test(E,g,w,U,lookup)
    return dict(status='PASS',scope='Finite constructed responses. No physical duration data.',
                A=A,weights=w,states=len(g),arrows=sum(map(len,g.values())),diamonds=d,
                schedules_by_DP=count,strict_intervals=intervals,rank_readings=levels,
                max_count_error='2/9',minimax_count_only_error='3/16',
                product_controls=products(g,w),controller_mark_pairs=controller(),decoded_rotations=len(lookup),refinements=refinement())

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=json.dumps(run(),sort_keys=True,indent=2)
    if args.check:
        check(Path(__file__).with_name('results.json').read_text('utf-8')==result+'\n',"snapshot mismatch")
        print('PASS | exact finite comparisons and controls | snapshot identical')
    else:
        print(result)
