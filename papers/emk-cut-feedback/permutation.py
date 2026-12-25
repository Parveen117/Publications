"""Finite-horizon, single-permutation realization of a finite map (SQ-6)."""


def validate(f, horizon):
    if not f or any(type(y) is not int or not 0 <= y < len(f) for y in f):
        raise ValueError("expected an endomap on a nonempty finite interval")
    if type(horizon) is not int or horizon < 0:
        raise ValueError("expected a nonnegative horizon")


def slots(f, horizon):
    """Lower bound by disjoint incoming images, including all initial states."""
    validate(f, horizon)
    count = [1] * len(f)
    for _ in range(horizon):
        incoming = [0] * len(f)
        for x, y in enumerate(f):
            incoming[y] += count[x]
        count = [max(1, s) for s in incoming]
    return count


def construct(f, horizon):
    """Return labels per state and one permutation on (x,j) indexed as x*L+j."""
    validate(f, horizon)
    n = len(f)
    count = [1] * n
    arcs = {}
    preferred = {}
    if horizon:
        for x, y in enumerate(f):
            if y not in preferred:
                preferred[y] = x
                arcs[x, 0] = (y, 0)

    for x in sorted(set(range(n)) - set(preferred.values())):
        previous = (x, 0)
        for _ in range(horizon):
            y = f[previous[0]]
            fresh = (y, count[y])
            count[y] += 1
            arcs[previous] = fresh
            previous = fresh

    width = max(count)
    if count != slots(f, horizon):
        raise ArithmeticError("construction missed the bound")
    perm = [None] * (n * width)
    for (x, label), (y, target) in arcs.items():
        perm[x*width+label] = y*width+target
    free = (i for i, v in enumerate(perm) if v is None)
    unused = sorted(set(range(len(perm))) - set(perm))
    for i, v in zip(free, unused, strict=True):
        perm[i] = v
    return width, tuple(perm)


def affine_labels(losses):
    """Losses d_0,...,d_N for an affine binary endomap."""
    if not losses or losses[0] != 0 or any(type(d) is not int or d < 0 for d in losses):
        raise ValueError("expected a nonnegative loss profile starting at zero")
    increments = [b-a for a, b in zip(losses, losses[1:])]
    if increments != sorted(increments, reverse=True) or any(d < 0 for d in increments):
        raise ValueError("affine increments must be nonnegative and nonincreasing")
    if not increments:
        return 1
    return 1 + sum((1 << d) - (1 << (d-losses[1])) for d in losses[1:])
