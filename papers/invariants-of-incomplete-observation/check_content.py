"""Finite T01 controls with the corrected scalar estimate and a loop example."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def refine(f, q):
    return {tuple(i*d+j for i, d, j in zip(cell, q, sub, strict=True)): value
            for cell, value in f.items() for sub in product(*(range(d) for d in q))}


def gauges(f, grid):
    vol = prod(grid)
    return (Q(len(f), vol), sum(abs(x)+abs(y) for x, y in f.values())/Q(vol),
            sum(x*x+y*y for x, y in f.values())/Q(vol))


def tail(z):
    return abs(z[0])+abs(z[1])


def multiply(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d, a*d+b*c)


def averages(f, n):
    return [sum(k**j for k in f.values())/len(f) for j in range(1, n+1)]


def run(check):
    grid = (2, 3, 4)
    f = {(-1, 1, 0): (Q(1, 3), -2), (0, -2, 2): (3, 5), (4, 5, 3): (1, 1)}
    h = {(-1, 1, 0): 1, (1, 1, 0): 1}
    k = {(0, 0, 0): Q(1, 4), (0, 0, 1): Q(3, 4)}
    def content(cells):
        return Q(len(cells), prod(grid))
    check("content", content(f)+content(h) == content(f.keys() | h.keys())+content(f.keys() & h.keys()))
    check("content", abs(content(f)-content(h)) <= content(f.keys() ^ h.keys()))
    shifted = {(i+3, j-4, (c+1) % grid[2]): x for (i, j, c), x in f.items()}
    check("content", gauges(shifted, grid) == gauges(f, grid))
    for q in product((1, 2, 3), repeat=3):
        fine = tuple(x*y for x, y in zip(grid, q))
        check("content", gauges(refine(f, q), fine) == gauges(f, grid))
        check("content", averages(refine(k, q), 9) == averages(k, 9))
    for coords in product(range(-2, 3), repeat=4):
        x, y = coords[:2], coords[2:]
        check("tail_product", tail(multiply(x, y)) <= tail(x)*tail(y))
    z = (1, 1)
    check("strict_counterexample", tail(multiply(z, z)) == 2 < tail(z)**2 == 4)
    # Two sequences converge to zero in normalized tail distance with different D.
    for i in range(1, 10):
        for vals, expected in [((1, 1), Q(0)), ((1, 3), Q(3, 25))]:
            a, b, c = averages({j: Q(v, 4*2**i) for j, v in enumerate(vals)}, 3)
            check("blind_limit", a <= Q(1, 2**i) and a*c/b**2-1 == expected)
    return {"coarse_content_tail_recognition": list(map(str, gauges(f, grid))),
            "refinement_factors_checked": 27, "tail_product_left_and_bound": [2, 4],
            "averages_orders_1_to_3": list(map(str, averages(k, 3)))}


if __name__ == "__main__":
    def require(group, ok):
        if not ok:
            raise AssertionError(group)
    print(run(require))
