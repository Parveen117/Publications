#!/usr/bin/env python3
"""Exact NTO-43--48: selection identifiability, connected calibration and fidelity budget."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import verify_dynamic_realization as d
c,w,p,i=d.c,d.w,d.p,d.i
I,O=p.I,p.O
mul,scale,add,sub=d.mul,d.scale,d.add,d.sub


def rank(A):
    A=[[F(x) for x in row] for row in A]
    r=0
    for k in range(len(A[0])):
        j=next((j for j in range(r,len(A)) if A[j][k]),None)
        if j is None:continue
        A[r],A[j]=A[j],A[r];v=A[r][k]
        A[r]=[x/v for x in A[r]]
        for j in range(r+1,len(A)):
            v=A[j][k]
            if v:A[j]=[a-v*b for a,b in zip(A[j],A[r])]
        r+=1
        if r==len(A):break
    return r


def invariants_dimension(actions):
    n=len(actions[0]);pairs=[(a,b) for a in range(n) for b in range(a,n)]
    basis=[]
    for a,b in pairs:
        X=d.zero(n);X[a][b]=X[b][a]=F(1);basis.append(X)
    rows=[]
    for U in actions:
        residuals=[sub(mul(mul(p.tr(U),X),U),X) for X in basis]
        rows.extend([[Y[a][b] for Y in residuals] for a,b in pairs])
    return len(pairs)-rank(rows)


def local(J,k):
    R=d.eye(6)
    for a in range(2):
        for b in range(2):R[2*k+a][2*k+b]=J[a][b]
    return R


def mix(a,b,q):
    R=d.eye(6);z,t=c.rational_circle(q)
    for j in range(2):
        R[2*a+j][2*a+j]=R[2*b+j][2*b+j]=z
        R[2*a+j][2*b+j]=-t;R[2*b+j][2*a+j]=t
    return R


def Hweights(H,weights):
    return d.diag(d.diag(scale(H,weights[0]),scale(H,weights[1])),scale(H,weights[2]))


def preserve(U,H):return mul(mul(p.tr(U),H),U)==H


def poly(x):
    y=2*x+F(8,5);a=(16+3*x)**2
    return y*(a-64*x)**2-4*x*a*(16+3*y)**2


def total_half_tangent_squared(x):
    a=(16+3*x)**2
    return 256*x*a/(a-64*x)**2


def eta(x):
    t=total_half_tangent_squared(x)
    return 4*t/(1+t)**2


def replay():
    checks=set();obs={}
    def need(k,v):
        if not v:raise AssertionError(k)
        if k in checks:raise AssertionError('duplicate '+k)
        checks.add(k)
    for m in (-5,-2,-1,1,2,4,5):
        H,C,K,P,om,J,Q=w.source(m,2)
        A=mul(J,c.involution(P));E=Q;B=c.complement(E)
        tag=f'm={m} jet2'
        for alpha in (F(-1),F(0),F(1,2),F(1),F(2)):
            for beta in (F(-1),F(0),F(1,2),F(1),F(2)):
                D=add(scale(E,alpha),scale(B,beta))
                g=d.block(O,scale(D,-1),D,O)
                z1,t1=c.rational_circle(alpha);z2,t2=c.rational_circle(beta)
                R=add(scale(E,z1),scale(B,z2));S=add(scale(E,t1),scale(B,t2))
                U=d.block(R,scale(S,-1),S,R);H4=d.diag(H,H)
                k=tag+f' alpha={alpha},beta={beta}'
                need(k+' mirror parity equivariance',p.bracket(D,A)==O)
                need(k+' both coupled generators permitted',add(mul(p.tr(g),H4),mul(H4,g))==d.zero(4))
                need(k+' exact conservative Cayley realization',mul(U,sub(d.eye(4),g))==add(d.eye(4),g) and preserve(U,H4))
                need(k+' exact common-mode rejection iff alpha zero',(mul(D,E)==O)==(alpha==0))
                need(k+' exact mirror-odd separation iff beta nonzero',(mul(D,B)!=O)==(beta!=0))
                need(k+' uniquely normalized common-mode-null map',(D==B)==(alpha==0 and beta==1))
                if alpha==0 and beta in (F(-1),F(1)):
                    need(k+' complete odd routing selected after calibration',R==E and S==scale(B,beta))
                if alpha==1 and beta==0:
                    need(k+' lawful mirror-even-only comparator rival',R==B and S==E)
        H,J=map(p.point,(H,J));acts=[local(J,k) for k in range(3)]
        U01=mix(0,1,F(1,2));U12=mix(1,2,F(2,3));H6=Hweights(H,(1,1,1))
        stem=f'm={m} calibration'
        need(stem+' all calibration gates preserve normalized joint metric',all(preserve(U,H6) for U in acts+[U01,U12]))
        dims=[invariants_dimension(acts),invariants_dimension(acts+[U01]),invariants_dimension(acts+[U01,U12])]
        need(stem+' independent/one-linked/connected invariant form dimensions',dims==[3,2,1])
        for weights in ((1,1,1),(1,1,2),(1,2,1),(2,3,4),(F(2,3),F(2,3),F(2,3))):
            B6=Hweights(H,weights);nm=stem+f' weights={weights}'
            need(nm+' block diagonal actual action cannot identify cost units',all(preserve(U,B6) for U in acts))
            need(nm+' first mixing requires matched units',preserve(U01,B6)==(weights[0]==weights[1]))
            need(nm+' whole connected family requires common unit',all(preserve(U,B6) for U in acts+[U01,U12])==(weights[0]==weights[1]==weights[2]))
        for q in (F(0),F(1,2),F(1),F(2),F(-3)):
            U=d.cayley(J,q)
            command=i.norm2(scale(J,q),H)/2
            displacement=i.norm2(sub(U,I),H)/2
            need(stem+f' q={q} distinct invariant command and finite-action residual costs',command==q*q and displacement==4*q*q/(1+q*q))
        obs[str(m)]={'metric_invariant_dimensions':dims}
    # Actual normalized balanced actuator ratio is only selected with connected calibration.
    a,b,k=F(3,4),F(1,4),F(5,8)
    need('balanced actuator coefficient',a*a+b*b==k and 1/k==F(8,5))
    need('independent marker rescaling crosses resource ratio switch',F(1,2)/k==F(4,5)<F(93,100) and 1/k>F(95,100))
    # Exact one- versus two-block transition. v^2=x, one-block tie u^2=y.
    xlo,xhi=F(1323,5000),F(2647,10000)
    need('switch bracket on two rising branches',0<xlo<xhi and 2*xhi+F(8,5)<F(16,3) and total_half_tangent_squared(xhi)<F(1,3))
    need('cross-multiplied equality polynomial changes sign',poly(xlo)>0>poly(xhi))
    elo,ehi=eta(xlo),eta(xhi)
    need('exact fidelity switch bounds',F(3361,5000)<elo<ehi<F(1681,2500))
    # Cross-check polynomial is the actual monotone rising half-angle comparison.
    for x in (F(1,100),F(1,10),F(1,5),xlo,xhi,F(3,10)):
        y=2*x+F(8,5);one=64*y/(16+3*y)**2;two=total_half_tangent_squared(x)
        need(f'x={x} exact switch sign from actual Cayley half angles',(one>two)==(poly(x)>0) and (one<two)==(poly(x)<0))
        need(f'x={x} admissible comparison before ceiling',y<F(16,3) and 0<two<F(1,3))
    # Uniform elimination of n>=3 by the analytic monotone savings proof.
    R2=w.Ring(F(2));R3=w.Ring(F(3));tar={2:R2(-1,1),3:R3(2,-1)}
    bd={2:(F(976,1000),F(977,1000)),3:(F(568,1000),F(569,1000))}
    for n,t in tar.items():
        lo,hi=bd[n]
        need(f'n={n} certified rising root bounds',a*b*hi*hi<1 and w.sign(t-t.r(c.half_angle(a,b,lo)))>0 and w.sign(t-t.r(c.half_angle(a,b,hi)))<0)
    E2hi=2*bd[2][1]**2;E3lo=3*bd[3][0]**2
    need('two beats three uniformly using maximal phase savings',k*(E2hi-E3lo)<1)
    need('two beats all four or more at every target',2+k*E2hi<4)
    need('one block at peak recognition is more expensive than two even at perfect',1+k*F(16,3)>2+k*E2hi)
    # Exact finite counterexample to perfect recognition minimization for any
    # finite sampled squared-error weights; analytic inequality covers all.
    t=tar[2];disc=t.r((a-b)**2)-4*a*b*t*t
    B=w.Ring(disc,t.r);N=B(2*t);D=B(a-b,1)
    def relative(N,D):
        sa,sb,sd=w.cayley_pair(a,N,D);oa,ob,od=w.cayley_pair(b,N,D)
        return oa*sa+ob*sb,oa*sb-ob*sa,od*sd
    X,Y,Z=relative(N,D);xx,yy=w.cpow(X,Y,2)
    need('perfect exchange optimum baseline exactly J',xx==0 and yy==Z**2)
    for lam in (F(0),F(1,10),F(1),F(10),F(100),F(1000),F(10**6)):
        r=1/(4*(1+lam));Nv=(1-r)*N
        x,y,z=relative(Nv,D);xx,yy=w.cpow(x,y,2)
        need(f'lambda={lam} finite positive amplitude reduction',0<r<=F(1,4) and 4*lam*r<2*k)
        need(f'lambda={lam} strictly imperfect record',w.sign(xx*xx)>0 and w.sign(yy*yy)>0)
        # Compare exact squared unresolved projection + command cost against perfect.
        gain=2*k*(N*N-Nv*Nv)*z**4-lam*xx*xx*D*D
        need(f'lambda={lam} exact strictly cheaper imperfect word',w.sign(gain)>0)
    # Sufficient exact penalty comparison for absolute unresolved amplitude.
    # f'(u)>208/425 for u2<1, and 2*k*425/208<3.
    need('derivative and coarse six-unit absolute-error price sufficient',2*k*F(425,208)<3 and 2+k*E2hi<4 and 6>2+k*E2hi)
    obs['reward_tradeoff']={'fidelity_switch_open_rational_bounds':['3361/5000','1681/2500'],
                           'minimum_word_at_perfect':2,'peak_one_block_fidelity':'3/4',
                           'finite_squared_error_weights_rejected':['0','1/10','1','10','100','1000','1000000'],
                           'sufficient_absolute_amplitude_penalty':'6',
                           'connected_metric_dimensions':[3,2,1]}
    return {'schema':'publications.nto-selection-boundary.v1','status':'EXACT_FINITE_CONTROLS_PASS',
            'parent_commit':'bd79cbafa7b8edd77c71a75a893bacef2e8c2cf7',
            'arithmetic':'Fraction, actual contextual source jets, exact invariant-form rank, formal quadratic-ring sign comparisons',
            'scope':'conditional comparator and calibration selection; exact fidelity-resource frontier and finite squared-penalty non-selection; no universal material law',
            'count':len(checks),'check_name_list_sha256':c.jsonhash(sorted(checks)),'witnesses':obs}


def main():
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=ap.parse_args()
    r=replay();data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode()
    f=HERE/'SELECTION_BOUNDARY_CERTIFICATE.json'
    if args.write:f.write_bytes(data)
    elif f.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    print(r['witnesses']['reward_tradeoff'])
if __name__=='__main__':main()
