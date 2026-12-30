#!/usr/bin/env python3
"""Exact finite RCG-1--7 replay; no numerical log or external dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
counts = Counter()
stats = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def ident(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def zero(n):
    return tuple((F(0),) * n for _ in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def scale(t, a):
    return tuple(tuple(t * x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def adj(a):
    return tuple(zip(*a))


def mul(a, b):
    n = len(a)
    ans = []
    for row in a:
        out = [F(0)] * n
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[j] += x*y
        ans.append(tuple(out))
    return tuple(ans)


def hs(a):
    return sum(x*x for row in a for x in row)


def blocks(a, b, c, d):
    return tuple(x+y for x, y in zip(a, b)) + tuple(x+y for x, y in zip(c, d))


def dbl(a):
    z = zero(len(a))
    return blocks(a, z, z, a)


def rot(n):
    i, z = ident(n), zero(n)
    return blocks(z, scale(-1, i), i, z)


def graph(p, t=F(1)):
    i = ident(len(p))
    c = F(2)*t*t/(1+t*t)
    s = F(2)*t/(1+t*t)
    a = sub(i, scale(c, p))
    b = scale(s, p)
    return blocks(a, b, b, scale(-1, a))


def partitions(n):
    def build(i, cells):
        if i == n:
            yield tuple(tuple(c) for c in cells)
            return
        for j in range(len(cells)):
            yield from build(i+1, cells[:j]+[cells[j]+[i]]+cells[j+1:])
        yield from build(i+1, cells+[[i]])
    yield from build(0, [])


def proj(pi):
    n = sum(map(len, pi))
    out = [list(r) for r in zero(n)]
    for cell in pi:
        for i in cell:
            for j in cell:
                out[i][j] = F(1, len(cell))
    return tuple(map(tuple, out))


def leq(pi, rho):
    return all(any(set(c) <= set(d) for d in pi) for c in rho)


def source(n, edges):
    a = [list(r) for r in zero(n)]
    for i, j in edges:
        a[i][j] = a[j][i] = F(1)
    return tuple(map(tuple, a))


def all_sources(n):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        yield source(n, [e for k, e in enumerate(edges) if mask >> k & 1])


def successor(pi, b):
    groups = []
    for cell in pi:
        d = {}
        for v in cell:
            key = tuple(sum(b[v][u] for u in c) for c in pi)
            d.setdefault(key, []).append(v)
        groups.extend(tuple(c) for c in d.values())
    return tuple(sorted(groups))


def residue(p, b):
    return mul(mul(sub(ident(len(p)), p), b), p)


def delta_check(p, q, e):
    n = len(p)
    i, z = ident(n), zero(n)
    d = sub(q, p)
    check("RCG1.nesting", mul(p, q) == p and mul(q, p) == p)
    check("RCG1.innovation_projection", adj(d) == d and mul(d, d) == d)
    check("RCG1.orthogonal_old", mul(p, d) == z and mul(d, p) == z)
    check("RCG1.absorption", mul(d, e) == e)
    check("RCG1.activation_iff", (e == z) == (d == z))
    check("RCG1.rank_trace", tr(d) == tr(q)-tr(p))
    rawp, rawq = sub(scale(2, p), i), sub(scale(2, q), i)
    raw = mul(rawq, rawp)
    check("RCG1.raw_rank_obstruction", raw == sub(i, scale(2, d)))
    check("RCG1.raw_minus_one_support", mul(add(raw, i), d) == z)
    return d


def lift_check(p, q, t=F(1), group="RCG23"):
    n = len(p)
    i, z = ident(2*n), zero(2*n)
    jp, jq = graph(p,t), graph(q,t)
    d = sub(q,p)
    db, r = dbl(d), rot(n)
    a = scale(t,mul(r,db))
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    w = add(add(sub(i,db),scale(c,db)), scale(s,mul(r,db)))
    for j in (jp,jq):
        check(group+".reflection", adj(j)==j and mul(j,j)==i)
        check(group+".balanced_trace", tr(j)==0)
    check(group+".endpoint_return",mul(jq,jp)==w)
    check(group+".unitary",mul(adj(w),w)==i)
    check(group+".marked_reversal",mul(mul(jp,w),jp)==adj(w))
    check(group+".cayley_forward",mul(add(w,i),a)==sub(w,i))
    check(group+".cayley_inverse",mul(w,sub(i,a))==add(i,a))
    # Explicit inverse of W+I: 1/2 identity on unaltered space,
    # ((1+c)I-sR)/( (1+c)^2+s^2 ) on innovation.
    den = (1+c)**2+s*s
    inv = add(scale(F(1,2),sub(i,db)),
              scale(1/den,sub(scale(1+c,db),scale(s,mul(r,db)))))
    check(group+".short_branch",mul(add(w,i),inv)==i)
    check(group+".anti_adjoint",adj(a)==scale(-1,a))
    check(group+".anticommutes",mul(jp,a)==scale(-1,mul(a,jp)))
    check(group+".square_support",mul(a,a)==scale(-t*t,db))
    check(group+".marked_recovery",mul(w,jp)==jq)
    recovered = tuple(tuple(a[n+j][k]/t for k in range(n)) for j in range(n))
    check(group+".innovation_recovery",recovered==d and add(p,recovered)==q)
    reverse = scale(-1,a)
    check(group+".reverse_cayley",mul(add(adj(w),i),reverse)==sub(adj(w),i))
    check(group+".norm",hs(a)==2*t*t*tr(d))
    check(group+".chord_cost",hs(sub(jq,jp))/4==2*t*t/(1+t*t)*tr(d))
    if t==1:
        check("RCG4.quarter_turn_on_support",mul(w,db)==a)
        check("RCG4.squared_return",mul(w,w)==sub(i,scale(2,db)))
        check("RCG4.fourth_return",mul(mul(w,w),mul(w,w))==i)
    return a,w


def chain_check(chain, group="RCG5"):
    n = len(chain[0])
    i, z = ident(2*n), zero(2*n)
    ads = []
    ws = i
    a_sum = z
    cost = F(0)
    for p,q in zip(chain, chain[1:]):
        d = dbl(sub(q,p))
        a = mul(rot(n),d)
        w = add(sub(i,d),a)
        for prev in ads:
            check(group+".orthogonal_support",mul(a,prev)==z and mul(prev,a)==z)
        ads.append(a)
        a_sum=add(a_sum,a)
        ws=mul(w,ws)
        cost += hs(sub(graph(q),graph(p)))/4
    dt=dbl(sub(chain[-1],chain[0]))
    check(group+".additive_cayley",a_sum==mul(rot(n),dt))
    check(group+".telescope",ws==mul(graph(chain[-1]),graph(chain[0])))
    check(group+".aggregate_cayley",mul(ws,sub(i,a_sum))==add(i,a_sum))
    check(group+".additive_squared_norm",sum(hs(a) for a in ads)==hs(a_sum))
    check(group+".cost_budget",cost==tr(chain[-1])-tr(chain[0]))
    return a_sum,ws,cost


def closure(pi,b):
    out=[pi]
    while True:
        nxt=successor(out[-1],b)
        if nxt==out[-1]:
            return out
        out.append(nxt)


def run():
    # Exhaust exact SRC least-adequacy and RCG lift on every finite
    # simple undirected source and partition through n=4.
    for n in range(1,5):
        ps=list(partitions(n))
        pp={pi:proj(pi) for pi in ps}
        for b in all_sources(n):
            stats["simple_sources"]+=1
            for pi,p in pp.items():
                rho=successor(pi,b)
                q=pp[rho]
                e=residue(p,b)
                stats["source_partition_cases"]+=1
                if p!=q: stats["active_cases"]+=1
                check("SRC.least_refinement",leq(pi,rho))
                for sigma,v in pp.items():
                    if leq(pi,sigma):
                        adequate=mul(v,e)==e
                        check("SRC.adequacy_iff",adequate==leq(rho,sigma))
                        stats["candidate_refinements"]+=1
                d=delta_check(p,q,e)
                check("RCG1.cell_count",tr(d)==len(rho)-len(pi))
                lift_check(p,q)
                c=closure(pi,b)
                check("RCG5.termination_bound",len(c)-1<=n-len(pi))
                check("RCG5.terminal_zero",residue(pp[c[-1]],b)==zero(n))
                chain_check([pp[x] for x in c])
    # Graph-lift composition across every strict 3-cut nesting on four roles.
    ps=list(partitions(4))
    pp={pi:proj(pi) for pi in ps}
    for p,q,r in ((p,q,r) for p in ps for q in ps for r in ps
                  if p!=q and q!=r and leq(p,q) and leq(q,r)):
        chain_check([pp[p],pp[q],pp[r]],"RCG5.all_nested_triples")
        stats["strict_nested_triples"]+=1
    # Two valid local repairs in opposite order; simultaneous versus two events.
    pi=((0,1),(2,3))
    a=((0,),(1,),(2,3))
    b=((0,1),(2,),(3,))
    z=((0,),(1,),(2,),(3,))
    path=source(4,[(0,1),(1,2),(2,3)])
    check("RCG7.simultaneous_successor",successor(pi,path)==z)
    for middle in (a,b):
        check("RCG7.admissible_local",leq(pi,middle) and leq(middle,successor(pi,path)))
        check("RCG7.local_completes",successor(middle,path)==z)
    p,qa,qb,qz=map(proj,(pi,a,b,z))
    one=chain_check([p,qz],"RCG7.direct")
    route_a=chain_check([p,qa,qz],"RCG7.route_a")
    route_b=chain_check([p,qb,qz],"RCG7.route_b")
    check("RCG7.route_invariant",one==route_a==route_b)
    check("RCG7.marker_required",p!=qb and sub(qa,p)==sub(qz,qb))
    # Normalization family: exact rational trig and Cayley.
    for t in (F(-2),F(-1),F(-1,2),F(1,2),F(1),F(2),F(7,3)):
        lift_check(p,qz,t,"RCG6.normalization")
        stats["normalization_cases"]+=1
    check("RCG6.nonunique_magnitude",graph(qz,F(1))!=graph(qz,F(2)))
    # Same P, vanishing source vs nonzero magnitude; scaling obstruction.
    check("RCG7.zero_source",successor(pi,zero(4))==pi)
    for a in (F(-3),F(1,1000000),F(2),F(7,11)):
        bs=scale(a,path)
        check("RCG6.source_scale_residue",residue(p,bs)==scale(a,residue(p,path)))
        check("RCG6.source_scale_successor",successor(pi,bs)==z)
    # Nonconstant signed, nonreciprocal rational source (allowed in SRC).
    directed=((F(1,3),F(-1),F(2,5)),(F(0),F(2),F(1,4)),(F(-2),F(1),F(0)))
    pi3=((0,1,2),)
    pp3=proj(pi3)
    q3=proj(successor(pi3,directed))
    delta_check(pp3,q3,residue(pp3,directed))
    lift_check(pp3,q3)
    check("RCG7.nonreciprocal",directed!=adj(directed) and q3!=pp3)
    # Nonlinear dimension can exceed the residual rank: one cell -> three
    # different row sums -> two-dimensional innovation from a rank-one E.
    diagonal=tuple(tuple(F(i+1) if i==j else F(0) for j in range(3)) for i in range(3))
    ee=residue(pp3,diagonal)
    q3=proj(successor(pi3,diagonal))
    d=delta_check(pp3,q3,ee)
    check("RCG7.nonlinear_innovation",tr(d)==2 and ee!=zero(3) and
          all(ee[i][0]==ee[i][j] for i in range(3) for j in range(3)))
    # SRC-5 same present typed residual but different future; original witness.
    first=source(5,[(0,1),(0,3),(0,4),(1,2),(1,4),(2,3)])
    second=source(5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)])
    p5=((0,1,2,3,4),)
    initial=proj(p5)
    check("RCG7.same_residue",residue(initial,first)==residue(initial,second))
    c1,c2=closure(p5,first),closure(p5,second)
    check("RCG7.same_first_change",c1[1]==c2[1])
    check("RCG7.different_future",len(c1[-1])!=len(c2[-1]))
    # Explicit covariance under role relabeling (one nontrivial permutation).
    perm=(2,0,3,1)
    u=tuple(tuple(F(j==perm[i]) for j in range(4)) for i in range(4))
    pp=mul(mul(u,p),adj(u)); qq=mul(mul(u,qz),adj(u))
    ud=dbl(u)
    check("RCG2.covariance",graph(pp)==mul(mul(ud,graph(p)),adj(ud)))
    aa=mul(rot(4),dbl(sub(qq,pp)))
    check("RCG3.covariance",aa==mul(mul(ud,one[0]),adj(ud)))
    return {
        "theorems":"RCG-1--7",
        "antecedent_main":"fe7fd904a964be308641d2752cb1bcdb9eb5469c",
        "sce_pinned_head":"e8d02901bf227b20e96e167fe37195ba4b86735d",
        "arithmetic":"exact fractions.Fraction; no assert, floats, or external libraries",
        "scope":"synthetic exhaustive finite source/partition controls; no physical experiment, actual RH-source evaluation, or unconditional physical activation",
        "statistics":dict(sorted(stats.items())),
        "check_counts":dict(sorted(counts.items())),
        "total_checks":sum(counts.values()),
    }


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if args.check and args.write:
        parser.error("choose only one of --check / --write")
    result=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    target=HERE/"CERTIFICATE.json"
    if args.write:
        target.write_text(result,encoding="utf-8")
    if args.check and target.read_text(encoding="utf-8")!=result:
        raise SystemExit("frozen certificate mismatch")
    print(result,end="")
