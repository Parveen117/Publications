#!/usr/bin/env python3
"""Exact finite arithmetic and symbolic polynomial replay of ATC-T1–6."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, isqrt
import json


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


# Polynomial ring over Q; 0 = formal t, 1 = formal gamma, p+2 = log(p).
def clean(p):
    return {m: c for m, c in p.items() if c}


def add(*args):
    out = defaultdict(Q)
    for p in args:
        for m, c in p.items():
            out[m] += c
    return clean(out)


def scale(p, c):
    return clean({m: Q(c) * v for m, v in p.items()})


def mul(p, q):
    out = defaultdict(Q)
    for a, v in p.items():
        for b, w in q.items():
            out[tuple(sorted(a+b))] += v*w
    return clean(out)


def var(i):
    return {(i,): Q(1)}


def factors(n):
    result = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0)+1
            n //= d
        d += 1
    if n > 1:
        result[n] = result.get(n, 0)+1
    return result


def topology(N):
    # Relative chain Euler value: apex contributes 1 and prefix chains
    # contribute the opposite sign. Recurrence I(n)=-sum_{d|n,d<n} I(d)
    # includes the artificial I(1)=-1 anchor.
    I = [0]*(N+1)
    I[1] = -1
    accum = [0]*(N+1)
    for n in range(1, N+1):
        if n > 1:
            I[n] = -accum[n]
        for m in range(2*n, N+1, n):
            accum[m] += I[n]
    return I


def actual_weights(N):
    # Direct independent enumeration of prime powers.
    out = [{} for _ in range(N+1)]
    primes = []
    for p in range(2, N+1):
        if any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        primes.append(p)
        q = p
        while q <= N:
            out[q] = var(p+2)
            q *= p
    return out, primes


def logarithms(N):
    return [{}]+[{(p+2,): Q(e) for p, e in factors(n).items()}
                 for n in range(1, N+1)]


def conv(I, P, N):
    out = [{} for _ in range(N+1)]
    for n in range(1, N+1):
        if I[n]:
            for k in range(1, N//n+1):
                if P[k]:
                    out[n*k] = add(out[n*k], scale(P[k], I[n]))
    return out


def cut_polynomials(I, P, logs, N):
    t, gamma = var(0), var(1)
    left, right = defaultdict(Q), defaultdict(Q)
    def accumulate(out, poly, weight):
        for m,c in poly.items():
            out[m] += c*weight
    for d in range(1, N+1):
        if not I[d]:
            continue
        a = logs[d]
        T = add(t, scale(a, -1))
        b = Q(I[d], d)
        accumulate(left, add(mul(gamma,T),
                   scale(mul(T,T), Q(-1,2))), b)
        accumulate(right, add(mul(gamma,T),
                    scale(add(mul(t,t), scale(mul(a,a),-1)),Q(-1,2))),b)
        for n in range(2, N//d+1):
            if P[n]:
                # Direct expansion, not a substitute using (1).
                accumulate(left, mul(P[n], add(T,scale(logs[n],-1))), b/n)
    return clean(left), clean(right)


def replay(N):
    checks = 0
    I = topology(N)
    P, primes = actual_weights(N)
    logs = logarithms(N)
    weighted_index = [scale(logs[n], I[n]) for n in range(N+1)]
    correlation = conv(I,P,N)
    trace = [{} for _ in range(N+1)]
    anchor = [0]*(N+1)
    for d in range(1, N+1):
        for m in range(d,N+1,d):
            anchor[m] += I[d]
            trace[m] = add(trace[m], weighted_index[d])
    for n in range(1,N+1):
        f = factors(n)
        expected = 0 if any(e>1 for e in f.values()) else (-1)**(len(f)+1)
        require(I[n]==expected, f"topological index parity {n}")
        require(anchor[n]==(-1 if n==1 else 0), f"anchor {n}")
        require(trace[n]==P[n], f"trace {n}")
        require(correlation[n]==scale(weighted_index[n],-1), f"correlation {n}")
        checks += 4

    # Polynomial identity in t, simultaneously covers the whole
    # interval log(cut)<=t<log(cut+1), including the left endpoint.
    cuts = sorted(set(range(1,min(N,128)+1)) |
                  {v for v in (256,512,1024,2048,N) if v<=N})
    for n in cuts:
        left,right = cut_polynomials(I,P,logs,n)
        require(left==right, f"finite cut polynomial {n}")
        checks += 1

    # For t in (0, log 2), R is t^2/2-gamma*t, nonzero.
    left,right = cut_polynomials(I,P,logs,1)
    expected = add(scale(mul(var(0),var(0)), Q(1,2)),
                   scale(mul(var(1),var(0)),-1))
    require(left==right==expected and bool(left), "local nonzero control")
    checks += 1

    # Mutate each channel independently; a wrong squarefree sign,
    # missing higher prime power and lost anchor must be rejected.
    mutant_I = I[:]
    mutant_I[6] *= -1
    mutant_P = P[:]
    mutant_P[4] = {}
    no_anchor = I[:]
    no_anchor[1] = 0
    for ii,pp,name in [(mutant_I,P,"sign"), (I,mutant_P,"power"),
                       (no_anchor,P,"anchor")]:
        l,r = cut_polynomials(ii,pp,logs,12)
        require(l != r, "mutation escaped: "+name)
        checks += 1

    # Exact T6 synthetic (not arithmetic) two-moment control.
    a = Q(1,4)
    coeffs = [Q(1),-2*a,a*a/2]
    for k in (0,1):
        require(sum(c*factorial(j+k)/a**(j+k+1)
                    for j,c in enumerate(coeffs))==0, "synthetic moment")
        checks += 1
    require(coeffs[2]/a==a/2 and a<Q(3,8), "synthetic slow-tail leading term")
    checks += 1

    return {"status":"pass", "max_integer":N, "primes":len(primes),
            "prime_powers":sum(bool(p) for p in P), "cut_intervals":len(cuts),
            "exact_checks":checks, "negative_controls":4,
            "arithmetic_critical_strip_estimate":"unproved",
            "inner_residue_zero":"unproved"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--max-integer", type=int, default=2048)
    args = parser.parse_args()
    require(args.max_integer>=12,"max integer must be at least 12")
    print(json.dumps(replay(args.max_integer), indent=2, sort_keys=True))


if __name__=="__main__":
    main()
