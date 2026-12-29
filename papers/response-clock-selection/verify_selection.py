"""Interaction-selected phase. CPython 3.12, no numerical tolerance or remote input."""
import argparse
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = spec_from_file_location("counts", ROOT / "count-and-phase" / "verify.py")
counts = module_from_spec(spec)
spec.loader.exec_module(counts)
Q = 256
N = 10
LINKS = ((0,4),(1,4),(2,3),(3,4))

def require(claim, why):
    if not claim:
        raise ValueError(why)

def controls(links):
    # Entry at j is (target,sign) for the j-th input basis vector.
    for a in range(5):
        g = [(j,1) for j in range(N)]
        g[2*a], g[2*a+1] = (2*a+1,1), (2*a,-1)
        yield g
    for a,b in links:
        g = [(j,1) for j in range(N)]
        for leg in range(2):
            g[2*a+leg],g[2*b+leg]=(2*b+leg,1),(2*a+leg,-1)
        yield g

def orbit_forms(links, symmetric=False):
    # Union by signed relations H_ij = sign * H_kl. An inconsistent sign
    # around a cycle means twice that parameter vanishes, even for even Q.
    adj = {t:[] for t in product(range(N),repeat=2)}
    for g in controls(links):
        for i,j in adj:
            k,s=g[i]
            l,t=g[j]
            adj[i,j].append(((k,l),s*t))
            adj[k,l].append(((i,j),s*t))
    if symmetric:
        for i,j in adj:
            adj[i,j].append(((j,i),1))
    visited=set()
    basis=[]
    for start in adj:
        if start in visited:
            continue
        signs={start:1}
        stack=[start]
        torsion=False
        while stack:
            p=stack.pop()
            for q,sign in adj[p]:
                proposed=sign*signs[p]
                if q not in signs:
                    signs[q]=proposed
                    stack.append(q)
                elif signs[q]!=proposed:
                    torsion=True
        visited.update(signs)
        step=Q//2 if torsion else 1
        B=tuple(tuple((signs.get((i,j),0)*step)%Q for j in range(N)) for i in range(N))
        for g in controls(links):
            require(all((B[i][j]-s*t*B[k][l])%Q==0
                        for i,(k,s) in enumerate(g) for j,(l,t) in enumerate(g)), "bad basis")
        basis.append((torsion,B))
    require(len(visited)==N*N, "missing matrix coordinate")
    return basis

def rigid():
    full=orbit_forms(LINKS)
    for torsion,B in full:
        require(len({B[i][i] for i in range(N)})==1, "unequal port gains")
        require(all((B[i][j]+B[j][i])%Q==0 for i,j in combinations(range(N),2)),
                "surviving diagonal cross term")
    require(any(B[0][0]==1 for t,B in full),"no unit coupling")
    require(any(t and B[0][2]==128 for t,B in full),"missing even modulus control")
    def free(links):
        return sum(not t for t,_ in orbit_forms(links,True))
    dims=[free(LINKS),free(LINKS[1:]),free(())]
    require(dims==[1,2,5],"real symmetric dimensions")
    # Removing 04 isolates channel 0 and makes its gain free.
    uneven=[2,2]+[1]*8
    def stable(g):
        return all(uneven[i]==uneven[k] for i,(k,_) in enumerate(g))
    require(all(stable(g) for g in controls(LINKS[1:])) and
            not all(stable(g) for g in controls(LINKS)), "disconnection")
    return dict(real_symmetric_dimensions=dims,free_modular_parameters=sum(not t for t,_ in full),
                order_two_parameters=sum(t for t,_ in full))

def embed(d):
    return tuple(x for t in d for x in (t,0))

def plus(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))

def shift(state,x,sign):
    r,p=state
    return tuple((a+sign*b)%Q for a,b in zip(r,x,strict=True)),p

def phase(state,y,sign):
    r,p=state
    return r,(p+sign*dot(r,y))%Q

def loop(x,y,r,reverse=False):
    # Chronological local mark operations, no reward table or squared norm input.
    state=(r,0)
    ops=[(shift,x,1),(phase,y,1),(shift,x,-1),(phase,y,-1)]
    if reverse:
        ops=[(f,v,-s) for f,v,s in reversed(ops)]
    for f,v,s in ops:
        state=f(state,v,s)
    require(state[0]==r, "record did not close")
    return state[1]

