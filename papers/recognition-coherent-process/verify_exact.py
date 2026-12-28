"""Exact finite witnesses for RCP-1; the infinite proofs are in THEOREM.md.

Run with Python 3.12. No third-party packages or floating point operations.
"""

from fractions import Fraction as F


def solve(a, b):
    """Exact rational square-system solver with pivot checks."""
    rows = [[F(v) for v in row] + [F(bi)] for row, bi in zip(a, b)]
    size = len(rows)
    assert all(len(row) == size + 1 for row in rows)
    for col in range(size):
        pivot = next((i for i in range(col, size) if rows[i][col]), None)
        assert pivot is not None, "comparison observer lost rank"
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [v / scale for v in rows[col]]
        for i in range(size):
            if i != col:
                scale = rows[i][col]
                rows[i] = [v - scale * w for v, w in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def clock_witness():
    r, k = F(2, 3), F(6)
    nodes = (F(4), F(1, 4), F(16), F(1, 16))
    c = (r, 1 / r, k, 1 / k)

    def reading(j):
        return sum(ci * node**j for ci, node in zip(c, nodes))

    expected = (
        F(25, 3), F(9509, 96), F(2375825, 1536),
        F(605028929, 24576), F(154685933825, 393216),
    )
    assert tuple(reading(j) for j in range(5)) == expected
    observer = [[node**i for node in nodes] for i in range(4)]
    for j in (0, 1, 2, 4):
        block = [reading(j + i) for i in range(4)]
        moved = solve(observer, block)
        assert tuple(moved[i] / nodes[i] ** j for i in range(4)) == c
    assert c[0] * c[1] == c[2] * c[3] == 1
    s = sum(nodes)
    t = (nodes[0] + nodes[1]) * (nodes[2] + nodes[3]) + 2
    assert (s, t) == (F(325, 16), F(4497, 64))
    assert reading(4) == s * reading(3) - t * reading(2) + s * reading(1) - reading(0)
    for j in range(8):
        chi = 16 / reading(j) ** 2
        assert chi > 0
        assert chi <= F(4, 9) * F(1, 256) ** j
    # An endpoint scalar going to zero is compatible with a nonzero ledger.
    assert 16 / reading(0) ** 2 == F(144, 625)


ZERO = (F(0),) * 5
ONE = (F(1),) + (F(0),) * 4
H = (F(0), F(1), F(0), F(0), F(0))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(a, b):
    return tuple(sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(5))


def matmul(a, b):
    return [[add(mul(a[i][0], b[0][j]), mul(a[i][1], b[1][j]))
             for j in range(2)] for i in range(2)]


def shear_witness():
    eye = [[ONE, ZERO], [ZERO, ONE]]
    plus_x = [[ONE, H], [ZERO, ONE]]
    minus_x = [[ONE, tuple(-v for v in H)], [ZERO, ONE]]
    plus_y = [[ONE, ZERO], [H, ONE]]
    minus_y = [[ONE, ZERO], [tuple(-v for v in H), ONE]]
    loop = matmul(matmul(matmul(plus_x, plus_y), minus_x), minus_y)
    expected = [
        [add(add(ONE, (F(0), F(0), F(1), F(0), F(0))),
             (F(0), F(0), F(0), F(0), F(1))),
         (F(0), F(0), F(0), F(-1), F(0))],
        [(F(0), F(0), F(0), F(1), F(0)),
         add(ONE, (F(0), F(0), F(-1), F(0), F(0)))],
    ]
    assert loop == expected
    assert loop[0][0][2] == 1 and loop[1][1][2] == -1
    assert loop[0][0][2] + loop[1][1][2] == 0  # trace blindness
    assert 2 * (loop[0][0][2] - loop[1][1][2]) == 4  # second jet
    reverse = matmul(matmul(matmul(plus_y, plus_x), minus_y), minus_x)
    assert reverse[0][0][2] == -1 and reverse[1][1][2] == 1
    commute = matmul(matmul(matmul(plus_x, plus_x), minus_x), minus_x)
    assert commute == eye
    for n in (0, 1, 2, 3):
        step = F(1, 2**n)
        scaled = [[tuple(coefficient * step**degree
                          for degree, coefficient in enumerate(entry))
                   for entry in row] for row in loop]
        accumulated = eye
        for _ in range(4**n):
            accumulated = matmul(accumulated, scaled)
        assert accumulated[0][0][2] == 1
        assert accumulated[1][1][2] == -1


if __name__ == "__main__":
    clock_witness()
    shear_witness()
    print("RCP-1 exact finite witnesses: PASS")
