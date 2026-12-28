#!/usr/bin/env python3.12
"""Exact rational, standalone replay of R35/R36 finite-source NTR-T2.

Source transcription (pinned extra-ideas commit 9b1eaed871e158ad867e6e35bf89ec7744e8ccf7):
  04-operator-evolution/R17_NATIVE_INPUT.json (constructed role tags)
  04-operator-evolution/native_signed_envelope.cjs (covV, B, block)
  04-operator-evolution/native_curvature_observer.cjs (jets, P, J, readout)

This reimplements only those displayed finite Laurent constructions. It is
not a replay of the full upstream R18–R36 frozen verification chain or a
formal proof of the source declarations' provenance. No upstream runtime is
imported, so the certificate runs with stock Python 3.12 and exact Fractions.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import reduce
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ZERO = F(0)
ONE = F(1)


def mat(rows):
    return tuple(tuple(F(x) for x in row) for row in rows)


def zeros(n):
    return tuple((ZERO,) * n for _ in range(n))


def eye(n):
    return tuple(tuple(ONE if i == j else ZERO for j in range(n)) for i in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def scale(a, c):
    c = F(c)
    return tuple(tuple(c * x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    bt = tuple(zip(*b))
    return tuple(tuple(sum((x * y for x, y in zip(row, col)), ZERO)
                       for col in bt) for row in a)


def dagger(a):
    return tuple(zip(*a))


def kron(a, b):
    return tuple(tuple(x * y for x in ar for y in br)
                 for ar in a for br in b)


def mv(a, v):
    return tuple(sum((x * y for x, y in zip(row, v)), ZERO) for row in a)


def inner(v, w):
    return sum((x * y for x, y in zip(v, w)), ZERO)


def la_unit(a):
    return {(0, 0): a}


def la_add(a, b):
    result = a.copy()
    for k, v in b.items():
        z = add(result[k], v) if k in result else v
        if z == zeros(len(z)):
            result.pop(k, None)
        else:
            result[k] = z
    return result


def la_scale(a, c):
    if not c:
        return {}
    return {k: scale(v, c) for k, v in a.items()}


def la_sub(a, b):
    return la_add(a, la_scale(b, -1))


def la_shift(a, dx, dy):
    return {(x + dx, y + dy): v for (x, y), v in a.items()}


def la_mul(a, b):
    out = {}
    for (x, y), va in a.items():
        for (u, v), vb in b.items():
            key = (x + u, y + v)
            product = mul(va, vb)
            if product == zeros(len(product)):
                continue
            z = add(out[key], product) if key in out else product
            if z == zeros(len(z)):
                out.pop(key, None)
            else:
                out[key] = z
    return out


def la_dag(a):
    return {(-x, -y): dagger(v) for (x, y), v in a.items()}


def field_add(a, b):
    out = a.copy()
    for key, vec in b.items():
        result = tuple(x + y for x, y in zip(out[key], vec)) if key in out else vec
        if all(x == ZERO for x in result):
            out.pop(key, None)
        else:
            out[key] = result
    return out


def apply(a, f):
    out = {}
    for (x, y), matrix in a.items():
        for (u, v), vector in f.items():
            key = (x + u, y + v)
            z = mv(matrix, vector)
            out = field_add(out, {key: z})
    return out


def onsite(matrix, f):
    return {key: mv(matrix, v) for key, v in f.items()}


def shift_field(f, dx, dy):
    return {(x + dx, y + dy): v for (x, y), v in f.items()}


def norm(f):
    return sum((inner(v, v) for v in f.values()), ZERO)


def overlap(f, dx, dy):
    shifted = shift_field(f, dx, dy)
    return sum((inner(v, shifted[k]) for k, v in f.items() if k in shifted), ZERO)


def reading(f, matrix):
    return sum((inner(v, mv(matrix, v)) for v in f.values()), ZERO)


def sf(x):
    return str(x)


def role_source():
    # R17_NATIVE_INPUT.json constructed_maps: parity_on_roles=[1,-2],
    # role_exchange=[2,1]. The following are exactly its fromTags matrices.
    i2, h, k = eye(2), mat([[1, 0], [0, -1]]), mat([[0, 1], [1, 0]])
    p = scale(add(i2, h), F(1, 2))
    q = sub(i2, p)
    c = add(h, k)
    i4 = eye(4)
    ps, qs, cs = kron(p, i2), kron(q, i2), kron(c, i2)
    x = la_shift(la_unit(kron(i2, h)), 1, 0)
    y = la_shift(la_unit(kron(i2, k)), 0, 1)

    def cov_v(a):
        # R35 source: I + (P_s + A^-1 Q_s) C_s (A-I)/2.
        left = la_add(la_unit(ps), la_mul(la_dag(a), la_unit(qs)))
        return la_add(la_unit(i4), la_scale(
            la_mul(la_mul(left, la_unit(cs)), la_sub(a, la_unit(i4))), F(1, 2)))

    vx, vy = cov_v(x), cov_v(y)
    w = la_mul(vy, vx)
    b = la_mul(w, w)

    # R35 source's 'block(B)' implementation, including the minus sign of
    # Z = -chi B chi and floor-divided address coordinates.
    z = {}
    for (dx, dy), a in b.items():
        for ex in range(2):
            for ey in range(2):
                sx = -((ex - dx) // 2)
                sy = -((ey - dy) // 2)
                fx, fy = (ex - dx) % 2, (ey - dy) % 2
                matrix = [[ZERO] * 16 for _ in range(16)]
                sign = -(-1 if (sx + sy) % 2 else 1)
                for i in range(4):
                    for j in range(4):
                        matrix[(ex * 2 + ey) * 4 + i][(fx * 2 + fy) * 4 + j] = sign * a[i][j]
                key = sx, sy
                current = mat(matrix)
                z[key] = add(z[key], current) if key in z else current
    z = {key: a for key, a in z.items() if a != zeros(16)}
    return b, z


def run():
    b, z = role_source()
    i16, u16 = eye(16), la_unit(eye(16))
    assert la_mul(la_dag(b), b) == la_unit(eye(4))
    assert la_mul(la_dag(z), z) == u16
    assert la_mul(z, la_dag(z)) == u16
    assert set(z).issubset({(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)})
    assert reduce(add, z.values(), zeros(16)) == i16
    entry_ledger = {key: sum((abs(x) for row in a for x in row), ZERO)
                    for key, a in z.items()}
    # Independently match the nine exact coefficient entry sums recorded by
    # the pinned R35_NATIVE_CERTIFICATE.json source coefficient moment ledger.
    assert entry_ledger == {(0, 0): 16, (1, 0): 12, (-1, 0): 12,
                            (0, 1): 8, (0, -1): 8,
                            (1, 1): 3, (-1, 1): 3,
                            (1, -1): 3, (-1, -1): 3}
    assert sum((mass * (abs(x) + abs(y)) ** 2
                for (x, y), mass in entry_ledger.items()), ZERO) == 88

    ax = reduce(add, (scale(a, x) for (x, y), a in z.items()), zeros(16))
    ay = reduce(add, (scale(a, y) for (x, y), a in z.items()), zeros(16))
    h, k = add(ax, ay), sub(ax, ay)
    j, p = mul(k, h), scale(add(i16, h), F(1, 2))
    read_second = scale(mul(p, j), -1)
    def row16(entries):
        return tuple(F(entries.get(i, 0)) for i in range(16))
    # First rows from the separately frozen R36_NATIVE_CERTIFICATE.json
    # derived_H, derived_K, derived_J arrays (all imaginary parts zero).
    assert h[0] == row16({0: F(1, 2), 2: F(1, 2),
                          7: F(-1, 2), 10: F(-1, 2)})
    assert k[0] == row16({0: F(-1, 2), 2: F(1, 2),
                          7: F(1, 2), 10: F(-1, 2)})
    assert j[0] == row16({2: F(-1, 2), 5: F(1, 2),
                          10: F(1, 2), 13: F(-1, 2)})
    assert mul(h, h) == i16 and mul(k, k) == i16
    assert add(mul(h, k), mul(k, h)) == zeros(16)
    assert mul(j, j) == scale(i16, -1)
    assert mul(p, p) == p
    assert mul(mul(read_second, ax), p) == scale(p, F(1, 2))
    assert mul(mul(read_second, ay), p) == scale(p, F(-1, 2))

    # A strong finite-source result. For all e in im(P), the total leakage
    # after the delta step is <e,Q e>. Exact rational matrix identities give
    # Q's eigenvalues without any numerical diagonalization:
    # T=128Q-81P, T²=50P, tr(T)=0, tr(P)=8. Therefore both eigenvalues
    # (81±5√2)/128 occur four times and exceed 1/2 (17²>50).
    leak_form = zeros(16)
    for a in z.values():
        m21 = mul(mul(read_second, a), p)
        leak_form = add(leak_form, mul(dagger(m21), m21))
    t = sub(scale(leak_form, 128), scale(p, 81))
    assert dagger(leak_form) == leak_form
    assert mul(p, leak_form) == leak_form == mul(leak_form, p)
    assert dagger(t) == t and mul(t, t) == scale(p, 50)
    assert sum((p[i][i] for i in range(16)), ZERO) == 8
    assert sum((t[i][i] for i in range(16)), ZERO) == ZERO
    assert 17 * 17 > 50

    sx = la_shift(u16, 1, 0)
    sy = la_shift(u16, 0, 1)
    lambda_x = la_mul(la_dag(la_sub(sx, u16)), la_sub(sx, u16))
    lambda_y = la_mul(la_dag(la_sub(sy, u16)), la_sub(sy, u16))
    defect = la_sub(la_scale(la_add(lambda_x, lambda_y), F(1, 2)),
                    la_scale(la_mul(lambda_x, lambda_y), F(1, 16)))
    assert la_mul(la_dag(la_sub(z, u16)), la_sub(z, u16)) == defect
    assert la_mul(z, sx) == la_mul(sx, z)
    assert la_mul(z, sy) == la_mul(sy, z)

    basis0 = (ONE,) + (ZERO,) * 15
    e = mv(p, basis0)
    assert e != (ZERO,) * 16 and mv(p, e) == e
    delta = {(0, 0): e}
    delta1 = apply(z, delta)
    hidden = onsite(read_second, delta1)
    e2, h2 = norm(delta), norm(hidden)
    s0, s1 = reading(delta, h), reading(delta1, h)
    jx0, jy0 = reading(delta, ax), reading(delta, ay)
    jx1, jy1 = reading(delta1, ax), reading(delta1, ay)
    assert h2 > ZERO and s0 == e2 and s1 == e2 - 2 * h2
    assert h2 == inner(e, mv(leak_form, e)) and h2 > e2 / 2 and s1 < ZERO
    assert norm(delta1) == e2

    # A finite, nonzero overlap in each direction, unlike the delta seed.
    packet = {(0, 0): e, (1, 0): e, (0, 1): e}
    packet1 = apply(z, packet)
    packet2 = apply(z, packet1)
    want = (norm(packet), overlap(packet, 1, 0), overlap(packet, 0, 1))
    assert want[1] == want[2] == e2 > ZERO
    assert (norm(packet1), overlap(packet1, 1, 0), overlap(packet1, 0, 1)) == want
    assert (norm(packet2), overlap(packet2, 1, 0), overlap(packet2, 0, 1)) == want
    def cost(f):
        shifted = apply(z, f)
        difference = field_add(shifted, {key: tuple(-v for v in vec)
                                         for key, vec in f.items()})
        return norm(difference)
    assert cost(packet) == cost(packet1) == cost(packet2)
    assert cost(delta) == cost(delta1)

    return {
        "status": "PASS_NTR2_FINITE_SOURCE_DELTA",
        "source_commit": "9b1eaed871e158ad867e6e35bf89ec7744e8ccf7",
        "source_blob_pins": {
            "04-operator-evolution/R17_NATIVE_INPUT.json": "f81b6dac7fcc751edab20f5c379aaa8086a41028",
            "04-operator-evolution/native_signed_envelope.cjs": "25595f56da260b349e078f2753d06d43c2780afa",
            "04-operator-evolution/native_curvature_observer.cjs": "d05f77b2cb7f9141227816be43c090d2422b6b7a",
            "04-operator-evolution/R35_NATIVE_CERTIFICATE.json": "efc19d5765242c563b28c296072f9c6e85962783",
            "04-operator-evolution/R36_NATIVE_CERTIFICATE.json": "592d025f840fcf8f83eb1c55e77aca325b7c9492"},
        "source_role_tags": {"parity_on_roles": [1, -2], "role_exchange": [2, 1]},
        "B_support_count": len(b),
        "Z_support": [list(x) for x in sorted(z)],
        "unitarity_B_and_Z": True,
        "R35_native_coefficient_entry_ledger": [[list(k), sf(v)] for k, v in sorted(entry_ledger.items())],
        "R35_native_absolute_entry_second_moment": "88",
        "R36_native_H_K_J_first_row_regression": True,
        "exact_scalar_defect_and_shift_commutation": True,
        "universal_plus_cut_leakage": {
            "T_definition": "128 Q - 81 P", "T_squared": "50 P",
            "trace_P": 8, "trace_T": 0,
            "relative_Q_eigenvalues": "(81 ± 5 sqrt(2))/128, each multiplicity 4",
            "strictly_more_than_half_for_all_nonzero_plus_cut_vectors": True,
            "strictly_negative_current_sum_after_delta_for_all_nonzero_plus_cut_vectors": True},
        "delta": {"e_norm_sq": sf(e2), "hidden_norm_sq_after_one_step": sf(h2),
                  "S_before": sf(s0), "S_after": sf(s1),
                  "jx_before": sf(jx0), "jy_before": sf(jy0),
                  "jx_after": sf(jx1), "jy_after": sf(jy1),
                  "outgoing_support": len(delta1), "defect_cost": sf(cost(delta))},
        "three_site_packet": {"norm": sf(want[0]), "Bx": sf(want[1]),
                              "By": sf(want[2]), "defect_cost": sf(cost(packet)),
                              "verified_steps": 2},
        "scope": "Exact standalone rational transcription of pinned R35/R36 finite formulas with R35 native coefficient ledger crosscheck; no full frozen R18–R36 verifier replay or physical momentum calibration.",
    }


def canonical(payload):
    return (json.dumps(payload, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=False) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    payload = run()
    blob = canonical(payload)
    digest = hashlib.sha256(blob).hexdigest()
    result = HERE / "NTR2_RESULT.json"
    expected = HERE / "EXPECTED_NTR2.sha256"
    if args.record:
        result.write_bytes(blob)
        expected.write_text(digest + "\n", encoding="utf-8")
    else:
        assert result.read_bytes() == blob, "NTR2 result changed"
        assert expected.read_text(encoding="utf-8").strip() == digest, "NTR2 digest changed"
    print(json.dumps({"status": payload["status"], "sha256": digest,
                      "delta": payload["delta"],
                      "three_site_packet": payload["three_site_packet"]}, sort_keys=True))


if __name__ == "__main__":
    main()
