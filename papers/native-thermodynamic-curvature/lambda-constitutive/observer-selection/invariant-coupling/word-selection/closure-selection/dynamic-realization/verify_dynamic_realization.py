#!/usr/bin/env python3
"""Exact NTO-37--42: reversible mirror comparator, recognition and controller ledger.
Fraction/finite source jets, with frozen parent verifiers. No floating point.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import verify_closure_selection as c
w,p,i=c.w,c.p,c.i
mul,sq,scale=w.mul,w.sq,w.scale
add,sub=p.add,p.sub
I,O=p.I,p.O


def eye(n):return [[F(a==b) for b in range(n)] for a in range(n)]
def zero(n):return [[F(0) for _ in range(n)] for _ in range(n)]
def block(A,B,C,D):return [x+y for x,y in zip(A,B)]+[x+y for x,y in zip(C,D)]
def diag(A,B):
    return block(A,[[F(0)]*len(B) for _ in A],[[F(0)]*len(A) for _ in B],B)
def kron(A,B):return [[a*b for a in ar for b in br] for ar in A for br in B]
def dotH(x,y,H):return mul(mul(p.tr(x),H),y)[0][0]
def norm(x,H):return dotH(x,x,H)
def cayley(A,q):
    O=eye(len(A))
    return mul(i.inv(sub(O,scale(A,q))),add(O,scale(A,q)))
def comparator(J,P,q):
    A=mul(J,c.involution(P));E=scale(add(I,A),F(1,2));Fcut=c.complement(E)
    G=block(O,scale(Fcut,-1),Fcut,O)
    z=(1-q*q)/(1+q*q);t=2*q/(1+q*q)
    D=add(E,scale(Fcut,z));S=scale(Fcut,t)
    return E,Fcut,G,block(D,scale(S,-1),S,D),z,t
def lower(M,n):return [[x.cut(n) if isinstance(x,p.Jet) else p.Jet(n,x) for x in row] for row in M]


def replay():
    checks=set();witnesses={}
    def need(name,test):
        if not test:raise AssertionError(name)
        if name in checks:raise AssertionError('duplicate '+name)
        checks.add(name)
    qs=[F(-2),F(-1),F(-1,2),F(0),F(1,3),F(1,2),F(1),F(2)]
    for m in (-5,-2,-1,1,2,4,5):
        H,C,K,P,omega,J,Q=w.source(m,2)
        H4=diag(H,H)
        A=mul(J,c.involution(P)); x=[[F(2)],[F(1)]]
        tag=f'm={m} jet2'
        for q in qs:
            E,Fcut,G,T,z,t=comparator(J,P,q);stem=tag+f' q={q}'
            need(stem+' comparator from native mirror difference',Fcut==scale(sub(I,A),F(1,2)) and E==Q)
            need(stem+' anti-dagger real generator',add(mul(p.tr(G),H4),mul(H4,G))==zero(4))
            need(stem+' exact Cayley adjoint equation',mul(T,sub(eye(4),scale(G,q)))==add(eye(4),scale(G,q)))
            need(stem+' total two-carrier norm preserved',mul(mul(p.tr(T),H4),T)==H4)
            rev=comparator(J,P,-q)[3]
            need(stem+' inverse retains full record',mul(rev,T)==eye(4))
            even,odd=mul(E,x),mul(Fcut,x)
            out=mul(T,x+[[F(0)],[F(0)]])
            head,slot=out[:2],out[2:]
            need(stem+' independent comparator routing',head==add(even,scale(odd,z)) and slot==scale(odd,t))
            need(stem+' incoming signed vector reconstructed',add(mul(E,head),add(scale(mul(Fcut,head),z),scale(slot,t)))==x)
            need(stem+' no tag losses',norm(head,H)+norm(slot,H)==norm(x,H))
            need(stem+' exact parity separation iff calibrated full transfer', (z==0)==(abs(q)==1))
            need(stem+' retained odd component remains observable',norm(mul(Fcut,head),H)+norm(slot,H)==norm(odd,H))
            # Finite sequence with disjoint initially empty record slots.
            h=x;slots=[]
            for n in (1,2,3,4):
                routed=mul(T,h+[[F(0)],[F(0)]]);h=routed[:2];slots.append(routed[2:])
                term=scale(odd,z**n)
                need(stem+f' n={n} residual even plus attenuated odd',h==add(even,term) and slots[-1]==scale(odd,t*z**(n-1)))
                need(stem+f' n={n} complete packet conservation',norm(h,H)+sum(norm(y,H) for y in slots)==norm(x,H))
                recon=add(mul(E,h),scale(mul(Fcut,h),z**n))
                for j,y in enumerate(slots):recon=add(recon,scale(y,t*z**j))
                need(stem+f' n={n} exact history recovery',recon==x)
                need(stem+f' n={n} finite leakage law',norm(mul(Fcut,h),H)==z**(2*n)*norm(odd,H))
            for n in (0,1):
                h0,_,_,p0,_,j0,_=w.source(m,n);e0,f0,g0,T0,_,_=comparator(j0,p0,q)
                need(stem+f' lower lambda depth {n}',lower(T,n)==T0 and lower(G,n)==g0 and lower(E,n)==e0)
        # At full-transfer comparator the selected apertures are actual output spans.
        H,C,K,P,J,Q=map(p.point,(H,C,K,P,J,Q));E,Fcut,G,T,z,t=comparator(J,P,F(1))
        need(tag+' full transfer produces exactly both native eigenprojectors',T==block(E,scale(Fcut,-1),Fcut,E))
        need(tag+' output projectors neutral with opposite signed seam',c.read(P,E,J)==(0,1) and c.read(P,Fcut,J)==(0,-1))
        need(tag+' pure wrong-sector input cannot fabricate positive event',mul(T,mul(Fcut,x)+[[F(0)],[F(0)]])[:2]==[[0],[0]])
        # Full J-invariance of the original two layers is not silently assumed.
        Zold=diag(J,J)
        need(tag+' comparator breaks common original J symmetry',p.bracket(G,Zold)!=zero(4))
        # Native phase-complete lift: independent phase copy, not the source J.
        J0=[[F(0),F(-1)],[F(1),F(0)]];N0=[[F(1),F(0)],[F(0),F(-1)]]
        lift=kron(G,I);Znew=kron(eye(4),J0);grade=kron(eye(4),N0)
        H8=kron(diag(H,H),I);T8=kron(T,I)
        need(tag+' phase lift is native grade-even and commutes represented turn',p.bracket(lift,Znew)==zero(8) and p.bracket(lift,grade)==zero(8))
        need(tag+' phase lift is skew and exact Cayley',add(mul(p.tr(lift),H8),mul(H8,lift))==zero(8) and mul(T8,sub(eye(8),lift))==add(eye(8),lift))
        need(tag+' lifted full norm preserved',mul(mul(p.tr(T8),H8),T8)==H8)
        # Coordinate covariance.
        U=[[F(2),F(1)],[F(1),F(1)]];Ui=p.inv(U)
        Hp=mul(mul(p.tr(Ui),H),Ui);Pp=mul(mul(U,P),Ui);Jp=mul(mul(U,J),Ui)
        D4=diag(U,U);D4i=diag(Ui,Ui)
        need(tag+' nonorthogonal frame comparator covariance',comparator(Jp,Pp,F(1))[3]==mul(mul(D4,T),D4i) and mul(mul(p.tr(D4i),diag(H,H)),D4i)==diag(Hp,Hp))
        # Ordinary common co-rotation preserves bias; cannot select mirror neutrality.
        for r in (F(-1),F(0),F(1,2),F(1),F(2)):
            co=cayley(J,r);pp=c.conj(co,P,H);qq=c.conj(co,P,H)
            need(tag+f' co-transport r={r} does not neutralize direct aperture',c.read(pp,qq,J)==(1,0))
        # Orthogonally discriminating event versus reference on a Q input.
        zvals=[(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1))]+[c.rational_circle(q) for q in qs]
        for n,(z,t) in enumerate(zvals):
            W=c.rot(z,t,J);stem=tag+f' event {n}'
            A0=mul(mul(W,Q),i.adjoint(W,H))
            need(stem+' reference-port signal equals overlap squared',i.trace(mul(Q,A0))==z*z)
            need(stem+' complement-port signal equals signed transfer squared',i.trace(mul(c.complement(Q),A0))==t*t)
            need(stem+' exact event discrimination iff complement exchange',(z==0)==(A0==c.complement(Q)))
            if z==0:need(stem+' perfect event is signed native quarter-turn',W==J or W==scale(J,-1))
        # Actual source and observer drive amplitudes enter the native controller cost.
        a,b=F(3,4),F(1,4)
        om=F(5*m*m,108)
        for u in (F(-2),F(-1,3),F(0),F(1,2),F(1),F(2)):
            Ds=scale(K,a*u/om);Do=scale(K,b*u/om)
            need(tag+f' u={u} scaled controllers from actual source curvature',Ds==scale(J,a*u) and Do==scale(J,b*u))
            need(tag+f' u={u} exact common-unit controller load', (i.norm2(Ds,H)+i.norm2(Do,H))/2==F(5,8)*u*u)
            Us=cayley(Ds,F(1));Uo=cayley(Do,F(1));W=mul(i.adjoint(Uo,H),Us)
            t=c.half_angle(a,b,u)
            z,r=(1-t*t)/(1+t*t),2*t/(1+t*t)
            need(tag+f' u={u} relative word reconstructed independently',W==c.rot(z,r,J))
        even,odd=mul(E,x),mul(Fcut,x)
        witnesses[str(m)]={'source_omega':str(om),'comparison_input_squared_norm':str(norm(x,H)),
                          'even_channel_squared_norm':str(norm(even,H)),'odd_channel_squared_norm':str(norm(odd,H))}
    # Physical register candidate: independent charged markers, transfer not creation.
    Jt=[[F(0),F(-1)],[F(1),F(0)]]
    for q in qs:
        U=cayley(Jt,q);o=mul(U,[[F(1)],[F(0)]])
        need(f'tag q={q} closed supply and buffer ledger',norm(o,I)==1)
        need(f'tag q={q} complete supply debit iff unit Cayley parameter',(o[0][0]==0)==(abs(q)==1))
        if abs(q)==1:need(f'tag q={q} unit scaled-generator charge',i.norm2(scale(Jt,q),I)/2==1)
    swap=cayley(Jt,F(1))
    for n in (1,2,3,4,5):
        packets=[[F(1)],[F(0)]]*n
        G=swap
        for _ in range(n-1):G=diag(G,swap)
        y=mul(G,packets)
        need(f'{n} fresh packets complete transfer',y==[[F(0)],[F(1)]]*n and norm(y,eye(2*n))==n)
        need(f'{n} independent block actuators exact tag charge',i.norm2(G,eye(2*n))/2==n)
        # A single marker walks along slots and encodes count instead of
        # keeping independently charged records of every block.
        v=[[F(1)]]+[[F(0)]]*n
        for k in range(n):
            S=eye(n+1);S[k][k]=S[k+1][k+1]=F(0);S[k+1][k]=F(1);S[k][k+1]=F(-1)
            v=mul(S,v)
            need(f'{n} slot compressed history event {k+1} one marker',norm(v,eye(n+1))==1 and v[k+1][0]==1)
        need(f'{n} count code unequal to cumulative fresh resource',norm(v,eye(n+1))==1 and norm(y,eye(2*n))==n)
    # Independent exact rising-root brackets used for the new actuator objective.
    a,b=F(3,4),F(1,4);R2=w.Ring(F(2));R3=w.Ring(F(3))
    ts={2:R2(-1,1),3:R3(2,-1)}
    bs={2:(F(976,1000),F(977,1000)),3:(F(568,1000),F(569,1000))}
    es={}
    need('one block cannot perfectly distinguish event',(a-b)**2<4*a*b)
    for n,t in ts.items():
        l,h=bs[n]
        need(f'n={n} exact rising root bracket',a*b*h*h<1 and w.sign(t-t.r(c.half_angle(a,b,l)))>0 and w.sign(t-t.r(c.half_angle(a,b,h)))<0)
        disc=t.r((a-b)**2)-4*a*b*t*t
        E=w.Ring(disc,t.r);N=E(2*t);D=E(a-b,1)
        sa,sb,sd=w.cayley_pair(a,N,D);oa,ob,od=w.cayley_pair(b,N,D)
        xx,yy=w.cpow(oa*sa+ob*sb,oa*sb-ob*sa,n)
        need(f'n={n} exact actual paired operator exchange',xx==0 and yy==(od*sd)**n)
        es[n]=(n*l*l,n*h*h)
    W2,W3=es[2],es[3];rho=F(8,5);drive=F(5,8)
    need('common actuator cost selects two over three',2+drive*W2[1]<3+drive*W3[0])
    need('common actuator cost selects two over all n>=4',2+drive*W2[1]<4)
    need('derived tag-to-drive ratio exceeds exact parent threshold',rho>W2[1]-W3[0])
    need('reusing or removing tags is not same objective',W3[1]<W2[0])
    witnesses['actuator_cost']={'tag_charge':'1','drive_coefficient':'5/8','tag_to_drive_ratio':'8/5','minimum_blocks':2,
                               'two_block_cost_open_bounds':list(map(str,(2+drive*W2[0],2+drive*W2[1]))),
                               'three_block_cost_open_bounds':list(map(str,(3+drive*W3[0],3+drive*W3[1])))}
    return {'schema':'publications.nto-dynamic-realization.v1','status':'EXACT_FINITE_CONTROLS_PASS',
            'parent_commit':'8b94d60fecb8aa7104662da07e910b54a467f113',
            'arithmetic':'Fraction, exact source jets and quadratic-ring sign comparisons',
            'scope':'reversible differential mirror comparator, perfect projective record discrimination and disjoint fresh-controller resource model; not a universal physical law',
            'count':len(checks),'check_name_list_sha256':c.jsonhash(sorted(checks)),'witnesses':witnesses}


def main():
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=ap.parse_args()
    r=replay();data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode()
    f=HERE/'DYNAMIC_REALIZATION_CERTIFICATE.json'
    if args.write:f.write_bytes(data)
    elif f.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for k,v in r['witnesses'].items():print(k,v)
if __name__=='__main__':main()
