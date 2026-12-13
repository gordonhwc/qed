# /// script
# requires-python = "==3.15.*"
# dependencies = []
# ///

"""Reproduce the sign table for Morrison and Swinarski, Conjecture-Problem 7.2.2(1).

All bounds use rational arithmetic. The derivation of the minimum coefficient
and the role of the reduced denominator are given in proof.pdf.
"""

from fractions import Fraction
from math import factorial, floor

K = 90_662
SCALE = 10**10


def arctan_sum(q: int, terms: int) -> Fraction:
    """First terms of the alternating series for arctan(1/q)."""
    return sum(
        Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1)) for j in range(terms)
    )


def pi_bounds() -> tuple[Fraction, Fraction]:
    # In Machin's identity the second arctangent has a negative sign.
    lower = 16 * arctan_sum(5, 12) - 4 * arctan_sum(239, 13)
    upper = 16 * arctan_sum(5, 13) - 4 * arctan_sum(239, 12)
    a = Fraction("3.14159265358979")
    b = Fraction("3.14159265358980")
    if not a < lower < upper < b:
        raise ArithmeticError("Failed to enclose pi.")
    return a, b


def cosine_sum(t: Fraction, n: int) -> Fraction:
    """Taylor polynomial C_n(t) of degree 2n."""
    return sum((-1) ** j * t ** (2 * j) / factorial(2 * j) for j in range(n + 1))


def scaled_cosine(x: Fraction, pi: tuple[Fraction, Fraction]) -> int:
    """Certify floor(10**10 * cos(pi*x)) using monotonicity and alternating sums."""
    if not 0 < x < Fraction(1, 2):
        raise ValueError("Expected 0 < x < 1/2.")
    lower = cosine_sum(pi[1] * x, 9)
    upper = cosine_sum(pi[0] * x, 10)
    value = floor(SCALE * lower)
    if not value <= SCALE * lower <= SCALE * upper < value + 1:
        raise ArithmeticError(f"Cosine bounds too wide at x = {x}.")
    return value


def sign_test(u: Fraction, rho: Fraction) -> Fraction:
    """D has the sign of the smallest coefficient when 1/3 < m/k < 1/2."""
    return 3 * u - (1 - 4 * u**2) * rho


def row(m: int, pi: tuple[Fraction, Fraction]) -> tuple[int, int, int]:
    """Return A, B and the lower integer endpoint for 10**8 D in the paper."""
    x = Fraction(m, K)  # Automatically reduced to p/b.
    if not Fraction(1, 3) < x < Fraction(1, 2):
        raise ValueError("This sign test is for 1/3 < m/k < 1/2.")

    a = scaled_cosine(x, pi)
    if x.numerator % 2 and x.denominator % 2:
        b = SCALE  # rho = 1 exactly.
    else:
        b = scaled_cosine(Fraction(1, x.denominator), pi)

    u_min, u_max = Fraction(a, SCALE), Fraction(a + 1, SCALE)
    r_min, r_max = Fraction(b, SCALE), min(Fraction(1), Fraction(b + 1, SCALE))
    # D increases with u and decreases with rho on this domain.
    lower = 10**8 * sign_test(u_min, r_max)
    upper = 10**8 * sign_test(u_max, r_min)
    left = floor(lower)
    if not left < lower <= upper < left + 1:
        raise ArithmeticError(f"Failed to bound the sign at m = {m}.")
    if m == 38_039 and not Fraction("-19.56") < lower <= upper < Fraction("-19.49"):
        raise ArithmeticError("The sharper middle-row bounds failed.")
    return a, b, left


def main() -> None:
    pi = pi_bounds()
    expected = {
        38_038: (2_500_335_121, 10_000_000_000, 16_756),
        38_039: (2_499_999_608, 9_999_999_993, -20),
        38_040: (2_499_664_093, 9_997_586_872, 1_305),
    }
    feasibility = {}
    for m, entry in expected.items():
        a, b, left = row(m, pi)
        if (a, b, left) != entry:
            raise ArithmeticError(f"Table mismatch at m = {m}.")
        feasibility[m] = left >= 0
        print(f"m = {m}, m/k = {Fraction(m, K)}, A = {a}, B = {b}")
        print(f"  {left} < 10^8 D < {left + 1}  |  feasible: {feasibility[m]}")

    if feasibility != {38_038: True, 38_039: False, 38_040: True}:
        raise ArithmeticError("The three swaps do not exhibit the claimed gap.")
    if 4 * 38_039 < K:
        raise ArithmeticError("The missing index is below the conjectured interval.")
    if (2 * 26_311 + 1) * 38_039 % (2 * K) != K - 1:
        raise ArithmeticError("The stated face does not attain the minimum.")
    print("Verified: swap 38039 is infeasible between two feasible swaps.")


if __name__ == "__main__":
    main()
