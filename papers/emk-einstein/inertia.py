"""IF-14. First arrival and exact multi-terminal inertia by finite differences."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts import KAPPA
from history_graph import graph, layer, distance


def laplacian(vertices, edges):
    pos = {u:i for i, u in enumerate(vertices)}
    L = s.zeros(len(vertices))
    for a,b,w in edges:
        i,j = pos[a], pos[b]
        w = s.Rational(w)
        if w <= 0 or i == j:
            raise ValueError("positive links with distinct endpoints required")
        L[i,i] += w
        L[i,j] -= w
        L[j,j] += w
        L[j,i] -= w
    return L


def eliminate(L, M, ports):
    n = L.rows
    if ports < 1 or ports >= n:
        raise ValueError("place the nonempty port set first, retain interior cells")
    A, B, D = L[:ports,:ports], L[:ports,ports:], L[ports:,ports:]
    inv = D.inv()
    H = -inv*B.T
    return A+B*H, M[:ports,:ports]+H.T*M[ports:,ports:]*H, H, -inv*M[ports:,ports:]*H


def run():
    counts = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    depth = 3
    vertices = [x for k in range(depth+1) for x in layer(k)]
    edges = graph(depth)
    L = s.Rational(KAPPA)*laplacian(vertices, edges)
    n = len(vertices)
    M = s.diag(*(s.Integer(1+i%4) for i in range(n)))
    prev, now = s.zeros(n), s.eye(n)
    arrivals = {}
    for k in range(2*depth+1):
        for i in range(n):
            for j in range(n):
                if now[i,j] != 0 and (i,j) not in arrivals:
                    arrivals[i,j] = (k, now[i,j])
        prev, now = now, (2*s.eye(n)-M.inv()*L)*now-prev
    for i, a in enumerate(vertices):
        check("causal", all(arrivals[i,j][0] == distance(a,b) and arrivals[i,j][1] > 0
                            for j,b in enumerate(vertices)))
    check("off_root", arrivals[5,13][0] == 4 and vertices[5][0] == vertices[13][0])
    # Ports 0,1 with a hidden midpoint of inertia 4.
    L = laplacian([0,1,2], [(0,2,1), (1,2,1)])
    M = s.diag(1,1,4)
    S, Me, H, B = eliminate(L, M, 2)
    check("stiffness", S == s.Matrix([[1,-1],[-1,1]])/2)
    check("mass", Me == s.Matrix([[2,1],[1,2]]))
    check("fixed", H == s.Matrix([[1,1]])/2 and B == s.Matrix([[-1,-1]]))
    X = s.Matrix([1,1])
    Y = s.Matrix([1,-1])
    check("modes", Me*X == 3*X and Me*Y == Y and S*X == s.zeros(2,1))
    # Direct acceleration trials checked at successive operation indices.
    for L0, M0, p in [
        (L, M, 2), (L, M, 1),
        (laplacian(range(5), [(0,2,3),(2,3,2),(1,3,4),(1,4,5),(2,4,1)]),
         s.diag(3,1,2,5,7), 2)]:
        K, N, T, shift = eliminate(L0, M0, p)
        check("total_inertia", (s.ones(1,p)*N*s.ones(p,1))[0] == M0.trace())
        check("total_stiffness", K*s.ones(p,1) == s.zeros(p,1))
        for a in [s.ones(p,1), s.Matrix(range(1,p+1)), s.Matrix([(-1)**j for j in range(p)])]:
            def y(t):
                z = s.ones(p,1)*t+a*t*(t-1)/2
                return z.col_join(T*z+shift*a)
            for t in [-1,0,1,2,4]:
                force = M0*(y(t+1)-2*y(t)+y(t-1))+L0*y(t)
                check("hidden_free", force[p:,:] == s.zeros(L0.rows-p,1))
                check("observed_force", force[:p,:] == K*y(t)[:p,:]+N*a)
    for m, w in [(3,2),(5,7),(11,1)]:
        M0 = s.diag(1,m)
        L0 = laplacian([0,1], [(0,1,w)])
        K, N, _, _ = eliminate(L0, M0, 1)
        check("passenger", K[0,0] == 0 and N[0,0] == 1+m)
    return {"checks": sum(counts.values()), "groups": dict(counts), "arrival_pairs": len(arrivals),
            "hidden_midpoint": {"static": str(S), "inertia": str(Me)}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
