#!/usr/bin/env python3
"""NTO-49--51 exact finite controls for the sharp absolute-residual price."""
import argparse
import hashlib
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import verify_selection_boundary as parent

w,c = parent.w,parent.c
a,b,k = F(3,4),F(1,4),F(5,8)


def relative(N,D):
    sa,sb,sd=w.cayley_pair(a,N,D)
    oa,ob,od=w.cayley_pair(b,N,D)
    return oa*sa+ob*sb,oa*sb-ob*sa,sd*od


def price_root():
    # ascending solution of t(u)=sqrt(2)-1, no floating point
    def p(u):
        t=8*u/(16+3*u*u)
        return t*t+2*t-1
    lo,hi=F(976,1000),F(977,1000)
    assert p(lo)<0<p(hi)
    for _ in range(28):
        mid=(lo+hi)/2
        if p(mid)<0: lo=mid
        else: hi=mid
    return lo,hi


def replay():
    checks=set()
    def need(name,ok):
        if not ok: raise AssertionError(name)
        if name in checks: raise AssertionError("duplicate "+name)
        checks.add(name)
    lo,hi=price_root()
    clo,chi=2+2*k*lo**2,2+2*k*hi**2
    need("exact narrow optimal perfect cost bracket",F(3)<clo<chi<F(13,4))
    need("cost bracket precision",chi-clo<F(1,10**9))
    # Exact algebraic optimum using nested positive square roots, inherited phase.
    R=w.Ring(F(2));t=R(-1,1)
    B=w.Ring(t.r((a-b)**2)-4*a*b*t*t,t.r)
    N,D=B(2*t),B(a-b,1)
    X,Y,Z=relative(N,D);xx,yy=w.cpow(X,Y,2)
    need("perfect two-block exchange exactly",xx==0 and yy==Z**2)
    need("positive rising amplitude",w.sign(N)>0 and w.sign(D)>0 and w.sign(D-N)>0)
    D2=D*D
    Cnum=2*D2+2*k*(N*N)
    need("exact price enclosed",w.sign(Cnum-clo*D2)>0 and w.sign(chi*D2-Cnum)>0)
    # Sufficient inequalities in the written all-real proof.
    M=2*k*F(425,208)
    need("one/two switch below one radian",parent.eta(F(2647,10000))<F(25,36))
    need("one/two switch above pi/4",parent.eta(F(1323,5000))>F(1,2))
    need("one-block bound strict at theta up to one",chi/2-k<1)
    need("two-block slope below perfect price times sinc lower bound",M<clo*(1-F(4,5)**2/6))
    need("pi/4 upper bound using 22/7",F(22,7)/4<F(4,5))
    # Exact rational words, including signed cancellation, descending amplitudes,
    # wrapping and non-optimal counts. The proof is not inferred from this grid.
    vals=tuple(map(F,('-3','-1','-1/2','0','1/4','1/2','1','2','3')))
    words=[()] + [(u,) for u in vals]
    words+=list(itertools.product(vals,repeat=2))
    words+=list(itertools.product((F(-1),F(0),F(1,2),F(2)),repeat=3))
    words += [tuple([F(1,3)]*n) for n in range(4,9)]
    for j,word in enumerate(words):
        x,y,z=F(1),F(0),F(1)
        for u in word:
            r,s,d=relative(u,F(1))
            x,y,z=x*r-y*s,y*r+x*s,z*d
        C=len(word)+k*sum(u*u for u in word)
        need(f"word {j} exact native phase normalization",x*x+y*y==z*z and z>0)
        delta=C*D2*z-Cnum*(z-abs(x))
        need(f"word {j} sharp-price lower bound",w.sign(delta)>=0)
        if word and x!=0:
            need(f"word {j} strictly dominated partial or wasted word",w.sign(delta)>0)
        if not word:
            need("zero word ties perfect at the critical price",delta==0)
        for shift in (F(-1,10),F(1,10)):
            # Below threshold compare with zero; above compare with perfect.
            P=Cnum+shift*D2
            Fword=C*D2*z+P*abs(x)
            reference=(P if shift<0 else Cnum)*z
            need(f"word {j} price shift {shift} endpoint dominance",w.sign(Fword-reference)>=0)
    return {"schema":"publications.nto-sharp-absolute-price.v1",
            "status":"EXACT_FINITE_CONTROLS_PASS","parent_commit":"a39de107b80cace7613d39e66a1802d1d2f82726",
            "count":len(checks),"check_name_list_sha256":c.jsonhash(sorted(checks)),
            "witnesses":{"critical_price_open_bounds":[str(clo),str(chi)],
                         "amplitude_open_bounds":[str(lo),str(hi)],
                         "tested_rational_words":len(words),"slope_upper":str(M)},
            "scope":"conditional calibrated frozen balanced native controller; sharp absolute-amplitude price and endpoint selection; no universal cost or material law"}


def main():
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--write",action="store_true");g.add_argument("--check",action="store_true")
    args=p.parse_args();r=replay();data=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
    path=HERE/"SHARP_PRICE_CERTIFICATE.json"
    if args.write:path.write_bytes(data)
    elif path.read_bytes()!=data:raise SystemExit("certificate mismatch")
    print(f"{r['status']} | {r['count']} checks | sha256 {hashlib.sha256(data).hexdigest()}")
    for k,v in r["witnesses"].items():print(k,v)
if __name__=="__main__":main()
