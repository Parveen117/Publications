"""Recognition Entropy Gates v5. Exact finite model, no physical authorization."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json


def exact(x):
    if isinstance(x, bool) or not isinstance(x, (int, Q, str)):
        raise ValueError("use integers or rational strings")
    return Q(x)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def vector(x, n):
    require(isinstance(x, (list, tuple)) and len(x) == n, "wrong vector shape")
    return tuple(map(exact, x))


def matrix(x, n, m):
    require(isinstance(x, (list, tuple)) and len(x) == n, "wrong matrix shape")
    return tuple(vector(row, m) for row in x)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y, strict=True)), Q())


def mv(M, x):
    return tuple(dot(row, x) for row in M)


def gram(B):
    cols = tuple(zip(*B, strict=True))
    return tuple(tuple(dot(a, b) for a in cols) for b in cols)


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), default=str,
                      allow_nan=False).encode("utf-8")


def digest(x):
    return sha256(canonical(x)).hexdigest()


def memory(x):
    require(isinstance(x, dict) and set(x) == {"depth", "phase", "winding", "flux", "seam"},
            "incomplete memory")
    h, w, tag = x["depth"], x["winding"], x["seam"]
    require(type(h) is int and h >= 0 and type(w) is int, "invalid depth or winding")
    require(isinstance(tag, str) and tag.strip(), "missing seam")
    p = exact(x["phase"])
    require(0 <= p < 1, "phase must be in [0,1) turns")
    return dict(depth=h, phase=p, winding=w, lifted=p+w, flux=exact(x["flux"]), seam=tag)


def read_model(p):
    require(isinstance(p, dict) and set(p) == {
        "L", "B", "decoder", "defects", "before", "after", "rails",
        "threshold", "error", "margin"}, "incomplete or extra fields")
    L, B = matrix(p["L"], 3, 3), matrix(p["B"], 4, 3)
    S = tuple(tuple((L[i][j]+L[j][i])/2 for j in range(3)) for i in range(3))
    require(S == gram(B), "EG1: symmetric part differs from B^T B")
    C = vector(p["decoder"], 4)
    require(0 < dot(C, C) <= 1, "EG2: zero or noncontractive decoder")
    defects = p["defects"]
    require(isinstance(defects, (tuple, list)) and defects, "EG4: missing defects")
    D = tuple(vector(d, 4) for d in defects)
    require(all(dot(d, d) > 0 and dot(d, C) == 0 and
                all(dot(d, col) == 0 for col in zip(*B)) for d in D),
            "EG4: zero defect or leakage")
    before, after = memory(p["before"]), memory(p["after"])
    require(before == after, "EG5: sector changed")
    low, high = matrix(p["rails"], 2, 2)
    require(low[0] <= low[1] < high[0] <= high[1], "invalid rail boxes")
    m, e = exact(p["margin"]), exact(p["error"])
    require(m > 0 and e >= 0, "invalid margin or error")
    return L, B, C, (low, high), exact(p["threshold"]), m, e, after


def event(L, B, C, a, b):
    x = (a, b, a*b)
    y = mv(B, x)
    flux = mv(L, x)
    skew = tuple((u-v)/2 for u, v in zip(flux, mv(tuple(zip(*L)), x)))
    q, value, beta = dot(y, y), dot(C, y), dot(C, C)
    require(dot(x, skew) == 0 and dot(x, flux) == q, "EG1: response mismatch")
    squares = tuple((C[i]*y[j]-C[j]*y[i])**2 for i, j in combinations(range(4), 2))
    reserve = (1-beta)*q
    require(q-value**2 == reserve+sum(squares), "EG2: cut identity")
    # EG3. For w=1-exp(-q), q/(1+q) <= w <= min(q,1).
    return dict(drives=(a, b), response=y, orientation=skew, q=q, score=value,
                reserve=reserve, cut_squares=squares, barrier_bounds=(q/(1+q), min(q, 1)))


def table(L, B, C, rails):
    out = {}
    for i, j in product(range(2), repeat=2):
        corners = [event(L, B, C, a, b) for a, b in product(rails[i], rails[j])]
        scores = [r["score"] for r in corners]
        out[str(i)+str(j)] = dict(lower=min(scores), upper=max(scores),
                                  q_max=max(r["q"] for r in corners), corners=corners)
    return out


def check_optimum(rows, C, low_mix, high_mix):
    """Optional independently supplied convex-pair witness. Indices are (row, corner)."""
    def combine(terms, high):
        require(terms, "empty mixture")
        result = [Q()]*4
        total = Q()
        for key, i, weight in terms:
            w = exact(weight)
            require(key in rows and (key == "11") == high and type(i) is int
                    and 0 <= i < 4 and w >= 0, "invalid mixture")
            total += w
            for j, t in enumerate(rows[key]["corners"][i]["response"]):
                result[j] += w*t
        require(total == 1, "weights must sum to one")
        return tuple(result)

    C = vector(C, 4)
    require(dot(C, C) == 1, "unit decoder needed")
    u, v = combine(low_mix, False), combine(high_mix, True)
    projections = [(k, dot(C, r["response"])) for k, row in rows.items()
                   for r in row["corners"]]
    lo = max(t for k, t in projections if k != "11")
    hi = min(t for k, t in projections if k == "11")
    gap = hi-lo
    require(gap > 0 and dot(C, u) == lo and dot(C, v) == hi and
            all(b-a == gap*c for a, b, c in zip(u, v, C)), "unproved optimum")
    return dict(low_point=u, high_point=v, threshold=(lo+hi)/2, radius=gap/2)


def evaluate(packet):
    """A failure contains no truth table bits. A pass certifies only the stated model."""
    base = dict(action="ABSTAIN_UNCERTIFIED_CHANNEL", hardware_validated=False)
    try:
        L, B, C, rails, threshold, margin, error, branch = read_model(packet)
        rows = table(L, B, C, rails)
        low = max(r["upper"] for k, r in rows.items() if k != "11")
        high = rows["11"]["lower"]
        available = min(threshold-low, high-threshold)-error
        base.update(model_sha256=digest(packet), rows=rows, branch=branch,
                    coefficients=mv(tuple(zip(*B)), C), beta=dot(C, C),
                    raw_gap=high-low, best_threshold=(low+high)/2,
                    available_margin=available, best_margin=(high-low)/2-error)
        require(available >= margin, "insufficient worst-case separation")
        bits = {k: int(r["lower"]-error >= threshold+margin) for k, r in rows.items()}
        return dict(base, status="PASS_MODEL", E_AND=bits,
                    E_NAND={k: 1-v for k, v in bits.items()})
    except (ValueError, TypeError, ZeroDivisionError, KeyError) as exc:
        return dict(base, status="ABSTAIN", reason=str(exc))


def circuit(packet, a, b, carry):
    """Nine regenerative NAND gates. The full truth map must pass before execution."""
    require(all(type(x) is int and x in (0, 1) for x in (a, b, carry)), "expected bits")
    result = evaluate(packet)
    if result["status"] != "PASS_MODEL":
        return result
    steps = []

    def nand(x, y):
        key = str(x)+str(y)
        bit = result["E_NAND"][key]
        steps.append((key, bit))
        return bit

    def xor(x, y):
        z = nand(x, y)
        return nand(nand(x, z), nand(y, z)), z

    middle, ab = xor(a, b)
    total, xc = xor(middle, carry)
    out = nand(ab, xc)
    return dict(status="PASS_MODEL", xor=middle, sum=total, carry=out,
                trace=steps, action=result["action"], hardware_validated=False)


def example():
    branch = dict(depth=1, phase="1/4", winding=1, flux="3/2", seam="reference")
    return dict(B=[[1, 1, 0], [1, -1, 0], [0, 0, "3/5"], [0, 0, 0]],
                L=[[2, 1, 0], [-1, 2, 0], [0, 0, "9/25"]],
                decoder=["4/5", 0, "3/5", 0], defects=[[0, 0, 0, 1]],
                before=branch, after=branch.copy(), rails=[[0, "1/4"], ["3/4", 1]],
                threshold="997/800", error="1/32", margin="1/8")
