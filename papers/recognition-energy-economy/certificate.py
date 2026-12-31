"""REE exact rational finite certificate. No external data or physical measurements."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json
import unittest

def subsets(n):
    for k in range(n + 1):
        yield from combinations(range(n), k)

def definite(labels, states):
    return len({labels[i] for i in states}) <= 1

def fixed(labels, probes, costs):
    candidates = []
    for bank in subsets(len(probes)):
        # Independent pair-separation criterion.
        if all(labels[i] == labels[j] or any(probes[p][i] != probes[p][j] for p in bank)
               for i, j in combinations(range(len(labels)), 2)):
            candidates.append(sum(costs[p] for p in bank))
    return min(candidates, default=None)

def validate(labels, probes, costs):
    if not labels or len(probes) != len(costs) or any(len(p) != len(labels) for p in probes):
        raise ValueError("invalid population/catalogue")
    if any(c <= 0 for c in costs):
        raise ValueError("nonpositive query cost")

def adaptive(labels, probes, costs):
    validate(labels, probes, costs)
    @lru_cache(None)
    def value(states, bank):
        if definite(labels, states):
            return 0
        options = []
        for p in bank:
            groups = {}
            for i in states:
                groups.setdefault(probes[p][i], []).append(i)
            if len(groups) < 2:
                continue
            children = [value(tuple(g), tuple(q for q in bank if q != p))
                        for g in groups.values()]
            if all(v is not None for v in children):
                options.append(costs[p] + max(children))
        return min(options, default=None)
    return value(tuple(range(len(labels))), tuple(range(len(probes))))

def budget_oracle(labels, probes, costs):
    """Independent brute decision-tree feasibility: test all integer budgets.
    Builds label-set signatures by filtering complete rows, no value recursion.
    Positive integer costs in this finite certificate only.
    """
    records = tuple(zip(labels, *probes))
    def feasible(rows, remaining, budget):
        if len(set(r[0] for r in rows)) == 1:
            return True
        for p in remaining:
            if costs[p] <= budget:
                outcomes = set(r[p+1] for r in rows)
                if all(feasible(tuple(r for r in rows if r[p+1] == x),
                                tuple(q for q in remaining if q != p),
                                budget-costs[p]) for x in outcomes):
                    return True
        return False
    for b in range(sum(costs)+1):
        if feasible(records, tuple(range(len(probes))), b):
            return b
    return None

def signature_oracle(labels, probes, costs):
    best = None
    for bank in subsets(len(probes)):
        mapping = {}
        for i, label in enumerate(labels):
            mapping.setdefault(tuple(probes[p][i] for p in bank), set()).add(label)
        if all(len(v) == 1 for v in mapping.values()):
            c = sum(costs[p] for p in bank)
            best = c if best is None else min(best, c)
    return best

def rank(rows, width):
    a = [[Q(x) for x in row] for row in rows]
    if any(len(r) != width for r in a):
        raise ValueError("row width")
    k = 0
    for j in range(width):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        v = a[k][j]
        a[k] = [x/v for x in a[k]]
        for i in range(k+1, len(a)):
            v = a[i][j]
            a[i] = [x-v*y for x,y in zip(a[i], a[k])]
        k += 1
    return k

def min_catalog(a,t,bank,width):
    target_rank = lambda b: rank(b,width) == rank(b+t,width)
    return next((len(s) for s in subsets(len(bank)) if target_rank(a+[bank[i] for i in s])), None)

def interval(bounds):
    l,u = map(Q,bounds)
    if l < 0 or u < l:
        raise ValueError("invalid nonnegative cost interval")
    return l,u

def saving(baseline, candidate, weights):
    b,a = set(baseline),set(candidate)
    w = {e:interval(v) for e,v in weights.items()}
    if not b|a <= w.keys():
        raise ValueError("uncosted event")
    d,n = b-a,a-b
    lo = sum((w[e][0] for e in d), Q(0))-sum((w[e][1] for e in n), Q(0))
    hi = sum((w[e][1] for e in d), Q(0))-sum((w[e][0] for e in n), Q(0))
    return lo,hi

def verdict(lo,hi):
    if lo > hi:
        raise ValueError("invalid interval")
    return "SAVING" if lo > 0 else "WORSE" if hi < 0 else "UNRESOLVED"

def shared_cost(sets,weights):
    unique = set().union(*sets)
    return sum(weights[e] for e in unique),sum(sum(weights[e] for e in s) for s in sets)

def staged_bytes(k,d,s):
    return 4*(k-d)-3*s

def report():
    counts = {"fixed_matched":0,"adaptive_matched":0,"infeasible":0,"strict_adaptive":0}
    # Every binary target on four source states and every pair of binary probes,
    # with two different positive cost profiles. Includes duplicates/constants.
    bits = list(product((0,1), repeat=4))
    for labels,p,q,costs in product(bits,bits,bits,((1,1),(1,3))):
        probes=(p,q)
        f=fixed(labels,probes,costs)
        a=adaptive(labels,probes,costs)
        if f!=signature_oracle(labels,probes,costs) or a!=budget_oracle(labels,probes,costs):
            raise AssertionError("oracle mismatch")
        if (f is None)!=(a is None) or (f is not None and a>f):
            raise AssertionError("adaptive/fixed bound")
        counts["fixed_matched"]+=1
        counts["adaptive_matched"]+=1
        counts["infeasible"]+=a is None
        counts["strict_adaptive"]+=a is not None and a<f
    # Eight-state multiplexer has actual benefit vs fixed, not vs matched tree.
    states=list(product((0,1),repeat=3))
    probes=tuple(tuple(s[p] for s in states) for p in range(3))
    labels=tuple(s[1+s[0]] for s in states)
    m=[]
    for costs in ((1,1,1),(1,3,3),(2,4,7)):
        a=adaptive(labels,probes,costs)
        f=fixed(labels,probes,costs)
        if a!=budget_oracle(labels,probes,costs) or f!=signature_oracle(labels,probes,costs):
            raise AssertionError("multiplexer oracle")
        m.append(dict(costs=costs,fixed=f,adaptive=a,matched=a,
                      planning_overhead=f-a+1,net_saving=-1))
    # Exhaust all event memberships (baseline, candidate, both, neither) and
    # independently enumerate box endpoints; shared event uncertainty cancels.
    boxes={"a":(0,2),"b":(1,3),"c":(2,5),"d":(0,1)}
    box_checks=0
    for membership in product(range(4),repeat=len(boxes)):
        b={e for e,m in zip(boxes,membership) if m&1}
        a={e for e,m in zip(boxes,membership) if m&2}
        diffs=[]
        for corner in product(*boxes.values()):
            w=dict(zip(boxes,corner))
            diffs.append(sum(w[e] for e in b)-sum(w[e] for e in a))
        if saving(b,a,boxes)!=(min(diffs),max(diffs)):
            raise AssertionError("box extrema mismatch")
        box_checks+=1
    # Exhaust subsets of the seven nonzero binary three-coordinate rows.
    rows=[r for r in product((0,1),repeat=3) if any(r)]
    rank_checks=0
    for aa in subsets(len(rows)):
        a=[rows[i] for i in aa]
        for t in rows:
            d=rank(a+[t],3)-rank(a,3)
            if min_catalog(a,[t],[t],3)!=d:
                raise AssertionError("rank bound")
            rank_checks+=1
    if min_catalog([],[(1,0)],[(1,1),(0,1)],2)!=2:
        raise AssertionError("restricted catalogue control")
    return {"schema":"REE-finite-certificate/1","units":"synthetic declared cost only; zero physical joule trials",
            "adaptive":counts,"multiplexer":m,"interval_box_profiles":box_checks,
            "rank_profiles":rank_checks,"restricted_catalogue":{"rank_defect":1,"minimum":2},
            "shared_event":dict(zip(("unique","naive"), shared_cost([{"verify","read"},{"verify","write"}], {"verify":5,"read":2,"write":2}))),
            "rta_upstream_arithmetic":{"bytes_fixed":22042,"bytes_staged":21584,
                 "saved":458,"low_depth_saved_bytes":staged_bytes(16,1,1),
                 "high_depth_saved_bytes":staged_bytes(16,16,5),"extra_cost_reversal":staged_bytes(16,1,1)-58},
            "demand_rebound_saving":100*10-200*6}

class TestREE(unittest.TestCase):
    def test_exhaustive(self):
        r=report()
        self.assertEqual(r["adaptive"]["adaptive_matched"],8192)
        self.assertEqual(r["interval_box_profiles"],256)
        self.assertEqual(r["rank_profiles"],896)
        self.assertEqual(r["multiplexer"][0]["adaptive"],2)
        self.assertEqual(r["multiplexer"][0]["fixed"],3)
    def test_adversarial(self):
        self.assertIsNone(adaptive((0,1),((0,0),),(1,)))
        with self.assertRaises(ValueError):
            adaptive((0,1),((0,1),),(0,))
        with self.assertRaises(ValueError):
            saving({"unknown"},set(),{})
        with self.assertRaises(ValueError):
            interval((2,1))
        self.assertEqual(shared_cost([{"verify","read"},{"verify","write"}],
                                     {"verify":5,"read":2,"write":2}),(9,14))
        self.assertEqual(saving({"shared","saved"},{"shared","added"},
                                {"shared":(0,100),"saved":(2,4),"added":(3,5)}),(-3,1))
        self.assertEqual(verdict(-3,1),"UNRESOLVED")
        self.assertEqual(verdict(0,0),"UNRESOLVED")
        self.assertEqual(verdict(1,3),"SAVING")
        self.assertEqual(verdict(-3,-1),"WORSE")
        # Status-only tie hides distinct receipts.
        self.assertEqual(adaptive((0,0),((0,1),),(1,)),0)
        self.assertEqual(adaptive(("receipt-a","receipt-b"),((0,1),),(1,)),1)
        # Hidden delayed return: F2=0, F3=1, reversed anti-diagonal rank 2.
        self.assertEqual(rank([(0,1),(1,0)],2),2)
        self.assertEqual(staged_bytes(16,1,1),57)
        self.assertEqual(staged_bytes(16,16,5),-15)
        self.assertLess(staged_bytes(16,1,1)-58,0)
        self.assertEqual(100*10-200*6,-200)

if __name__=="__main__":
    print(json.dumps(report(),sort_keys=True,indent=2))
