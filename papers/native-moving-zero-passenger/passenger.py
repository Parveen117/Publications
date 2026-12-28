"""H248. Feed A and B excursions through stdin. Read the passenger once.

The controller deals with labels. The moving passenger sees only adjacent
projectors and the receiver sees only the terminal state. No sampling.
"""

import argparse
from itertools import islice
import sys

import sympy as sp


I = sp.eye(2)
Z = sp.diag(1, -1)
X = sp.Matrix([[0, 1], [1, 0]])
BASE = sp.diag(1, 1, 0, 0)
E1 = sp.eye(4)[:, 0]
E2 = sp.eye(4)[:, 1]
PLUS = (E1 + E2) / sp.sqrt(2)


def response(angle):
    return sp.cos(angle)*Z + sp.sin(angle)*X


def rotation(angle):
    return sp.Matrix([[sp.cos(angle), -sp.sin(angle)],
                      [sp.sin(angle), sp.cos(angle)]])


def projector_loop(angle):
    """Generate four projectors, including the common departure and return."""
    q = (I - response(angle))/2
    for j in range(4):
        line = rotation(j*sp.pi/3)[:, 0]
        yield (sp.kronecker_product(sp.diag(1, 0), I-q)
               + sp.kronecker_product(line*line.T, q))


def direct_step(p, r):
    """Polar link for H248 projector pairs with a single 60-degree turn."""
    ident = sp.eye(p.rows)
    gap2 = ((p-r)**2).applyfunc(sp.expand)
    if (gap2**2 - 3*gap2/4).applyfunc(sp.expand) != sp.zeros(p.rows):
        raise ValueError("Outside the H248 pulse family")
    b = (r*p + (ident-r)*(ident-p)).applyfunc(sp.expand)
    # gap2 has eigenvalues 0 and 3/4. On them the inverse root is 1 and 2.
    return (b*(ident + 4*gap2/3)).applyfunc(sp.expand)


def controller(symbols, separation):
    """Keep the route input on the control side of the experiment."""
    for symbol in symbols:
        if symbol.isspace():
            continue
        if symbol not in ("A", "B"):
            raise ValueError("Use only A, B and whitespace")
        angle = 0 if symbol == "A" else separation
        yield from islice(projector_loop(angle), 1, None)


def passenger(cuts):
    """Start at BASE. Keep just the current plane and a four-entry vector."""
    p, v = BASE, E1
    for r in cuts:
        v = (direct_step(p, r)*v).applyfunc(sp.expand)
        p = r
    return v


def receive(v):
    """Ideal probability for the fixed diagonal effect."""
    return sp.simplify(PLUS.dot(v)**2)


def main():
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degrees", type=int, default=45,
                        choices=(0, 30, 45, 60, 90, 120, 135, 150, 180))
    args = parser.parse_args()
    events = iter(lambda: sys.stdin.read(1), "")
    try:
        v = passenger(controller(events, args.degrees*sp.pi/180))
    except ValueError as exc:
        parser.error(str(exc))
    print(f"p_yes = {receive(v)}")


if __name__ == "__main__":
    main()
