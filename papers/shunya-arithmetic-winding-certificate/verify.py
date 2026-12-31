"""Exact rational supporting controls; no actual unknown winding evaluated."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
T = 3 * 10**12
C = F(17)


def git_blob_hash(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def tail(n, r, c):
    y = c * r
    assert n + 2 > y
    return y**(n + 1) / factorial(n + 1) / (1 - y / (n + 2))


def mul(x, y):
    return x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def poly_at(p, z):
    v = (F(0), F(0))
    for c in reversed(p):
        v = mul(v, z)
        v = v[0] + c, v[1]
    return v


def pmul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def mesh_winding(p, r, E, m):
    """SAWC-3 certificate for actual P if supplied valid disk error E."""
    assert r > 0 and E >= 0 and m >= 1
    D = sum(k*abs(c)*r**(k-1) for k, c in enumerate(p) if k)
    margin = E + D*(2*r/m)
    vals = []
    rot = (F(1), F(0))
    for _ in range(4):
        for j in range(m):
            t = F(j, m)
            z = mul(rot, (r*(1-t*t)/(1+t*t), 2*r*t/(1+t*t)))
            x, y = poly_at(p, z)
            assert x*x+y*y > margin*margin, "uncertified boundary"
            vals.append((x,y))
        rot = mul(rot, (F(0), F(1)))
    w = 0
    for (x0,y0), (x1,y1) in zip(vals, vals[1:] + vals[:1]):
        up = y0 <= 0 < y1
        down = y1 <= 0 < y0
        if up or down:
            x = (x0*y1-x1*y0)/(y1-y0)
            if x > 0:
                w += 1 if up else -1
    return w


def sign_lower(p, r, E, nodes):
    assert all(-r < x < r for x in nodes)
    assert all(x < y for x, y in zip(nodes, nodes[1:]))
    vals = [poly_at(p, (x, F(0)))[0] for x in nodes]
    assert all(abs(v) > E for v in vals)
    return sum(x*y < 0 for x, y in zip(vals, vals[1:]))


def jet_control(n):
    # Large synthetic root locations, unit spacing, disks radius 1/4.
    M = max(2, n+1)
    a = F(5329,4)
    r = F(2*T*T + 2)
    roots = [(r,2)] + [(r+j,1) for j in range(1,M-1)]
    p = [F(1)]
    for x, mult in roots:
        for _ in range(mult):
            p = pmul(p, [F(1),-1/x])
    d = F(1,4)
    bounds = []
    for x, mult in roots:
        lo = (d/x)**mult
        for y, k in roots:
            if x != y:
                lo *= ((abs(x-y)-d)/y)**k
        # Perturbation strictly smaller than all boundary lower bounds.
        assert lo > 0 and a*(x-d-1) > T*T
        assert a*d < T  # hence |delta|=|Im(mu)|/(2 gamma)<1/2.
        bounds.append(lo / (x+d)**(n+1))
    eps = min(bounds)/2
    q = p[:]
    q[n+1] += eps
    assert p[:n+1] == q[:n+1] and p[n+1] != q[n+1]
    assert p[0] == q[0] == 1 and q[-1] != 0
    assert all((-1)**k * c > 0 for k,c in enumerate(q))
    assert all(eps < b for b in bounds)
    # For real z in the double-root interval, every other factor is
    # positive and the perturbation strictly positive.
    assert r-d > 0 and all(x == r or r+d < x for x,_ in roots)
    return {"initial_exact_jet_order":n,"degree":M,
            "same_coefficients_through_order":n,
            "off_seam_pair_by_written_rouche_proof":1,
            "all_disk_dominance_bounds":True}


def main():
    up = HERE.parent / "shunya-complementary-act-recognition" / "CERTIFICATE.json"
    raw = up.read_bytes()
    assert git_blob_hash(raw) == "079ca82cb6a43bba3ee448541d7e17b7d92695b5"
    old = json.loads(raw)["actual_arithmetic"]
    a = F(old["s37_a"])
    qlo,qhi = map(F, old["s37_q_interval"])
    assert a == F(5329,4) and qhi >= qlo > 0
    upper = a*qhi/(1-F(1,2*T*T))
    assert upper < C
    rem = tail(100,F(6,5),C)
    assert rem < F(1,10**26)

    # Certified synthetic simple real roots at 2 and 3.
    real = pmul([F(1),-F(1,2)],[F(1),-F(1,3)])
    R=F(4)
    w = mesh_winding(real,R,F(0),128)
    s = sign_lower(real,R,F(0),[F(1),F(5,2),F(7,2)])
    assert (w,s,(w-s)//2) == (2,2,0)

    # Double seam root vs a displaced pair: same exact first coefficient,
    # equal full winding and no sign reversal, different relative winding.
    double = [F(1),-F(1),F(1,4)]
    pair = [F(1),-F(1),F(17,64)]
    assert double[:2] == pair[:2]
    assert double[1]**2-4*double[0]*double[2] == 0
    assert pair[1]**2-4*pair[0]*pair[2] < 0
    controls = []
    for p, h in ((double,0),(pair,1)):
        w = mesh_winding(p,R,F(0),128)
        s = sign_lower(p,R,F(0),[F(1),F(7,2)])
        assert (w,s,(w-s)//2) == (2,0,1)
        controls.append({"total_winding":w,"sign_lower":s,
                         "relative_upper":(w-s)//2,"known_synthetic_H":h})
    # Nonzero coefficient error can be covered by the same polygon test.
    assert mesh_winding(real,R,F(1,100),128) == 2
    assert sign_lower(real,R,F(1,100),[F(1),F(5,2),F(7,2)]) == 2
    # Insufficient mesh must abstain on even a valid polynomial.
    try:
        mesh_winding(real,R,F(0),1)
    except AssertionError:
        coarse_mesh_rejected = True
    else:
        raise AssertionError("unsafe coarse mesh accepted")

    result = {
        "schema":"SAWC-1-6/rational-support/v1",
        "status":"PASS",
        "RH":"OPEN",
        "new_foundational_assumptions":0,
        "pinned_SCAR_blob":git_blob_hash(raw),
        "actual_anchor":str(a),
        "actual_C_upper":"17",
        "actual_C_strictly_below_17":True,
        "actual_Taylor_tail_order_100_radius_6_over_5_strict_upper":"1/100000000000000000000000000",
        "actual_high_order_coefficients_evaluated":False,
        "actual_unknown_winding_evaluated":False,
        "synthetic_distinct_real_roots":{"W":2,"S":2,"H_upper":0},
        "synthetic_double_vs_pair":controls,
        "synthetic_nonzero_error_accepted":True,
        "coarse_mesh_rejected":coarse_mesh_rejected,
        "finite_jet_negative_controls":[jet_control(n) for n in (1,2,5,8)],
        "scope":"Pinned arithmetic tail majorant and exact finite rational controls; no new zero height, no actual unknown winding or global closure."
    }
    (HERE/"CERTIFICATE.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
