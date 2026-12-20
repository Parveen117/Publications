#!/usr/bin/env python3
"""Exact NTO-31--36 controls for lossless cuts, mirror closure and tagged resource.
Uses the frozen NTO-25 verifier, Fraction and rational source jets.
No floating point, root estimates by rounding, or external packages.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import verify_word_selection as w
p,i=w.p,w.i
mul,sq,scale=w.mul,w.sq,w.scale
I,O=p.I,p.O


def complement(P): return p.sub(I,P)
def involution(P): return p.sub(scale(P,2),I)
def project_pair(Q,X):
    R=complement(Q)
    return p.add(mul(mul(Q,X),Q),mul(mul(R,X),R)),p.add(mul(mul(Q,X),R),mul(mul(R,X),Q))
def read(P,Q,J): return 2*i.trace(mul(P,Q))-1,w.score(P,Q,J)
def make_cut(N,A,d,s): return scale(p.add(I,p.add(scale(N,d),scale(A,s))),F(1,2))
def rational_circle(t): return (1-t*t)/(1+t*t),2*t/(1+t*t)
def rot(z,s,J): return p.add(scale(I,z),scale(J,s))
def conj(W,X,H): return mul(mul(W,X),i.adjoint(W,H))
def half_angle(a,b,u): return (a-b)*u/(1+a*b*u*u)
def jsonhash(obj): return hashlib.sha256(json.dumps(obj,separators=(',',':')).encode()).hexdigest()


def replay():
    checks=set(); witnesses={}
    def need(k,v):
        if not v: raise AssertionError(k)
        if k in checks: raise AssertionError('duplicate '+k)
        checks.add(k)
    vals=[F(-3),F(-2),F(-1),F(-1,2),F(0),F(1,2),F(1),F(2),F(3)]
    for m in (-5,-2,-1,1,2,4,5):
        H,C,K,P,omega,J,Qplus=w.source(m,2)
        N=involution(P); A=mul(J,N); Qminus=complement(Qplus)
        tag=f'actual m={m} jet2'
        need(tag+' mirror involution and covariance',sq(A)==I and i.adjoint(A,H)==A and mul(mul(A,P),A)==complement(P))
        need(tag+' mirror reverses orientation',mul(mul(A,J),A)==scale(J,-1))
        need(tag+' signed mirror eigenprojectors',Qplus==scale(p.add(I,A),F(1,2)) and Qminus==scale(p.sub(I,A),F(1,2)))
        # Original second port is a rival cut, defined independently of the selected one.
        B=mul(p.inv(H),p.tr(C)); Qold=i.rank1(H,[[r[1]] for r in B])
        candidates=[('old',Qold),('P',P),('Pbar',complement(P)),('Qplus',Qplus),('Qminus',Qminus)]
        candidates += [(f'r={t}',make_cut(N,A,*rational_circle(t))) for t in vals]
        for name,Q in candidates:
            sub=tag+' '+name
            d,s=read(P,Q,J); M=involution(Q); D,S=project_pair(Q,N)
            need(sub+' valid rank-one cut',sq(Q)==Q and i.adjoint(Q,H)==Q and i.trace(Q)==1)
            need(sub+' exact circle of information',d*d+s*s==1 and M==p.add(scale(N,d),scale(A,s)))
            need(sub+' full signed reconstruction',make_cut(N,A,d,s)==Q)
            need(sub+' diagonal equals d times cut involution',D==scale(M,d))
            need(sub+' disjoint ledger reconstructs full distinction',p.add(D,S)==N and i.hsp(D,S,H)==0)
            need(sub+' normalized information conservation',i.norm2(D,H)==2*d*d and i.norm2(S,H)==2*s*s and i.norm2(N,H)==2)
            need(sub+' mirror-stationary iff neutral', (mul(mul(A,Q),A)==Q)==(d==0))
            need(sub+' local source-label indistinguishability iff neutral', (project_pair(Q,P)[0]==project_pair(Q,complement(P))[0])==(d==0))
            need(sub+' seam retains exact signed distinction',w.score(P,Q,J)==s and i.norm2(p.bracket(P,Q),H)==s*s/2)
            need(sub+' exact projector residual and sign ambiguity',i.norm2(p.sub(Q,Qplus),H)==1-s and i.norm2(p.sub(Q,Qminus),H)==1+s)
            need(sub+' complement flips both signed readings',read(P,complement(Q),J)==(-d,-s))
            d0,s0=d.at(),s.at()
            if s0>=0:
                need(sub+' positive-sheet quantitative bound',d0*d0/2<=1-s0<=d0*d0)
            if name=='old':
                witnesses[str(m)]={'old_contact':str((1+d0)/2),'old_signed_bias':str(d0),'old_signed_seam':str(s0),'old_diagonal_information':str(d0*d0),'old_seam_information':str(s0*s0)}
        for j in (0,1):
            h,c,k,pp,om,jj,qq=w.source(m,j)
            nn=involution(pp); aa=mul(jj,nn)
            need(tag+f' depth {j} mirror and neutral aperture recomputation',p.cut(A,j)==aa and p.cut(Qplus,j)==qq)
            D,S=project_pair(Qplus,N); DD,SS=project_pair(qq,nn)
            need(tag+f' depth {j} conserved signed distinction',p.cut(D,j)==DD and p.cut(S,j)==SS and DD==O and SS==nn)
        # Exact co-ordinate covariance, nonorthogonal frame.
        H,P,J,A,Qplus=map(p.point,(H,P,J,A,Qplus));N=involution(P)
        T=[[F(2),F(1)],[F(1),F(1)]];Ti=p.inv(T)
        Ht=mul(mul(p.tr(Ti),H),Ti)
        tt=lambda X:mul(mul(T,X),Ti)
        need(tag+' nonorthogonal frame mirror',tt(A)==mul(tt(J),involution(tt(P))) and i.adjoint(tt(A),Ht)==tt(A))
        need(tag+' all information in seam is covariant',project_pair(tt(Qplus),tt(N))==(O,tt(N)))
        for t in vals:
            Q=make_cut(N,A,*rational_circle(t));ds=read(P,Q,J)
            for r in (F(-1),F(0),F(1),F(2)):
                z,s=rational_circle(r);U=rot(z,s,J)
                stem=tag+f' aperture={t}, word={r}'
                need(stem+' lawful rotation preserves complete carrier',i.adjoint(U,H)==p.inv(U) and p.det(U)==1)
                need(stem+' exchange iff signed quarter-turn',(conj(U,Q,H)==complement(Q))==(z==0))
                need(stem+' exchange independent of aperture', (conj(U,Q,H)==complement(Q))==(conj(U,P,H)==complement(P)))
                need(stem+' invariant source-record norm',i.norm2(conj(U,N,H),H)==2 and read(conj(U,P,H),conj(U,Q,H),J)==ds)
        need(tag+' two exchanges hidden central sign',sq(J)==scale(I,-1) and conj(sq(J),P,H)==P and sq(J)!=I)
        need(tag+' four exchanges complete matrix closure',sq(sq(J))==I)
        need(tag+' reflection counterexample excluded by orientation-preserving catalogue',conj(A,P,H)==complement(P) and p.det(A)==-1 and sq(A)==I)
    # No lossless selection without neutrality: P, Q+ have identical total ledgers.
    H=I;P=[[F(1),F(0)],[F(0),F(0)]];J=[[F(0),F(-1)],[F(1),F(0)]];N=involution(P);A=mul(J,N)
    Q=w.aperture(P,J);Qm=complement(Q)
    need('neutral pair has opposite signed seam but identical unsigned ledger',read(P,Q,J)==(0,1) and read(P,Qm,J)==(0,-1))
    need('closure and conservation allow direct record and pure seam record',project_pair(P,N)==(N,O) and project_pair(Q,N)==(O,N))
    need('strict full return target is identity not exchange',conj(I,Q,H)==Q and conj(J,Q,H)==Qm)
    # Orthogonal tag and amplitude readout in normalized residual space.
    for u in (F(-2),F(-1,3),F(0),F(1,4),F(1),F(3,2)):
        r=[[F(1)],[u]];r0=[[F(1)],[F(0)]];r1=[[F(0)],[u]]
        need(f'orthogonal tag additivity u={u}',p.mat(p.tr(r),r)[0][0]==1+u*u and p.mat(p.tr(r0),r1)[0][0]==0)
    # Root bracketing is exact: monotone rational t(u) on the rising branch.
    a,b=F(3,4),F(1,4);delta=a-b
    R2=w.Ring(F(2)); R3=w.Ring(F(3))
    targets={2:R2(-1,1),3:R3(2,-1)}
    bounds={2:(F(976,1000),F(977,1000)),3:(F(568,1000),F(569,1000))}
    energies={}
    need('balanced one-block exchange impossible',delta*delta-4*a*b<0)
    for n,t in targets.items():
        lo,hi=bounds[n]
        need(f'n={n} rising branch bracket',0<lo<hi and a*b*hi*hi<1)
        need(f'n={n} exact rational bracket for smaller root',w.sign(t-t.r(half_angle(a,b,lo)))>0 and w.sign(t-t.r(half_angle(a,b,hi)))<0)
        disc=t.r(delta*delta)-4*a*b*t*t
        need(f'n={n} finite algebraic word feasible',w.sign(disc)>0)
        E=w.Ring(disc,t.r); U=E(2*t); D=E(delta,1)
        need(f'n={n} homogeneous quadratic root',E(t)*a*b*U*U-delta*U*D+E(t)*D*D==0)
        sa,sb,sd=w.cayley_pair(a,U,D);oa,ob,od=w.cayley_pair(b,U,D)
        x=oa*sa+ob*sb;y=oa*sb-ob*sa;z=od*sd
        xx,yy=w.cpow(x,y,n)
        need(f'n={n} exact composed exchange word',xx==0 and yy==z**n)
        need(f'n={n} reverse word achieves minus J',w.cpow(x,-y,n)==(xx,-yy))
        energies[n]=(n*lo*lo,n*hi*hi)
    E2,E3=energies[2],energies[3]
    gap=(E2[0]-E3[1],E2[1]-E3[0])
    need('exact two versus three threshold enclosed',F(93,100)<gap[0]<gap[1]<F(95,100))
    need('unit tag overhead wins globally against three blocks',2+E2[1]<3+E3[0])
    need('unit tag overhead wins globally against four or more blocks',2+E2[1]<4)
    need('half unit tag overhead makes three better than two',F(3,2)+E3[1]<1+E2[0])
    # Exact four-block rising-branch bound via the rational double-angle map.
    # tan(theta_4)=2*t4/(1-t4^2)=tan(theta_2/2)=t2.
    def doubled(u):
        t=half_angle(a,b,u)
        return 2*t/(1-t*t)
    lo4,hi4=F(4,10),F(42,100)
    need('four blocks exact amplitude bracket by half angle',w.sign(targets[2]-R2(doubled(lo4)))>0 and w.sign(targets[2]-R2(doubled(hi4)))<0)
    need('four blocks reduce untagged linear amplitude',4*hi4<2*bounds[2][0])
    need('four blocks reduce untagged quadratic amplitude',4*hi4*hi4<E2[0])
    witnesses['balanced_resource']={
        'u2_open_rational_bounds':list(map(str,bounds[2])),
        'u3_open_rational_bounds':list(map(str,bounds[3])),
        'E2_minus_E3_open_bounds':list(map(str,gap)),
        'unit_tag_cost_minimum_blocks':2,
        'half_unit_tag_cost_two_not_optimal':True,
        'zero_tag_cost_split_improves':True}
    return {'schema':'publications.nto-closure-selection.v1','status':'EXACT_FINITE_CONTROLS_PASS',
            'arithmetic':'Fraction, contextual rational jets, exact formal quadratic rings and signed rational root brackets',
            'parent_commit':'1df24ff0f1630038a87a1929c906bd8e035a7cfe',
            'scope':'rank-two conservative ledger, declared source-label neutrality and exchange closure, conditional tagged resource objective; no universal material law',
            'count':len(checks),'check_name_list_sha256':jsonhash(sorted(checks)),'witnesses':witnesses}

def main():
    ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=ap.parse_args()
    r=replay(); data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode()
    f=HERE/'CLOSURE_SELECTION_CERTIFICATE.json'
    if args.write:f.write_bytes(data)
    elif f.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for k,v in r['witnesses'].items():print(k,v)

if __name__=='__main__':main()
