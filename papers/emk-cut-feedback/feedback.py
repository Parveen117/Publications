"""Binary cuts and the exact finite examples in SQ-1 to SQ-3. Standard library."""
from argparse import ArgumentParser
from collections import Counter
import json


TRUTH = "0111001001001110"


def checked_word(bits, width):
    if not isinstance(bits, str) or len(bits) != width or set(bits) - set("01"):
        raise ValueError(f"expected exactly {width} bits")
    return bits


def square(x):
    """Read the truth table in abcd order, a the most significant bit."""
    if type(x) is not int or not 0 <= x < 16:
        raise ValueError("expected a four-bit integer")
    return int(TRUTH[x])


def pair(bridge="0001"):
    """Bridge entries are in order 00,01,10,11 on the two a roles."""
    table = tuple(map(int, checked_word(bridge, 4)))

    def cut(x):
        left, right = divmod(x, 16)
        index = 2 * (left >> 3) + (right >> 3)
        return square(left) ^ square(right) ^ table[index]

    return cut


def response(cut, width, order=None):
    """Build the whole map directly from paired answers. For small cuts only."""
    if type(width) is not int or not 1 <= width <= 12:
        raise ValueError("enumeration is limited to 1 through 12 bits")
    powers = tuple(1 << i for i in reversed(range(width)))
    if order is None:
        blocks = (powers,)
    else:
        order = tuple(order)
        if any(type(i) is not int for i in order) or sorted(order) != list(range(width)):
            raise ValueError("serial order must permute the coordinate indices")
        blocks = tuple((powers[i],) for i in order)
    answers = tuple(map(cut, range(1 << width)))
    if any(type(a) is not int or a not in (0, 1) for a in answers):
        raise ValueError("nonbinary cut")
    out = []
    for x in range(1 << width):
        for block in blocks:
            x ^= sum(e for e in block if answers[x ^ e] != answers[x])
        out.append(x)
    return tuple(out)


def trace(mapping, x, count):
    for _ in range(count):
        yield x
        x = mapping[x]


def layers(mapping):
    """Descending images, stopping before the first repeated set."""
    levels = [set(range(len(mapping)))]
    while True:
        image = {mapping[x] for x in levels[-1]}
        if image == levels[-1]:
            return levels
        levels.append(image)


def example(bridge, start):
    cut = pair(bridge)
    f = response(cut, 8)
    levels = layers(f)
    x = int(checked_word(start, 8), 2)
    path = list(trace(f, x, 7))
    readings = "".join(str(cut(z)) for z in path)
    return {
        "bridge": bridge,
        "coupled": bool(bridge.count("1") % 2),
        "image_sizes_until_stable": list(map(len, levels)),
        "serial_image_size": len(set(response(cut, 8, range(8)))),
        "path": [f"{z:08b}" for z in path],
        "cut_answers": readings,
        "steps_to_cycle": next(j for j, z in enumerate(path) if z in levels[-1]),
        "three_readings_over_all_starts": dict(sorted(Counter(
            "".join(str(cut(y)) for y in trace(f, z, 3)) for z in range(256)
        ).items())),
    }


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--bridge", default="0001")
    cli.add_argument("--start", default="10000000")
    args = cli.parse_args()
    try:
        print(json.dumps(example(args.bridge, args.start), indent=2))
    except ValueError as error:
        cli.error(str(error))
