"""IDS finite rational identities and negative controls; no external packages."""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
from itertools import product
import json

BASE=Path(__file__).resolve().parents[2]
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

def cols(A,js):
    return tuple(tuple(row[j] for j in js) for row in A)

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

def independent(A):
    return cols(A,rref(A)[1])

def kernel(A):
    B,piv=rref(A)
    free=[j for j in range(len(A[0])) if j not in piv]
    out=[]
    for j in free:
        x=[F(0)]*len(A[0])
        x[j]=F(1)
        for i,k in enumerate(piv):
            x[k]=-B[i][j]
        out.append(tuple(x))
    if not out:
        return None
    return tr(tuple(out))

def cmt(A,B):
    return sub(mul(A,B),mul(B,A))

def power(A,n):
    B=I(len(A))
    for _ in range(n):
        B=mul(B,A)
    return B

def ortho_project(B):
    return mul(mul(B,inverse(mul(tr(B),B))),tr(B))

def space_eq(A,B):
    return rank(A)==rank(B)==rank(cat(A,B))

def cayley(S):
    n=len(S)
    return mul(add(I(n),S),inverse(sub(I(n),S)))

def graph(E):
    q,p=len(E),len(E[0])
    n=p+q
    K=diag(*([1]*p+[-1]*q))
    S=block(Z(p,p),sc(-1,tr(E)),E,Z(q,q))
    U=cayley(S)
    J=mul(U,K)
    G=I(p)+E  # vertical concatenation
    P=ortho_project(G)
    return K,S,U,J,G,P

def grams(E):
    return mul(tr(E),E),mul(E,tr(E))

def even(U):
    return sc(F(1,2),add(U,tr(U)))

def odd(U):
    return sc(F(1,2),sub(U,tr(U)))

def graph_checks(E):
    p,q=len(E[0]),len(E)
    n=p+q
    K,S,U,J,G,P=graph(E)
    Pold=diag(*([1]*p+[0]*q))
    H,L=grams(E)
    Id=I(n)
    check("graph_involutions",mul(K,K)==Id and tr(K)==K)
    check("graph_involutions",tr(S)==sc(-1,S) and mul(mul(K,S),K)==sc(-1,S))
    check("graph_involutions",mul(tr(U),U)==Id and mul(mul(K,U),K)==tr(U))
    check("graph_involutions",mul(J,J)==Id and tr(J)==J)
    check("independent_projector",J==sub(sc(2,P),Id))
    check("independent_projector",mul(J,G)==G and rank(P)==p)
    check("independent_projector",J==mul(mul(add(Id,S),K),inverse(add(Id,S))))
    check("inverse_graph",mul(P,P)==P and tr(P)==P)
    Pvv=tuple(row[:p] for row in P[:p])
    Pwv=tuple(row[:p] for row in P[p:])
    check("inverse_graph",mul(Pwv,inverse(Pvv))==E)
    check("inverse_cayley",mul(sub(U,Id),inverse(add(U,Id)))==S)
    check("active_rank",rank(sub(U,Id))==rank(sub(J,K))==2*rank(E))
    check("active_rank",rank(S)==2*rank(E))
    S2=mul(S,S)
    B=block(H,Z(p,q),Z(q,p),L)
    check("even_odd",S2==sc(-1,B))
    C,D=even(U),odd(U)
    check("even_odd",C==mul(add(Id,S2),inverse(sub(Id,S2))))
    check("even_odd",D==sc(2,mul(S,inverse(sub(Id,S2)))))
    check("even_odd",mul(sub(Id,C),inverse(add(Id,C)))==B)
    check("even_odd",sc(F(1,2),mul(D,sub(Id,S2)))==S)
    O=tuple(row[:p] for row in D[p:])
    check("even_odd",sc(F(1,2),mul(O,add(I(p),H)))==E)
    check("adaptive_graph_span",space_eq(cat(cols(Id,range(p)),cols(U,range(p))),cat(cols(Id,range(p)),G)))
    neg=graph(sc(-1,E))[2]
    check("negative_sign",neg==tr(U))
    check("negative_sign",(U==neg)==(rank(E)==0))
    T0,T1=Id,C
    for k in range(1,7):
        check("even_returns",even(power(U,k))==T1)
        check("negative_sign",even(power(neg,k))==T1)
        T0,T1=T1,sub(sc(2,mul(C,T1)),T0)
    return U

