"""IRPS-1–8: independent exact rational finite controls, not a universal proof."""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
from math import gcd
from itertools import product
import json

ROOT=Path(__file__).resolve().parents[2]
counts={}

def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name]=counts.get(name,0)+1

def M(rows):
    return tuple(tuple(F(x) for x in row) for row in rows)

def I(n):
    return M([[int(i==j) for j in range(n)] for i in range(n)])

def Z(m,n):
    return M([[0]*n for _ in range(m)])

def tr(A):
    return tuple(zip(*A))

def mul(A,B):
    if len(A[0])!=len(B):
        raise ValueError("shape")
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in tr(B)) for a in A)

def add(A,B):
    if len(A)!=len(B) or len(A[0])!=len(B[0]):
        raise ValueError("shape")
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))

def sc(c,A):
    return tuple(tuple(c*x for x in a) for a in A)

def sub(A,B):
    return add(A,sc(-1,B))

def cat(*As):
    return tuple(sum(rows,()) for rows in zip(*As))

def block(A,B,C,D):
    return cat(A,B)+cat(C,D)

def bdiag(A,B):
    return block(A,Z(len(A),len(B[0])),Z(len(B),len(A[0])),B)

def diag(*args):
    return M([[a if i==j else 0 for j in range(len(args))] for i,a in enumerate(args)])

