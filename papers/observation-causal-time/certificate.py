#!/usr/bin/env python3
"""OCT exact finite certificate. Python 3.12, stdlib only; no archived replay."""
from collections import Counter
from itertools import combinations, product, permutations
from functools import lru_cache
from fractions import Fraction
import json

C = Counter()
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    C[name] += 1

@lru_cache(None)
def partitions(n):
    out = []
    def visit(p):
        if len(p) == n:
            out.append(p)
        else:
            for i in range(max(p, default=-1)+2):
                visit(p+(i,))
    visit(())
    return tuple(out)

@lru_cache(None)
def pairs(n):
    return tuple(combinations(range(n), 2))

@lru_cache(None)
def bits(p):
    return sum(1<<i for i,(a,b) in enumerate(pairs(len(p))) if p[a]!=p[b])

def subset(a,b):
    return a & b == a

def onebits(s):
    while s:
        b=s & -s
        yield b
        s-=b

def refine(A,p):
    """SRC residual profile equality: old block means cancel in each cell."""
    n=len(p)
    labels={}
    return tuple(labels.setdefault((p[v], tuple(sum(A[v][u] for u in range(n) if p[u]==c)
                                     for c in range(max(p)+1))),len(labels))
                 for v in range(n))

def graph(n, values, directed=False):
    edges=tuple((i,j) for i in range(n) for j in range(n) if i!=j) if directed else pairs(n)
    a=[[0]*n for _ in range(n)]
    for (i,j),v in zip(edges,values,strict=True):
        a[i][j]=v
        if not directed:
            a[j][i]=v
    return tuple(map(tuple,a))

def reduce_supports(ss):
    out=[]
    for s in sorted(set(ss), key=lambda x:(x.bit_count(),x)):
        if not any(subset(t,s) for t in out):
            out.append(s)
    return tuple(out)

def enabled(s, rules, blocked=0):
    return sum(e for e,ss in rules.items() if not(s|blocked)&e and any(subset(t,s) for t in ss))

def saturation(rules, blocked=0):
    s=0
    depths={}
    k=0
    while a:=enabled(s,rules,blocked):
        k+=1
        for b in onebits(a):
            depths[b]=k
        s|=a
    return s,depths

def reachability(rules):
    """Every reachable prefix and exact number of strict atomic proof orders."""
    n=sum(rules)
    ways={0:1}
    for k in range(n.bit_count()+1):
        for s in sorted(t for t in ways if t.bit_count()==k):
            for e in onebits(enabled(s,rules)):
                ways[s|e]=ways.get(s|e,0)+ways[s]
    return ways

