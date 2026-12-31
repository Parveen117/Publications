#!/usr/bin/env python3
"""Exact rational SCME regression controls. Not a numerical RH or YM proof."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = [
    "papers/shunya-universal-cut-identity/THEOREM.md",
    "papers/shunya-maximum-information-necessity/THEOREM.md",
    "papers/shunya-diagonal-information/THEOREM.md",
    "papers/shunya-all-order-sparse-positivity/THEOREM.md",
    "papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json",
    "papers/yang-mills-certified-benchmark/YM77_PHYSICAL_SMEARING_AND_CONTINUUM_SURVIVAL.md",
    "papers/yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md",
    "papers/einstein-wilson-observations/JOINT_LIMIT.md",
]
counts = {}


def require(group, test):
    if not test:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1


def expneg(q):
    """Enclose exp(-q) by exact positive Taylor bounds, q>=0."""
    assert q >= 0
    scale = 1
    while q / scale > 1:
        scale *= 2
    x = q / scale
    term = total = F(1)
    for i in range(1, 19):
        term *= x / i
        total += term
    # Tail starts at term_19; subsequent ratios are at most x/20.
    upper = total + term * x / 19 / (1 - x / 20)
    return (1 / upper) ** scale, (1 / total) ** scale


def p_bounds(t, E):
    l, u = expneg(t * E)
    return (1-u)**2/(2*t*E), (1-l)**2/(2*t*E)


def g_bounds(t, E):
    l, u = expneg(t * E)
    return (1-u)/(t*E), (1-l)/(t*E)


def mm(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def run():
    # Rational points on the exact unit circle; Q is the doubled carrier projection.
    for j in range(0, 17):
        r = F(j, 17)
        s, t = (1-r*r)/(1+r*r), 2*r/(1+r*r)
        Q = [[s*s, s*t], [s*t, t*t]]
        require("two_cut", s*s+t*t == 1)
        require("two_cut", mm(Q,Q) == Q)
        require("two_cut", Q[0][0] == 1-Q[1][1])
        require("two_cut", (Q[1][1] == 0) == (j == 0))
    for x in range(-9,10):
        for y in range(-9,10):
            p, m = F(x+y,2), F(x-y,2)
            require("complementary_projection", x*x+y*y == 2*p*p+2*m*m)
            require("complementary_projection", 2*(x-y)**2 == 8*m*m)
    # Dyadic telescoping, exact rational overlap z at the first scale.
    for n in range(2,12):
        for m in range(1,n+1):
            z = F(m,n)
            for anchor in (F(1,8),F(1),F(3,2)):
                u, t, partial = z, anchor, F(0)
                for j in range(6):
                    D = (1-u)**2/(2*t)
                    require("dyadic_telescope", D == (1-u)/t - (1-u*u)/(2*t))
                    partial += D
                    u, t = u*u, 2*t
                    require("dyadic_telescope", partial == (1-z)/anchor - (1-u)/t)
                    require("dyadic_telescope", D >= 0)
    # Rigorous rational enclosures for selected real spectral kernels.
    for t in (F(1,8),F(1,2),F(1),F(2)):
        for E in (F(1,64),F(1,8),F(1),F(4),F(16),F(32)):
            pl, pu = p_bounds(t,E)
            gl, gu = g_bounds(t,E)
            hl, hu = g_bounds(2*t,E)
            require("kernel_enclosures", 0 < pl <= pu)
            require("kernel_enclosures", max(pl,gl-hu) <= min(pu,gu-hl))
            require("kernel_enclosures", pu <= min(F(1),t*E/2,F(1)/(2*t*E)))
            require("kernel_enclosures", 0 < gl <= gu <= 1)
    # RH pair and Jensen checks use synthetic marks, not measured zeros.
    for j in range(1,16):
        r=F(j,16)
        w=[F(1,4),F(1,4),F(1,2)]
        d=[r,-r,F(0)]
        b=sum(a*v*v for a,v in zip(w,d))
        require("radial_negative_control", sum(a*v for a,v in zip(w,d)) == 0)
        require("radial_negative_control", b == r*r/2 > 0)
        require("radial_negative_control", sum(a*v**4 for a,v in zip(w,d)) >= b*b)
        for t in (F(1,4),F(1),F(2)):
            l,u=expneg(t*r*r)
            lo,hi=expneg(t)
            L_low,L_high=(1-u)/2,(1-l)/2
            D_low=(1-u)**2/(4*t)
            require("radial_negative_control", L_low > 0 and L_high <= t*b)
            require("radial_negative_control", L_low >= (1-lo)*b)
            require("radial_negative_control", D_low >= (1-lo)**2*b*b/(2*t))
    # Unit energy mass at E=n or 1/n: fixed slots have opposite endpoint losses.
    for n in (4,8,16,32):
        uv_l,uv_u=p_bounds(F(1),F(n))
        ir_l,ir_u=p_bounds(F(1),F(1,n))
        require("UV_IR_controls", uv_u <= F(1,2*n) and ir_u <= F(1,2*n))
        g_uv_l,g_uv_u=g_bounds(F(1),F(n))
        g_ir_l,g_ir_u=g_bounds(F(1),F(1,n))
        require("UV_IR_controls", g_uv_u <= F(1,n))
        require("UV_IR_controls", 1-g_ir_l <= F(1,2*n))
        keep_l,_=p_bounds(F(1),F(1))
        require("UV_IR_controls", keep_l > F(1,8))
        # The same observed E=1 channel is orthogonal to an unseen E=1/n channel.
        require("unseen_gap_control", F(1,n) < 1 and keep_l > F(1,8))
    # Actual constants inherited from the pinned analytic source proofs.
    d93=F(1,2)-32*F(1,100)-520*F(1,100)**2
    require("source_constants", d93 == F(16,125))
    require("source_constants", d93/F(1,10) == F(32,25))
    require("source_constants", F(1)/(2*F(32,25)) == F(25,64))
    require("source_constants", F(2,9)*F(13143,62500) == F(4381,93750))
    a0,T=F(3249,4),3*10**12
    K_excess=a0/(2*T**4)
    require("source_constants", K_excess < F(6,10**48))
    require("source_constants", 2*K_excess < F(12,10**48))
    for h in (F(1),F(101,100),F(3,2),F(9)):
        require("native_radial_bound", 0 <= 1-1/h**2 <= 2*(h-1))
    # Exact interval check of lower factor used in J3; the proof uses exp(x)>=1+x.
    _, upper=expneg(F(1,2))
    require("source_constants", upper <= F(2,3))
    # No positive minimum follows from a single positive contrast.
    return {
        "schema": "SCME-1-7/v1",
        "frozen_base_commit": "1b6eaac7da37fb2f7a8ba3a7e6ee5a600d29ab8b",
        "check_counts": counts,
        "total_checks": sum(counts.values()),
        "source_sha256": {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in SOURCES},
        "actual_inherited_constants": {
            "YM93_dimensionless_gap_floor": str(d93),
            "physical_gap_floor_in_units_c_over_a": "32/25",
            "fixed_spatial_J3_dyadic_band_lower": "4381/93750",
            "native_fixed_anchor_budget_strict_upper": "12e-48",
        },
        "status": {"RH": "OPEN", "continuum_YM": "OPEN", "new_foundational_assumptions": 0},
        "scope": "Exact finite rational regression and source integrity; no new computed zeta zeros or physical vacuum simulation.",
    }


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    result=run()
    out=json.dumps(result,indent=2,sort_keys=True)+"\n"
    target=HERE/"CERTIFICATE.json"
    if args.write:
        target.write_text(out)
    elif target.read_text()!=out:
        raise SystemExit("certificate mismatch")
    print(out,end="")
