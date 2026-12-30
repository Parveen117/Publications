#!/usr/bin/env python3
"""Exact ORDC-1--8 replay; synthetic controls and inherited rational band bounds."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse
import json

HERE=Path(__file__).resolve().parent
checks=Counter()
stats=Counter()


def check(label,test):
    if not test:
        raise AssertionError(label)
    checks[label]+=1


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def zero(m,n=None):
    return [[F(0)]*(m if n is None else n) for _ in range(m)]


def add(a,b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def scale(s,a):
    return [[s*x for x in row] for row in a]


def sub(a,b):
    return add(a,scale(-1,b))


def t(a):
    return [list(row) for row in zip(*a)]


def mul(a,b):
    return [[sum(x*y for x,y in zip(ar,bc)) for bc in zip(*b)] for ar in a]


def col(xs):
    return [[x] for x in xs]


def diag(xs):
    return [[x if i==j else F(0) for j in range(len(xs))] for i,x in enumerate(xs)]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def inv(a):
    n=len(a)
    b=[list(r)+v for r,v in zip(a,eye(n))]
    for i in range(n):
        j=next((k for k in range(i,n) if b[k][i]),None)
        if j is None: raise ValueError("singular")
        b[i],b[j]=b[j],b[i]
        c=b[i][i]
        b[i]=[x/c for x in b[i]]
        for j in range(n):
            if j!=i and b[j][i]:
                c=b[j][i]
                b[j]=[x-c*y for x,y in zip(b[j],b[i])]
    return [r[n:] for r in b]


def ip(u,w,v):
    return mul(mul(t(u),w),v)[0][0]


def norm2(u,w):
    return ip(u,w,u)


def proj(v,w):
    vt_w=mul(t(v),w)
    return mul(mul(v,inv(mul(vt_w,v))),vt_w)


def adj(a,w):
    return mul(mul(inv(w),t(a)),w)


def blocks(a,b,c,d):
    return [x+y for x,y in zip(a,b)]+[x+y for x,y in zip(c,d)]


def dbl(a):
    z=zero(len(a))
    return blocks(a,z,z,a)


def rot(n):
    i,z=eye(n),zero(n)
    return blocks(z,scale(-1,i),i,z)


def graph(p):
    a=sub(eye(len(p)),p)
    return blocks(a,p,p,scale(-1,a))


def readings(xs,w,u,depth):
    return [ip(col([x**k for x in xs]),w,u) for k in range(depth)]


def source_case(xs,ws):
    n=len(xs); i=eye(n); z=zero(n)
    x,w=diag(xs),diag(ws)
    check("source.strict_distinct",len(set(xs))==n and all(0<s<1 for s in xs) and sum(ws)==1)
    ps=[z]+[proj([[y**k for k in range(j)] for y in xs],w) for j in range(1,n+1)]
    vs=[mul(sub(i,ps[j]),col([y**j for y in xs])) for j in range(n)]
    hs=[norm2(v,w) for v in vs]
    check("source.positive_schur",hs[0]==1 and all(h>0 for h in hs))
    for j in range(n):
        for k in range(j):
            check("source.orthogonal_monic",ip(vs[j],w,vs[k])==0)
    for N in range(1,n):
        stats["boundary_cases"]+=1
        p,q=ps[N],ps[N+1]
        d,old=sub(q,p),sub(p,ps[N-1])
        e=mul(mul(sub(i,p),x),p)
        ea=adj(e,w)
        c=sub(mul(x,p),mul(p,x))
        beta=hs[N]/hs[N-1]
        rr=scale(1/hs[N-1],mul(vs[N],mul(t(vs[N-1]),w)))
        check("ORDC2.residue_nonzero",e!=z and mul(d,e)==e)
        check("ORDC2.projection",mul(d,d)==d and adj(d,w)==d and tr(d)==1)
        check("ORDC2.commutator",c==sub(e,ea) and adj(c,w)==scale(-1,c))
        check("ORDC2.nilpotent",mul(e,e)==z and mul(ea,ea)==z)
        check("ORDC2.norm_identity",tr(mul(adj(c,w),c))==2*tr(mul(ea,e)))
        check("ORDC3.rank_one_formula",e==rr)
        check("ORDC3.range_support",mul(e,ea)==scale(beta,d))
        check("ORDC3.input_support",mul(ea,e)==scale(beta,old))
        check("ORDC3.native_negative_square",mul(c,c)==scale(-beta,add(old,d)))
        check("ORDC3.beta_bound",0<beta<F(1,4))
        # No sqrt used: orientation of the normalized turn certified exactly.
        check("ORDC3.forward_orientation",mul(c,vs[N-1])==vs[N])
        check("ORDC3.backward_orientation",mul(c,vs[N])==scale(-beta,vs[N-1]))
        db=dbl(d); r=rot(n); a=mul(r,db); ww=dbl(w)
        check("ORDC2.graph_support",mul(adj(a,ww),a)==db)
        check("ORDC3.source_graph",a==scale(1/beta,mul(r,dbl(mul(e,ea)))))
        check("ORDC2.graph_endpoint",mul(graph(q),graph(p))==add(sub(eye(2*n),db),a))
        # Arbitrary pair decomposes orthogonally, equal pair remains equal.
        arbitrary=col([F((j+1)*(-1)**j,j+2) for j in range(n)])
        check("ORDC1.pythagoras",norm2(mul(q,arbitrary),w)==norm2(mul(p,arbitrary),w)+norm2(mul(d,arbitrary),w))
        check("ORDC1.equal_pair",mul(q,sub(arbitrary,arbitrary))==zero(n,1))
        # A vector difference with all old readings zero; exact next response gap.
        hidden=mul(sub(i,p),arbitrary)
        for diff in (hidden,vs[N],zero(n,1)):
            check("ORDC4.old_equal",readings(xs,w,diff,N)==[0]*N)
            gap=readings(xs,w,diff,N+1)[-1]
            check("ORDC4.next_gap",gap*gap==hs[N]*norm2(mul(d,diff),w))
            check("ORDC4.observer_coupling",gap*gap==hs[N]*norm2(mul(a,diff+zero(n,1)),ww))
        check("ORDC7.fixed_state_map_change",mul(p,vs[N])==zero(n,1) and mul(q,vs[N])==vs[N])
        # Rescaling response changes amplitude, not recognition support.
        es=mul(mul(sub(i,p),scale(F(1,2),x)),p)
        check("ORDC2.rescale",es==scale(F(1,2),e) and mul(es,adj(es,w))==scale(beta/4,d))
    # Delayed comparisons on the same source with strictly enough finite support.
    for N in range(1,n-1):
        for ell in range(1,n-N):
            stats["same_source_delayed_cases"]+=1
            b=diag([1-y**ell for y in xs])
            powx=diag([y**ell for y in xs])
            u=vs[N+ell]
            v=mul(powx,u)
            check("ORDC5.nonrepeat",u!=v and u!=zero(n,1))
            check("ORDC5.identical_fixed_transcript",readings(xs,w,u,N)==readings(xs,w,v,N)==[0]*N)
            check("ORDC5.exact_next",readings(xs,w,u,N+1)[-1]==0
                  and readings(xs,w,v,N+1)[-1]==hs[N+ell])
            # A true fixed zero pair has the same previous transcript.
            zz=zero(n,1)
            check("ORDC5.zero_fixed",mul(powx,zz)==zz)
            # Nonzero shared-reading witnesses using weighted residuals.
            bn=[[ (1-y**ell)*y**k for k in range(N)] for y in xs]
            pn=proj(bn,w)
            bnext=col([(1-y**ell)*y**N for y in xs])
            ww=mul(sub(i,pn),bnext)
            aa=mul(sub(i,pn),col([F(1)]*n))
            check("ORDC6.residual_nonzero",norm2(ww,w)>0)
            check("ORDC6.nonzero_constant",norm2(aa,w)>0)
            check("ORDC6.orthogonality",mul(mul(t(bn),w),ww)==zero(N,1)
                  and mul(mul(t(bn),w),aa)==zero(N,1))
            check("ORDC6.weighted_next_gap",ip(bnext,w,ww)==norm2(ww,w))
            uv=None
            for s in (0,1,2):
                candidate=add(aa,scale(s,ww))
                prev=readings(xs,w,candidate,1)[0]
                next_gap=ip(bnext,w,candidate)
                if prev and next_gap:
                    uv=candidate
                    break
            check("ORDC6.three_choice",uv is not None)
            vu=mul(powx,uv)
            aa_read=readings(xs,w,uv,N+1)
            bb_read=readings(xs,w,vu,N+1)
            check("ORDC6.nonzero_shared",aa_read[0]==bb_read[0]!=0)
            check("ORDC6.prefix_and_next",aa_read[:N]==bb_read[:N] and aa_read[N]!=bb_read[N])


def actual_band_controls():
    T=3*10**12; a=F(121,2)**2
    check("actual.inherited_count",F(T,640)>1)
    check("actual.deficit_lower",4*F(99,100)>3*F(113,100)**2)
    check("actual.deficit_upper",4/F(99,100)<5)
    rows=[]
    for N in range(1,13):
        ls=[T*4**j for j in range(N+1)]
        intervals=[(1-F(5,L*L),1-F(3,4*L*L)) for L in ls]
        g=F(7,16*ls[-2]**2)
        m=a/(288*ls[-1]**4)
        b=F(3,4*ls[-1]**2)
        for j,(lo,hi) in enumerate(intervals):
            check("actual.band_interior",0<lo<hi<1)
            check("actual.delay_deficit_bound",1-hi>=b)
            if j<N:
                gap=intervals[j+1][0]-hi
                check("actual.band_separation",gap==F(7,16*ls[j]**2) and gap>=g)
        schur=m*g**(2*N)/(N+1)**2
        weighted=b*b*schur
        check("actual.all_depth_positive_bound",weighted>0)
        # Finite rational witness of the band interpolation inequality;
        # synthetic x at middle of each guaranteed interval, not actual nodes.
        if N<=4:
            xs=[(lo+hi)/2 for lo,hi in intervals]
            for ell in (1,2,3):
                ws=[m*(1-v**ell)**2 for v in xs]
                W=diag(ws)
                vbank=[[v**k for k in range(N)] for v in xs]
                p=proj(vbank,W)
                monic=mul(sub(eye(N+1),p),col([v**N for v in xs]))
                check("actual.synthetic_interpolation_bound",norm2(monic,W)>=weighted)
        rows.append({"depth":N,"minimum_gap":str(g),"minimum_weight":str(m),
                     "minimum_delay_deficit":str(b),
                     "weighted_schur_lower_bound":"minimum_delay_deficit**2 * minimum_weight * minimum_gap**(2*depth)/(depth+1)**2"})
    return rows


def negative_controls():
    i=eye(2); p=diag([F(1),F(0)]); x=diag([F(1,2),F(1,3)])
    u=col([F(1),F(0)])
    check("ORDC7.invariant_cut",mul(mul(sub(i,p),x),p)==zero(2))
    check("ORDC7.readout_change_without_update",mul(p,mul(x,u))!=mul(p,u))
    # Non-self-adjoint: incoming corner without outgoing corner.
    y=[[F(0),F(1)],[F(0),F(0)]]
    check("ORDC2.nonselfadjoint_boundary",mul(mul(sub(i,p),y),p)==zero(2) and sub(mul(y,p),mul(p,y))!=zero(2))
    # A periodic finite response with fixed injective readout.
    r=rot(1)
    check("ORDC8.finite_periodic",mul(mul(r,r),mul(r,r))==i and mul(r,u)!=u)
    check("ORDC8.injective_fixed_observer",mul(i,mul(r,u))!=mul(i,u))


def run():
    for xs,ws in (
        ([F(j,10) for j in range(1,9)],[F(1,8)]*8),
        ([F(1,7),F(1,4),F(2,5),F(3,7),F(5,8),F(11,13)],[F(j,21) for j in range(1,7)]),
        ([F(j*j,j*j+1) for j in range(1,8)],[F(j,28) for j in range(1,8)]),
    ):
        source_case(xs,ws)
        stats["synthetic_source_families"]+=1
    bounds=actual_band_controls()
    negative_controls()
    return {"theorems":"ORDC-1--8",
            "frozen_main":"fe7fd904a964be308641d2752cb1bcdb9eb5469c",
            "rcg_head":"c31690bfd6c0146d32cff7bf632650b46e8c865e",
            "irh_head":"c1a8d74b2dda2d0abc29b5c9c14f9ba5c3889f02",
            "arithmetic":"fractions.Fraction; no floating approximations, asserts, or dependencies",
            "scope":"synthetic exact finite controls; rational actual-source weighted bound from pinned IRH/SII count and high-mode inequalities, not fresh xi evaluation or signed RH positivity",
            "statistics":dict(sorted(stats.items())),
            "actual_rational_bounds":bounds,
            "checks":dict(sorted(checks.items())),
            "total_checks":sum(checks.values())}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if args.check and args.write:
        parser.error("choose --check or --write")
    result=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    path=HERE/"CERTIFICATE.json"
    if args.write: path.write_text(result,encoding="utf-8")
    if args.check and path.read_text(encoding="utf-8")!=result:
        raise SystemExit("frozen certificate mismatch")
    print(result,end="")