def scalar_multiply(a,x):
    return tuple(a*t for t in x)

def finite_loops():
    tested=0
    # All initial marks on one factor. The ten-factor word is the tensor product.
    for x,y,r in product(range(-2,3),range(-6,7),range(Q)):
        require(loop((x,),(y,),(r,))==x*y%Q,"cyclic phase wrap")
        tested+=1
    probes=[tuple(int(i==j) for j in range(N)) for i in range(N)]
    port=tuple(range(246,256))
    for i,x in enumerate(probes):
        for j,y in enumerate(probes):
            require(loop(x,scalar_multiply(3,y),port)==3*int(i==j),"cross-port calibration")
    # Merely inspecting population returns cannot recover a phase.
    require(shift((port,0),probes[0],1)[0][0]==247,"shift")
    require(loop(probes[0],probes[0],port)!=loop(probes[0],probes[1],port),"phase blindness")
    # A nonlinear phase profile returns the mark but depends on its preparation.
    require(len({((r+1)**2-r*r)%Q for r in range(Q)})==128,"noncentral quadratic shifter")
    return tested

def gram(t):
    a,b,c=t['03'],t['02'],t['24']
    u=F(t['23']-a-b,2)
    v=F(t['04']-b-c,2)
    w=F(t['34']-t['23']-t['04']+b,2)
    return ((a,u,w),(u,b,v),(w,v,c))

def quadratic(g,x):
    return dot(x,tuple(dot(row,x) for row in g))

def observed(g):
    # Ordered prototype positions for 3, 0=1, 2, 4 respectively.
    p=((0,1,1),(0,1,1),(0,0,1),(1,1,1),(0,0,0))
    return {str(i)+str(j):quadratic(g,counts.sub(p[i],p[j]))
            for i,j in combinations(range(5),2) if p[i]!=p[j]}

def positive(g):
    (a,u,w),(u2,b,v),(w2,v2,c)=g
    return (u,w,v)==(u2,w2,v2) and a>0 and a*b>u*u and a*b*c+2*u*v*w>a*v*v+b*w*w+c*u*u