def krylov(H,X):
    return cat(*(mul(power(H,j),X) for j in range(max(1,rank(H)))))

def recover(H,L,X,Y):
    A=krylov(H,X)
    if rank(A)!=rank(H):
        return None
    B=cat(*(mul(power(L,j),Y) for j in range(max(1,rank(H)))))
    js=rref(A)[1]
    A,B=cols(A,js),cols(B,js)
    N=kernel(H)
    if N is not None:
        A,B=cat(A,N),cat(B,Z(len(L),len(N[0])))
    return mul(B,inverse(A))

def check_metric_covariance():
    # Rational change of basis: keep its transported positive pairing.
    E=M([[1,2],[0,F(1,3)]])
    K,S,U,J,G,P=graph(E)
    Bv=M([[2,1],[0,1]])
    Bw=M([[1,0],[1,3]])
    B=block(Bv,Z(2,2),Z(2,2),Bw)
    metric=mul(tr(B),B)
    adjoint=lambda A: mul(mul(inverse(metric),tr(A)),metric)
    conj=lambda A: mul(mul(inverse(B),A),B)
    Kp,Sp,Up,Jp=map(conj,(K,S,U,J))
    Ep=mul(mul(inverse(Bw),E),Bv)
    Gv,Gw=mul(tr(Bv),Bv),mul(tr(Bw),Bw)
    Eadj=mul(mul(inverse(Gv),tr(Ep)),Gw)
    check("metric_covariance",Sp==block(Z(2,2),sc(-1,Eadj),Ep,Z(2,2)))
    check("metric_covariance",adjoint(Sp)==sc(-1,Sp))
    check("metric_covariance",cayley(Sp)==Up and mul(Up,Kp)==Jp)
    check("metric_covariance",adjoint(Jp)==Jp and mul(Jp,Jp)==I(4))
    Gp=I(2)+Ep
    Gpadj=mul(tr(Gp),metric)
    proj=mul(mul(Gp,inverse(mul(Gpadj,Gp))),Gpadj)
    check("metric_covariance",proj==conj(P) and sub(sc(2,proj),I(4))==Jp)

def check_marks():
    # Simple positive spectrum; one cyclic rational mark determines all signs.
    E=diag(F(1,2),F(2,3),F(3,4))
    H,L=grams(E)
    X=M([[1],[1],[1]])
    check("simple_spectrum",rank(krylov(H,X))==3)
    check("simple_spectrum",recover(H,L,X,mul(E,X))==E)
    check("simple_spectrum",recover(H,L,X,mul(sc(-1,E),X))==sc(-1,E))
    # If the target even block is omitted, an isometric embedding can vary.
    E0=M([[1,0],[0,2],[0,0]])
    x=M([[1],[1]])  # cyclic for H_V, so sufficient if H_W were known.
    normal=M([[2],[-1],[1]])  # orthogonal to E0 x.
    reflection=sub(I(3),sc(F(2,6),mul(normal,tr(normal))))
    Ealt=mul(reflection,E0)
    check("missing_second_gram",mul(reflection,reflection)==I(3))
    check("missing_second_gram",rank(krylov(grams(E0)[0],x))==2)
    check("missing_second_gram",grams(E0)[0]==grams(Ealt)[0] and grams(E0)[1]!=grams(Ealt)[1])
    check("missing_second_gram",mul(E0,x)==mul(Ealt,x) and E0!=Ealt)
    # Repeated eigenvalue of multiplicity 2 + one simple block.
    E=diag(1,1,2)
    H,L=grams(E)
    X=M([[1],[0],[1]])
    Ealt=diag(1,-1,2)
    check("repeated_block",grams(E)==grams(Ealt) and mul(E,X)==mul(Ealt,X) and E!=Ealt)
    check("repeated_block",rank(krylov(H,X))==2)
    check("repeated_block",recover(H,L,X,mul(E,X)) is None)
    X2=M([[1,0],[0,1],[1,1]])
    check("repeated_block",rank(krylov(H,X2))==3)
    check("repeated_block",recover(H,L,X2,mul(E,X2))==E)
    # Rectangular singular case, fixed kernel and two positive simple blocks.
    E=M([[1,0,0],[0,2,0],[0,0,0],[0,0,0]])
    H,L=grams(E)
    X=M([[1],[1],[0]])
    check("singular_marks",rank(krylov(H,X))==2)
    check("singular_marks",recover(H,L,X,mul(E,X))==E)
    # Entire block repeated, one mark never enough even with all even returns.
    E=I(2)
    X=M([[1],[1]])
    Ealt=M([[0,1],[1,0]])
    H,L=grams(E)
    check("repeated_block",grams(E)==grams(Ealt) and mul(E,X)==mul(Ealt,X))
    check("repeated_block",rank(krylov(H,X))==1 and recover(H,L,X,mul(E,X)) is None)
    check("repeated_block",recover(H,L,I(2),E)==E)

