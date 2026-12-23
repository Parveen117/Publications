"""RC-3. Rooted EMK comparison graph, first returns and finite detection."""
from collections import Counter, deque
import sympy as s

I = s.eye(2)
Z = s.zeros(2)
R = s.Matrix([[0, -1], [1, 0]])
K = s.diag(1, -1)
U = (3*I+4*R)/5


def build(edges):
    """Transport T in an edge (i,j,w,T) maps column i to column j."""
    n = 1+max(max(i, j) for i, j, w, T in edges)
    G = [{} for _ in range(n)]
    L = s.zeros(2*n)
    for i, j, w, T in edges:
        if min(i, j) < 0 or i == j or j in G[i] or w <= 0 or T.T*T != I:
            raise ValueError("need a simple positive graph of isometries")
        G[i][j] = (w, T)
        G[j][i] = (w, T.T)
        D = s.zeros(2, 2*n)
        D[:, 2*i:2*i+2] = -T
        D[:, 2*j:2*j+2] = I
        L += w*D.T*D
    if not G[0]:
        raise ValueError("missing root")
    degree = [sum((w for w, _ in row.values()), s.S.Zero) for row in G]
    return G, degree, L


def horizon(edges, G, degree):
    """BFS transport and one explicit first-return witness per chord."""
    queue = deque([0])
    parent, depth, tree = {0: None}, {0: 0}, {0: I}
    while queue:
        i = queue.popleft()
        for j, (_, T) in G[i].items():
            if j not in parent:
                parent[j] = i
                depth[j] = depth[i]+1
                tree[j] = T*tree[i]
                queue.append(j)
    if len(parent) < len(G):
        raise ValueError("disconnected")
    N, C, test, trial = 0, s.S.One, Z, Z
    for i, j, w, T in edges:
        if i == parent[j] or j == parent[i]:
            continue
        N = max(N, depth[i]+depth[j]+1)
        coeff = s.Rational(w)
        for k in (i, j):
            while k != 0:
                coeff *= G[k][parent[k]][0]/degree[k]
                k = parent[k]
        C = max(C, w/coeff)
        D = I-tree[j].T*T*tree[i]
        test += coeff*D.T*D
        trial += w*D.T*D
    return N, C, test, trial


def returns(G, degree, steps):
    """Aggregate by terminal vertex, retaining both total weight and matrix."""
    sums = {0: (s.S.One, I)}
    mass, H = s.S.Zero, Z
    for _ in range(steps):
        fresh = {}
        for i, (weight, M) in sums.items():
            for j, (w, T) in G[i].items():
                p = w/degree[i]
                if j == 0:
                    mass += p*weight
                    H += p*T*M
                else:
                    before, total = fresh.get(j, (s.S.Zero, Z))
                    fresh[j] = (before+p*weight, total+p*T*M)
        sums = fresh
    return degree[0]*(mass*I-H), 1-mass


def psd(X):
    return X == X.T and X[0, 0] >= 0 and X[1, 1] >= 0 and X.det() >= 0


