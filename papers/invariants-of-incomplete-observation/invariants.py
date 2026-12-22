"""Ideal loop observations, exact arithmetic and a conservative error check.

Python 3.12, standard library. F[n-1] is blank-subtracted for n >= 1.
The exact routines assume a positive mixture with common leg angles and gain.
"""
from fractions import Fraction as Q
from math import comb


def exact(x):
    if not isinstance(x, (int, Q, str)) or isinstance(x, bool):
        raise TypeError("supply integer, rational string or Fraction")
    return Q(x)


def echoes(atoms, t, gain, count):
    """Independent Chebyshev recurrence for the full loop repeated n times."""
    t, gain = exact(t), exact(gain)
    pairs = [(exact(k), exact(mass)) for k, mass in atoms]
    if not 0 <= t <= 1 or gain <= 0 or count < 1:
        raise ValueError("invalid setting")
    if any(not 0 <= k <= 1 or p <= 0 for k, p in pairs) or sum(p for k, p in pairs) != 1:
        raise ValueError("invalid probability law")
    readings = [Q(0)]*count
    for k, p in pairs:
        z = 1-2*t*k
        previous, current = Q(1), z
        for i in range(count):
            readings[i] += gain*p*(1-current)/2
            previous, current = current, 2*z*current-previous
    return readings


def dispersion(f):
    a, b, c = map(exact, f[:3])
    if a <= 0 or min(b, c) < 0 or 4*a <= b:
        raise ValueError("blind or inconsistent readings")
    return (a*c-(b-a)**2)/(4*a-b)**2


def certify_two(f, epsilon):
    """Input error bound applies after subtraction, including blank uncertainty."""
    a, b, c = map(exact, f[:3])
    e = exact(epsilon)
    if e < 0:
        raise ValueError("negative error")
    if min(a, b, c) < -e or 4*(a+e) < b-e:
        return "inconsistent"
    if a <= e or 4*(a-e) <= b+e:
        return "unresolved"
    low = (a-e)*max(Q(0), c-e)-(abs(b-a)+2*e)**2
    high = (a+e)*(c+e)-max(Q(0), abs(b-a)-2*e)**2
    if high < 0:
        return "inconsistent"
    return "at_least_two_conditional" if low > 0 else "unresolved"


def moments(f):
    """S[k-1] = gain * E[(t*K)^k]. No zeroth moment assumed."""
    f = tuple(map(exact, f))
    return [sum((-1)**(j+1)*comb(2*k, k-j)*f[j-1] for j in range(1, k+1))
            / 4**(k-1) for k in range(1, len(f)+1)]


def hankel(f, r, known_gain=None):
    """With known gain this counts all strengths, including zero."""
    s = moments(f)
    if known_gain is not None:
        if exact(known_gain) <= 0:
            raise ValueError("invalid gain")
        s.insert(0, exact(known_gain))
    if r < 1 or len(s) < 2*r-1:
        raise ValueError("insufficient observations")
    return [[s[i+j] for j in range(r)] for i in range(r)]


def cosine_gram(f, r):
    """Conventional comparator. F is even in n and F0=0."""
    if r < 1 or len(f) < 2*r-1:
        raise ValueError("insufficient observations")
    y = [Q(0), *map(exact, f)]
    c = [y[i+1]-2*y[i]+y[abs(i-1)] for i in range(2*r-1)]
    return [[(c[i+j]+c[abs(i-j)])/2 for j in range(r)] for i in range(r)]


def cosine_dispersion(f):
    gram = cosine_gram(f, 2)
    if gram[0][0] <= 0:
        raise ValueError("blind setting")
    mean, second = gram[0][1]/gram[0][0], gram[1][1]/gram[0][0]
    if mean >= 1:
        raise ValueError("blind setting")
    return (second-mean**2)/(1-mean)**2


def determinant(a):
    a = [list(map(exact, row)) for row in a]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("square matrix required")
    value = Q(1)
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return Q(0)
        if pivot != i:
            a[pivot], a[i] = a[i], a[pivot]
            value = -value
        value *= a[i][i]
        for j in range(i+1, n):
            ratio = a[j][i]/a[i][i]
            for k in range(i+1, n):
                a[j][k] -= ratio*a[i][k]
    return value


def witness(r, mode):
    """Return ((atoms, gain), (atoms, gain)) with r versus r-1 positive strengths."""
    if r < 2 or mode not in ("unknown", "calibrated", "silent"):
        raise ValueError("invalid witness request")
    degree = 2*r-2
    laws = []
    for parity in (0, 1):
        weights = []
        for j in range(parity, degree+1, 2):
            k = Q(j+1, 2*r)
            w = Q(comb(degree, j))
            weights.append((k, w if mode == "calibrated" else w/k))
        mass = sum(w for k, w in weights)
        laws.append((weights, mass))
    common = max(g for weights, g in laws)
    sides = []
    for weights, total in laws:
        g = total if mode == "unknown" else common
        if total < g:
            weights = weights+[(Q(0), g-total)]
        sides.append(([(k, w/g) for k, w in weights], g))
    return tuple(sides)
