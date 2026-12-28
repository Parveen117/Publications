"""Exact integer replay of H160's oriented Virasoro mode arithmetic.

The proof in THEOREM.md applies to all integers. This independent,
finite replay is intended to catch sign and chirality mistakes.
"""

from fractions import Fraction


def k(m: int, c: int = 2) -> Fraction:
    return Fraction(c * (m**3 - m), 12)


def vir_bracket(m: int, n: int, c: int = 2) -> tuple[int, int, Fraction]:
    """Coefficient and label of L_{m+n}, then scalar central part."""
    return m - n, m + n, k(m, c) if m + n == 0 else Fraction(0)


def reversed_aux_bracket(m: int, n: int) -> tuple[int, int, Fraction]:
    # G_n=-Q_{-n}; [G_m,G_n]=[Q_{-m},Q_{-n}], Q=-G.
    coeff_q, label_q, central = vir_bracket(-m, -n)
    return -coeff_q, -label_q, central


def aux_as_q(n: int) -> tuple[int, int]:
    """G_n=-Q_{-n}, encoded as (coefficient, Q-label)."""
    return -1, -n


def adjoint_q_term(coeff: int, label: int) -> tuple[int, int]:
    """The real coefficient is fixed and Q_label^dagger=Q_{-label}."""
    return coeff, -label


def check() -> None:
    for m in range(-7, 8):
        assert k(-m) == -k(m)
        assert adjoint_q_term(*aux_as_q(m)) == aux_as_q(-m)
        for n in range(-7, 8):
            w, label, cm = vir_bracket(m, n)
            wg, labelg, cg = reversed_aux_bracket(m, n)
            assert (wg, labelg, cg) == (
                w, label, -cm
            ), (m, n, (wg, labelg, cg), (w, label, -cm))
            # A=T^+_n has Witt +; B=T^-_{-n} has Witt -.
            assert w - (-w) == 2 * (m - n)
            assert cm + cg == 0
    assert 2 * k(2) == 2 and 2 * k(3) == 8
    assert 2 * -k(2) == -2 and 2 * -k(3) == -8
    # Matter injectivity constant for k>max(E,1), examples E=0..8.
    for e in range(9):
        mode = max(e + 1, 2)
        assert k(mode) > 0 and mode > e
        assert Fraction(mode**3 - mode, 6) == k(mode)
    print("H160 exact mode, star-label and norm-coefficient checks: PASS")


if __name__ == "__main__":
    check()