def run():
    counts = Counter()

    def check(name, condition):
        if not condition:
            raise ArithmeticError((name, counts[name]))
        counts[name] += 1

    def examine(edges):
        G, degree, L = build(edges)
        N, C, test, trial = horizon(edges, G, degree)
        F = -L[2:, 2:].inv()*L[2:, :2]
        S = L[:2, :2]+L[:2, 2:]*F
        lifted = I.col_join(F)
        check("extension", (L*lifted)[2:, :] == s.zeros(2*len(G)-2, 2))
        check("elimination", lifted.T*L*lifted == S and psd(S))
        B, tail = returns(G, degree, N)
        for diff in (test, B-test, S-B, trial-S, C*B-trial):
            check("sandwich", psd(diff))
        check("kernel", S.nullspace() == B.nullspace())
        check("truncation", psd(2*degree[0]*tail*I-S+B))
        # A finite rooted Jacobi sweep starting from zero retains the same
        # matrix part. The missing constant term is the unreturned mass.
        M = [I]+[Z]*(len(G)-1)
        for _ in range(N):
            new = [sum((w*T.T*M[j]/degree[i] for j, (w, T) in row.items()), Z)
                   for i, row in enumerate(G)]
            flux = degree[0]*(I-new[0])
            M = [I]+new[1:]
        if N:
            check("hidden_sweeps", flux == B+degree[0]*tail*I)
        return S, B, N, C

    def cycle(W, weights):
        n = len(weights)
        return [(i, (i+1) % n, w, W if i == n//2 else I) for i, w in enumerate(weights)]

    first = cycle(U, [1]*5)
    S, B, N, C = examine(first)
    check("five", (N, C, S, B) == (5, 16, 4*I/25, I/20))
    G, d, _ = build(first)
    for i in range(N):
        check("blind", returns(G, d, i)[0] == Z)
    for W in (I, U, U.T, K, R, -I):
        weights = [1, 2, 3, 1, 2]
        exact = (I-W).T*(I-W)/sum(s.Rational(1, w) for w in weights)
        check("series", examine(cycle(W, weights))[0] == exact)
    check("fixed_line", examine(cycle(K, [1]*3))[0] == s.diag(0, s.Rational(4, 3)))
    check("tree", examine([(0, 1, 1, R), (1, 2, 2, U), (1, 3, 3, K)])[:3] == (Z, Z, 0))
    # Stationary elimination and the return horizon react differently to
    # an unpinned branch. The extra branch changes return probabilities.
    leaf = examine(first+[(0, 5, 7, K), (5, 6, 1, U), (6, 7, 4, I)])
    check("leaf", leaf[0] == S and leaf[2] == N)
    # Attach at an interior vertex to lower the weight of both witnesses.
    side = examine(first+[(1, 5, 2, U)])
    check("leaf", side[0] == S and side[1] == B/2 and side[2] == N)
    # Move the probe one comparison outward. The intervening link screens
    # the cycle even though its holonomy itself is unchanged.
    stem = [(0, 1, 1, R)]+[(i+1, j+1, w, T) for i, j, w, T in first]
    screened = examine(stem)
    check("stem", screened[0] == R.T*S*(I+S).inv()*R == 4*I/29)
    check("stem", screened[2] == 7)
    G, d, _ = build(stem)
    check("stem", returns(G, d, 6)[0] == Z)
    mixed = first + [(0, 2, 3, K), (1, 4, 2, R*K)]
    original = examine(mixed)
    frames = [U, R, K, R*K, U.T]
    rotated = [(i, j, w, frames[j].T*T*frames[i]) for i, j, w, T in mixed]
    turned = examine(rotated)
    for j in (0, 1):
        check("frames", turned[j] == U.T*original[j]*U)
    check("frames", original[0].det() > 0)
    for w in (s.Rational(1, 8), 1, 4):
        split = [(0, 1, 2*w, U), (1, 2, 2*w, R), (2, 0, 1, K)]
        check("series_word", examine(split)[0] ==
              (I-K*R*U).T*(I-K*R*U)/(1+s.S.One/w))
    # Simultaneous pin-free averaging on two vertices alternates. Damping
    # the same exchange reaches agreement in one step.
    P = Z.row_join(U.T).col_join(U.row_join(Z))
    neg = I.col_join(-U)
    check("oscillatory", P*neg == -neg and P*P == s.eye(4))
    check("damped", (s.eye(4)+P)*neg/2 == s.zeros(4, 2))
    check("damped", (s.eye(4)+P)*I.col_join(U)/2 == I.col_join(U))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "five_cycle": {"horizon": N, "constant": int(C),
                           "truncated": str(B[0, 0]), "full": str(S[0, 0]),
                           "one_link_stem": str(screened[0][0, 0])}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
