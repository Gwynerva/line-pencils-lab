"""Rational energy bound for the synchronized triangular mask in d=3."""

from fractions import Fraction
from math import gcd, isqrt


def main(height=64):
    total = Fraction(2, 3)
    for a in range(1, height + 1):
        for b in range(1, height + 1):
            if gcd(a, b) != 1:
                continue
            high, low = max(a, b), min(a, b)
            coordinate = (Fraction(high) - Fraction(low, 3)) / high**2
            total += coordinate**2 * (Fraction(1, 3*high) + Fraction(1, 3*(high+low)))
    scale = 10**30
    square_root_lower = Fraction(isqrt(2*scale**2), scale)
    square_root_upper = square_root_lower + Fraction(1, scale)
    lower = square_root_lower * total
    upper = square_root_upper * (total + Fraction(4, 3*height))
    assert lower > Fraction("1.65712892934")
    assert upper < Fraction("1.68659171190")
    print("full triangular host energy in (1.65712892934, 1.68659171190): PASS")


if __name__ == "__main__":
    main()
