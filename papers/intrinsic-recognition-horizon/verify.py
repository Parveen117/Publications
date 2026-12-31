#!/usr/bin/env python3
"""IRH exact rational controls and replay of inherited rational band bounds."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent
counts = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def zero(m,n=None):
    return [[F(0)]*(m if n is None else n) for _ in range(m)]


def t(a):
    return [list(row) for row in zip(*a)]


def mul(a,b):
    return [[sum(x*y for x,y in zip(ar,bc)) for bc in zip(*b)] for ar in a]


def add(a,b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def scale(s,a):
    return [[s*x for x in row] for row in a]


def sub(a,b):
    return add(a,scale(-1,b))


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def blocks(a,b,c,d):
    return [x+y for x,y in zip(a,b)]+[x+y for x,y in zip(c,d)]


def diag(xs):
    return [[F(0) if i!=j else x for j in range(len(xs))] for i,x in enumerate(xs)]


def dbl(a):
    z=zero(len(a))
    return blocks(a,z,z,a)


def rot(n):
    z,i=zero(n),eye(n)
    return blocks(z,scale(-1,i),i,z)


def inv(a):
    n=len(a)
    b=[list(r)+s for r,s in zip(a,eye(n))]
    for i in range(n):
        j=next((j for j in range(i,n) if b[j][i]),None)
        if j is None:
            raise ValueError("singular")
        b[i],b[j]=b[j],b[i]
        v=b[i][i]
        b[i]=[x/v for x in b[i]]
        for j in range(n):
            if j!=i and b[j][i]:
                v=b[j][i]
                b[j]=[x-v*y for x,y in zip(b[j],b[i])]
    return [r[n:] for r in b]


def ldl(a):
    n=len(a); l=eye(n); d=[]
    for i in range(n):
        v=a[i][i]-sum(l[i][k]**2*d[k] for k in range(i))
        if v<=0:
            return d+[v]
        d.append(v)
        for j in range(i+1,n):
            l[j][i]=(a[j][i]-sum(l[j][k]*l[i][k]*d[k] for k in range(i)))/v
    return d


def strict(a):
    ds=ldl(a)
    return len(ds)==len(a) and all(x>0 for x in ds)


def forms(m,n):
    h=[[m[i+j] for j in range(n)] for i in range(n)]
    a=[[m[i+j+1] for j in range(n)] for i in range(n)]
    return h,a,sub(h,a)


def moments(xs,ws,degree):
    return [sum(w*x**k for x,w in zip(xs,ws)) for k in range(degree+1)]


def compressed_moments(m,n,degree):
    h,a,b=forms(m,n)
    check("IRH2.strict_forms",all(strict(j) for j in (h,a,b)))
    y=mul(inv(h),a)
    check("IRH2.self_adjoint",mul(h,y)==mul(t(y),h))
    col=[[F(i==0)] for i in range(n)]
    out=[]
    for k in range(degree+1):
        out.append(sum(h[0][i]*col[i][0] for i in range(n)))
        col=mul(y,col)
    return out,y


def cheb_returns(m,degree):
    p=[F(1)]; q=[F(-1),F(2)]
    ret=[m[0]]
    if degree:
        ret.append(sum(x*y for x,y in zip(q,m)))
    for k in range(2,degree+1):
        nxt=[F(0)]*(len(q)+1)
        for i,x in enumerate(q):
            nxt[i]-=2*x
            nxt[i+1]+=4*x
        for i,x in enumerate(p):
            nxt[i]-=x
        p,q=q,nxt
        ret.append(sum(x*y for x,y in zip(q,m)))
    return ret


def graph(p):
    i=eye(len(p))
    a=sub(i,p)
    return blocks(a,p,p,scale(-1,a))


def pproj(xs,ws,n):
    v=[[x**j for j in range(n)] for x in xs]
    w=diag(ws)
    vt_w=mul(t(v),w)
    return mul(mul(v,inv(mul(vt_w,v))),vt_w)


def validate_orbit(xs,ws):
    n=len(xs); max_depth=min(n-1,6)
    m=moments(xs,ws,2*n+8)
    check("IRH1.energy_sequence",all(a>b>0 for a,b in zip(m,m[1:])))
    check("IRH2.full_strict",all(strict(j) for j in forms(m,n)))
    x=diag(xs); w=diag(ws); i=eye(n)
    ps=[pproj(xs,ws,k) for k in range(1,max_depth+2)]
    deltas=[]
    changes=[]
    for k in range(1,max_depth+1):
        p,q=ps[k-1],ps[k]
        e=mul(mul(sub(i,p),x),p)
        d=sub(q,p)
        check("IRH3.nesting",mul(p,q)==p and mul(q,p)==p)
        check("IRH3.weighted_projection",mul(p,p)==p and mul(w,p)==mul(t(p),w))
        check("IRH3.innovation",d!=zero(n) and mul(d,d)==d and tr(d)==1)
        check("IRH3.residue_nonzero",e!=zero(n) and mul(d,e)==e)
        check("IRH3.residue_rank_one",all(e[a][c]*e[b][d0]==e[a][d0]*e[b][c]
              for a in range(n) for b in range(a+1,n)
              for c in range(n) for d0 in range(c+1,n)))
        for old in deltas:
            check("IRH4.orthogonality",mul(old,d)==zero(n) and mul(d,old)==zero(n))
        deltas.append(d)
        dj=dbl(d); r=rot(n); ii=eye(2*n)
        jp,jq=graph(p),graph(q)
        a=mul(r,dj)
        ret=add(sub(ii,dj),a)
        check("IRH3.graph_reflections",mul(jp,jp)==ii and mul(jq,jq)==ii)
        check("IRH3.graph_weighted",mul(dbl(w),jp)==mul(t(jp),dbl(w)))
        check("IRH3.graph_return",mul(jq,jp)==ret)
        check("IRH3.cayley",mul(add(ret,ii),a)==sub(ret,ii)
              and mul(ret,sub(ii,a))==add(ii,a))
        check("IRH3.square_support",mul(a,a)==scale(-1,dj))
        check("IRH3.innovation_hs",tr(scale(-1,mul(a,a)))==2)
        changes.append(a)
        acum=zero(2*n)
        for aa in changes:
            acum=add(acum,aa)
        check("IRH4.cumulative",acum==mul(r,dbl(sub(q,ps[0]))))
        check("IRH4.rank_budget",tr(scale(-1,mul(acum,acum)))==2*k)
        check("IRH4.norm_one",mul(mul(acum,acum),acum)==scale(-1,acum) and acum!=zero(2*n))
        # Schur norm, actual normalized finite synthetic measure.
        h0=forms(m,k)[0]
        v=[[m[k+j]] for j in range(k)]
        h=m[2*k]-mul(mul(t(v),inv(h0)),v)[0][0]
        check("IRH5.positive_schur",h>0)
        mc,y=compressed_moments(m,k,2*k+2)
        check("IRH5.prefix",mc[:2*k]==m[:2*k])
        check("IRH5.next_moment",m[2*k]-mc[2*k]==h)
        rtrue,rfinite=cheb_returns(m,2*k),cheb_returns(mc,2*k)
        check("IRH5.return_prefix",rtrue[:2*k]==rfinite[:2*k])
        check("IRH5.sharp_return",rtrue[2*k]-rfinite[2*k]==2**(4*k-1)*h)
        # Explicit exterior alternative: subtract a small uniform bank,
        # reconstruct the adjusted finite carrier, add it back at all orders.
        u=[F(1,j+1) for j in range(2*n+9)]
        eps=F(1,2)
        retained=m[:2*k]
        while True:
            adjusted=[a-eps*b for a,b in zip(retained,u)]
            if all(strict(j) for j in forms(adjusted,k)):
                break
            eps/=2
            if eps<F(1,2**1000):
                raise AssertionError("epsilon selection")
        adjusted_mc,_=compressed_moments(adjusted,k,2*n+6)
        infinite=[a+eps*b for a,b in zip(adjusted_mc,u)]
        check("IRH7.exterior_prefix",infinite[:2*k]==retained)
        check("IRH7.finite_mass",mc[0]==infinite[0]==1)
        check("IRH7.uniform_strict_extension",all(strict(j) for j in forms(infinite,k+2)))
        # The finite bank annihilates a nonzero degree-k polynomial.
        check("IRH7.finite_terminates",not strict(forms(mc,k+1)[0]))
        check("IRH7.infinite_has_new_reading",infinite[2*k]>mc[2*k])
        # Arbitrarily deeper finite witnesses (executed three sizes);
        # subtract a uniform discrete positive measure on M rational nodes.
        for size in (k+1,k+2,k+4):
            us=moments([F(j+1,size+1) for j in range(size)],[F(1,size)]*size,2*size)
            eps=F(1,2)
            while True:
                adjusted=[a-eps*b for a,b in zip(retained,us)]
                if all(strict(j) for j in forms(adjusted,k)):
                    break
                eps/=2
            comp,_=compressed_moments(adjusted,k,2*size)
            extension=[a+eps*b for a,b in zip(comp,us)]
            check("IRH7.finite_extension_prefix",extension[:2*k]==retained)
            check("IRH7.finite_extension_depth",all(strict(j) for j in forms(extension,size)))


def zsq(g,delta,eta=F(1)):
    # mu=(gamma-i*delta)^2; complex arithmetic represented by rational pairs.
    re=g*g-delta*delta
    im=-2*g*delta
    den=(eta+re)**2+im*im
    return ((eta-re)**2+im*im)/den


def band_certificate():
    T=3*10**12
    a=F(121,2)**2
    check("IRH6.inherited_count_lower",F(T,640)>1)
    check("IRH6.deficit_lower",4*F(99,100)>3*F(113,100)**2)
    check("IRH6.deficit_upper",4/F(99,100)<5)
    rows=[]
    for n in range(1,13):
        ls=[4**j*T for j in range(n+1)]
        intervals=[(1-F(5,L*L),1-F(3,4*L*L)) for L in ls]
        g=F(7,16*ls[-2]**2)
        w=a/(288*ls[-1]**4)
        for j,(lo,hi) in enumerate(intervals):
            check("IRH6.interior_band",0<lo<hi<1)
            # Exact controls at rational high-mode witnesses, not actual zeros.
            for gam in (F(ls[j]),F(21*ls[j],20),F(2*ls[j])):
                for de in (F(0),F(1,4),F(-1,2)):
                    v=zsq(gam,de)
                    check("IRH6.rational_mode_enclosure",lo<=v<=hi)
                    check("IRH6.rational_deficit",3/gam**2<=1-v<=5/gam**2)
        for j in range(n):
            gap=intervals[j+1][0]-intervals[j][1]
            check("IRH6.adjacent_gap",gap==F(7,16*ls[j]**2) and gap>=g)
        low=w*g**(2*n)/(n+1)**2
        check("IRH6.positive_actual_bound",low>0)
        # Exact bound serialized in factored form, avoids large integers.
        rows.append({"depth":n,"minimum_mode_weight":str(w),"minimum_gap":str(g),
                     "schur_bound":"minimum_mode_weight * minimum_gap**(2*depth)/(depth+1)**2",
                     "return_numerator_scale":str(2**(4*n-1))})
    return rows


def run():
    # Use positive rational weights at distinct rational synthetic modes.
    # No claim that these witness locations or weights are actual xi zeros.
    for xs,ws in (
        ([F(j,9) for j in range(1,8)],[F(1,7)]*7),
        ([zsq(F(g),F(1,4)) for g in range(2,9)],[F(1,7)]*7),
        ([F(1,7),F(2,5),F(3,7),F(5,8),F(11,13)],[F(j,15) for j in range(1,6)]),
    ):
        check("IRH1.distinct_synthetic_support",len(set(xs))==len(xs) and sum(ws)==1)
        validate_orbit(xs,ws)
    bands=band_certificate()
    # Counterexample to universal dynamics => infinity.
    r=rot(1); i=eye(2)
    check("IRH8.finite_periodic",r!=i and mul(mul(r,r),mul(r,r))==i)
    # A finite source with an invariant seed-containing carrier terminates.
    xs=[F(1,3),F(2,3)]; ws=[F(1,2),F(1,2)]
    p=pproj(xs,ws,2)
    check("IRH8.finite_saturation",p==eye(2) and mul(mul(sub(eye(2),p),diag(xs)),p)==zero(2))
    return {"theorems":"IRH-1--8",
            "frozen_main":"fe7fd904a964be308641d2752cb1bcdb9eb5469c",
            "sce_head":"e8d02901bf227b20e96e167fe37195ba4b86735d",
            "rcg_head":"c31690bfd6c0146d32cff7bf632650b46e8c865e",
            "arithmetic":"fractions.Fraction; no floats, assert or third-party libraries",
            "scope":"exact synthetic finite algebra plus explicit rational actual-source band-bound replay dependent on the frozen SII analytic count and tail bounds; no new xi evaluation or RH positivity",
            "synthetic_source_families":3,"actual_rational_bound_depths":bands,
            "check_counts":dict(sorted(counts.items())),"total_checks":sum(counts.values())}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    if args.check and args.write:
        p.error("choose --check or --write")
    data=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    path=HERE/"CERTIFICATE.json"
    if args.write:
        path.write_text(data,encoding="utf-8")
    if args.check and path.read_text(encoding="utf-8")!=data:
        raise SystemExit("frozen certificate mismatch")
    print(data,end="")
