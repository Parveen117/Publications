"""Fixed two-copy decision. Each input is a count of pairs, including ++."""
import argparse

PAIRS = 6144
BUDGET = 2
MINUS_MIN = 17
MISMATCH_MAX = 2


def decide(pp, pm, mp, mm, max_errors):
    counts = (pp, pm, mp, mm)
    if any(type(n) is not int or n < 0 for n in counts) or sum(counts) != PAIRS:
        raise ValueError("require exactly 6144 complete pair outcomes")
    if type(max_errors) is not int or not 0 <= max_errors <= BUDGET:
        raise ValueError("the established error bound must be at most two relabeled pairs")
    if mm >= MINUS_MIN and pm+mp <= MISMATCH_MAX:
        return "reject separable independent-pair null"
    return "reject specified identical pure-packet prediction"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("pp", "pm", "mp", "mm", "max_errors"):
        parser.add_argument(key, type=int)
    try:
        print("Conditional on H264 assumptions and an independently justified error budget")
        print(decide(**vars(parser.parse_args())))
    except ValueError as exc:
        parser.error(str(exc))
