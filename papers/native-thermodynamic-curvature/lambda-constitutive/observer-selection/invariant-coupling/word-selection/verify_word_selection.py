#!/usr/bin/env python3
"""Exact NTO-25--30 finite controls. No floats, root approximations or new dependencies."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent), str(HERE.parent.parent.parent)]
import verify_lambda_constitutive as p
import verify_invariant_coupling as i

# A formal quadratic ring over Q or a lower quadratic ring. No division
# needed. Identities remain exact at the chosen nonnegative real root,
# even when the formal ring is reducible.
class Ring:
    def __init__(self, d, base=F):
        self.d, self.base = d, base
    def __call__(self, a=0, b=0):
        if isinstance(a, Elem) and a.r is self:
            if b: raise ValueError("ambiguous coefficient")
            return a
        return Elem(self, self.base(a), self.base(b))

class Elem:
    def __init__(self, r, a, b): self.r, self.a, self.b = r, a, b
    def __add__(self, y):
        y = self.r(y)
        return self.r(self.a+y.a, self.b+y.b)
    __radd__ = __add__
    def __neg__(self): return self.r(-self.a,-self.b)
    def __sub__(self,y): return self + (-self.r(y))
    def __rsub__(self,y): return self.r(y) - self
    def __mul__(self,y):
        y = self.r(y)
        return self.r(self.a*y.a+self.b*y.b*self.r.d, self.a*y.b+self.b*y.a)
    __rmul__ = __mul__
    def __pow__(self,n):
        if n<0: raise ValueError("nonnegative powers only")
        out=self.r(1)
        for _ in range(n): out=out*self
        return out
    def __eq__(self,y):
        y=self.r(y)
        return self.a==y.a and self.b==y.b

def sign(x):
    if not isinstance(x,Elem): return (x>0)-(x<0)
    a,b=sign(x.a),sign(x.b)
    if not b or sign(x.r.d)==0: return a
    if not a or a==b: return b
    return a*sign(x.a*x.a-x.b*x.b*x.r.d)

def mul(A,B): return p.mat(A,B)
def sq(A): return mul(A,A)
def scale(A,s): return p.scale(A,s)
def aperture(P,J): return scale(p.add(p.I,p.bracket(J,P)),F(1,2))
def score(P,Q,J): return i.trace(mul(J,p.bracket(P,Q)))
def metric_product(A,H): return mul(mul(p.tr(A),H),A)

def sqrtjet(x,root):
    if root<=0 or root*root!=x.at(): raise ValueError('positive rational root of constant required')
    y=p.Jet(x.n,root)
    for _ in range(x.n+1): y=(y+x/y)*F(1,2)
    if y*y!=x: raise ArithmeticError('square root residual')
    return y

def source(m,n):
    sv,lam,_=p.source(m,n+1); H,C,K=p.geom(sv,lam)
    B=mul(p.inv(H),p.tr(C)); P=i.rank1(H,[[row[0]] for row in B])
    if not m: raise ValueError("zero oriented curvature")
    omega=sqrtjet(-i.trace(sq(K))*F(1,2), F(5*m*m,108))
    J=scale(K,1/omega)
    Q=aperture(P,J)
    return H,C,K,P,omega,J,Q

# Cayley unit rotation numerator/denominator: u=N/D and generator f J.
def cayley_pair(f,N,D):
    v=f*N
    return D*D-v*v, 2*D*v, D*D+v*v

def cpow(x,y,n):
    a,b=1,0
    for _ in range(n): a,b=a*x-b*y,a*y+b*x
    return a,b

def replay():
    checks=set(); witnesses={}
    def need(name,test):
        if not test: raise AssertionError(name)
        if name in checks: raise AssertionError("duplicate "+name)
        checks.add(name)
    for m in (-5,-2,-1,1,2,4,5):
        H,C,K,P,om,J,Q=source(m,2)
        tag=f'm={m} jet2'
        need(tag+': source normalization',sq(J)==scale(p.I,-1) and scale(J,om)==K)
        need(tag+': H-skew orientation',i.adjoint(J,H)==scale(J,-1))
        A=p.bracket(J,P); Qm=p.sub(p.I,Q)
        need(tag+': signed seam involution',sq(A)==p.I and i.adjoint(A,H)==A)
        for j,Z in enumerate((Q,Qm)):
            need(tag+f': aperture {j} rank one',sq(Z)==Z and i.trace(Z)==1 and i.adjoint(Z,H)==Z)
            need(tag+f': aperture {j} signed optimum',score(P,Z,J)==1-2*j and i.trace(mul(P,Z))==F(1,2))
            need(tag+f': aperture {j} is not full invariant quotient',p.bracket(J,Z)!=p.O)
        need(tag+': reversing curvature selects the complement',aperture(P,scale(J,-1))==Qm)
        need(tag+': projection contact norm',i.norm2(mul(Q,P),H)==F(1,2) and i.norm2(p.bracket(P,Q),H)==F(1,2))
        need(tag+': minimal closure of initial cut',p.add(Q,mul(mul(J,Q),scale(J,-1)))==p.I)
        for n in (0,1):
            h,c,k,pp,oo,jj,qq=source(m,n)
            need(tag+f': depth {n} recomputed source and signed aperture',p.cut(Q,n)==qq and p.cut(J,n)==jj and om.cut(n)==oo and p.cut(P,n)==pp)
        H,C,K,P,J,Q=map(p.point,(H,C,K,P,J,Q))
        # Covariant common frame, independent candidate lines, fixed source.
        T=[[F(2),F(1)],[F(1),F(1)]]; Ti=p.inv(T)
        Hp=mul(mul(p.tr(Ti),H),Ti)
        Pp=mul(mul(T,P),Ti); Jp=mul(mul(T,J),Ti)
        need(tag+': covariance',aperture(Pp,Jp)==mul(mul(T,Q),Ti) and i.adjoint(Jp,Hp)==scale(Jp,-1))
        for x,y in ((1,0),(0,1),(1,1),(1,-1),(2,3),(-3,2)):
            R=i.rank1(H,[[F(x)],[F(y)]])
            s=score(P,R,J)
            need(tag+f': candidate {x},{y} global score gap',1-s==i.norm2(p.sub(Q,R),H) and -1<=s<=1)
        S=mul(mul(mul(C,J),p.inv(H)),p.tr(C)); G=mul(mul(C,p.inv(H)),p.tr(C))
        need(tag+': saturated signed kinetic adapter',S==[[0,F(10,3)],[F(-10,3),0]] and p.sym(p.add(scale(G,2),S))==scale(G,2))
        witnesses[str(m)]={'omega':str(om.at()),'selected_aperture':i.serial(Q),'contact':'1/2','saturated_skew12':'10/3'}
    try: source(0,0)
    except ValueError: need('flat curvature rejects normalized orientation',True)
    else: need('flat curvature rejects normalized orientation',False)
    H=p.I; P=[[F(1),F(0)],[F(0),F(0)]]; J=[[F(0),F(-1)],[F(1),F(0)]]
    Q=aperture(P,J); reflection=[[F(1),F(0)],[F(0),F(-1)]]
    need('source-only reflection fixes P but exchanges signed apertures',mul(mul(reflection,P),reflection)==P and mul(mul(reflection,Q),reflection)==p.sub(p.I,Q))
    need('repeat transfer word not same as frozen-return word',i.norm2(i.word(P,Q,2),H)==F(1,8) and i.norm2(i.word(P,Q),H)==F(1,2))

    R2=Ring(F(2)); R3=Ring(F(3))
    ts=[R2(1),R2(-1,1),R3(2,-1)]
    counts={1:0,2:0,3:0}
    for c in sorted({F(n,64) for n in range(65)} | {F(1,5),F(1,4),F(1,2),F(4,5),F(9,10)}):
        a=(1+c)/(1+2*c); b=c/(1+2*c); delta=a-b
        discriminants=[t.r(delta*delta)-4*a*b*t*t for t in ts]
        n=next(k for k,d in enumerate(discriminants,1) if sign(d)>=0)
        counts[n]+=1
        t=ts[n-1]; disc=discriminants[n-1]; tag=f'c={c}'
        need(tag+': shorter steps excluded by exact peak bound',all(sign(d)<0 for d in discriminants[:n-1]))
        need(tag+': target feasible with positive finite small root',sign(t)>0 and sign(disc)>=0 and delta>0)
        E=Ring(disc,t.r); N=E(2*t); D=E(delta,1)
        need(tag+': selected amplitude solves half-angle quadratic',E(t)*a*b*N*N-delta*N*D+E(t)*D*D==0)
        # On smaller root, ab*u^2<=1: D^2-ab*N^2=2*disc+2*delta*sqrt(disc).
        need(tag+': rising-branch selected amplitude',D*D-a*b*N*N==E(2*disc,2*delta))
        sa,sb,sd=cayley_pair(a,N,D); oa,ob,od=cayley_pair(b,N,D)
        x,y,z=oa*sa+ob*sb,oa*sb-ob*sa,od*sd
        need(tag+': independently composed source and inverse observer rotations',x*x+y*y==z*z)
        # Cross multiplication avoids division in a potentially reducible ring.
        need(tag+': exact relative target half-angle',x*E(1+t*t)==z*E(1-t*t) and y*E(1+t*t)==z*E(2*t))
        xx,yy=cpow(x,y,n)
        need(tag+': full minimal relative word is J',xx==0 and yy==z**n)
        # Exact lower bound on concavity sign over the rising branch follows
        # from (a+b+sqrt(ab)) > sqrt(ab), test the coefficient gap.
        need(tag+': strict concavity coefficient',a+b>0 and a>b>=0)
        if c in (0,F(1,2),1):
            witnesses['contact_'+str(c)]={'a':str(a),'b':str(b),'minimum_blocks':n,'one_block_feasible':sign(discriminants[0])>=0}
    need('all three length regimes represented',all(counts.values()))
    need('orthogonal contact differs from signed seam maximum',witnesses['contact_0']['minimum_blocks']==1 and witnesses['contact_1/2']['minimum_blocks']==2)
    need('coincident contact needs three blocks',witnesses['contact_1']['minimum_blocks']==3)
    # Uniform third-block sufficiency: 4c(1+c)<=8 and 8(7-4sqrt3)<1.
    need('uniform three-block upper bound exact', sign(R3(1)-8*ts[2]*ts[2])>0)
    need('balanced seam one-block impossible and two-block possible',sign(R2(1)-3*ts[0]*ts[0])<0 and sign(R2(1)-3*ts[1]*ts[1])>0)
    # The balanced optimum targets theta=pi/4 via t=sqrt2-1.
    h=ts[1]; x,y=1-h*h,2*h
    need('balanced two equal returns square to J',x*x-y*y==0 and 2*x*y==(1+h*h)**2)
    witnesses['contact_grid_length_counts']={str(k):v for k,v in counts.items()}
    return {'schema':'publications.nto-word-selection.v1','status':'EXACT_FINITE_CONTROLS_PASS',
            'arithmetic':'Fraction, contextual rational jets, exact formal quadratic rings and real sign comparison',
            'parent_commit':'a5125e51da47bc921fd7f4ca67e17fea5f898651',
            'scope':'declared signed-seam maximization and frozen-generator minimal relative word; not a unique material law',
            'count':len(checks),'check_name_list_sha256':hashlib.sha256(json.dumps(sorted(checks),separators=(',',':')).encode()).hexdigest(),
            'witnesses':witnesses}

def main():
    ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true')
    args=ap.parse_args(); r=replay()
    data=(json.dumps(r,indent=2,sort_keys=True)+'\n').encode()
    path=HERE/'WORD_SELECTION_CERTIFICATE.json'
    if args.write:path.write_bytes(data)
    elif path.read_bytes()!=data:raise SystemExit('certificate mismatch')
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for k,v in r['witnesses'].items():print(k,v)

if __name__=='__main__':main()
