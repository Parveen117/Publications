"""IF-16. Earliest signals, stability and a nonlinear first-arrival envelope."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts import KAPPA, CUBIC, raw_drop, experiment
from history_graph import layer, graph


def evolve(depth, d, x, m, nonlinear=False, seed=1):
    """Time-step the entire free interior of a grounded graph, both directions."""
    if m <= 0:
        raise ValueError("positive inverse drift required")
    cells = [u for n in range(depth) for u in layer(n,d)]
    edges = graph(depth,d,seed)
    prev = Counter()
    now = Counter({cells[0]:x})
    for k in range(depth):
        yield now
        if k == depth-1:
            break
        kicks = Counter()
        for u,v,w in edges:
            z = now[u]-now[v]
            order = 1 if v[1] > u[1] else -1
            impulse = w*(raw_drop(z,order) if nonlinear else KAPPA*z)
            kicks[v] += impulse
            kicks[u] -= impulse
        prev,now = now, Counter({u:2*now[u]-prev[u]+kicks[u]/m for u in cells})


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    for order in (1,-1):
        check("background", experiment(1,0,order) != 0)
    for d in (1,2,3):
        depth = 6
        for m in (KAPPA, 2*KAPPA, KAPPA*Q(9,10)):
            for n,s in enumerate(evolve(depth,d,Q(1),m)):
                check("no_early_signal", all(not s[v] for v in layer(n+1,d)))
                check("first", all(s[v] == (KAPPA/m)**n/(n+1)**d for v in layer(n,d)))
                check("total", sum(s[v] for v in layer(n,d)) == (KAPPA/m)**n)
        trial = list(evolve(3,d,Q(1),KAPPA,seed=2))[-1]
        check("same_total", sum(trial[v] for v in layer(2,d)) == 1)
        check("nonuniform", len(set(trial[v] for v in layer(2,d))) > 1)
    check("coefficients", CUBIC[1]/KAPPA == Q(1,3) and CUBIC[-1]/KAPPA == Q(1,12))
    corners = {}
    for x in (Q(1,2),Q(1),Q(1,4)):
        product = x
        for n,s in enumerate(evolve(5,2,x,KAPPA,nonlinear=True)):
            if n:
                product *= 1-x**2/(3*n**4)
            amplitudes = [s[v]*(n+1)**2 for v in layer(n)]
            check("bound", x*(1-4*x**2/9) <= product <= min(amplitudes) <= max(amplitudes) <= x)
            check("zero_ahead", all(s[v] == 0 for v in layer(n+1)))
            if n:
                a,b = s[n,n,n],s[n,0,0]
                check("persistent_gap", (n+1)**2*(b-a) >= x**3/6)
                if n == 1 and x == Q(1,2):
                    check("split", (a,b,b-a) == (Q(11,96),Q(47,384),Q(1,128)))
                    corners = {"plus": str(a), "minus": str(b)}
    # Rayleigh test with alternating signs, retaining the edge to the ground.
    for d,N in [(1,5),(2,6),(3,5),(2,25)]:
        deg = Counter()
        energy = Q(0)
        for u,v,w in graph(N,d):
            deg[u] += w
            if v[0] < N:
                deg[v] += w
            energy += w*(4 if v[0] < N else 1)
        size = sum(n**d for n in range(1,N+1))
        ratio = energy/size
        check("degree", max(deg.values()) < 2 and len(deg) == size)
        check("rayleigh", ratio == 4-Q(3*N**d,size) and ratio < 4)
        if N == 25:
            check("unstable_trial", ratio > 4*Q(9,10) and (2-ratio*Q(10,9))**2 > 4)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "nonlinear_first_at_half": corners,
            "critical_inverse_drift": str(KAPPA), "trial_25_over_kappa": str(ratio)}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
