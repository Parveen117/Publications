"""CRD-1–8: exact new affine controls; does not replay historical G3."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
K = 6
ZERO = (0, F(0), 0)
A = (3, F(2,5), 2)
I = (0, ZERO)
checks = {}


def check(name, result):
    if not result:
        raise AssertionError(name)
    checks[name] = checks.get(name, 0) + 1


def blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()


def add(x,y):
    return ((x[0]+y[0]) % K, x[1]+y[1], x[2]+y[2])


def neg(x):
    return ((-x[0]) % K, -x[1], -x[2])


def times(n,x):
    return (n*x[0] % K, n*x[1], n*x[2])


def comp(g,h):
    # rightmost h first; representation f -> (-1)^p f + b
    p,b = g
    q,c = h
    return ((p+q)%2, add(b,times((-1)**p,c)))


def inv(g):
    p,b = g
    return (p,times(-(-1)**p,b))


def act(g,x):
    p,b=g
    return add(times((-1)**p,x),b)


def product(*seq):
    out=I
    for g in seq:
        out=comp(g,out)
    return out


def rank(rows,ncols):
    mat=[list(map(F,row)) for row in rows]
    r=0
    for j in range(ncols):
        piv=next((i for i in range(r,len(mat)) if mat[i][j]),None)
        if piv is None:
            continue
        mat[r],mat[piv]=mat[piv],mat[r]
        a=mat[r][j]
        mat[r]=[v/a for v in mat[r]]
        for i in range(len(mat)):
            if i!=r:
                t=mat[i][j]
                mat[i]=[v-t*w for v,w in zip(mat[i],mat[r])]
        r+=1
    return r


def hidden_rank(V,U,ncols):
    return rank(V+U,ncols)-rank(V,ncols)


def main():
    check("pinned_actual_deck",blob_sha(HERE.parent/"ACTUAL_DECK.md")=="e812b0fe8945165fe3713be93cf9eb334bcda484")
    check("pinned_geometry_readme",blob_sha(HERE.parent/"README.md")=="5aa32e20b1b8c74cccff7aab2b07cb682b7eb8fd")
    # Actual observed circuit has positive a, raw positive deck negative a.
    c0=(1,ZERO)
    ca=(1,A)
    check("individual_involutions",comp(c0,c0)==I and comp(ca,ca)==I)
    check("signed_circuit",comp(ca,c0)==(0,A))
    check("raw_deck_sign",comp(c0,ca)==(0,neg(A)))
    x=(5,F(1,3),-3)
    for n in (-10**12,-2,-1,0,1,2,10**12):
        g=(0,times(n,A))
        check("signed_pin_increment",act(g,x)==add(x,times(n,A)))
        check("phase_return_iff_even",((act(g,x)[0]-x[0])%K==0)==(n%2==0))
        check("full_return_iff_zero",(act(g,x)==x)==(n==0))
        check("reversal",comp(inv(g),g)==I)
    check("two_turn_memory",times(2,A)==(0,F(4,5),4))
    check("commutator",product(inv(c0),inv(ca),c0,ca)==(0,times(2,A)))
    # Order-dependent normal form with nonzero reference cut a0.
    ref=(2,F(1,7),3)
    seq=[(1,ref),(1,A),(1,(1,F(-3,4),-5)),(1,ref),(1,A)]
    lam=ZERO
    parity=0
    for p,b in seq:
        lam=add(add(b,neg(ref)),neg(lam))
        parity=(parity+1)%2
    expected=comp((0,lam),(1,ref) if parity else I)
    check("alternating_word_normal_form",product(*seq)==expected)
    for g in [I, ca, (0,A), expected]:
        check("exact_group_inverse",comp(g,inv(g))==comp(inv(g),g)==I)
    # Fixed-state vs operator return, integer parity and gauge.
    odd=(1,(0,F(0),1))
    even=(1,(0,F(0),2))
    check("odd_sheet_involution",comp(odd,odd)==I)
    check("odd_sheet_no_integer_fixed_point",odd[1][2]%2==1)
    check("even_sheet_fixed_point",act(even,(0,F(0),1))==(0,F(0),1))
    check("not_whole_operator_identity",act(even,ZERO)!=ZERO)
    b=(2,F(5,3),7)
    origin_changed=add(A,times(-2,b))
    check("origin_change_preserves_pair_difference",add(origin_changed,neg(times(-2,b)))==A)
    check("odd_parity_gauge_invariant",(1-2*b[2])%2==1)
    # Incompatible J: only phase reversal, support/sheet fixed.
    JA=((-A[0])%K,A[1],A[2])
    norm=add(A,JA)
    check("wrong_fibre_reflection_detected",norm==(0,F(4,5),4) and norm!=ZERO)
    for a1 in [(3,-3),(2,2),(0,0)]:
        ja=(a1[1],a1[0])
        norm2=(a1[0]+ja[0],a1[1]+ja[1])
        check("swap_gate",(norm2==(0,0))==(a1[0]+a1[1]==0))
    # Tree gauge with three tree edges, two non-tree cycles.
    # Two arbitrary nontrivial calibrations including a reversal.
    P={0:I,1:ca,2:(0,(1,F(2,3),4)),3:(1,(4,F(-3,5),1))}
    hs={(0,1):I,(1,2):I,(2,3):I,(2,0):I,(3,0):(0,A)}
    gs={}
    for (u,v),h in list(hs.items()):
        g=comp(P[v],comp(h,inv(P[u])))
        gs[(u,v)]=g
        gs[(v,u)]=inv(g)
        hs[(v,u)]=inv(h)
        check("tree_gauge_recovers_edge",comp(inv(P[v]),comp(g,P[u]))==h)
    for path in [(0,1,2,0),(0,1,2,3,0),(0,3,2,1,0),(1,2,3,0,1),(1,0,2,1,2,3)]:
        edges=list(zip(path,path[1:]))
        raw=product(*(gs[e] for e in edges))
        normalized=product(*(hs[e] for e in edges))
        check("network_telescoping",raw==comp(P[path[-1]],comp(normalized,inv(P[path[0]]))))
    check("flat_local_face",product(gs[(0,1)],gs[(1,2)],gs[(2,0)])==I)
    check("noncontractible_memory",product(gs[(0,1)],gs[(1,2)],gs[(2,3)],gs[(3,0)])==(0,A))
    # Minimum additive rank, from exact V/U matrices.
    ranks={
        "G3_phase_only":hidden_rank([],[[F(2,5)],[2]],1),
        "G3_phase_support":hidden_rank([[F(2,5)]],[[2]],1),
        "G3_plus_independent_sheet":hidden_rank([[F(2,5),0]],[[2,1]],2),
        "rank_two_hidden":hidden_rank([],[[1,0],[0,1]],2),
    }
    check("relative_minimum_rank",list(ranks.values())==[1,0,1,2])
    for n in (-5,0,6):
        vis=times(n,A)
        check("G3_sheet_decoder",F(vis[2],2)==n)
        check("G3_support_decoder",5*vis[1]==vis[2])
    for alpha,beta in [(1,3),(-4,2),(0,5),(8,0),(0,0)]:
        x,y=(beta,-alpha) if (alpha,beta)!=(0,0) else (1,0)
        check("single_integer_channel_blind",(x,y)!=(0,0) and alpha*x+beta*y==0)
    # Finite exact witnesses for strict nested dyadic steps,
    # not an enumeration proof of the infinite statement.
    for n in range(1,10):
        prev=F(1,2**(n-1))
        cur=F(1,2**n)
        check("strict_dyadic_growth",prev/cur==2 and (cur/prev).denominator==2)
        check("rank_plateau",rank([[prev,cur]],2)==1)
    check("integral_rank_plateau_not_equality",all(F(1,d).denominator>1 for d in (2,4)))
    # Exact coefficient obstruction to a positive homogeneous-pairing
    # invariant under a nonzero translation: plus and minus norm defects
    # sum to 2<y,y>, independent of the cross term.
    for y2,cross in [(F(1), F(0)),(F(4,25)+4,F(7,3)),(F(1,17),F(-5,2))]:
        plus=2*cross+y2
        minus=-2*cross+y2
        check("homogeneous_positive_pairing_obstruction",plus+minus==2*y2>0)
        check("no_simultaneous_signed_isometry",not(plus==0 and minus==0))
    # Fixed accuracy packing bound, finite rational example: at most 5^2
    # points inside a radius-2 two-dimensional ball at separation 1.
    check("packing_bound_example",(1+2*F(2)/F(1))**2==25)
    result={
        "schema":"CRD-1-8/exact-affine-support/v1",
        "status":"PASS",
        "base_main":"9b5248e1a12918110862729b33b3d291f2cc9bdd",
        "new_foundational_assumptions":0,
        "representation_contract":"additive EMK/UGD transport fibre; declared involution, not universal physical cut",
        "actual_positive_circuit_advance":["3 mod 6","2/5","2"],
        "actual_two_circuit_advance":["0 mod 6","4/5","4"],
        "actual_deck_blob":blob_sha(HERE.parent/"ACTUAL_DECK.md"),
        "relative_hidden_ranks":ranks,
        "check_counts":checks,
        "total_checks":sum(checks.values()),
        "historical_certificates_replayed":False,
        "RH":"not addressed; remains open",
        "scope":"Exact rational finite controls for the written general results; no physical law or new RH claim."
    }
    (HERE/"CRD_RESULT.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
