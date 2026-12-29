#!/usr/bin/env python3
"""Exact rational replay of RH invariant-change transport. No fresh zero computation."""
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, json
from collections import defaultdict

SOURCE_HASH = "1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d"
HERE = Path(__file__).resolve().parent

def add(*ps):
    out = defaultdict(F)
    for p in ps:
        for k,v in p.items(): out[k] += v
    return {k:v for k,v in out.items() if v}
def scale(p,a):
    return {k:a*v for k,v in p.items() if a*v}
def mul(p,q):
    out=defaultdict(F)
    for k,v in p.items():
        for j,w in q.items(): out[tuple(sorted(k+j))] += v*w
    return {k:v for k,v in out.items() if v}
def c(k): return {(): F(1)} if k==0 else {(k,): F(1)}
def derivative(p):
    # d/d log b of each c_k (a=b^2), from LAT-T1
    out={}
    for ks,v in p.items():
        for i,k in enumerate(ks):
            d=scale(add(scale(c(k),k),mul(c(1),c(k)),scale(c(k+1),-k-1)),2)
            out=add(out,scale(mul({ks[:i]+ks[i+1:]:F(1)},d),v))
    return out
def moment_polynomials(N):
    # ordinary polynomials in y, represented by a list in ascending order
    t0=[F(1)]; t1=[F(-1),F(2)]; ts=[t0,t1]
    for k in range(1,N):
        p=[F(0)]*(len(ts[-1])+1)
        for j,x in enumerate(ts[-1]): p[j]-=2*x; p[j+1]+=4*x
        for j,x in enumerate(ts[-2]): p[j]-=x
        ts.append(p)
    r=[add(*(scale(c(k),x) for k,x in enumerate(p))) for p in ts]
    ell=[{}]+[add({():F(n)},*(scale(r[k],2*(n-k)*(-1)**k) for k in range(1,n)))
              for n in range(1,N+2)]
    return r,ell

def ia(x,y): return (x[0]+y[0],x[1]+y[1])
def im(x,y):
    p=[a*b for a in x for b in y]; return min(p),max(p)
def interval(p,cs):
    out=(F(0),F(0))
    for ks,a in p.items():
        v=(a,a)
        for k in ks: v=im(v,cs[k])
        out=ia(out,v)
    return out

def verify_actual(rawfile):
    raw=rawfile.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE_HASH
    src=json.loads(raw)
    assert src['status']=='PASS_ILC1_INFINITE_LAYER_CUT'
    fixture=next(v for v in src['fixtures'] if v['kind']=='complete_actual_single_point_layers')
    jet=fixture['jet']
    assert (jet['s'],jet['w'],jet['a'],jet['degree'])==(29,'57/2','3249/4',15)
    cs=[tuple(map(F,i)) for i in jet['moments']]
    assert len(cs)==16 and cs[0]==(1,1)
    q0=tuple(map(F,jet['q0']))
    assert q0[0]>0
    r,ell=moment_polynomials(15)
    for n in range(1,16):
        assert add(ell[n+1],scale(ell[n],-2),ell[n-1])==scale(r[n],2*(-1)**n)
        assert derivative(ell[n])==add(scale(add(ell[n+1],scale(ell[n-1],-1)),F(n,2)),
                                      scale(mul(add(c(0),scale(c(1),-1)),ell[n]),-2))
    # Polynomial identity for the normalized finite energy, including the
    # derivative of the source normalization C=4a q(a).
    for N in range(1,16):
        E=add(*(scale(mul(ell[n],ell[n]),F(1,n)) for n in range(1,N+1)))
        assert add(derivative(E),scale(mul(add(c(0),scale(c(1),-1)),E),4))==mul(ell[N],ell[N+1])
    li=[interval(p,cs) for p in ell[1:]]
    assert all(lo>0 for lo,hi in li)
    C=tuple(4*F(jet['a'])*v for v in q0)
    flux=[im(im(C,C),im(li[n-1],li[n])) for n in range(1,16)]
    assert all(lo>0 for lo,hi in flux)
    print("ACTUAL: pinned 16 moment intervals at s=29; 16 positive normalized Li readings")
    print("IDENTITIES: 15 second differences, 15 generator rows, 15 finite flux laws exact as polynomials")
    print("ACTUAL: finite energy derivatives strictly positive for N=1..15 at this anchor only")
    for i in [0,1,2,3,7,15]:
        print(f"  ell_{i+1}: {float(li[i][0]):.12g} .. {float(li[i][1]):.12g} (display only)")
    return {'source_sha256':SOURCE_HASH,'anchor':jet['w'],'li_positive_count':len(li),
            'generator_rows':15,'second_difference_rows':15,'positive_flux_count':15,
            'normalized_li_intervals':[[str(x) for x in v] for v in li],
            'unnormalized_flux_intervals':[[str(x) for x in v] for v in flux]}

