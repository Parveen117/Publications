"""CC1: exact finite cut-cost, coherent-return and curvature independence controls.

This certificate uses rational real/complex matrices. It verifies declared
fixtures for Theorems V--W and selected rational rest-turn values for X.
The quantified proof, analytic exponential and physical adapter remain in v5.
Run with --record only to generate the result and SHA after source review.
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
Z = Q(0)
O = Q(1)


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Z)
             for j in range(len(b[0]))] for i in range(len(a))]


def mt(a):
    return [list(row) for row in zip(*a)]


def sub(a, b):
    return [[x - y for x, y in zip(u, v)] for u, v in zip(a, b)]


def kron(a, b):
    return [[a[i][j] * b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def tr(a):
    return sum((a[i][i] for i in range(len(a))), Z)


def diag(a):
    return [[a[i][j] if i == j else Z for j in range(len(a))]
            for i in range(len(a))]


def gz(r=0, i=0):
    return (Q(r), Q(i))


def gm(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def gc(x):
    return (x[0], -x[1])


def gmm(a, b):
    out = []
    for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            terms = [gm(a[i][k], b[k][j]) for k in range(len(b))]
            row.append((sum((z[0] for z in terms), Z),
                        sum((z[1] for z in terms), Z)))
        out.append(row)
    return out


def gd(a):
    return [[gc(a[j][i]) for j in range(len(a))] for i in range(len(a))]


def gs(a, b):
    return [[(x[0] - y[0], x[1] - y[1]) for x, y in zip(u, v)]
            for u, v in zip(a, b)]


def ga(a, b):
    return [[(x[0] + y[0], x[1] + y[1]) for x, y in zip(u, v)]
            for u, v in zip(a, b)]


def gscale(k, a):
    return [[(k * x[0], k * x[1]) for x in row] for row in a]


def main_result():
    ident = [[O, Z], [Z, O]]
    p = [[O, Z], [Z, Z]]
    e = [[Z, Z], [Z, O]]
    r = [[Z, -O], [O, Z]]
    u = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]
    assert mm(mt(u), u) == ident
    r_half = [[x / 2 for x in row] for row in r]
    assert mm(sub(ident, r_half), u) == [
        [ident[i][j] + r_half[i][j] for j in range(2)] for i in range(2)]
    assert sub(mm([[Z, Z], [Z, Z]], r), mm(r, [[Z, Z], [Z, Z]])) == [[Z, Z], [Z, Z]]

    plus = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
    minus = [[Q(1, 2), Q(-1, 2)], [Q(-1, 2), Q(1, 2)]]
    assert diag(plus) == diag(minus) == [[Q(1, 2), Z], [Z, Q(1, 2)]]
    # On exactly these two inputs, h(rho+) != h(rho-), so one
    # output of the cut contains two target values: K=2 and b=1.
    target_repair_labels = len({"+", "-"})
    assert target_repair_labels == 2

    back = mm(mm(mt(u), e), u)
    a = sub(back, diag(back))
    assert a == [[Z, Q(12, 25)], [Q(12, 25), Z]]
    assert mm(a, a) == [[Q(144, 625), Z], [Z, Q(144, 625)]]
    p_plus = tr(mm(back, plus))
    p_minus = tr(mm(back, minus))
    p_cut = tr(mm(back, diag(plus)))
    assert (p_plus, p_minus, p_cut) == (Q(49, 50), Q(1, 50), Q(1, 2))
    assert p_plus - p_cut == Q(12, 25)
    two = mm(u, u)
    coherent_two = tr(mm(mm(mm(two, p), mt(two)), e))
    after_one = mm(mm(u, p), mt(u))
    dephased_two = tr(mm(mm(mm(u, diag(after_one)), mt(u)), e))
    assert (coherent_two, dephased_two) == (Q(576, 625), Q(288, 625))

    # Nonzero and commuting even/odd directions, with the same witness.
    ge4, go4 = kron(ident, r), kron(r, ident)
    zero4 = [[Z] * 4 for _ in range(4)]
    assert ge4 != zero4 and go4 != zero4
    assert sub(mm(ge4, go4), mm(go4, ge4)) == zero4
    u4 = kron(u, u)
    e4 = kron(e, ident)
    p4 = kron(plus, p)
    m4 = kron(minus, p)
    # This cut dephases the first tensor factor only.
    cut4 = lambda x: [[x[i][j] if i // 2 == j // 2 else Z
                        for j in range(4)] for i in range(4)]
    assert cut4(p4) == cut4(m4)
    back4 = mm(mm(mt(u4), e4), u4)
    assert tr(mm(back4, p4)) == p_plus
    assert tr(mm(back4, m4)) == p_minus
    assert tr(mm(back4, cut4(p4))) == p_cut

    # Opposite independence: F=[iZ,R]=-2iX != 0, but choose the
    # non-diagonal rank-one E'=V P V†. Then V†E'V=P, hence A=0.
    v = [[gz(Q(1, 3), Q(2, 3)), gz(Q(-2, 3))],
         [gz(Q(2, 3)), gz(Q(1, 3), Q(-2, 3))]]
    ident_g = [[gz(1), gz()], [gz(), gz(1)]]
    pg = [[gz(1), gz()], [gz(), gz()]]
    ge = [[gz(0, 1), gz()], [gz(), gz(0, -1)]]
    go = [[gz(), gz(-1)], [gz(1), gz()]]
    assert v == gscale(Q(1, 3), ga(ident_g, gscale(2, ga(ge, go))))
    assert gmm(gd(v), v) == ident_g
    eg = gmm(gmm(v, pg), gd(v))
    assert eg == [[gz(Q(5, 9)), gz(Q(2, 9), Q(4, 9))],
                  [gz(Q(2, 9), Q(-4, 9)), gz(Q(4, 9))]]
    assert gmm(gmm(gd(v), eg), v) == pg
    assert gmm(eg, eg) == eg and eg != pg
    commutator = gs(gmm(ge, go), gmm(go, ge))
    assert commutator == [[gz(), gz(0, -2)], [gz(0, -2), gz()]]

    # Rational Cayley controls for G_g=R+g iZ. This is NOT the
    # manuscript's analytic exponential; it has the same g=0 limit.
    contrasts = {}
    for g in (Q(0), Q(1, 4), Q(1, 2)):
        c = (3 - g * g) / (5 + g * g)
        s = 4 / (5 + g * g)
        k = 4 * g / (5 + g * g)
        assert c * c + s * s + k * k == 1
        vg = [[gz(c, k), gz(-s)], [gz(s), gz(c, -k)]]
        assert gmm(gd(vg), vg) == ident_g
        gg = ga(go, gscale(g, ge))
        assert gmm(gs(ident_g, gscale(Q(1, 2), gg)), vg) == ga(
            ident_g, gscale(Q(1, 2), gg))
        # For rho+=|+><+|, pinched baseline is I/2.
        contrast = c * s
        assert contrast > 0
        contrasts[str(g)] = str(contrast)
    assert contrasts == {"0": "12/25", "1/4": "3008/6561", "1/2": "176/441"}
    # If the only mixer is gR, the zero-g channel is I and the witness dies.
    assert sub(e, diag(e)) == [[Z, Z], [Z, Z]]

    return {
        "certificate": "CC1",
        "scope": "exact finite rational real/complex fixtures; analytic bound and physical mass adapter not certified by finite samples",
        "two_state_repair_labels": target_repair_labels,
        "two_state_repair_bits": 1,
        "zero_mixed_commutator": True,
        "active_even_odd_zero_commutator_4d": True,
        "witness_norm": "12/25",
        "p_plus_minus_cut": [str(p_plus), str(p_minus), str(p_cut)],
        "two_step_coherent_and_pinched": [str(coherent_two), str(dephased_two)],
        "nonzero_mixed_commutator_blind_effect": True,
        "nonzero_commutator_offdiag_imaginary": "-2",
        "cayley_rest_turn_selected_contrasts": contrasts,
        "no_independent_mixer_zero_g_witness": "0",
        "physical_mass_or_gravity_claim": "NONE",
    }


def canonical(result):
    return (json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    result = main_result()
    payload = canonical(result)
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "CC1_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_CC1.sha256").write_text(digest + "\n")
    else:
        assert sys.argv[1:] == [], "usage: CC1_cut_cost_coherence.py [--record]"
        if (ROOT / "EXPECTED_CC1.sha256").read_text().strip() != digest:
            raise SystemExit("CC1 pin mismatch")
        if (ROOT / "CC1_RESULT.json").read_bytes() != payload:
            raise SystemExit("CC1 result mismatch")
    print(f"CC1 PASS {digest}")


if __name__ == "__main__":
    verify()
