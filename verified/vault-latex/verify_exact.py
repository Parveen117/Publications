"""Exact finite controls for the reviewed Vault-to-Publications LaTeX packet.

Run with Python 3.12 from this directory. The general proofs are in the TeX;
these checks exercise their finite calibrations and an excluded source claim.
"""
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def matrix_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
        for i in range(len(a))
    )


def matrix_add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a[0]))) for i in range(len(a)))


def matrix_scale(s, a):
    return tuple(tuple(s * x for x in row) for row in a)


def determinant(a):
    a = [[Fraction(x) for x in row] for row in a]
    n = len(a)
    sign = 1
    product = Fraction(1)
    for c in range(n):
        pivot = next((r for r in range(c, n) if a[r][c]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != c:
            a[pivot], a[c] = a[c], a[pivot]
            sign = -sign
        p = a[c][c]
        product *= p
        for r in range(c + 1, n):
            ratio = a[r][c] / p
            for k in range(c, n):
                a[r][k] -= ratio * a[c][k]
    return sign * product


def main():
    clock = ROOT / "clock_free"
    tex = list(clock.rglob("*.tex"))
    assert len(tex) == 16, len(tex)
    for path in tex:
        if path.name != "main.tex":
            assert path.is_file()
        assert path.read_text().count(r"\begin{proof}") == path.read_text().count(r"\end{proof}")
    assert "there is no need to assume" in (clock / "sections/03_clocks_and_blindness.tex").read_text().lower()

    eye = ((1, 0), (0, 1))
    rot = ((0, -1), (1, 0))
    seam = ((0, 1), (1, 0))
    assert matrix_mul(rot, rot) == matrix_scale(-1, eye)
    assert matrix_mul(seam, seam) == eye
    assert matrix_add(matrix_mul(rot, seam), matrix_mul(seam, rot)) == matrix_scale(0, eye)
    cases = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            x = matrix_add(matrix_scale(a, rot), matrix_scale(b, seam))
            delta = b * b - a * a
            assert matrix_mul(x, x) == matrix_scale(delta, eye)
            assert matrix_add(matrix_mul(x, matrix_mul(x, x)), matrix_scale(-delta, x)) == matrix_scale(0, eye)
            cases += 1

    # The paper's nonlinear phase loop at (0,0,0), using half-turn sectors.
    theta, phase, memory = 0, 0, 0
    theta = (theta + 1) % 2
    phase, memory = phase + 1, memory + int(theta == 1)
    theta = (theta - 1) % 2
    phase, memory = phase - 1, memory - int(theta == 1)
    assert (theta, phase, memory) == (0, 0, 1)

    split = (
        (-6, -6, 0, 0, 0),
        (0, 6, 0, 0, 0),
        (0, 0, -12, -6, 0),
        (0, 0, 6, 0, 0),
        (0, 0, 0, 0, 2),
    )
    assert determinant(split) == -2592

    # An excluded proof step: G=identity is target-complete when A=0 and
    # Pi(v,w)=w, but G does not vanish on the target-null e_1. The old proof
    # therefore could not descend G to K/(K intersect ker Pi).
    e1 = (1, 0)
    assert e1[1] == 0 and e1 != (0, 0)
    assert determinant(((1, 0), (0, 1))) == 1

    # An excluded Vault appendix claim: norms of two opposite face
    # circulations need not cancel, although the oriented edge cochains do.
    assert abs(1) + abs(-1) == 2 and 1 + (-1) == 0

    # Exact Stokes cancellation on a nonconstant 2-by-2 oriented mesh.
    def h(x, y):
        return Fraction(2 * x - y + 1, 3)

    def v(x, y):
        return Fraction(x + 2 * y + 1, 5)

    faces = sum(
        h(x, y) + v(x + 1, y) - h(x, y + 1) - v(x, y)
        for x in range(2) for y in range(2)
    )
    boundary = (
        sum(h(x, 0) for x in range(2))
        + sum(v(2, y) for y in range(2))
        - sum(h(x, 2) for x in range(2))
        - sum(v(0, y) for y in range(2))
    )
    assert faces == boundary

    # A terminating seam-aware diamond has the same class at both ends;
    # the classes include the visible word and the declared parity ledger.
    edges = {
        ("a", 0): (("b", 2), ("c", 0)),
        ("b", 2): (("d", 0),),
        ("c", 0): (("d", 0),),
    }

    def normal_classes(state):
        if state not in edges:
            return {(state[0], state[1] % 2)}
        return set().union(*(normal_classes(next_state) for next_state in edges[state]))

    assert normal_classes(("a", 0)) == {("d", 0)}
    print(f"PASS: {len(tex)} manuscript LaTeX files; {cases} exact R/K cases; "
          "phase holonomy, repair determinant, mesh Stokes, seam diamond, "
          "and two negative controls")


if __name__ == "__main__":
    main()