def global_rotation(P,T):
    Q=sub(I(len(P)),P)
    E=mul(mul(Q,T),P)
    S=sub(E,tr(E))
    return cayley(S)

def check_adaptive():
    # Two different responses have common first missing axis, then separate.
    # Their union word bank is reconstructed from circular comparisons alone.
    T1=M([[0,1,0,0],[1,0,1,0],[0,1,0,0],[0,0,0,0]])
    T2=M([[0,2,0,0],[2,0,0,1],[0,0,0,0],[0,1,0,0]])
    V=M([[1],[0],[0],[0]])
    sizes=[rank(V)]
    for _ in range(3):
        P=ortho_project(V)
        Us=[global_rotation(P,T) for T in (T1,T2)]
        new=cat(V,*(mul(U,V) for U in Us))
        expected=cat(V,mul(T1,V),mul(T2,V))
        check("adaptive_bank",space_eq(new,expected))
        V=independent(new)
        sizes.append(rank(V))
    check("adaptive_bank",sizes==[1,2,4,4])
    return sizes

def check_order():
    t=F(1,2); 
    E1=M([[t],[0]])
    E2=M([[0],[t]])
    E3=M([[2*t],[0]])
    pairs=[(E1,E2),(E1,E3),(E1,E1),(sc(-1,E1),E2)]
    discrepancy=[]
    for E,Fx in pairs:
        _,S,U,*_=graph(E)
        _,T,W,*_=graph(Fx)
        A,B=sub(I(3),S),sub(I(3),T)
        Ai,Bi=inverse(A),inverse(B)
        C=cmt(S,T)
        D=cmt(U,W)
        exact=sc(4,mul(mul(mul(mul(Ai,Bi),C),Bi),Ai))
        check("finite_commutator",D==exact)
        check("finite_commutator",rank(C)==rank(D))
        upper=sub(mul(tr(Fx),E),mul(tr(E),Fx))
        lower=sub(mul(Fx,tr(E)),mul(E,tr(Fx)))
        check("finite_commutator",C==block(upper,Z(1,2),Z(2,1),lower))
        discrepancy.append(rank(D))
    check("hidden_order",mul(tr(E1),E2)==Z(1,1))
    check("hidden_order",discrepancy==[2,0,0,2])
    # Source T_i=(I+X_i)/2 are positive contractions via orthogonal
    # eigenvectors e0 +/- ei (eigenvalues 1,0) and remaining axis (1/2).
    for i,E in [(1,E1),(2,E2)]:
        X=M([[int((a,b) in ((0,i),(i,0))) for b in range(3)] for a in range(3)])
        T=sc(F(1,2),add(I(3),X))
        other=3-i
        vplus=tuple((F(int(a in (0,i))),) for a in range(3))
        vminus=tuple((F(int(a==0)-int(a==i)),) for a in range(3))
        vrem=cols(I(3),[other])
        check("positive_source",mul(T,vplus)==vplus and mul(T,vminus)==Z(3,1) and mul(T,vrem)==sc(F(1,2),vrem))
        check("positive_source",tuple(row[:1] for row in T[1:])==E)
    return discrepancy

