#!/usr/bin/env python3
"""NTO-13--18 exact reference controls; not a material dynamics simulation.
Uses the frozen NTO-7 verifier's rational TLM source and matrix operations.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import verify_lambda_constitutive as p


def zero(n,m): return [[F(0) for _ in range(m)] for _ in range(n)]
def identity(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def trace(A): return sum((A[i][i] for i in range(len(A))),F(0))
def hs(A,H,B): return trace(p.mat(p.mat(p.tr(A),H),B))
def copies(Y,n): return [r*n for r in Y]
def matvec(A,x): return p.mv(A,x)
def solve(A,b):
    """Exact independent Gaussian elimination of the normal system."""
    M=[[F(x) for x in r]+[F(y)] for r,y in zip(A,b)]
    n=len(M)
    for k in range(n):
        j=next((j for j in range(k,n) if M[j][k]),None)
        if j is None: raise ValueError('unobservable generator direction')
        M[k],M[j]=M[j],M[k]
        d=M[k][k]; M[k]=[x/d for x in M[k]]
        for j in range(n):
            if j!=k:
                a=M[j][k]; M[j]=[x-a*y for x,y in zip(M[j],M[k])]
    return [r[-1] for r in M]


def gram(basis,H,Y):
    fields=[p.mat(e,Y) for e in basis]
    return [[hs(A,H,B) for B in fields] for A in fields]


def block_system(basis,H,Ys,Yc,Ym):
    S,C,M=(gram(basis,H,Y) for Y in (Ys,Yc,Ym))
    top=p.add(S,C); bot=p.add(C,M); neg=p.scale(C,-1)
    return [a+b for a,b in zip(top,neg)]+[a+b for a,b in zip(neg,bot)],S,C,M


def solve_joint(basis,H,Ys,Yc,Ym,k,m):
    A,S,C,M=block_system(basis,H,Ys,Yc,Ym)
    rhs=matvec(S,k)+matvec(M,m)
    sol=solve(A,rhs); n=len(basis)
    return sol[:n],sol[n:]


def weights(H,Y): return hs(Y,H,Y)
def coefficients(s,c,m):
    s,c,m=map(F,(s,c,m))
    if min(s,c,m)<0: raise ValueError('negative comparison weight')
    d=s*c+s*m+c*m
    if d<=0: raise ValueError('joint cut lacks sufficient anchors')
    return s*(c+m)/d,s*c/d

def ssum(x,y):return [a+b for a,b in zip(x,y)]
def sdiff(x,y):return [a-b for a,b in zip(x,y)]
def scl(x,k):return [k*a for a in x]
def cost(basis,H,Ys,Yc,Ym,k,m,x,y):
    def make(cs):
        A=zero(len(H),len(H))
        for a,B in zip(cs,basis): A=p.add(A,p.scale(B,a))
        return A
    total=F(0)
    for d,Y in ((sdiff(x,k),Ys),(sdiff(x,y),Yc),(sdiff(y,m),Ym)):
        Z=p.mat(make(d),Y); total+=hs(Z,H,Z)/2
    return total


def relative(K,omega2,x,y,q):
    """Independent closed form for rank-two relative Cayley readout."""
    a=1+q*q*x*y*omega2; b=q*(x-y)
    den=a*a+b*b*omega2
    return p.scale(p.add(p.scale(p.I,a*a-b*b*omega2),p.scale(K,2*a*b)),1/den),a,b,den


def experiment(H,C,Us,Uo,gamma=F(1)):
    cols=[]
    for x in ([1,0],[0,1]):
        z=p.mv(p.inv(H),p.mv(p.tr(C),scl(x,gamma)))
        w=p.mv(Us,z); compared=p.mv(p.inv(Uo),w)
        direct=p.frozen_probe(C,z,gamma); out=p.frozen_probe(C,compared,gamma)
        cols.append(ssum(scl(direct,2),out))
    return p.tr(cols)


def append(a,b):return [r+s for r,s in zip(a,b)]
def serial(A):return [[str(x) for x in r] for r in A]


def run():
    checks={}; witnesses={}
    def need(name,test):
        if not test: raise AssertionError(name)
        if name in checks: raise AssertionError('duplicate: '+name)
        checks[name]=True
    # All actual TLM source fixtures share the same H at p. The orientation
    # basis is the independently recovered m=1 curvature, not a kinetic fit.
    SV,lam,_=p.source(1,2)
    hh,cc,kk=p.geom(SV,lam); K0=p.point(kk); omega2=F(25,11664)
    need('generator square',p.mat(K0,K0)==p.scale(p.I,-omega2))
    for deform in (0,1,-1,2,5):
        sv,lm,_=p.source(deform,2); H,C,K=map(p.point,p.geom(sv,lm))
        need(f'm={deform}: actual source curvature',K==p.scale(K0,deform*deform))
        Y=p.mat(p.inv(H),p.tr(C)) # actual stationary source response columns
        k=F(deform*deform)
        for loads in ((1,1,1),(2,1,3),(3,2,0),(1,0,2),(0,1,2)):
            Ys,Yc,Ym=[copies(Y,n) for n in loads]
            s,c,m=[weights(H,Z) for Z in (Ys,Yc,Ym)]
            a,b=coefficients(s,c,m)
            tag=f'm={deform},records={loads}'
            need(tag+': weights from independent records', [s,c,m]==[n*weights(H,Y) for n in loads])
            need(tag+': ordered coefficients',0<=b<=a<=1)
            for mem in (F(0),F(-3),F(1,2)):
                t=tag+f',memory={mem}'
                X,Z=solve_joint([K0],H,Ys,Yc,Ym,[k],[mem]); x,y=X[0],Z[0]
                need(t+': joint block normal solve',x==mem+a*(k-mem) and y==mem+b*(k-mem))
                need(t+': pair force balance',s*(k-x)==c*(x-y)==m*(y-mem))
                E=cost([K0],H,Ys,Yc,Ym,[k],[mem],[x],[y])
                dx,dy=F(2,7),F(-4,9)
                direct=cost([K0],H,Ys,Yc,Ym,[k],[mem],[x+dx],[y+dy])-E
                exact=omega2*(s*dx*dx+c*(dx-dy)**2+m*dy*dy)/2
                need(t+': exact positive excess energy',direct==exact and exact>0)
                if all(loads) and k!=mem:
                    drops=[k-x,x-y,y-mem]; flow=s*drops[0]
                    need(t+': stiffness ratio reconstruction',[flow/d for d in drops]==[s,c,m] and all(d*flow>0 for d in drops))
                for q in (F(-1),F(0),F(1),F(2,3)):
                    u=t+f',q={q}'
                    Us=p.cayley(p.scale(K0,x),q); Uo=p.cayley(p.scale(K0,y),q)
                    W=p.mat(p.inv(Uo),Us);Wr,A,B,D=relative(K0,omega2,x,y,q)
                    need(u+': relative return exact',W==Wr and D==(1+omega2*q*q*x*x)*(1+omega2*q*q*y*y))
                    need(u+': both transports preserve source pairing',all(p.mat(p.mat(p.tr(T),H),T)==H for T in (Us,Uo,W)))
                    L=experiment(H,C,Us,Uo)
                    G=p.mat(p.mat(C,p.inv(H)),p.tr(C))
                    prediction=p.add(p.scale(G,2),p.mat(p.mat(p.mat(C,W),p.inv(H)),p.tr(C)))
                    need(u+': independent receive experiment',L==prediction and p.psd(p.sub(p.sym(L),G)))
                    need(u+': scalar signed prediction',p.sk(L)[0][1]==F(25,162)*2*A*B/D)
                    # Reverse q exchanges the sign only: same stored generators,
                    # rank two commute. Do not claim physical reversal of memory update.
                    Lr=experiment(H,C,p.inv(Us),p.inv(Uo))
                    need(u+': orientation transpose',Lr==p.tr(L))
                    if loads==(1,1,1) and mem==0 and q==1:
                        witnesses[f'source_{deform}']={'source_fraction':str(a),'observer_fraction':str(b),'X_s':str(x),'X_o':str(y),'relative_return':serial(W),'skew_12':str(p.sk(L)[0][1])}
                    if loads==(1,1,1) and deform==0 and mem==F(1,2) and q==1:
                        witnesses['actual_flat_lambda_with_memory']={'source':str(k),'prior_memory':str(mem),'X_s':str(x),'X_o':str(y),'skew_12':str(p.sk(L)[0][1])}
                    if loads==(3,2,0) and q and k!=mem:
                        need(u+': unanchored observer follows source',x==y==k and W==p.I and p.sk(L)==p.O)
                    if loads==(1,0,2) and q:
                        need(u+': uncoupled observer stays with memory',x==k and y==mem)
                # Exact memory handoff uses retained observer generator; same
                # current source after different earlier anchors predicts a distinct lag.
                if loads==(1,1,1) and deform==1 and mem==0:
                    r=mem; hist=[]
                    for n in range(1,6):
                        xs,ys=solve_joint([K0],H,Ys,Yc,Ym,[k],[r]); r=ys[0]; hist.append(str(r))
                        need(f'memory handoff {n}',r==k+(1-b)**n*(mem-k))
                    witnesses['memory_handoff']={'observer_generators':hist,'remaining_gap':str(k-r)}
    # Lift the selection through actual contextual lambda jets with different
    # independent column catalogs; weights may vary across source layers.
    def jet_selection(deform,depth):
        sv,lam,_=p.source(deform,depth+1); H,C,K=p.geom(sv,lam)
        Y=p.mat(p.inv(H),p.tr(C)); Ys=Y;Yc=[[r[0]] for r in Y];Ym=[[r[1]] for r in Y]
        s,c,m=[weights(H,Z) for Z in (Ys,Yc,Ym)];d=s*c+s*m+c*m
        a=s*(c+m)/d;b=s*c/d
        # Nonzero independently retained memory, compatible with H.
        M=p.scale(K,F(-1,2));Xs=p.add(M,p.scale(p.sub(K,M),a));Xo=p.add(M,p.scale(p.sub(K,M),b))
        Us=p.cayley(Xs,F(2,3));Uo=p.cayley(Xo,F(2,3));W=p.mat(p.inv(Uo),Us)
        G=p.mat(p.mat(C,p.inv(H)),p.tr(C));L=p.add(p.scale(G,2),p.mat(p.mat(p.mat(C,W),p.inv(H)),p.tr(C)))
        return H,C,K,M,s,c,m,Xs,Xo,W,L
    for deform in (1,2,5):
        H,C,K,M,s,c,m,Xs,Xo,W,L=jet_selection(deform,2)
        need(f'jet {deform}: matched force ledger through all layers',p.scale(p.sub(K,Xs),s)==p.scale(p.sub(Xs,Xo),c)==p.scale(p.sub(Xo,M),m))
        need(f'jet {deform}: metric-compatible relative return',p.mat(p.mat(p.tr(W),H),W)==H)
        for n in (0,1):
            Hn,Cn,Kn,Mn,sn,cn,mn,Xsn,Xon,Wn,Ln=jet_selection(deform,n)
            need(f'jet {deform}: depth {n} independent source replay',p.cut(Xs,n)==Xsn and p.cut(Xo,n)==Xon and p.cut(W,n)==Wn and p.cut(L,n)==Ln)
    # Rank-two universal formulation: half-turn even with nonzero joint lag,
    # and instantaneously flat source with retained loading history.
    R=[[F(0),F(-1)],[F(1),F(0)]]; H=C=p.I;Y=p.I
    for name,k,mem in (('opposed_memory_halfturn',F(3),F(-3)),('flat_source_with_memory',F(0),F(1)),('flat_source_without_memory',F(0),F(0))):
        x,y=solve_joint([R],H,Y,Y,Y,[k],[mem]); x=x[0];y=y[0]
        Us,Uo=p.cayley(p.scale(R,x),F(1)),p.cayley(p.scale(R,y),F(1))
        W,A,B,D=relative(R,F(1),x,y,F(1)); L=experiment(H,C,Us,Uo)
        need(name+': closed form',p.mat(p.inv(Uo),Us)==W)
        if name=='opposed_memory_halfturn':need(name+': hidden skew',x==1 and y==-1 and A==0 and W==p.scale(p.I,-1) and p.sk(L)==p.O)
        elif name=='flat_source_with_memory':need(name+': nonzero skew',x==F(1,3) and y==F(2,3) and p.sk(L)!=p.O)
        else:need(name+': true flat reading',W==p.I and p.sk(L)==p.O)
        witnesses[name]={'source_generator':str(x),'observer_generator':str(y),'relative_return':serial(W),'skew_12':str(p.sk(L)[0][1])}
    # General skew-carrier controls. A one-direction record in R^3 cannot
    # see rotations in its orthogonal plane; all three links blind together.
    H3=identity(3); basis=[]
    for i,j in ((0,1),(0,2),(1,2)):
        R3=zero(3,3);R3[i][j]=-1;R3[j][i]=1;basis.append(R3)
    e1=[[F(1)],[F(0)],[F(0)]]
    try:solve_joint(basis,H3,e1,e1,e1,[1,2,3],[0,0,0])
    except ValueError:need('rank-three blind record rejects singular selection',True)
    else:need('rank-three blind record rejects singular selection',False)
    Y3=identity(3)
    X,Z=solve_joint(basis,H3,Y3,Y3,Y3,[1,2,3],[0,0,0])
    need('rank-three full records select unique generator',X==[F(2,3),F(4,3),F(2)] and Z==[F(1,3),F(2,3),F(1)])
    # Non-orthogonal calibrated common frame invariance of the normal system.
    H=p.I; Y=p.I; R=[[F(0),F(-1)],[F(1),F(0)]]
    T=[[F(2),F(1)],[F(1),F(1)]]; Ti=p.inv(T)
    hp=p.mat(p.mat(p.tr(Ti),H),Ti); rp=p.mat(p.mat(T,R),Ti); yp=p.mat(T,Y)
    need('typed common frame covariance',solve_joint([rp],hp,yp,yp,yp,[3],[-2])==solve_joint([R],H,Y,Y,Y,[3],[-2]))
    # Same ratios despite common multiplicity; relative readout alone cannot
    # identify both actual source and observer generators.
    need('common load scaling invisibility',coefficients(1,2,3)==coefficients(7,14,21))
    # Different positive edge counts, same relative Cayley response for q=1
    # and unit R: choose scalar x,y from rational tangent-addition relation.
    W1,*_=relative(R,F(1),F(1,2),F(1,5),F(1))
    W2,*_=relative(R,F(1),F(2,3),F(1,3),F(1))
    need('relative return alone does not recover two generators',W1==W2)
    # Missing all anchors/couplings: reject, don't return an arbitrary zero.
    try:coefficients(F(0),F(1),F(0))
    except ValueError:need('unanchored selection rejected',True)
    else:need('unanchored selection rejected',False)
    try:coefficients(F(-1),F(2),F(3))
    except ValueError:need('negative comparison load rejected',True)
    else:need('negative comparison load rejected',False)
    digest=hashlib.sha256(json.dumps(sorted(checks),separators=(',',':')).encode()).hexdigest()
    return {'schema':'publications.nto-observer-selection.v1','status':'EXACT_FINITE_CONTROLS_PASS','arithmetic':'Python 3.12 Fraction, frozen NTO-7 source reconstruction','parent_commit':'d52bda20a5c2e236e23c9e811f146d4695d506b8','scope':'stationary native quadratic generator mismatch and recorded memory handoff; no unique universal law or material measurement','count':len(checks),'check_name_list_sha256':digest,'witnesses':witnesses}


def main():
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=ap.parse_args()
    r=run(); data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode();path=Path(__file__).with_name('OBSERVER_SELECTION_CERTIFICATE.json')
    if args.write:path.write_bytes(data)
    elif path.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for name,w in r['witnesses'].items():print(name,w.get('skew_12',w.get('remaining_gap')))
if __name__=='__main__':main()