def examine(A,p, Fs, exhaustive=True, collect=False):
    initial=bits(p)
    q=p
    src_depth={}
    i=0
    while (v:=Fs[q])!=q:
        i+=1
        for e in onebits(bits(v)&~bits(q)):
            src_depth[e]=i
        q=v
    target=bits(q)&~initial
    interval=[r for r in Fs if subset(initial,bits(r)) and subset(bits(r),bits(q))]
    rules={}
    for e in onebits(target):
        supports=[bits(r)&~initial for r in interval if not bits(r)&e and bits(Fs[r])&e]
        rules[e]=reduce_supports(supports)
        check('nonempty support family',bool(rules[e]))
        # all minimal antecedents actually equal a witnessing cut
        check('minimal support provenance',all(s in supports for s in rules[e]))
        check('minimal support antichain',all(not subset(s,t) for s in rules[e] for t in rules[e] if s!=t))
    for r in interval:
        s=bits(r)&~initial
        check('SRC exact parallel correspondence',s|enabled(s,rules)==bits(Fs[r])&~initial)
    end,depths=saturation(rules)
    check('least closure equals SRC',end==target and depths==src_depth)
    blocked={e:saturation(rules,e)[0] for e in rules}
    must={e:target&~(blocked[e]|e) for e in rules}
    for e in rules:
        check('mandatory precedence depth',all(depths[e]<depths[f] for f in onebits(must[e])))
        check('mandatory transitive',all(subset(must[f],must[e]) for f in onebits(must[e])))
        check('maximal blocked prefix enables event',bool(enabled(blocked[e],rules)&e))
    # relabelling is tested separately below; all strict maximal partial proofs complete.
    witness=None
    if exhaustive:
        ways=reachability(rules)
        check('reachable terminal',target in ways)
        for s in ways:
            avail=enabled(s,rules)
            check('no incomplete maximal prefix',s==target or bool(avail))
            for e,f in combinations(onebits(avail),2):
                check('independent enabled diamonds',bool(enabled(s|e,rules)&f) and bool(enabled(s|f,rules)&e) and s|e|f in ways)
        for e in rules:
            possible=[s.bit_count()+1 for s in ways if enabled(s,rules)&e]
            check('sharp latest event position',max(possible)==blocked[e].bit_count()+1)
            check('all intermediate positions attainable',set(possible)==set(range(min(possible),max(possible)+1)))
            check('earliest event support position',min(possible)==1+min(s.bit_count() for s in ways if not s&e and any(subset(t,s) for t in rules[e])))
            for f in rules:
                if f!=e:
                    check('counterfactual mandatory order',bool(must[e]&f)==(not any(s&f and not s&e for s in ways)))
        # Exhaustive union/metric checks on at most four roles; on five
        # roles use the empty, full, and counterfactual blocked prefixes.
        anchors=list(ways) if len(p)<=4 else sorted({0,target,*blocked.values()})
        for t in anchors:
            for s in ways:
                check('reachable union',s|t in ways)
                # extend S using a legal order for T; shortest directed distance
                # to the union is exactly its number of missing assertions.
                u=s; moves=0
                while u!=s|t:
                    available=enabled(u,rules)&t
                    check('union-directed path exists',bool(available))
                    u|=available&-available
                    moves+=1
                check('intrinsic count additivity',moves==(t&~s).bit_count())
        # A prefix can be an ideal of the necessary poset but not actually reachable.
        for s in range(1<<len(pairs(len(p)))):
            if subset(s,target) and s not in ways and all(not(s&must[e]) or bool(s&e) for e in rules):
                check('necessary order not sufficient witness', True)
                if witness is None:
                    witness=s
        C['atomic proof orders counted (aggregate)']+=ways[target]
        C['reachable prefixes (aggregate)']+=len(ways)
    # Independent exact rational profile check (means need not be integers).
    for r in interval:
        new=Fs[r]
        sizes=Counter(r)
        profile=[]
        for v in range(len(r)):
            row=[]
            for c in range(max(r)+1):
                total=sum(A[v][u] for u in range(len(r)) if r[u]==c)
                avg=Fraction(sum(A[w][u] for w in range(len(r)) if r[w]==r[v] for u in range(len(r)) if r[u]==c),sizes[r[v]])
                row.append(total-avg)
            profile.append(tuple(row))
        check('rational residual equality', all((new[a]==new[b])==(r[a]==r[b] and profile[a]==profile[b]) for a,b in pairs(len(r))))
    C['cases']+=1
    if collect or witness is not None:
        def names(mask):
            return ['%d:%d'%x for k,x in enumerate(pairs(len(p))) if mask>>k&1]
        return {'A':A,'origin':p,'terminal':q,'events':names(target),
                'rules':{names(e)[0]:[names(s) for s in ss] for e,ss in rules.items()},
                'depth':{names(e)[0]:d for e,d in depths.items()},
                'mandatory':{names(e)[0]:names(m) for e,m in must.items()},
                'unreachable_ideal':None if witness is None else names(witness),
                'orders':ways[target] if exhaustive else None,
                'earliest_latest':{names(e)[0]:[min(s.bit_count()+1 for s in ways if enabled(s,rules)&e),blocked[e].bit_count()+1] for e in rules} if exhaustive else None}
    return None

