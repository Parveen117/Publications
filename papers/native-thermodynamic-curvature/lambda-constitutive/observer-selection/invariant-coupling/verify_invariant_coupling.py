#!/usr/bin/env python3
"""Exact NTO-19--24 controls for span-normalized cut-word interaction.
The frozen NTO-7 and NTO-13 verifiers supply actual lambda sources and
ordinary comparison operations. All calculations are Fraction/finite jets.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent.parent))
sys.path.insert(0,str(HERE.parent))
import verify_lambda_constitutive as p
import verify_observer_selection as o


def trace(A):return sum((A[i][i] for i in range(len(A))),F(0))
def inv(A):
    if len(A)==2:return p.inv(A)
    n=len(A)
    return p.tr([o.solve(A,[F(i==j) for i in range(n)]) for j in range(n)])
def adjoint(A,H):return p.mat(p.mat(inv(H),p.tr(A)),H)
def hsp(A,B,H):return trace(p.mat(adjoint(A,H),B))
def norm2(A,H):return hsp(A,A,H)
def projector(H,Y):
    """Unweighted support: greedily find independent columns by Gram rank.
    Duplicate/scale/representation changes in Y do not reweight the support.
    """
    n=len(H); cols=[]
    for v in p.tr(Y):
        V=p.tr(cols+[v]); gram=p.mat(p.mat(p.tr(V),H),V)
        try:iv=inv(gram)
        except ValueError:continue
        except ZeroDivisionError:continue
        cols.append(v)
    if not cols:return o.zero(n,n)
    V=p.tr(cols); G=p.mat(p.mat(p.tr(V),H),V)
    return p.mat(p.mat(p.mat(V,inv(G)),p.tr(V)),H)


def rank1(H,v):
    g=p.mat(p.mat(p.tr(v),H),v)[0][0]
    return p.scale(p.mat(p.mat(v,p.tr(v)),H),1/g)

def word(P,Q,n=1):
    T=o.identity(len(P)); A=p.mat(Q,P)
    for _ in range(n):T=p.mat(A,T)
    return T

def load(H,T):return norm2(T,H)
def op_gram(H,T,basis):
    D=[p.mat(B,T) for B in basis]
    return [[hsp(A,B,H) for B in D] for A in D]
def blocks(S,C,M):
    neg=p.scale(C,-1)
    return [a+b for a,b in zip(p.add(S,C),neg)]+[a+b for a,b in zip(neg,p.add(C,M))]
def stationary(H,Ts,Tc,Tm,basis,k,m):
    S,C,M=[op_gram(H,T,basis) for T in (Ts,Tc,Tm)]
    A=blocks(S,C,M); sol=o.solve(A,p.mv(S,k)+p.mv(M,m));n=len(basis)
    return sol[:n],sol[n:]

def cost(H,Ts,Tc,Tm,R,k,m,x,y):
    return sum((norm2(p.mat(p.scale(R,d),T),H) for d,T in ((k-x,Ts),(x-y,Tc),(y-m,Tm))),F(0))/2

def serial(A):return [[str(x) for x in row] for row in A]


def replay():
    checks={};witnesses={}
    def need(name,test):
        if not test:raise AssertionError(name)
        if name in checks:raise AssertionError('duplicate: '+name)
        checks[name]=True
    sv,lm,_=p.source(1,2);h,c,k=p.geom(sv,lm);K0=p.point(k);omega2=F(25,11664)
    for m in (-5,-2,-1,0,1,2,4,5):
        sv,lm,_=p.source(m,2);H,C,K=map(p.point,p.geom(sv,lm));B=p.mat(inv(H),p.tr(C))
        v1,v2=([[r[i]] for r in B] for i in (0,1));P,Q=projector(H,v1),projector(H,v2);I=p.I
        tag=f'm={m}'
        for j,Z in enumerate((P,Q)):
            need(tag+f': cut {j} is self-adjoint rank-one projector',adjoint(Z,H)==Z and p.mat(Z,Z)==Z and trace(Z)==1)
        need(tag+': duplicate and scale invariance',projector(H,p.tr([p.flat(v1),p.flat(p.scale(v1,-3)),p.flat(v1)]))==P)
        need(tag+': full probe span',projector(H,B)==I and projector(H,p.mat(B,[[2,1],[1,1]]))==I)
        need(tag+': empty probe span',projector(H,[[],[]])==p.O)
        need(tag+': common metric scale cancels',projector(p.scale(H,7),v1)==P)
        Pm, Qm=p.sub(I,P),p.sub(I,Q)
        T=word(P,Q);t=load(H,T);expected=F((m-1)**2,(m-1)**2+9)
        need(tag+': actual source invariant coupling',t==trace(p.mat(P,Q))==expected)
        need(tag+': reversed direction equal scalar strength',load(H,word(Q,P))==t)
        need(tag+': complementary recognition ledger',load(H,word(P,Qm))+t==1 and load(H,word(Pm,Q))+t==1)
        # Native EMK trace scalar of normalized involutions.
        N=p.sub(p.scale(P,2),I);M=p.sub(p.scale(Q,2),I)
        need(tag+': native involution scalar formula',p.mat(N,N)==I and p.mat(M,M)==I and t==(1+trace(p.mat(N,M))/2)/2)
        comm=p.bracket(P,Q)
        need(tag+': commutator maximum/45-degree identity',norm2(comm,H)==2*t*(1-t)==F(1,2)-2*(t-F(1,2))**2)
        if m in (-2,4):need(tag+': equal complementary contact and anticommuting involutions',t==F(1,2) and p.add(p.mat(N,M),p.mat(M,N))==p.O)
        if 0<t<1:need(tag+': squared-overlap alternative fails ledger',t*t+(1-t)**2<1)
        for n in (1,2,3,4):need(tag+f': ordered repeat word {n}',load(H,word(P,Q,n))==t**(2*n-1))
        Tr=[[F(2),F(1)],[F(1),F(1)]];Ti=inv(Tr);Hp=p.mat(p.mat(p.tr(Ti),H),Ti)
        Pp=projector(Hp,p.mat(Tr,v1));Qp=projector(Hp,p.mat(Tr,v2))
        need(tag+': nonorthogonal common frame covariance',Pp==p.mat(p.mat(Tr,P),Ti) and Qp==p.mat(p.mat(Tr,Q),Ti) and load(Hp,word(Pp,Qp))==t)
        for n in (1,2):
            Ts,Tc,Tm=P,word(P,Q,n),Q
            sigma,con,nu=[load(H,Z) for Z in (Ts,Tc,Tm)]
            a,b=o.coefficients(sigma,con,nu)
            need(tag+f': invariant word {n} fractions',sigma==nu==1 and con==t**(2*n-1) and a==(1+con)/(1+2*con) and b==con/(1+2*con))
            for mem in (F(0),F(-3),F(1,2)):
                d=F(m*m);x,y=stationary(H,Ts,Tc,Tm,[K0],[d],[mem]);x=x[0];y=y[0]
                name=tag+f',n={n},mem={mem}'
                need(name+': independent invariant Gram solve',x==mem+a*(d-mem) and y==mem+b*(d-mem))
                need(name+': native coupling current',sigma*(d-x)==con*(x-y)==nu*(y-mem))
                e=cost(H,Ts,Tc,Tm,K0,d,mem,x,y);dx,dy=F(2,7),F(-4,9)
                delta=cost(H,Ts,Tc,Tm,K0,d,mem,x+dx,y+dy)-e
                need(name+': invariant norm excess exact',delta==omega2*(sigma*dx*dx+con*(dx-dy)**2+nu*dy*dy)/2 and delta>0)
                # At 0<=t<=1 one-step anchoring yields bounded fractions.
                need(name+': anchored fractions in allowed range',F(2,3)<=a<=1 and 0<=b<=F(1,3))
                for q in (F(-1),F(0),F(1),F(2,3)):
                    Us=p.cayley(p.scale(K0,x),q);Uo=p.cayley(p.scale(K0,y),q);W,A,Delt,D=o.relative(K0,omega2,x,y,q)
                    L=o.experiment(H,C,Us,Uo); G=p.mat(p.mat(C,inv(H)),p.tr(C))
                    z=name+f',q={q}'
                    need(z+': independently computed relative return',p.mat(inv(Uo),Us)==W)
                    need(z+': exact signed invariant coupling response',p.sk(L)[0][1]==F(25,162)*2*A*Delt/D and p.psd(p.sub(p.sym(L),G)))
                    need(z+': observer reversal and paired output',o.experiment(H,C,inv(Us),inv(Uo))==p.tr(L))
                    if n==1 and mem==0 and q==1:
                        witnesses[str(m)]={'cut_overlap':str(t),'complement':str(1-t),'source_fraction':str(a),'observer_fraction':str(b),'skew12':str(p.sk(L)[0][1]),'first_cut':serial(P),'second_cut':serial(Q)}
                    if m==0 and n==1 and mem==F(1,2) and q==1:
                        witnesses['flat_source_memory']={'overlap':str(t),'skew12':str(p.sk(L)[0][1])}
    need('equal native curvature but unequal recognized contact',witnesses['1']['cut_overlap']=='0' and witnesses['-1']['cut_overlap']=='4/13' and witnesses['1']['skew12']!=witnesses['-1']['skew12'])
    # General operator cost is not universally selected by scalar trace.
    H=o.identity(3);P=[[1,0,0],[0,0,0],[0,0,0]];Q=[[0,0,0],[0,1,0],[0,0,0]]
    R23=[[0,0,0],[0,0,-1],[0,1,0]]
    need('equal scalar loads can hide different higher-rank generators',load(H,P)==load(H,Q)==1 and norm2(p.mat(R23,P),H)==0 and norm2(p.mat(R23,Q),H)==1)
    # Complementary cuts are additive for the transfer itself. After a general
    # generator the two previously orthogonal components can meet again.
    U=rank1(H,[[F(1)],[F(0)],[F(1)]]);V=p.sub(H,U);R12=[[0,-1,0],[1,0,0],[0,0,0]]
    A=p.mat(R12,p.mat(U,P));B=p.mat(R12,p.mat(V,P))
    need('general generator requires seam cross term',norm2(p.mat(R12,P),H)==norm2(A,H)+norm2(B,H)+2*hsp(A,B,H) and hsp(A,B,H)!=0)
    need('general complementary transfer ledger still holds',load(H,p.mat(U,P))+load(H,p.mat(V,P))==1)
    # Orthogonal splitting exact on the unit normalized residual and
    # homogeneous degree two, versus an invariant quartic alternative.
    X=[[F(3)],[F(4)]];H2=p.I;e1=[[F(1)],[F(0)]];e2=[[F(0)],[F(1)]]
    A=p.mat(rank1(H2,e1),X);B=p.mat(rank1(H2,e2),X)
    xx=p.mat(p.mat(p.tr(X),H2),X)[0][0];aa=p.mat(p.tr(A),A)[0][0];bb=p.mat(p.tr(B),B)[0][0]
    need('orthogonal ledger uniquely excludes quartic alternative',xx==aa+bb and xx*xx!=aa*aa+bb*bb)
    rot=[[F(0),F(-1)],[F(1),F(0)]];P1=rank1(H2,e1)
    need('isotropic carrier cannot select this rank-one cut invariantly',p.mat(p.mat(rot,P1),p.tr(rot))==p.sub(p.I,P1) and P1!=p.sub(p.I,P1))
    # Construct on the actual finite TLM jet ring, avoiding a division by
    # overlap (which may be zero at the point). Projector ranks stay constant.
    def jets(m,n):
        sv,lam,_=p.source(m,n+1);H,C,K=p.geom(sv,lam);B=p.mat(inv(H),p.tr(C))
        P,Q=[rank1(H,[[r[i]] for r in B]) for i in (0,1)];t=trace(p.mat(P,Q));d=1+2*t
        a,b=(1+t)/d,t/d;M=p.scale(K,F(-1,2));Xs=p.add(M,p.scale(p.sub(K,M),a));Xo=p.add(M,p.scale(p.sub(K,M),b))
        Us=p.cayley(Xs,F(1));Uo=p.cayley(Xo,F(1));W=p.mat(inv(Uo),Us);G=p.mat(p.mat(C,inv(H)),p.tr(C));L=p.add(p.scale(G,2),p.mat(p.mat(p.mat(C,W),inv(H)),p.tr(C)))
        return H,P,Q,t,Xs,Xo,W,L
    for m in (-1,1,4):
        H,P,Q,t,Xs,Xo,W,L=jets(m,2)
        need(f'jet {m}: analytical source contact germ',t==(m-1)**2/(p.det(H)+(m-1)**2))
        need(f'jet {m}: idempotence and orthogonal-complement ledger',p.mat(P,P)==P and p.mat(Q,Q)==Q and t+trace(p.mat(P,p.sub(p.I,Q)))==1)
        need(f'jet {m}: exact relative metric preservation',p.mat(p.mat(p.tr(W),H),W)==H)
        for n in (0,1):
            h,p1,q1,t1,x,y,w,l=jets(m,n)
            need(f'jet {m}: depth {n} recomputes source, contact and selected dynamics',p.cut(P,n)==p1 and p.cut(Q,n)==q1 and t.cut(n)==t1 and p.cut(Xs,n)==x and p.cut(Xo,n)==y and p.cut(W,n)==w and p.cut(L,n)==l)
        if m==1:
            need('m=1 structural contact zero throughout retained TLM germ',t.at()==0 and not t.c)
            witnesses['m1_structural_zero_contact_jet']={str(k):str(v) for k,v in sorted(t.c.items())}
    # An independently differentiated quartic perturbation of m=1 keeps
    # point H and first source H jet but opens contact in higher layers.
    n=5;s=p.Jet(n,{(1,0):1});v=p.Jet(n,{(0,1):1})
    u=10*s-10*v+s*s+s*v+F(5,2)*v*v+s*s*v/2+s*s*v*v
    HH=[[u.d(i).d(j) for j in (0,1)] for i in (0,1)];a,b=HH[0];c=HH[1][1]
    PR=-u.d(1).cut(3);S,V=(1+s).cut(3),(1+v).cut(3);D=a*c-b*b
    lm=(-S*D/c,-S*a,-V*c,-V*D/a,PR/c,PR*a/D)
    H,C,K=p.geom((S,V),lm);B=p.mat(inv(H),p.tr(C));P,Q=[rank1(H,[[r[i]] for r in B]) for i in (0,1)];t=trace(p.mat(P,Q))
    need('quartic perturbation preserves m=1 point H and source curvature',p.point(H)==[[2,1],[1,5]] and p.point(K)==K0 and p.point(C)==[[2,1],[0,5]])
    need('quartic perturbation opens hidden higher contact',t.at()==0 and bool(t.c))
    witnesses['quartic_zero_point_contact_jet']={str(k):str(v) for k,v in sorted(t.c.items())}
    # Exact full-basis contact in R^3 resolves normal block, same scalar rank-one
    # anchors can be blind even with positive row-level contact.
    basis=[]
    for i,j in ((0,1),(0,2),(1,2)):
        A=o.zero(3,3);A[i][j]=-1;A[j][i]=1;basis.append(A)
    try:stationary(H3:=o.identity(3),P3:=projector(H3,[[1],[0],[0]]),P3,P3,basis,[1,2,3],[0,0,0])
    except ValueError:need('rank-deficient invariant operator stiffness rejected',True)
    else:need('rank-deficient invariant operator stiffness rejected',False)
    x,y=stationary(H3,H3,H3,H3,basis,[1,2,3],[0,0,0])
    need('complete cuts resolve higher-rank normal system',x==[F(2,3),F(4,3),F(2)] and y==[F(1,3),F(2,3),F(1)])
    digest=hashlib.sha256(json.dumps(sorted(checks),separators=(',',':')).encode()).hexdigest()
    return {'schema':'publications.nto-invariant-coupling.v1','status':'EXACT_FINITE_CONTROLS_PASS','arithmetic':'Python Fraction, frozen NTO-7 and NTO-13 controls, contextual jets','parent_commit':'1f8060668d324b0bde218493339c88c9f4beec63','scope':'orthogonal-additive, isotropic, span-normalized cut-word ledger and declared feedback graph/protocol; no unique material law or absolute constants','count':len(checks),'check_name_list_sha256':digest,'witnesses':witnesses}


def main():
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=ap.parse_args()
    r=replay();data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode();path=HERE/'INVARIANT_COUPLING_CERTIFICATE.json'
    if args.write:path.write_bytes(data)
    elif path.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for k,w in r['witnesses'].items():print(k,w.get('cut_overlap',w.get('overlap')),w.get('skew12',w))
if __name__=='__main__':main()
