"""H252. Exact forward controls and finite-dimensional separation checks."""

from itertools import product
import math
import sys

import sympy as s

from schedule import design


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")


def proj(v):
    v = s.Matrix(v)
    return v*v.H/(v.H*v)[0]


def pulses():
    # Three different projectors, with complex and noncommuting entries.
    Pe = proj([1, s.I, 2])
    Pm = proj([1, 0, 0])
    Pl = proj([1, 1, s.I])
    one = s.eye(3)
    w = (-1+s.I*s.sqrt(3))/2

    def measured(early, middle):
        U = (one+(middle-1)*Pm)*(one+(early-1)*Pe)
        return U.H*Pl*U

    def fourier(early):
        return (sum((z*measured(early, z) for z in (1, w, w**2)),
                    s.zeros(3))/3).applyfunc(s.expand)

    T = Pm*Pl*(one-Pm)
    assert fourier(1) == T
    comm = ((fourier(-s.I)-fourier(s.I))/(2*s.I)).applyfunc(s.expand)
    assert comm == Pe*T-T*Pe and comm != s.zeros(3)
    reconstructed = s.zeros(3)
    for use in product((0, 1), repeat=3):
        W = one
        for select, P in zip(use, (Pe, Pm, Pl)):
            if select:
                W = (one-2*P)*W
        reconstructed += (-1)**sum(use)*W/8
    assert reconstructed == Pl*Pm*Pe


def schedule():
    # Test every emitted setting and weight on a rational moving projector.
    # This trajectory is an algebra fixture, independent of H234 propagation.
    plan = design(2)
    assert len(plan["settings"]) == len({v["id"] for v in plan["settings"]}) == 43
    for bad in (-2, 0, 1, 3):
        try:
            design(bad)
        except ValueError:
            continue
        raise AssertionError("invalid occupation")
    h = s.Rational(1, 3)
    P = [proj([1, t*h, s.I*(t*h)**2]) for t in range(6)]
    w = (-1+s.I*s.sqrt(3))/2
    phases = {-3: -s.I, 3: s.I, 4: w, 8: w**2}
    psi = s.Matrix([1, 2, 2*s.I])/3
    readings = {}
    for item in plan["settings"]:
        v = psi
        last = -1
        assert len(item["phases"]) <= 2
        for tick, angle in item["phases"]:
            assert last < tick < item["arrival"]
            last = tick
            v = (s.eye(3)+(phases[angle]-1)*P[tick])*v
        readings[item["id"]] = s.expand((v.H*P[item["arrival"]]*v)[0])
    recovered = {}
    for signal in plan["signals"]:
        d, b, j = signal["scale"]
        num = sum(a*w**r*readings[name] for a, r, name in signal["terms"])
        recovered[signal["name"]] = s.expand(num/(d*s.I**b*h**j))
    assert len(recovered) == 7
    assert recovered["P"] == (psi.H*P[3]*psi)[0]

    def delta(start, j):
        return sum(((-1)**(j-a)*math.comb(j, a)*P[start+a]
                    for a in range(j+1)), s.zeros(3))/h**j

    for j in (1, 2):
        T = P[3]*delta(3, j)*(s.eye(3)-P[3])
        assert recovered[f"T{j}"] == s.expand((psi.H*T*psi)[0])
        for i in (1, 2):
            early = delta(0, i)
            C = early*T-T*early
            assert recovered[f"C{i},{j}"] == s.expand((psi.H*C*psi)[0])


def difference(order, power, start):
    return sum((-1)**(order-a)*math.comb(order, a)*(start+a)**power
               for a in range(order+1))


def grid():
    # Each slot differentiates one factor. Lower total degrees cancel.
    for orders in ((1, 1), (2, 2), (0, 2, 1), (3, 0, 1, 2)):
        starts, next_slot = [], 0
        for j in orders:
            starts.append(next_slot)
            next_slot += j+1
        total = sum(orders)
        for powers in product(range(total+1), repeat=len(orders)):
            if sum(powers) <= total:
                got = math.prod(difference(j, a, start)
                                for j, a, start in zip(orders, powers, starts))
                expected = math.prod(map(math.factorial, orders)) if powers == orders else 0
                assert got == expected


def determinant():
    # Include arbitrary contamination in every earlier cell allowed by the proof.
    b = s.Symbol("beta", real=True)
    mu = [1, *s.symbols("mu1:5", positive=True)]
    c = [1, -s.I*s.sqrt(2)*b, -2*b**2]
    cells = [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0),
             (1, 1), (1, 2), (2, 1), (2, 2)]
    rows = []
    for i, j in cells:
        row = []
        for k, l in cells:
            if (k, l) == (i, j):
                row.append(s.conjugate(c[i])*c[j]*mu[i+j])
            elif (k <= i and l <= j) or (i*j and k == 0):
                row.append(s.Symbol(f"h{i}{j}_{k}{l}"))
            else:
                row.append(0)
        rows.append(row)
    assert s.expand(s.Matrix(rows).det()) == 512*b**18*mu[1]**2*mu[2]**3*mu[3]**2*mu[4]


def radial():
    # Verify diagonal derivative recovery for a positive test weight dz on
    # [1,2]. This algebra check uses no radial truncation of the propagator.
    z = s.Symbol("z", positive=True)
    for M in (1, 2, 3, 4):
        rows = []
        for order in range(M):
            for a in range(2*M-1):
                row = []
                for j, k in product(range(M), repeat=2):
                    # Remove the constant phase and coefficient from (c z')^order.
                    poly = s.Poly(z**(a+k)*(z*(1+z))**order
                                  * (z**j).diff(z, order), z)
                    row.append(sum(val*s.Rational(2**(d+1)-1, d+1)
                                   for (d,), val in poly.terms()))
                rows.append(row)
        assert s.Matrix(rows).rank() == M**2
        if M >= 2:
            assert s.Matrix(rows[:2*M-1]).rank() < M**2
        for a, b in product(range(2*M-1), range(M)):
            # B_i^* Z_0^a C^b B_j with adjacent P factors collapsed.
            slots = [2, 0]+[1, 1, 0]*a+[1, 2, 0]*b+[2]
            assert len(slots) <= 9*M-6 and sum(slots) <= 4+7*(M-1)


if __name__ == "__main__":
    for test in (pulses, schedule, grid, determinant, radial):
        test()
        print("PASS H252", test.__name__)