def affine(J,a):
    return J,mul(sub(I(len(J)),J),a)

def compose(g,h):
    A,b=g; B,c=h
    return mul(A,B),add(b,mul(A,c))

def check_affine():
    K,S,U,J,*_=graph(M([[1]]))
    a=M([[2],[-3]])
    C,D=affine(J,a),affine(K,a)
    e=(I(2),Z(2,1))
    check("anchor",compose(C,C)==e and compose(D,D)==e)
    g=compose(C,D)
    r=e
    for _ in range(4):
        r=compose(r,g)
    check("anchor",r==e)
    for i in range(2):
        check("anchor",add(mul(g[0],a),g[1])==a)
    A=diag(-1)
    z=affine(A,M([[2]])); w=affine(A,M([[5]]))
    check("anchor_negative",compose(z,z)==compose(w,w)==(I(1),Z(1,1)))
    check("anchor_negative",compose(w,z)==(I(1),M([[6]])))
    check("anchor_negative",compose(z,w)==(I(1),M([[-6]])))
    # Common anchor equation on inconsistent offsets has rank mismatch.
    check("anchor_negative",rank(M([[2],[2]]))==1 and rank(M([[2,4],[2,10]]))==2)

def sha(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\x00"+b).hexdigest()

def main():
    pins={
        "emk-recognition-geometry/NONCOMMUTATIVE_CIRCULAR_RECOGNITION.md":"7ace900ad93163b1df7e8ae814b0bdaaa5d5a4e4",
        "layered-shunya/GENERATOR_CLOSURE.md":"39e7f174740b54b7125f54d96f5d98f18482fcd8",
        "emk-ugd-algebra/CONNECTION_CALCULUS.md":"d07f13191ce6443ca54966b0e751a585108254d2",
        "emk-ugd-algebra/README.md":"33c86acf1cbff1238df18d34aa62bedc78d74161",
    }
    for p,h in pins.items():
        check("frozen_source",sha(BASE/p)==h)
    # Scalar graph families and exact quarter-turn.
    for t in [F(-2),F(-1),F(-1,2),F(0),F(1,3),F(1),F(2)]:
        U=graph_checks(M([[t]]))
        c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
        check("scalar_rotation",U==M([[c,-s],[s,c]]))
    K,S,U,J,*_=graph(M([[1]]))
    R=M([[0,-1],[1,0]])
    check("native_emk",S==R and U==R and J==mul(R,K))
    check("native_emk",mul(R,R)==sc(-1,I(2)))
    # Rectangular, zero, rank-deficient, repeated and nonsymmetric maps.
    for E in [Z(3,2),M([[1,2],[0,1],[2,0]]),M([[1,2],[2,4],[0,0]]),
              M([[F(1,2),F(2,3),0],[0,1,0]]),diag(1,1,2),M([[0,1],[-2,0]])]:
        graph_checks(E)
    check_metric_covariance()
    check_marks()
    sizes=check_adaptive()
    discrepancies=check_order()
    check_affine()
    print(json.dumps({
        "status":"PASS","proof":"IDS-1–8","checks":sum(counts.values()),
        "by_category":dict(sorted(counts.items())),"local_frozen_pins":pins,
        "scope":"Finite exact fixtures and algebraic/source provenance only; no RH, autonomous physical law, or actual-prime arithmetic evaluation.",
        "native_slope_one":"EMK quarter-turn",
        "sharp_marks":{"simple_rank_3":1,"positive_multiplicity_2":2,"fully_repeated_rank_2":2},
        "adaptive_word_bank_dimensions":sizes,
        "fixed_base_commutator_ranks":discrepancies,
        "different_anchor_drift":"6"
    },indent=2,sort_keys=True))

if __name__=="__main__":
    main()
