# /// script
# requires-python = "==3.15.*"
# dependencies = []
# ///

"""Check the six-coin counterexample to Berlanga, Gasarch and Tian, Conjecture 1.2."""

from fractions import Fraction
from itertools import product
from math import prod


def distribution(p: Fraction) -> list[int]:
    """Count weighted sequences by number of heads, with denominator p.denominator**6."""
    heads = p.numerator
    weights = (p.denominator - heads, heads)
    counts = [0] * 7
    for sequence in product((0, 1), repeat=6):
        counts[sum(sequence)] += prod(weights[face] for face in sequence)
    if sum(counts) != p.denominator**6:
        raise ArithmeticError("The probabilities do not sum to one.")
    return counts


def probability_range(p: Fraction) -> Fraction:
    counts = distribution(p)
    total = sum(counts)
    span = Fraction(max(counts) - min(counts), total)
    print(f"p = {p}: {counts} / {total}, range = {span}")
    return span


def main() -> None:
    fair = probability_range(Fraction(1, 2))
    biased = probability_range(Fraction(4, 7))
    if (fair, biased) != (Fraction(19, 64), Fraction(4833, 16807)):
        raise ArithmeticError("The computed ranges differ from the paper.")
    if biased >= fair:
        raise ArithmeticError("The biased coins do not improve the range.")
    print(f"Verified: {biased} < {fair}. Difference: {fair - biased}.")


if __name__ == "__main__":
    main()