# Gaussian rational arithmetic for exact synthetic controls.
class Q:
    def __init__(self,x=0,y=0): self.x=F(x);self.y=F(y)
    @staticmethod
    def of(x):return x if isinstance(x,Q) else Q(x)
    def __add__(self,o):
        o=Q.of(o);return Q(self.x+o.x,self.y+o.y)
    __radd__=__add__
    def __neg__(self):return Q(-self.x,-self.y)
    def __sub__(self,o):return self+-Q.of(o)
    def __rsub__(self,o):return Q.of(o)+-self
    def __mul__(self,o):
        o=Q.of(o);return Q(self.x*o.x-self.y*o.y,self.x*o.y+self.y*o.x)
    __rmul__=__mul__
    def bar(self):return Q(self.x,-self.y)
    def norm2(self):return self.x*self.x+self.y*self.y
    def inv(self):return self.bar()*(1/self.norm2())
    def __truediv__(self,o):return self*Q.of(o).inv()
    def __pow__(self,n):
        out=Q(1);z=self
        while n:
            if n%2:out=out*z
            z=z*z;n//=2
        return out
    def __eq__(self,o):
        o=Q.of(o);return (self.x,self.y)==(o.x,o.y)

def mock(u,count):
    # Even, real degree-four xi toy with zeros +-w,+-conjugate(w).
    # At b=1, w=(u+1)/(u-1). Poles in t have inverse values below.
    w=(u+1)/(u-1)
    us=[u,u.bar(),u.inv(),u.bar().inv()]
    assert all((w0+1)/(w0-1)==z for w0,z in zip([w,w.bar(),-w,-w.bar()],us))
    values=[];dots=[]
    for n in range(count+1):
        l=4-sum(z**n for z in us)
        dl=-F(n,2)*sum((z**(n+1)-z**(n-1)) for z in us) if n else Q(0)
        assert l.y==0 and dl.y==0
        values.append(l.x);dots.append(dl.x)
    assert values[0]==0
    for n in range(1,count):
        assert dots[n]==F(n,2)*(values[n+1]-values[n-1])
        assert sum(2*values[k]*dots[k]/k for k in range(1,n+1))==values[n]*values[n+1]
    return w,values,dots

def verify_controls():
    phase=Q(F(3,5),F(4,5));radius=F(11,10)
    w,bad,_=mock(radius*phase,160)
    assert 0<w.x<F(1,2) and w.y!=0 and bad[1]>0
    on,good,_=mock(phase,160)
    assert on.x==0 and all(x>0 for x in good[1:])
    R=1/radius
    # Leading pair is 2 cos(n theta). Bound the modulus denominators
    # from below by |Im|, no floating-point angle or square root needed.
    d0=abs(phase.y);dsep=abs((phase-phase.bar()).y)
    M=F(2);Qsum=F(2);K=20;eps=Qsum/(8*M)
    assert phase.norm2()==1
    assert 2*M/(K*d0)<=Qsum/(4*M)
    assert 2*2/(K*dsep)<=Qsum/2
    N=1
    while 4*R**N+2*R**(2*N)>eps/2:N+=1
    # Exact finite replay of the theorem's bounded-block negative and positive witnesses.
    for n in range(N,len(bad)-K+1):
        assert min(bad[j]*R**j for j in range(n,n+K))<=-eps/2
        assert max(bad[j]*R**j for j in range(n,n+K))>=eps/2
    first_negative=next(n for n in range(1,len(bad)) if bad[n]<0)
    first_flux=next(n for n in range(1,len(bad)-1) if bad[n]*bad[n+1]<0)
    # A finite generator is not positivity-preserving on arbitrary data.
    # For ell=(1,0,0,...), derivative of coordinate 2 is -1.
    assert F(2,2)*(0-1)==-1
    print(f"CONTROL: on-line {len(good)-1} positive readings, off-line first negative n={first_negative}, first negative flux N={first_flux}")
    print(f"CONTROL: both signs at scaled amplitude >= {eps/2} in each checked length-{K} block starting n>={N}")
    print(f"CONTROL: off-line w={w.x}+({w.y})i, radius gain={radius}; same generator and flux law")
    return {'on_line_positive_count':len(good)-1,'off_line_first_negative':first_negative,
            'off_line_first_negative_flux':first_flux,'off_line_w':[str(w.x),str(w.y)],
            'dominant_radius':str(R),'block_length':K,'first_guaranteed_block':N,
            'checked_blocks':len(bad)-K-N+1,'scaled_sign_margin':str(eps/2)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=HERE.parent/'native-infinite-layer-cut'/'CERTIFICATE.json')
    p.add_argument('--output',type=Path)
    a=p.parse_args()
    result={'actual':verify_actual(a.source),'controls':verify_controls(),'scope':'finite identities and archived interval transfer; no RH proof, new zero computation or external validation'}
    if a.output:a.output.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS RH_INVARIANT_CHANGE_EXACT_REPLAY')
if __name__=='__main__':main()
