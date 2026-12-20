#!/usr/bin/env python3
"""Independent exact rational controls for NTO-7--12 (Python 3.12).

This is a reference verifier of the written finite TLM/NT/Cayley adapter,
not a new canonical Morphic engine, empirical measurement, or physical clock.
Run --write to generate the candidate, --check to verify its exact bytes.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json


class Jet:
    """Finite two-variable Taylor coefficients, not derivative values."""
    def __init__(self, n, data=0):
        self.n = n
        if isinstance(data, Jet):
            if data.n < n:
                raise ValueError('cannot invent higher layers')
            data = data.c
        if not isinstance(data, dict):
            data = {(0, 0): data}
        self.c = {k: F(v) for k, v in data.items() if sum(k) <= n and v}

    def at(self, i=0, j=0):
        return self.c.get((i, j), F(0))

    def coerce(self, x):
        if isinstance(x, Jet) and x.n != self.n:
            raise ValueError('align jet depths explicitly')
        return x if isinstance(x, Jet) else Jet(self.n, x)

    def __eq__(self, x):
        return self.c == self.coerce(x).c

    def __add__(self, x):
        x = self.coerce(x)
        return Jet(self.n, {k: self.c.get(k, 0)+x.c.get(k, 0) for k in self.c.keys() | x.c.keys()})

    __radd__ = __add__

    def __neg__(self):
        return Jet(self.n, {k: -v for k, v in self.c.items()})

    def __sub__(self, x):
        return self + (-self.coerce(x))

    def __rsub__(self, x):
        return self.coerce(x) - self

    def __mul__(self, x):
        x = self.coerce(x)
        out = {}
        for (i, j), a in self.c.items():
            for (k, l), b in x.c.items():
                if i+j+k+l <= self.n:
                    idx = (i+k, j+l)
                    out[idx] = out.get(idx, 0)+a*b
        return Jet(self.n, out)

    __rmul__ = __mul__

    def inverse(self):
        a = self.at()
        if not a:
            raise ValueError('singular constant term')
        h = (self-a)*(1/a)
        term = acc = Jet(self.n, 1)
        for _ in range(self.n):
            term = -term*h
            acc = acc+term
        return acc*(1/a)

    def __truediv__(self, x):
        return self*self.coerce(x).inverse()

    def __rtruediv__(self, x):
        return self.coerce(x)*self.inverse()

    def d(self, axis):
        if self.n < 1:
            raise ValueError('derivative consumes a layer')
        return Jet(self.n-1, {(i-(axis==0), j-(axis==1)): v*(i if axis==0 else j)
                              for (i,j),v in self.c.items() if (i if axis==0 else j)})

    def cut(self, n):
        return Jet(n, self)


def tr(A): return [list(r) for r in zip(*A)]
def mat(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in tr(B)] for r in A]
def add(A,B): return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def scale(A,s): return [[s*a for a in r] for r in A]
def sub(A,B): return add(A,scale(B,-1))
def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
    a,b=A[0]; c,d=A[1]; delta=det(A)
    if not isinstance(delta,Jet): delta=F(delta)
    return [[d/delta,-b/delta],[-c/delta,a/delta]]
def sk(A): return scale(sub(A,tr(A)),F(1,2))
def sym(A): return scale(add(A,tr(A)),F(1,2))
def bracket(A,B): return sub(mat(A,B),mat(B,A))
def dj(A,k): return [[x.d(k) for x in r] for r in A]
def cut(A,n): return [[x.cut(n) for x in r] for r in A]
def point(A): return [[x.at() if isinstance(x,Jet) else F(x) for x in r] for r in A]
def col(x): return [[a] for a in x]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def flat(x): return [r[0] for r in x]
def mv(A,x): return flat(mat(A,col(x)))
I=[[F(1),F(0)],[F(0),F(1)]]
O=[[F(0),F(0)],[F(0),F(0)]]


def source(m,n):
    """TLM-T5 source: actual Hessian and pressure from a cubic energy."""
    s,v=Jet(n,{(1,0):1}),Jet(n,{(0,1):1})
    a,b,c=2+m*v,1+m*s,Jet(n,5)
    P=10-s-5*v-m*s*s/2
    S,V=1+s,1+v
    D=a*c-b*b
    lam=(-S*D/c,-S*a,-V*c,-V*D/a,P/c,P*a/D)
    return (S,V),lam,[[a,b],[b,c]]


def reconstruct(SV,lam):
    """Only actual lambda record plus coordinate labels; no Hessian input."""
    S,V=SV
    _,lv,ls,_,zs,_=lam
    a,c=-lv/S,-ls/V
    # b0 is the pressure's s derivative, all nonconstant b coefficients
    # follow from Hessian compatibility b_s=a_v, b_v=c_s.
    p=c*zs
    n=a.n
    if n < 1: raise ValueError('at least first lambda layer required')
    bdata={(0,0):-p.d(0).at()}
    for i in range(n+1):
        for j in range(n+1-i):
            if i:
                bdata[i,j]=F(j+1,i)*a.at(i-1,j+1)
            elif j:
                bdata[i,j]=c.at(1,j-1)/j
    b=Jet(n,bdata)
    H=[[a,b],[b,c]]
    # independent remaining declared source coordinates, to their retained depth
    # (the constructed b uses the supplied source Hessian integrability).
    delta=a*c-b*b
    if lam[0] != -S*delta/c or lam[3] != -V*delta/a or lam[5] != p*a/delta:
        raise ValueError('inconsistent lambda coordinate identities')
    # At finite precision mixed derivative identities consume a layer.
    if b.d(0)!=a.d(1) or b.d(1)!=c.d(0):
        raise ValueError('inconsistent Hessian integrability')
    return H


def geom(SV,lam):
    H1=reconstruct(SV,lam)
    n=H1[0][0].n-1
    H=cut(H1,n)
    Hi=inv(H)
    Xs,Xv=mat(Hi,dj(H1,0)),mat(Hi,dj(H1,1))
    curvature=scale(bracket(Xs,Xv),-F(1,4))
    _,lv,ls,_,_,_=lam
    C=[[(-lv).d(0),(-lv).d(1)],[(-ls).d(0),(-ls).d(1)]]
    return H,C,curvature


def cayley(K,q): return mat(inv(sub(I,scale(K,q))),add(I,scale(K,q)))


def lifted(H,C,K,q,gamma=F(1),copies=2):
    Hi=inv(H); U=cayley(K,q)
    G=scale(mat(mat(C,Hi),tr(C)),gamma*gamma)
    delayed=scale(mat(mat(mat(C,U),Hi),tr(C)),gamma*gamma)
    return add(scale(G,copies),delayed),U,G


def frozen_probe(C,z,gamma):
    # negative finite difference in receive-port potential -gamma*y^T C z
    # with retained z fixed. Independent of the predicted response matrix.
    def energy(y): return -gamma*dot(y,mv(C,z))
    return [energy([0,0])-energy(e) for e in ([1,0],[0,1])]


def ordered_protocol(H,C,K,q,gamma=F(1),copies=2):
    """Basis experiments: solve source stationarity and midpoint linear system;
    read output via the receive-port energy difference, not via lifted()."""
    cols=[]
    for x in ([1,0],[0,1]):
        rhs=[gamma*a for a in mv(tr(C),x)]
        z=mv(inv(H),rhs)
        if mv(H,z)!=rhs: raise AssertionError('source stationarity')
        w=mv(inv(sub(I,scale(K,q))),mv(add(I,scale(K,q)),z))
        if [b-a for a,b in zip(z,w)] != [q*a for a in mv(K,[a+b for a,b in zip(z,w)])]:
            raise AssertionError('midpoint balance')
        direct=frozen_probe(C,z,gamma); returned=frozen_probe(C,w,gamma)
        cols.append([copies*a+b for a,b in zip(direct,returned)])
    return tr(cols)


def psd(A): return A==tr(A) and A[0][0]>=0 and A[1][1]>=0 and det(A)>=0

def encode(A): return [[str(x) for x in r] for r in A]


def certificate():
    checks={}; witnesses={}
    def need(name,test):
        if not test: raise AssertionError(name)
        if name in checks: raise AssertionError('duplicate test name: '+name)
        checks[name]=True
    for m in (0,1,-1,2,5):
        SV,lam,Hactual=source(m,3)
        H1=reconstruct(SV,lam)
        need(f'm={m}:same-source Hessian through order 3',H1==Hactual)
        H,C,K=geom(SV,lam)
        h,c,k=point(H),point(C),point(K)
        need(f'm={m}:point Hessian and source probe',h==[[2,1],[1,5]] and c==[[2,m],[0,5]])
        expected=scale([[5,25],[-10,-5]],F(m*m,324))
        need(f'm={m}:independent NT coefficient',k==expected)
        need(f'm={m}:curvature compatible at all retained jet layers',add(mat(tr(K),H),mat(H,K))==cut([[Jet(2),Jet(2)],[Jet(2),Jet(2)]],2))
        # Given covariant L3 and L2, reconstruct ordinary second derivatives.
        # Gamma is H^-1 partial_i H / 2; E is the declared flat six-component frame.
        Gamma=[point(scale(mat(inv(H),dj(H1,i)),F(1,2))) for i in (0,1)]
        actual_low=cut(Hactual,2)
        Gamma_direct=[point(scale(mat(inv(actual_low),dj(Hactual,i)),F(1,2))) for i in (0,1)]
        restored=[]
        for f in lam:
            grad=[f.d(i).at() for i in (0,1)]
            for i in (0,1):
                for j in (0,1):
                    ordinary=f.d(i).d(j).at()
                    correction=sum(Gamma[i][r][j]*grad[r] for r in (0,1))
                    L3=ordinary-sum(Gamma_direct[i][r][j]*grad[r] for r in (0,1))
                    restored.append(L3+correction==ordinary)
        need(f'm={m}:covariant L3 triangular recovery',all(restored))
        for q in (F(-1),F(0),F(1),F(2,3)):
            tag=f'm={m},q={q}'
            L,U,G=lifted(h,c,k,q)
            Lrev,Ur,_=lifted(h,c,k,-q)
            Lj,Uj,_=lifted(H,C,K,q)
            need(tag+':independent basis protocol',L==ordered_protocol(h,c,k,q))
            need(tag+':finite energy preservation',mat(mat(tr(U),h),U)==h)
            need(tag+':reversal and transpose',mat(Ur,U)==I and Lrev==tr(L))
            need(tag+':production lower bound',psd(sub(sym(L),G)) and det(G)>0 and G[0][0]>0)
            w2=F(25*m**4,11664)
            expected_a=F(25*m*m,81)*q/(1+q*q*w2)
            need(tag+':independent scalar skew law',sk(L)==[[0,expected_a],[-expected_a,0]])
            need(tag+':flat iff q*m=0', (sk(L)==O)==(not q*m))
            need(tag+':zero projection commutes',point(Lj)==L and point(Uj)==U)
            # Direct lower-level source reconstruction, not a mere cut of output.
            sv_low,lam_low,_=source(m,2)
            h_low,c_low,k_low=geom(sv_low,lam_low)
            l_low,u_low,_=lifted(h_low,c_low,k_low,q)
            need(tag+':tower truncation commutes',cut(Lj,1)==l_low and cut(Uj,1)==u_low)
            # Co-moving detector has the same source and transport, different receiver.
            moving=mat(c,Ur)
            co=add(scale(G,2),mat(mat(mat(moving,U),inv(h)),tr(c)))
            need(tag+':co-moving detector no-go',co==scale(G,3) and sk(co)==O)
            # Full matrix = Schur cross block; same-port joint cost is symmetric.
            A=add(c,mat(c,U))
            joint=mat(mat(A,inv(h)),tr(A))
            need(tag+':joint stationary source is symmetric',joint==tr(joint) and psd(joint))
            if m and q:
                need(tag+':geometry alone does not select kinetic orientation',L!=co and sk(L)!=O)
            # Nonorthogonal carrier reframe, keeping force labels fixed.
            T=[[F(2),F(1)],[F(1),F(1)]]; Ti=inv(T)
            hp=mat(mat(tr(Ti),h),Ti); cp=mat(c,Ti); kp=mat(mat(T,k),Ti)
            lp,_,_=lifted(hp,cp,kp,q)
            need(tag+':dual frame covariance',lp==L)
            if q==1:
                witnesses[str(m)]={'lambda0':[str(x.at()) for x in lam], 'H':encode(h),'C':encode(c), 'F_H':encode(k),'U':encode(U),'L_forward':encode(L),'L_reverse':encode(Lrev),'skew_12':str(sk(L)[0][1]), 'co_moving':encode(co)}
    # Independent higher-degree energy with both variable diagonal entries and
    # mixed derivatives in b. Differentiate the potential itself, not a
    # predetermined Hessian; exercise both b coefficient recurrence branches.
    n=5
    s,v=Jet(n,{(1,0):1}),Jet(n,{(0,1):1})
    u=10*s-10*v+s*s+s*v+F(5,2)*v*v+s*s*v+2*s*v*v+s*s*s+v*v*v+s*s*v*v+s*v*v*v
    hh=[[u.d(i).d(j) for j in (0,1)] for i in (0,1)]
    a,b=hh[0]; c=hh[1][1]; P=-u.d(1).cut(3)
    S,V=(1+s).cut(3),(1+v).cut(3); D=a*c-b*b
    other=(-S*D/c,-S*a,-V*c,-V*D/a,P/c,P*a/D)
    need('independent quartic source Hessian through order 3',reconstruct((S,V),other)==hh)
    ho,co,ko=geom((S,V),other)
    h,c,k=point(ho),point(co),point(ko)
    need('independent quartic source nonzero curvature',k!=O)
    l,u,g=lifted(h,c,k,F(1,3),F(2,3))
    need('independent quartic source protocol at nonunit gain',l==ordered_protocol(h,c,k,F(1,3),F(2,3)))
    need('independent quartic source fixed-port skew differs from co-moving',sk(l)!=O and psd(sub(sym(l),g)))
    SV,lam,_=source(1,3)
    try:
        reconstruct(tuple(x.cut(0) for x in SV),tuple(x.cut(0) for x in lam))
    except ValueError: need('reject insufficient source layer',True)
    else: need('reject insufficient source layer',False)
    bad=list(lam); bad[0]=bad[0]+1
    try: reconstruct(SV,tuple(bad))
    except ValueError: need('reject inconsistent unused response channel',True)
    else: need('reject inconsistent unused response channel',False)
    need('same first scalar responses for all fixtures',len({tuple(w['lambda0']) for w in witnesses.values()})==1)
    need('flat versus curved prediction separated by layer',witnesses['0']['skew_12']=='0' and witnesses['1']['skew_12']=='3600/11689')
    return {'schema':'publications.nto-lambda-constitutive.v1','status':'EXACT_FINITE_CONTROLS_PASS','arithmetic':'Python Fraction, truncated two-variable rational jets','scope':'selected source, declared stationary quadratic preparation, Cayley midpoint and matched fixed dual ports; no independent material data, no universal kinetics','source_pin':'6f8c92b33da4589bde995cf7dfa1ba651c68a1bf','nto_parent':'01da3348f3594b378a04535d83be0dd3127c0e79','check_count':len(checks),'checks':checks,'witnesses':witnesses}


def main():
    p=argparse.ArgumentParser(); mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true')
    args=p.parse_args(); result=certificate()
    data=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode()
    path=Path(__file__).with_name('LAMBDA_CONSTITUTIVE_CERTIFICATE.json')
    if args.write: path.write_bytes(data)
    elif path.read_bytes()!=data: raise SystemExit('certificate mismatch')
    print(f"{result['status']} | {result['check_count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for m,w in result['witnesses'].items(): print(f"m={m}, q=1: L_a12={w['skew_12']}")

if __name__=='__main__': main()
