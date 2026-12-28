"""IF-15. Signed mixed work from a grounded network, including nonradial controls."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts import KAPPA, EMITTER
from history_graph import layer, graph, distance
from inertia import laplacian
from routing import reading, toggle


def grounded(depth, d=2, seed=1):
    vertices = [x for k in range(depth+1) for x in layer(k, d)]
    size = len(vertices)-len(layer(depth, d))
    K = s.Rational(KAPPA)*laplacian(vertices, graph(depth, d, seed))[:size,:size]
    return vertices[:size], K


def potential(k, depth, d):
    return sum((Q(1, n**d) for n in range(k+1, depth+1)), Q(0))/KAPPA


def compare(G, fixed, i, j, Q0, q):
    """IF-11 agreement for locations i and j with the moving source subtracted."""
    difference = Q0*(G[i,fixed]-G[j,fixed])
    trial = s.Matrix([q,0,0,0,difference,0])
    return reading(trial), toggle(trial)


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    check("scale", EMITTER/KAPPA == Q(1,36) and EMITTER**2/KAPPA == Q(1,1536))
    # Evaluate the entire original edge system, including the reaction on the outer layer.
    for d in (1,2,3):
        depth = 6
        f = Counter()
        for a,b,w in graph(depth, d):
            current = KAPPA*w*(potential(a[0],depth,d)-potential(b[0],depth,d))
            f[a] += current
            f[b] -= current
        for k in range(depth+1):
            target = Q(1) if k == 0 else -Q(1,(depth+1)**d) if k == depth else Q(0)
            check("all_rows", all(f[x] == target for x in layer(k,d)))
    # Invert the unreduced network without a radial ansatz.
    for depth,d in [(5,1),(3,2),(4,2),(3,3)]:
        v,K = grounded(depth,d)
        G = K.inv(method="DM")
        check("green", K*G == s.eye(len(v)) and G == G.T)
        check("pointwise", all(G[i,0] == potential(a[0],depth,d) for i,a in enumerate(v)))
        e = s.eye(len(v))
        for a,b,_ in graph(depth-1,d):
            i,j = v.index(a), v.index(b)
            check("drop", G[0,i]-G[0,j] == Q(1,b[0]**d)/KAPPA)
        # Recover mixed work by four separate preparations at each vertex.
        def energy(drive):
            y = G*drive
            return (y.T*K*y/2-drive.T*y)[0]
        for A,B in [(1,1), (1,-1), (4,1), (3,-2)]:
            left = s.Rational(A*EMITTER)*e[:,0]
            phi = [energy(left+s.Rational(B*EMITTER)*e[:,i])-energy(left)
                   -energy(s.Rational(B*EMITTER)*e[:,i])+energy(s.zeros(len(v),1))
                   for i in range(len(v))]
            check("cross", all(phi[i] == -A*B*EMITTER**2*G[0,i] for i in range(len(v))))
            check("signed_work", all(phi[v.index(a)]-phi[v.index(b)] == -Q(A*B,1536*b[0]**d)
                                     for a,b,_ in graph(depth-1,d)))
    v,K = grounded(3)
    G = K.inv(method="DM")
    r,a,b,c = (v.index(x) for x in [(0,0,0),(1,0,0),(2,0,0),(2,1,1)])
    check("equal_distance", distance(v[a],v[b]) == distance(v[a],v[c]) == 1)
    check("off_root", G[a,b] == Q(8008672,20636289) and G[a,c] == Q(32,243))
    check("self", G[r,b] == G[r,c] and G[b,b] != G[c,c])
    check("sign_control", G[r,a] > G[r,b] and
          G[r,a]-G[a,a]*2 < G[r,b]-G[b,b]*2)
    # Move each source separately, preserving the other. Use IF-11 on each contrast.
    directions = {}
    for target in [b,c]:
        gaps = []
        for j in range(1,5):
            gain, sign = compare(G,target,j,r,1,1)
            opposite, _ = compare(G,target,r,j,1,1)
            check("label_swap", gain == -opposite)
            gaps.append(gain)
            check("agreement", sign == (1 if gain >= 0 else -1))
        check("root_harmonic", sum(gaps) == 0)
        directions[str(v[target])] = list(map(str,gaps))
        if target == b:
            check("mutual_corner", gaps[0] == Q(195968,764307) and max(gaps[1:]) < 0)
        else:
            check("mutual_center", all(x == 0 for x in gaps))
        for strength in (1,-1):
            gain, sign = compare(G,r,a,target,1,strength)
            check("probe", sign == strength and gain == strength*Q(8,27))
    for d,depth in [(1,5),(2,4),(3,3)]:
        labels,L = grounded(depth,d)
        # Read the central-probe column with no symmetry reduction.
        for k in range(2,depth,2):
            t = labels.index((k,)+((k//2,)*d))
            psi = L.inv(method="DM")[:,t]
            check("reflection", all(psi[labels.index(z)] == psi[0] for z in layer(1,d)))
    # A seed change leaves all layer counts and total budgets unchanged.
    v2,K2 = grounded(3,seed=2)
    G2 = K2.inv(method="DM")
    check("seed", v == v2 and G2[r,b] == Q(12136,106239) and G2[r,c] == Q(161024,956151))
    # Relative edge-weight error bound, tested for all internal edges.
    eps = Q(1,20)
    full = v+layer(3)
    alt = [(i,j,w*(1+(-1)**t*eps)) for t,(i,j,w) in enumerate(graph(3))]
    new = (s.Rational(KAPPA)*laplacian(full,alt)[:len(v),:len(v)]).inv(method="DM")
    for u,t,_ in graph(2):
        i,j = v.index(u),v.index(t)
        delta = new[r,i]-new[r,j]-(G[r,i]-G[r,j])
        rhs2 = (eps/(1-eps))**2*G[r,r]*(G[i,i]+G[j,j]-2*G[i,j])
        check("weight_bound", delta**2 <= rhs2)
    check("changed", any(new[r,j] != G[r,j] for j in range(len(v))))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "unit_pair_outward_force": [str(-Q(1,1536*n**2)) for n in range(1,5)],
            "root_step_gains_unit_drives": directions,
            "off_root_green": [str(G[a,j]) for j in (b,c)],
            "seed_two_green": [str(G2[r,j]) for j in (b,c)]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