def rref(A):
    a=[list(row) for row in A]
    piv=[]
    for j in range(len(a[0])):
        k=len(piv)
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[k],a[i]=a[i],a[k]
        t=a[k][j]
        a[k]=[x/t for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                t=a[i][j]
                a[i]=[x-t*y for x,y in zip(a[i],a[k])]
        piv.append(j)
        if len(piv)==len(a):
            break
    return M(a),piv

def rank(A):
    return len(rref(A)[1])

def inverse(A):
    n=len(A)
    if len(A[0])!=n:
        raise ValueError("square")
    B,piv=rref(cat(A,I(n)))
    if piv[:n]!=list(range(n)):
        raise ValueError("singular")
    return tuple(row[n:] for row in B)

def space_eq(A,B):
    return rank(A)==rank(B)==rank(cat(A,B))

def norm2(A):
    return sum(x*x for row in A for x in row)

def cmt(A,B):
    return sub(mul(A,B),mul(B,A))

def cayley(S):
    Id=I(len(S))
    return mul(add(Id,S),inverse(sub(Id,S)))

def odd(U):
    return sc(F(1,2),sub(U,tr(U)))

def feedback(U):
    B=sc(F(1,2),odd(U))
    R=cayley(B)
    return mul(tr(R),U),R

def fun(S):
    H=sc(-1,mul(S,S))
    return mul(mul(S,H),inverse(add(I(len(S)),sc(2,H))))

def f(t):
    t=F(t)
    return t**3/(1+2*t*t)

def fp(t):
    t=F(t)
    return t*t*(3+2*t*t)/(1+2*t*t)**2

def from_E(E):
    p,q=len(E[0]),len(E)
    return block(Z(p,p),sc(-1,tr(E)),E,Z(q,q))

def to_E(S,p):
    return tuple(row[:p] for row in S[p:])

def gram(E):
    return mul(tr(E),E)

def graph_projection(E):
    G=I(len(E[0]))+E
    return mul(mul(G,inverse(mul(tr(G),G))),tr(G))

def sha(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\x00"+b).hexdigest()

def check_graph(E,steps):
    p,q=len(E[0]),len(E)
    Id=I(p+q); K=diag(*([1]*p+[-1]*q))
    S0=from_E(E); S=S0
    U0=cayley(S0); U=U0; memory=Id
    for _ in range(steps):
        E0=to_E(S,p)
        H=gram(E0)
        check("starting_graph",mul(U,K)==sub(sc(2,graph_projection(E0)),Id))
        check("skew_grade",tr(S)==sc(-1,S) and mul(mul(K,S),K)==sc(-1,S))
        B=sc(F(1,2),odd(U))
        Hs=sc(-1,mul(S,S))
        check("odd_read",B==mul(S,inverse(add(Id,Hs))))
        N,R=feedback(U)
        T=fun(S)
        check("exact_feedback",N==cayley(T))
        check("exact_feedback",mul(sub(N,Id),inverse(add(N,Id)))==T)
        check("skew_grade",tr(T)==sc(-1,T) and mul(mul(K,T),K)==sc(-1,T))
        J=mul(N,K)
        check("graph_involution",mul(J,J)==Id and tr(J)==J)
        Et=to_E(T,p)
        check("response_update",Et==mul(mul(E0,H),inverse(add(I(p),sc(2,H)))))
        L=mul(E0,tr(E0))
        check("response_update",Et==mul(mul(L,inverse(add(I(q),sc(2,L)))),E0))
        Ht=mul(mul(H,H),H)
        Hinv=inverse(add(I(p),sc(2,H)))
        check("gram_update",gram(Et)==mul(mul(Ht,Hinv),Hinv))
        check("graph_involution",J==sub(sc(2,graph_projection(Et)),Id))
        check("rank_preservation",rank(T)==rank(S)==2*rank(E0)==2*rank(Et))
        check("support_preservation",space_eq(T,S) and space_eq(tr(T),tr(S)))
        check("support_preservation",space_eq(Et,E0) and space_eq(tr(Et),tr(E0)))
        check("polar_sign",mul(tr(E0),Et)==mul(mul(H,H),Hinv))
        check("polar_sign",mul(tr(S),T)==mul(mul(Hs,Hs),inverse(add(Id,sc(2,Hs)))))
        check("contraction_exact",4*norm2(T)<=norm2(S))
        check("active_rotation",rank(sub(N,Id))==2*rank(Et))
        memory=mul(memory,R)
        check("source_retention",mul(memory,N)==U0)
        check("source_retention",mul(tr(memory),memory)==Id)
        U=N; S=T
    check("rank_preservation",rank(S)==rank(S0))
    check("source_retention",memory==mul(U0,tr(U)))

def check_scalar():
    R=M([[0,-1],[1,0]])
    for t in map(F,[-3,-1,F(-1,3),0,F(1,3),1,3]):
        S=sc(t,R)
        U=cayley(S)
        N,_=feedback(U)
        u=f(t)
        check("scalar_exact",fun(S)==sc(u,R))
        check("scalar_exact",N==cayley(sc(u,R)))
        check("scalar_sign",((u>0)-(u<0))==((t>0)-(t<0)))
        check("scalar_cubic",abs(u)<=abs(t)**3)
        check("scalar_global",abs(u)<=abs(t)/2 and (u!=0)==(t!=0))
    starts=[F(1),F(-2,3),F(3,2),F(7,11)]
    sequence=[]
    for x in starts:
        p,q=x.numerator,x.denominator
        vals=[str(x)]
        for _ in range(4):
            y=f(x)
            p,q=p**3,q*(q*q+2*p*p)
            check("arithmetic",gcd(p,q)==1 and F(p,q)==y)
            check("arithmetic",y.denominator>x.denominator)
            vals.append(str(y))
            x=y
        sequence.append(vals[:4])
    check("arithmetic",sequence[0]==["1","1/3","1/33","1/36003"])
    # Finite exact injectivity is an analytic theorem; rational pair controls.
    points=[F(n,7) for n in range(-8,9)]
    for a,b in zip(points,points[1:]):
        check("finite_injectivity",f(a)<f(b))
    for t in [F(1,2),F(1,4),F(1,8)]:
        check("inverse_condition",f(t)/t==t*t/(1+2*t*t))
        check("inverse_condition",f(t)/t<t*t)
    check("rational_inverse_boundary",f(F(1))!=1 and f(F(-1))!=1)
    return sequence[0]

def check_dominance():
    # Two equal leading singular directions and one subleading, plus kernel.
    a,b=F(1,3),F(1,2)
    E=diag(b,b,a,0)
    S=from_E(E)
    r0=a/b
    ratio_factor=r0*r0*(1+2*b*b)/(1+2*r0*r0*b*b)
    ratios=[str(a/b)]
    for n in range(1,4):
        N=fun(S)
        a,b=f(a),f(b)
        expected=diag(b,b,a,0)
        check("spectral_selection",N==from_E(expected))
        check("spectral_selection",a/b<=r0*ratio_factor**n)
        check("spectral_selection",rank(N)==rank(S)==6)
        check("spectral_selection",a/b<F(ratios[-1]))
        ratios.append(str(a/b))
        S=N
    return {"initial_ratio":ratios[0],"after_three_ratio":ratios[-1],"rank_at_every_step":6,"leading_limit_rank":4}

def check_gain_and_lipschitz():
    L=F(9,16)
    for t in [F(n,5) for n in range(-15,16)]:
        check("lipschitz_derivative",L-fp(t)==(2*t*t-3)**2/(16*(1+2*t*t)**2))
        check("lipschitz_derivative",0<=fp(t)<=L)
    # Rational approximants approach the analytically sharp derivative.
    a,b=F(6,5),F(49,40)
    check("sharpness",L-fp(b)<L-fp(a))
    check("sharpness",L-fp(b)<F(1,1000000))
    vals=[F(-2),F(-1),F(-1,3),F(0),F(1,2),F(1),F(2)]
    for a,b in product(vals,repeat=2):
        check("lipschitz_scalar",abs(f(a)-f(b))<=L*abs(a-b))
    # Noncommuting skew directions in same graph grade.
    Es=[M([[1],[0]]),M([[0],[2]]),M([[F(1,3)],[F(-1,2)]]),M([[0],[0]])]
    Ss=list(map(from_E,Es))
    check("noncommuting_lipschitz",rank(cmt(Ss[0],Ss[1]))==2)
    for S,T in product(Ss,repeat=2):
        check("matrix_HS_lipschitz",norm2(sub(fun(S),fun(T)))<=L*L*norm2(sub(S,T)))
    # The first-order cancellation within gain gamma. Finite identity:
    # Cayley update for C(-gamma D) has generator
    # S [I-S²-2gamma I] (I-(1+2gamma)S²)^(-1).
    R=M([[0,-1],[1,0]])
    for t,gamma in product([F(1,2),F(2,3)], [F(0),F(1,4),F(1,2),F(1)]):
        S=sc(t,R); U=cayley(S)
        Cneg=cayley(sc(-gamma,odd(U)))
        V=mul(Cneg,U)
        s=t*(1+t*t-2*gamma)/(1+(1+2*gamma)*t*t)
        check("gain_identity",V==cayley(sc(s,R)))
        if gamma==F(1,2):
            check("gain_identity",s==f(t))

def check_moving_and_noise():
    R=M([[0,-1],[1,0]])
    # Exact noncommuting moving-source product, 3D.
    A=from_E(M([[1],[0]]))
    B=from_E(M([[0],[1]]))
    M0=cayley(A)
    U0=cayley(B)
    _,Q=feedback(U0)
    # Choose a drift in a different direction than M0.
    G=cayley(B)
    Y=mul(M0,U0)
    Mp=mul(M0,Q)
    Up=mul(mul(mul(mul(tr(Q),tr(M0)),G),M0),U0)
    check("moving_source",mul(Mp,Up)==mul(G,Y))
    wrong=mul(mul(tr(Q),G),U0)
    check("moving_source_negative",mul(Mp,wrong)!=mul(G,Y))
    # Choose actual change to force -I, defeating fixed-source convergence.
    target=sc(-1,I(3))
    drift=mul(mul(mul(mul(M0,Q),target),tr(U0)),tr(M0))
    forced=mul(mul(mul(mul(tr(Q),tr(M0)),drift),M0),U0)
    check("moving_source_negative",forced==target)
    check("moving_source",mul(Mp,forced)==mul(drift,Y))
    # Tracking sharp floor on one active plane; nonzero disturbance.
    x=F(1); delta=F(2,3)
    for _ in range(3):
        check("sharp_floor",x-f(x)==delta)
        x=f(x)+delta
        check("sharp_floor",x==1)
    # Bound for nonconstant scalar perturbations, including sign changes.
    L=F(9,16); x,y=F(1,2),F(-1,3)
    bound=abs(x-y)
    radial=abs(x)
    for w,v in [(F(1,5),F(-1,7)),(F(-1,4),F(1,6)),(F(0),F(1,9)),(F(-1,10),F(0))]:
        x,y=f(x)+w,f(y)+v
        bound=L*bound+abs(w-v)
        radial=radial/2+abs(w)
        check("tracking_scalar",abs(x-y)<=bound)
        check("tracking_scalar",abs(x)<=radial)
    # Noncommuting matrix trajectories; all disturbances along one
    # plane at each step. Bound measured in sqrt(2) units to keep it rational.
    A=from_E(M([[1],[0]]))
    B=from_E(M([[0],[1]]))
    S,T=sc(F(1,2),A),sc(F(-1,3),A)
    envelope=F(5,6)
    for axis,w,v in [(B,F(1,5),F(-1,7)),(A,F(-1,4),F(1,6)),(B,F(0),F(1,9))]:
        S,T=add(fun(S),sc(w,axis)),add(fun(T),sc(v,axis))
        envelope=L*envelope+abs(w-v)
        check("tracking_matrix",norm2(sub(S,T))<=2*envelope**2)
        check("tracking_matrix",tr(S)==sc(-1,S) and tr(T)==sc(-1,T))
    # Perturbed rank can disappear or be created.
    S=sc(F(1,2),R)
    check("rank_noise_negative",rank(add(fun(S),sc(-1,fun(S))))==0 and rank(S)==2)
    check("rank_noise_negative",rank(add(fun(Z(2,2)),S))==2)

def check_odd_boundary():
    R=M([[0,-1],[1,0]])
    # Same odd reading on different transverse graph rotations.
    U=cayley(sc(F(1,2),R))
    V=cayley(sc(F(2),R))
    check("odd_alias",U!=V and odd(U)==odd(V))
    N,Q=feedback(U)
    W,P=feedback(V)
    check("odd_alias",Q==P and N!=W)
    check("odd_alias",N==cayley(sc(f(F(1,2)),R)) and W==cayley(sc(f(F(2)),R)))
    check("chart_boundary",feedback(sc(-1,I(2)))[0]==sc(-1,I(2)))
    check("chart_boundary",odd(I(2))==odd(sc(-1,I(2))))
    # A mixed graph and -1 branch evolves on only the chart block.
    mixed=bdiag(U,M([[-1]]))
    N,_=feedback(mixed)
    check("chart_boundary",N==bdiag(feedback(U)[0],M([[-1]])))
    check("chart_boundary",rank(add(mixed,I(3)))==rank(add(N,I(3)))==2)
    check("chart_boundary",rank(sub(N,I(3)))==3)

def check_metric():
    # Nonorthonormal rational basis with transported positive pairing.
    S=from_E(M([[F(1,2)],[F(2,3)]]))
    T=M([[2,1,0],[0,1,1],[0,0,3]])
    Ti=inverse(T)
    G=mul(tr(T),T)
    Gi=inverse(G)
    adj=lambda A: mul(mul(Gi,tr(A)),G)
    conj=lambda A: mul(mul(Ti,A),T)
    P=conj(S)
    U=cayley(P)
    B=sc(F(1,4),sub(U,adj(U)))
    N=mul(cayley(sc(-1,B)),U)
    check("metric_covariance",adj(P)==sc(-1,P))
    check("metric_covariance",adj(U)==inverse(U))
    check("metric_covariance",fun(P)==conj(fun(S)))
    check("metric_covariance",N==cayley(fun(P)) and rank(fun(P))==rank(P))

def main():
    pins={
        "emk-recognition-geometry/INTRINSIC_DIRECTION_SELECTION.md":"058b16c38ec9f4ad3ef71232ff0a742094b811c7",
        "emk-recognition-geometry/NONCOMMUTATIVE_CIRCULAR_RECOGNITION.md":"7ace900ad93163b1df7e8ae814b0bdaaa5d5a4e4",
        "layered-shunya/GENERATOR_CLOSURE.md":"39e7f174740b54b7125f54d96f5d98f18482fcd8",
        "emk-ugd-algebra/README.md":"33c86acf1cbff1238df18d34aa62bedc78d74161"
    }
    for p,h in pins.items():
        check("frozen_source",sha(ROOT/p)==h)
    # Exact controls are intentionally shallow: rational heights grow cubically.
    for E,steps in [
        (Z(2,2),2),
        (M([[1]]),3),
        (M([[F(-2,3)]]),3),
        (M([[1,2],[2,4],[0,0]]),2),
        (M([[1,F(1,2)],[0,1],[F(1,3),0]]),2),
        (M([[F(2,3),0,1],[0,1,0]]),2),
        (diag(1,1,F(1,2)),2)
    ]:
        check_graph(E,steps)
    slopes=check_scalar()
    dominant=check_dominance()
    check_gain_and_lipschitz()
    check_moving_and_noise()
    check_odd_boundary()
    check_metric()
    print(json.dumps({
        "status":"PASS","proof":"IRPS-1–8","checks":sum(counts.values()),
        "by_category":dict(sorted(counts.items())),"local_frozen_pins":pins,
        "scope":"Exact finite rational controls only; analytic claims in written proof. No physical law, actual-prime/RH closure, or prior replay.",
        "scalar_slopes":slopes,"global_unforced_amplitude_factor_bound":"1/2",
        "sharp_HS_comparison_constant":"9/16",
        "persistent_floor_witness":{"disturbance":"2/3","fixed_amplitude":"1"},
        "dominant_block_control":dominant,
        "orthogonal_minus_one_branch":"fixed, odd reading zero"
    },indent=2,sort_keys=True))

if __name__=="__main__":
    main()