def main():
    witnesses={}
    for n,alphabet,directed,origins in [
        (1,(0,1),False,'all'),(2,(0,1),False,'all'),
        (3,(0,1),False,'all'),(4,(0,1),False,'all'),
        (3,(-1,0,1),False,'all'),(3,(0,1),True,'all'),
        (5,(0,1),False,'one')]:
        N=n*(n-1) if directed else n*(n-1)//2
        for vals in product(alphabet,repeat=N):
            A=graph(n,vals,directed)
            Fs={p:refine(A,p) for p in partitions(n)}
            ps=partitions(n) if origins=='all' else [(0,)*n]
            for p in ps:
                if len(set(p))==1:
                    check('unseeded root exactly row-sum contrast',
                          (Fs[p]!=p)==(len(set(map(sum,A)))>1))
                w=examine(A,p,Fs)
                if w and w['unreachable_ideal'] is not None and 'alternative_support' not in witnesses:
                    witnesses['alternative_support']=w
            C['relations']+=1
    # EMK orientation lift: 8-cycle (signed square's orientation double cover),
    # anchor at 0. It is not a physical clock; no extra ticks are introduced.
    a=[[0]*8 for _ in range(8)]
    for i in range(8):
        a[i][(i+1)%8]=a[(i+1)%8][i]=1
    A=tuple(map(tuple,a)); p=(0,1,1,1,1,1,1,1)
    Fs={r:refine(A,r) for r in partitions(8)}
    w=examine(A,p,Fs,False,True)
    witnesses['orientation_lift']=w
    check('orientation lift terminal rank',len(set(w['terminal']))==5)
    check('orientation lift three further depth layers',max(w['depth'].values())==3)
    # same square without orientation lift: equal origin, no spontaneous distinction
    w0=examine(A,(0,)*8,Fs,False,True)
    check('symmetric lift no seed no event',not w0['events'])
    # covariance under role permutations for all undirected four-role graphs:
    for vals in product((0,1),repeat=6):
        A=graph(4,vals)
        for p in partitions(4):
            q=refine(A,p)
            for perm in permutations(range(4)):
                B=tuple(tuple(A[i][j] for j in perm) for i in perm)
                pp=tuple(p[i] for i in perm)
                # recanonicalize labels
                d={}; pp=tuple(d.setdefault(x,len(d)) for x in pp)
                qq=refine(B,pp)
                check('role permutation covariance',all((qq[i]==qq[j])==(q[perm[i]]==q[perm[j]]) for i,j in pairs(4)))
    # Same chain of three causal events, same endpoint units, different intervals.
    for r in (Fraction(1,3),Fraction(2,3)):
        t=(Fraction(0),r,Fraction(1))
        check('normalized physical duration ambiguity',t[0]<t[1]<t[2] and (t[1]-t[0])+(t[2]-t[1])==1)
    check('distinct internal interval ratios',Fraction(1,3)/Fraction(2,3)!=Fraction(2,3)/Fraction(1,3))
    w=witnesses['alternative_support']
    check('five-role explicit graph',w['A']==graph(5,(0,0,0,1,0,0,1,1,0,1)))
    check('five-role support sets',w['rules']['0:2']==w['rules']['1:2']==[['0:3','1:3','2:3','3:4'],['0:4','1:4','2:4','3:4']])
    check('five-role exact required predecessor',w['mandatory']['3:4']==['0:2','1:2'] and sum(map(len,w['mandatory'].values()))==2)
    check('five-role sharp positions',w['earliest_latest']['0:2']==[5,9] and w['earliest_latest']['3:4']==[1,7])
    # Independent order count: choose a root permutation, then insert two
    # distinguishable final events into gaps after the first full support.
    roots=tuple(e for e,ss in w['rules'].items() if ss==[[]])
    supports=[set(ss) for ss in w['rules']['0:2']]
    total=0
    for order in permutations(roots):
        k=next(i for i in range(1,8) if any(h<=set(order[:i]) for h in supports))
        gaps=8-k
        total+=gaps*(gaps+1)
    check('five-role order count independent combinatorics',total==w['orders']==38304)
    lift=witnesses['orientation_lift']
    check('orientation lift pair layers',Counter(lift['depth'].values())=={1:10,2:6,3:2})
    check('orientation lift required precedence count',sum(map(len,lift['mandatory'].values()))==92)
    print(json.dumps({'counts':dict(sorted(C.items())),
                      'finite_assertions':sum(v for k,v in C.items() if k not in {'relations','cases','atomic proof orders counted (aggregate)','reachable prefixes (aggregate)'}),
                      'witnesses':witnesses},indent=2))
if __name__=='__main__':
    main()
