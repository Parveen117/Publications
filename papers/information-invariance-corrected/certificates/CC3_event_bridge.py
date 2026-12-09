"""CC3: exact rational polar event-bridge and analyzer controls.

The event bridge supplies a phase reference only on its active support.
This finite certificate audits rank-one and rank-two examples, including a
counterexample to treating the bare polar phase family as a complete
analyzer catalogue. It does not establish a physical detector or a new law.
"""

from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class G:
    """Gaussian rational; all matrix arithmetic below stays exact."""

    re: Q = Q(0)
    im: Q = Q(0)

    def __add__(self, other):
        other = g(other)
        return G(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.re, -self.im)

    def __sub__(self, other):
        return self + -g(other)

    def __rsub__(self, other):
        return g(other) + -self

    def __mul__(self, other):
        other = g(other)
        return G(self.re * other.re - self.im * other.im,
                 self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def conj(self):
        return G(self.re, -self.im)


def g(z):
    return z if isinstance(z, G) else G(Q(z))


O, ONE, I = G(), G(Q(1)), G(Q(0), Q(1))


def mat(rows):
    return tuple(tuple(g(x) for x in row) for row in rows)


def eye(n):
    return mat([[int(i == j) for j in range(n)] for i in range(n)])


def zero(n):
    return mat([[0] * n for _ in range(n)])


def madd(a, b):
    return mat([[x + y for x, y in zip(row_a, row_b)]
                for row_a, row_b in zip(a, b)])


def mscale(z, a):
    return mat([[g(z) * x for x in row] for row in a])


def msub(a, b):
    return madd(a, mscale(-1, b))


def mm(a, b):
    return mat([[sum((a[i][k] * b[k][j] for k in range(len(b))), O)
                 for j in range(len(b[0]))] for i in range(len(a))])


def dagger(a):
    return mat([[a[j][i].conj() for j in range(len(a))]
                for i in range(len(a[0]))])


def tr(a):
    return sum((a[i][i] for i in range(len(a))), O)


def plus_prob(rho, analyzer):
    n = len(rho)
    assert mm(analyzer, analyzer) == eye(n)
    assert dagger(analyzer) == analyzer
    answer = tr(mm(rho, mscale(Q(1, 2), madd(eye(n), analyzer))))
    assert answer.im == 0 and 0 <= answer.re <= 1
    return answer.re


def pinch(rho, p, q):
    return madd(mm(mm(p, rho), p), mm(mm(q, rho), q))


def analyzers(v):
    """X_V=V+V† and Y_V=i(V−V†) on equal-rank P,Q blocks."""
    return madd(v, dagger(v)), mscale(I, msub(v, dagger(v)))


def rational_rank(rows):
    a = [[Q(x) for x in row] for row in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for row in range(len(a)):
            if row != rank:
                scale = a[row][col]
                a[row] = [x - scale * y for x, y in zip(a[row], a[rank])]
        rank += 1
    return rank


def bridge(w):
    """Partial isometry P→Q with lower-left internal unitary W."""
    r = len(w)
    return mat([[0] * (2 * r) for _ in range(r)]
               + [list(w[j]) + [0] * r for j in range(r)])


def offdiag(b):
    """Hermitian hidden operator with QP block B and PQ block B†."""
    r = len(b)
    bd = dagger(b)
    return mat([[0] * r + list(bd[j]) for j in range(r)]
               + [list(b[j]) + [0] * r for j in range(r)])


def result():
    p1, q1 = mat([[1, 0], [0, 0]]), mat([[0, 0], [0, 1]])
    j1 = msub(p1, q1)
    pi_a1 = mscale(Q(1, 2), madd(eye(2), mat([[0, 1], [1, 0]])))
    c1 = mm(mm(q1, pi_a1), p1)
    u1 = bridge(mat([[1]]))
    x1, y1 = analyzers(u1)
    assert dagger(pi_a1) == pi_a1 and mm(pi_a1, pi_a1) == pi_a1
    assert mscale(2, c1) == u1 and mm(dagger(c1), c1) == mscale(Q(1, 4), p1)
    assert mm(dagger(u1), u1) == p1 and mm(u1, dagger(u1)) == q1
    assert x1 == mat([[0, 1], [1, 0]]) and y1 == mat([[0, -I], [I, 0]])
    assert mm(x1, x1) == mm(y1, y1) == eye(2)
    assert madd(mm(x1, y1), mm(y1, x1)) == zero(2)
    complex_structure = msub(u1, dagger(u1))
    assert mm(complex_structure, complex_structure) == mscale(-1, eye(2))
    assert mscale(Q(1, 2), msub(mm(complex_structure, j1),
                                mm(j1, complex_structure))) == x1

    rho1 = mscale(Q(1, 2), madd(eye(2), madd(mscale(Q(3, 5), x1),
                                                    mscale(Q(4, 5), y1))))
    erased1 = pinch(rho1, p1, q1)
    optimal1 = madd(mscale(Q(3, 5), x1), mscale(Q(4, 5), y1))
    assert dagger(rho1) == rho1 and mm(rho1, rho1) == rho1
    assert rho1[0][1] == G(Q(3, 10), Q(-2, 5))
    assert erased1 == mscale(Q(1, 2), eye(2))
    probs1 = [plus_prob(rho1, a) for a in (x1, y1, optimal1)]
    erased_probs1 = [plus_prob(erased1, a) for a in (x1, y1, optimal1)]
    contrasts1 = [a - b for a, b in zip(probs1, erased_probs1)]
    assert probs1 == [Q(4, 5), Q(9, 10), Q(1)]
    assert erased_probs1 == [Q(1, 2)] * 3
    assert contrasts1 == [Q(3, 10), Q(2, 5), Q(1, 2)]
    # Offdiagonal difference has eigenvalues ±1/2, hence trace distance 1/2.
    hidden1 = msub(rho1, erased1)
    assert mm(hidden1, hidden1) == mscale(Q(1, 4), eye(2))

    phase = G(Q(3, 5), Q(4, 5))
    frame = mat([[1, 0], [0, phase]])
    assert mm(frame, dagger(frame)) == eye(2)
    u1_rot = mm(mm(frame, u1), dagger(frame))
    x1_rot, y1_rot = analyzers(u1_rot)
    assert x1_rot == mm(mm(frame, x1), dagger(frame))
    assert y1_rot == mm(mm(frame, y1), dagger(frame))
    assert mm(mm(frame, j1), dagger(frame)) == j1
    rho_x = mscale(Q(1, 2), madd(eye(2), x1))
    rho_x_rot = mm(mm(frame, rho_x), dagger(frame))
    assert plus_prob(rho_x, x1) == plus_prob(rho_x_rot, x1_rot) == 1
    assert plus_prob(rho_x_rot, x1) == Q(4, 5)
    assert pinch(rho_x, p1, q1) == pinch(rho_x_rot, p1, q1)

    p2 = mat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
    q2 = msub(eye(4), p2)
    u2 = bridge(eye(2))
    pi_a2 = mscale(Q(1, 2), madd(eye(4), madd(u2, dagger(u2))))
    assert dagger(pi_a2) == pi_a2 and mm(pi_a2, pi_a2) == pi_a2
    assert mm(mm(q2, pi_a2), p2) == mscale(Q(1, 2), u2)
    assert mm(dagger(u2), u2) == p2 and mm(u2, dagger(u2)) == q2
    x2, y2 = analyzers(u2)
    d = mat([[1, 0], [0, -1]])
    b = mscale(Q(1, 8), d)
    hidden2 = offdiag(b)
    rho2 = madd(mscale(Q(1, 4), eye(4)), hidden2)
    erased2 = pinch(rho2, p2, q2)
    assert erased2 == mscale(Q(1, 4), eye(4))
    assert mm(hidden2, hidden2) == mscale(Q(1, 64), eye(4))
    # Eigenvalues of rho2: 3/8 and 1/8, each twice; hidden trace norm 1/2.
    assert tr(rho2) == ONE and tr(hidden2) == O
    assert tr(mm(hidden2, x2)) == tr(mm(hidden2, y2)) == O
    assert all(plus_prob(rho2, a) == plus_prob(erased2, a) == Q(1, 2)
               for a in (x2, y2, madd(mscale(Q(3, 5), x2),
                                      mscale(Q(4, 5), y2))))
    w2 = d
    xw, yw = analyzers(bridge(w2))
    assert plus_prob(rho2, xw) == Q(3, 4)
    assert plus_prob(erased2, xw) == Q(1, 2)
    assert plus_prob(msub(erased2, hidden2), xw) == Q(1, 4)
    assert tr(mm(dagger(w2), b)) == G(Q(1, 4))
    # Rich internal catalogue W={I,X,Y,Z}: 8 binary analyzers span the
    # 8 real dimensions of a general complex 2×2 QP offdiagonal block.
    internal = (eye(2), mat([[0, 1], [1, 0]]),
                mat([[0, -I], [I, 0]]), d)
    catalog = []
    for w in internal:
        assert mm(w, dagger(w)) == eye(2)
        catalog.extend(analyzers(bridge(w)))
    basis = []
    for index in range(4):
        for scalar in (ONE, I):
            basis.append(offdiag(mat([[scalar if 2 * j + k == index else O
                                       for k in range(2)] for j in range(2)])))
    response = [[tr(mm(h, a)).re for h in basis] for a in catalog]
    assert all(tr(mm(h, a)).im == 0 for a in catalog for h in basis)
    assert rational_rank(response) == 8
    assert all(mm(a, a) == eye(4) for a in catalog)

    return {
        "certificate": "CC3",
        "scope": "selected exact rational polar-bridge and analyzer controls, not a physical apparatus or general theorem",
        "rank_one_active_polar_support_dimensions": [1, 1],
        "rank_one_bridge_from_event": True,
        "event_operator_in_both_examples": "orthogonal projection (I+U+U_dagger)/2",
        "event_bridge_polar_scale": "1/2",
        "rank_one_complex_structure_squares_to_negative_identity": True,
        "rank_one_x_y_anticommute": True,
        "rank_one_state_rho01_re_im": ["3/10", "-2/5"],
        "rank_one_x_y_optimal_intact_plus_probabilities": list(map(str, probs1)),
        "rank_one_x_y_optimal_erased_plus_probabilities": list(map(str, erased_probs1)),
        "rank_one_x_y_optimal_contrasts": list(map(str, contrasts1)),
        "rank_one_hidden_trace_distance": "1/2",
        "relative_frame_phase_re_im": [str(phase.re), str(phase.im)],
        "co_transported_state_analyzer_plus_probability": "1",
        "transported_state_fixed_old_x_plus_probability": "4/5",
        "rank_two_rho_eigenvalues_each_twice": ["1/8", "3/8"],
        "rank_two_hidden_trace_distance": "1/4",
        "rank_two_bare_x_y_phase_family_contrasts": ["0", "0", "0"],
        "rank_two_internal_w": "diag(1,-1)",
        "rank_two_internal_w_intact_erased_contrast": "1/4",
        "rank_two_internal_w_pair_plus_probabilities": ["3/4", "1/4"],
        "rank_two_four_internal_unitaries_x_y_catalogue_rank": rational_rank(response),
        "rank_two_hidden_real_linear_dimension": 8,
        "bridge_zero_active_support": "NO_POLAR_ANALYZER_FROM_ZERO_BRIDGE",
        "first_cut_alone_selects_unique_relative_phase": False,
        "post_erasure_same_system_recovery": "IMPOSSIBLE_FOR_EQUAL_PINCHED_INPUTS",
        "universal_curvature_or_action_claim": "NONE",
    }


def canonical_bytes(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    payload = canonical_bytes(result())
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "CC3_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_CC3.sha256").write_text(digest + "\n")
    else:
        assert not sys.argv[1:], "usage: CC3_event_bridge.py [--record]"
        if (ROOT / "EXPECTED_CC3.sha256").read_text().strip() != digest:
            raise SystemExit("CC3 pin mismatch")
        if (ROOT / "CC3_RESULT.json").read_bytes() != payload:
            raise SystemExit("CC3 result mismatch")
    print(f"CC3 PASS {digest}")


if __name__ == "__main__":
    verify()
