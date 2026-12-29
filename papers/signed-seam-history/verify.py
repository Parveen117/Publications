"""SH-1 exact finite controls; stdlib only, no floats or random sampling."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from geometry import run as geometry_checks

ROOT = Path(__file__).resolve().parent
COUNTS = Counter()

def check(label, expr):
    if not expr:
        raise AssertionError(label)
    COUNTS[label] += 1

def reduce_word(word):
    result = []
    for a in word:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)

def sign(word, m):
    return (-1) ** sum(abs(a) <= m for a in word)

def words(b, nmax):
    layers = [[()]]
    alphabet = tuple(range(1, b + 1)) + tuple(range(-b, 0))
    for _ in range(nmax):
        layers.append([w + (a,) for w in layers[-1] for a in alphabet
                       if not w or a != -w[-1]])
    return layers

def recurrence(b, m, nmax):
    if b == 0:
        return [1] + [0] * nmax, [1] + [0] * nmax
    d = 2*b
    c = 2*(b-2*m)
    T = [1] + [d*(d-1)**(n-1) for n in range(1, nmax+1)]
    D = [1]
    if nmax >= 1:
        D.append(c)
    if nmax >= 2:
        D.append(c*c-d)
    for n in range(3, nmax+1):
        D.append(c*D[-1]-(d-1)*D[-2])
    return T, D

def cost(T, D):
    return (T+abs(D))//2

def census_and_completion(b, m, N, layers):
    T,D = recurrence(b,m,N)
    for n, layer in enumerate(layers[:N+1]):
        counts = Counter(sign(w,m) for w in layer)
        check("count-total", len(layer)==T[n])
        check("count-signed", counts[1]-counts[-1]==D[n])
        check("sharp-known-length", max(counts[1], counts[-1])==cost(T[n],D[n]))
        check("fiber-formula", 2*counts[1]==T[n]+D[n] and 2*counts[-1]==T[n]-D[n])
    ball = [w for layer in layers[:N+1] for w in layer]
    B = cost(sum(T),sum(D))
    fibers = {s:[w for w in ball if sign(w,m)==s] for s in (1,-1)}
    check("sharp-unknown-length", max(map(len,fibers.values()))==B)
    enc = {w:(s,j) for s in fibers for j,w in enumerate(fibers[s])}
    dec = {v:k for k,v in enc.items()}
    check("encoding-injective", len(dec)==len(ball))
    states = {(s,j) for s in fibers for j in range(B)}
    operations = {}
    for a in range(1,b+1):
        pa = {}
        for w,z in enc.items():
            nxt = reduce_word(w+(a,))
            if nxt in enc:
                pa[z] = enc[nxt]
        check("partial-injective", len(pa)==len(set(pa.values())))
        for s in (1,-1):
            inp = sorted(z for z in states if z[0]==s and z not in pa)
            out = sorted(z for z in states if z[0]==s*sign((a,),m) and z not in pa.values())
            check("completion-fiber-balance", len(inp)==len(out))
            pa.update(zip(inp,out))
        # Each of these opposite-domain fiber maps has disjoint codomain.
        check("permutation", set(pa)==states and set(pa.values())==states)
        inv = {v:k for k,v in pa.items()}
        operations[a],operations[-a] = pa,inv
        for z in states:
            check("inverse", inv[pa[z]]==z and pa[inv[z]]==z)
            check("sign-covariance", pa[z][0]==z[0]*sign((a,),m))
    for w in ball:
        z=enc[()]
        for a in w:
            z=operations[a][z]
        check("decode-prefix", dec[z]==w)
        for a,op in operations.items():
            nxt=reduce_word(w+(a,))
            if nxt in enc:
                check("all-in-ball-transitions", dec[op[z]]==nxt)
    return B

def square():
    def cut(x):
        a,b,c,d=x
        return a*b-a*c-b*d+c+d-c*d
    truth="".join(str(cut(x)) for x in product((0,1),repeat=4))
    check("cut-truth", truth=="0111001001001110")
    expected={(0,1):1,(0,2):-1,(1,3):-1,(2,3):-1,(0,3):0,(1,2):0}
    for (i,j),m in expected.items():
        others=[k for k in range(4) if k not in (i,j)]
        for base in product((0,1),repeat=2):
            vals={}
            for u,v in product((0,1),repeat=2):
                x=[0]*4
                x[i],x[j]=u,v
                for k,z in zip(others,base): x[k]=z
                vals[u,v]=cut(x)
            check("mixed-difference", vals[1,1]-vals[1,0]-vals[0,1]+vals[0,0]==m)
    edges=[(0,1,1),(1,3,-1),(3,2,-1),(2,0,-1)]
    for gauges in product((1,-1),repeat=4):
        gs=[gauges[u]*m*gauges[v] for u,v,m in edges]
        check("gauge-invariant-square", gs[0]*gs[1]*gs[2]*gs[3]==-1)
    for edge_signs in product((1,-1),repeat=4):
        adj=defaultdict(list)
        for ((u,v,_),m) in zip(edges,edge_signs):
            for x,y in ((u,v),(v,u)):
                for s in (1,-1): adj[x,s].append((y,s*m))
        reached={(0,1)}
        queue=list(reached)
        for z in queue:
            for dest in adj[z]:
                check("lift-reciprocity", z in adj[dest])
                if dest not in reached:
                    reached.add(dest);queue.append(dest)
        negative=edge_signs.count(-1)%2==1
        check("lift-component-size", len(reached)==(8 if negative else 4))
    return truth

def main():
    truth=square()
    geometry_checks(check)
    examples={}
    for b in range(1,4):
        layers=words(b,5)
        for m in range(b+1):
            examples[f"rank{b}-negative{m}"]=[census_and_completion(b,m,N,layers) for N in range(6)]
    for b in range(1,9):
        for m in range(b+1):
            T,D=recurrence(b,m,20)
            # Independent signed transfer on the last-letter states.
            alphabet=tuple(range(1,b+1))+tuple(range(-b,0))
            v={a:sign((a,),m) for a in alphabet}
            for n in range(1,21):
                check("last-letter-transfer", sum(v.values())==D[n])
                check("class-integrality", (T[n]+D[n])%2==0 and abs(D[n])<=T[n])
                v={a:sign((a,),m)*sum(v[z] for z in alphabet if z!=-a) for a in alphabet}
    w=(1,2,-1,-2); wi=tuple(-a for a in reversed(w))
    exponent=lambda p: tuple(p.count(i)-p.count(-i) for i in (1,2))
    check("same-length-commutator-blindness", w!=wi and len(w)==len(wi)==4 and
          reduce_word(w)==w and reduce_word(wi)==wi and exponent(w)==exponent(wi)==(0,0))
    for m in range(3):
        for u in words(2,3)[-1]:
            x,y=reduce_word(w+u),reduce_word(wi+u)
            check("continued-winding-sign-blindness", exponent(x)==exponent(y) and sign(x,m)==sign(y,m))
    check("one-loop-horizon", examples["rank1-negative1"]==list(range(1,7)))
    T,D=recurrence(2,1,4)
    check("two-loop-anchor", T[4]==108 and D[4]==12 and cost(T[4],D[4])==60 and
          sum(T)==161 and sum(D)==9 and cost(sum(T),sum(D))==85)
    check("zero-rank", recurrence(0,0,3)==([1,0,0,0],[1,0,0,0]))
    return {"schema":"SH-1-exact-controls-v1", "truth":truth,
            "groups":dict(sorted(COUNTS.items())), "exact_checks":sum(COUNTS.values()),
            "horizon_alphabets_N0_to_N5":examples,
            "source_sha256":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
                             for p in ("THEOREM.md","GEOMETRY.md","verify.py","geometry.py")},
            "scope":"finite exact integer controls; general proof is written, no physical validation"}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    data=json.dumps(main(),indent=2,sort_keys=True)+"\n"
    if args.check:
        if data != (ROOT/"certificate.json").read_text():
            raise SystemExit("certificate mismatch")
        print("PASS: "+str(json.loads(data)["exact_checks"])+" exact checks")
    else:
        print(data,end="")