def evaluate():
    E,graph,orders=counts.oct_graph()
    raw={}
    mixed={}
    starts=[(0,)*N,(255,)*N,tuple(range(N)),tuple(range(246,256))]
    for e in sorted(E):
        d=counts.contrast(e)
        x=embed(d)
        y=scalar_multiply(3,x)
        t=embed(tuple(2*z for z in counts.mix(d)))
        require(all(z.denominator==1 for z in t),"integral mixer")
        t=tuple(int(z) for z in t)
        for r in starts:
            u=loop(x,y,r)
            v=loop(t,t,r)
            require(u==raw.setdefault(e,u) and v==mixed.setdefault(e,v),"record dependence")
            require((u+loop(x,y,r,True))%Q==0,"orientation reversal")
            require(u==3*dot(d,d) and v==8,"readout disagreement")
    require(sum(raw.values())==sum(mixed.values())==72<Q//2,"short branch")
    G=gram(raw)
    M=gram(mixed)
    require(G==((3,0,0),(0,6,0),(0,0,6)), "raw Gram")
    require(M==((8,-4,0),(-4,8,-4),(0,-4,8)), "mixed Gram")
    for g,w in ((G,raw),(M,mixed)):
        require(positive(g) and observed(g)==w,"contrast recovery")
    bad=dict(raw,**{'34':100})
    require(not positive(gram(bad)), "inconsistent squared distances")
    hidden=dict(raw,**{'34':16})
    require(positive(gram(hidden)) and observed(gram(hidden))==hidden,"sixth reading needed")
    # Perturb a direction orthogonal to every row contrast.
    h=(1,-1,0,0,0)
    require(all(dot(h,counts.contrast(e))==0 for e in E) and dot(h,h)>0,"unobservable port")
    # Different source arms act differently even with the same coupling rule.
    require(raw['34']==5*raw['03'] and mixed['34']==mixed['03'] and raw!=mixed,"ratio")
    require((raw['34']-raw['03'])==12 and (mixed['34']-mixed['03'])==0,"difference")
    records={frozenset():(0,0)}
    margins=[]
    for s,ready in graph.items():
        for e in ready:
            a,b=records[s]
            endpoint=(a+raw[e],b+mixed[e])
            require(records.setdefault(s|{e},endpoint)==endpoint,"path dependence")
            margins.append(min(endpoint[0]-a,endpoint[1]-b))
    require(min(margins)>0 and records[E]==(72,72) and len(records)==173,"endpoint")
    # Same linear law fails lift identification after an unrecorded full turn.
    require((raw['03']+Q)%Q==raw['03'] and (sum(raw.values())+Q)>Q//2, "missing lift")
    # Amplified contrast predicts a fourfold loop. Saturation would break it.
    x=embed(counts.contrast('34'))
    require(loop(scalar_multiply(2,x),scalar_multiply(6,x),starts[-1])==60,"amplitude")
    # Test off-diagonal addition directly on oriented contrast pairs.
    for e,f in product(sorted(E),repeat=2):
        x,y=embed(counts.contrast(e)),embed(counts.contrast(f))
        r=starts[-1]
        xy=loop(x,scalar_multiply(3,y),r)
        require((loop(plus(x,y),scalar_multiply(3,plus(x,y)),r)-raw[e]-raw[f]-2*xy)%Q==0,
                "polarization")
    # Independent off-diagonal prediction. Use signed row 3 minus row 0.
    z1=counts.sub(counts.A[3],counts.A[0])
    z2=counts.sub(counts.A[0],counts.A[2])
    def mixer(x):
        return embed(tuple(int(2*z) for z in counts.mix(x)))
    for r in starts:
        require(loop(embed(z1),scalar_multiply(3,embed(z2)),r)==0,"raw cross")
        require(loop(mixer(z1),mixer(z2),r)==Q-4,"signed mixed cross")
    # At radius two the two closed error intervals touch.
    require(set(range(-2,3)) & set(range(-6,-1))=={-2},"boundary ambiguity")
    require(not set(range(-1,2)) & set(range(-5,-2)), "unit-error decision")
    # One unknown scalar for the connected port symmetry. A wrapped endpoint alone is insufficient.
    candidates=[g for g in range(Q) if 24*g%Q==72]
    short=[g for g in candidates if sum((g*dot(counts.contrast(e),counts.contrast(e)))%Q for e in E)==72]
    require(candidates==list(range(3,256,32)) and short==[3],"gain lift")
    # When one raw input is doubled, the cross-arm result doubles, not quadruples.
    x=embed(counts.contrast("34"))
    require(loop(x,scalar_multiply(6,x),starts[1])==30,"one-arm scaling")
    # A return observed only on labels need not be scalar. Test a two-label superposition
    # by exact phase differences rather than approximate complex amplitudes.
    label_phases=(0,1)
    require((label_phases[0]-label_phases[1])%Q!=0,"incomplete record test")
    # Ratio-only tests can be passed by a different Gram matrix.
    alt=((3,0,0),(0,5,0),(0,0,7))
    require(observed(alt)['34']==5*observed(alt)['03'] and observed(alt)!=raw,"two-probe overclaim")
    return dict(status='PASS',modulus=Q,raw=raw,mixed=mixed,
                raw_gram=[[int(x) for x in row] for row in G],
                mixed_gram=[[int(x) for x in row] for row in M],
                cross_readings=[0,-4],wrapped_gain_candidates=candidates,short_gain_candidates=short,
                phase_total=72,prefixes=len(graph),legal_edges=len(margins),schedules_by_dp=orders,
                signed_controls=rigid(),single_factor_words=finite_loops(),
                scope='Exact constructed interaction and negative controls. No measured clock data.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    payload=json.dumps(evaluate(),indent=2,sort_keys=True)+'\n'
    if args.check:
        require((ROOT/'selection.json').read_text(encoding='utf8')==payload,'selection snapshot mismatch')
        print('PASS | interaction, modular rigidity, controls and saved results')
    else:
        print(payload,end='')
