"""Exact Fourier replay of H70.3–4, setting the common 2π wave factor to 1."""
import sympy as sp

I = sp.I
half = sp.Rational(1, 2)
T, S = sp.symbols("T S", real=True)


def cos(n):
    return {n: half, -n: half}


def sin(n):
    return {n: -I * half, -n: I * half}


def scale(f, c):
    return {n: c * v for n, v in f.items()}


def mul(f, g):
    out = {}
    for n, x in f.items():
        for m, y in g.items():
            out[n + m] = out.get(n + m, 0) + x * y
    return out


def der(f):
    return {n: I * n * v for n, v in f.items()}


def pair(f, g, cutoff):
    return sp.expand(sum(x * g.get(-n, 0)
                         for n, x in f.items() if abs(n) <= cutoff))


def bracket(j, K, cutoff):
    N, M = cos(j), sin(j)
    t, P = scale(cos(K), T), scale(sin(K), S)

    def gradients(lapse):
        # H70.3, specialized only to u=R=0 after differentiating H2.
        return (mul(der(lapse), der(t)),
                scale(mul(lapse, P), 2),
                der(mul(lapse, der(t))),
                mul(lapse, P))

    an, bn, cn, dn = gradients(N)
    am, bm, cm, dm = gradients(M)
    return sp.expand(
        half * pair(an, bm, cutoff) - half * pair(am, bn, cutoff)
        - pair(cn, dm, cutoff) + pair(cm, dn, cutoff)
    )


if __name__ == "__main__":
    for j, K in [(1, 2), (1, 3), (1, 5), (2, 3), (2, 5), (3, 7)]:
        assert 0 < j < K
        assert sp.simplify(bracket(j, K, K) - sp.Rational(K * K, 4) * T * S) == 0
        assert sp.simplify(bracket(j, K, K + j)) == 0
    print("PASS_EXACT_FINITE_BAND_CASCADE: 6 j<K fixtures")
