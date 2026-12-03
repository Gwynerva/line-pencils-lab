r"""Verify the covariance improvement to the upper bound for log c(n)/sqrt(n).

Run from the repository root:
    & .\2026-11-28\.c-work\research-cpu.ps1 { python .\2026-11-30\verify_c_upper_covariance.py }

Inputs proved in 2026-11-28/unexpected-math-research-2026-11-28.md:
  * The unmodified dual objective is < 9.060686212996 and falls by at
    least d times the squared distance to [.763,.766] at parameter a.
  * The hinge B_s at s=.666 is < 1.560942, and the two-scale correction
    alone saves .00518 uniformly, counting the same concavity drop.

With B_s >= b0, put g_I(x)=max(0,(I-1)x-(I-b0)/s) for x >= 1, else 0.
The covariance test q=g_I/x gives variance at least integral(g_I**2/x).
The unused hinge budget pays the additional dual weight
    R(x) = min_{3.9 <= I <= 10.1} c*s**2*g_I(x)**2 / (2*x*(I-b0)).
Rational calculations verify this range of I and each minimum in R.
Monotone lower rectangles certify the net gain, using directed Decimal
arithmetic. Decimal exp and ln are correctly rounded to nearest, so a
next representable value supplies the matching one-sided bound.
"""

from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction


D = Decimal
Q = Fraction
NEAREST = Context(prec=42)
DOWN = Context(prec=42, rounding=ROUND_FLOOR)
UP = Context(prec=42, rounding=ROUND_CEILING)

STEP = D(".001")
V, C, DUAL_D, E, S, TAU, B0 = map(
    D, (".0823", ".2375", "1.73", ".485", ".666", ".0175", "1.49")
)
STAR_LO, STAR_HI = D(".763"), D(".766")
I_LO, I_HI = Q("3.9"), Q("10.1")
GAIN = D(".021305")


def check_incidence_range():
    # For I <= 1 the hinge is <= 1. On [1,3] and [3,3.9],
    # I-s*sqrt(P(I)) is convex with P=I**2-I+2*(I-3)_+.
    for incidence in (Q(3), I_LO):
        pairs = incidence**2 - incidence + 2 * max(Q(0), incidence - 3)
        assert Q(S) ** 2 * pairs > (incidence - Q(B0)) ** 2

    # For I >= 10.1, use the archived cubic crossing branch. At I_HI
    # the corresponding upper bound on the hinge is below b0 and falls.
    # The radical sqrt(G) is convex there and thereafter.
    cubic = Q(1296, 17689)
    incidence = I_HI
    pairs = cubic * incidence**3 + incidence**2 - incidence
    slope = 3 * cubic * incidence**2 + 2 * incidence - 1
    assert Q(S) ** 2 * pairs > (incidence - Q(B0)) ** 2
    assert Q(S) ** 2 * slope**2 > 4 * pairs
    assert cubic * incidence**2 * (3 * cubic * incidence**2 + 4 * incidence - 6) > 1


def covariance_weight(index):
    x = Q(index, 1000)
    if x < 1:
        return D(0)
    lower, upper = I_LO - Q(B0), I_HI - Q(B0)
    a, b = x - 1 / Q(S), (Q(B0) - 1) * x
    if min(a * lower + b, a * upper + b) <= 0:
        return D(0)
    y = min(upper, max(lower, b / abs(a))) if a else upper
    value = Q(C) * Q(S) ** 2 * (a * y + b) ** 2 / (2 * x * y)
    return DOWN.divide(D(value.numerator), D(value.denominator))


def base_weight(x):
    # Every argument here is > E. The tangent and hinge are exact decimals
    # at these grid values (all products have fewer than 42 digits).
    return V * (E**4 + 4 * E**3 * (x - E)) + C * max(0, x - S)


def gain_lower(weight_upper, extra_lower):
    if not extra_lower:
        return D(0)
    total_lower = DOWN.add(weight_upper, extra_lower)
    exp_total_upper = NEAREST.next_plus(NEAREST.exp(total_lower.copy_negate()))
    exp_weight_lower = NEAREST.next_minus(NEAREST.exp(weight_upper.copy_negate()))
    numerator = DOWN.subtract(1, exp_total_upper)
    denominator = UP.subtract(1, exp_weight_lower)
    ratio = DOWN.divide(numerator, denominator)
    return max(D(0), NEAREST.next_minus(NEAREST.ln(ratio)))


def covariance_only(a, penalties):
    result = D(0)
    for index in range(1000, 7000):
        x_right = (index + 1) * STEP
        hinge_upper = UP.divide(DUAL_D * (x_right - a) ** 2, x_right)
        upper_weight = UP.add(base_weight(x_right), hinge_upper)
        result = DOWN.add(result, gain_lower(upper_weight, penalties[index]))
    return DOWN.multiply(result, STEP)


def combined_gain(a_index, penalties):
    a, b = a_index * STEP, (a_index + 2) * STEP
    result = D(0)
    for index in range(6000):
        left, right = index * STEP, (index + 1) * STEP
        hinge_upper = UP.divide(DUAL_D * right**2, a + right)
        upper_weight = UP.add(base_weight(b + right), hinge_upper)
        extra_lower = DOWN.add(TAU * min(a + left, 14 * left), penalties[a_index + index])
        result = DOWN.add(result, gain_lower(upper_weight, extra_lower))
    drop = DUAL_D * max(0, STAR_LO - b, a - STAR_HI) ** 2
    return DOWN.add(DOWN.subtract(DOWN.multiply(result, STEP), 3 * TAU), drop)


def main():
    check_incidence_range()
    penalties = [covariance_weight(index) for index in range(7000)]
    bounds = {
        "B_s < 1.49": C * (D("1.560942") - B0) + D(".00518"),
        "a <= .650": DUAL_D * (STAR_LO - D(".650")) ** 2,
        ".650 <= a <= .655": DOWN.add(
            covariance_only(D(".650"), penalties), DUAL_D * (STAR_LO - D(".655")) ** 2
        ),
        ".655 <= a <= .825": min(combined_gain(index, penalties) for index in range(655, 825, 2)),
        ".825 <= a": DOWN.add(
            covariance_only(D(".825"), penalties), DUAL_D * (D(".825") - STAR_HI) ** 2
        ),
    }
    for interval, bound in bounds.items():
        assert bound > GAIN, (interval, bound)
        print(f"{interval}: gain >= {bound}")
    certified_upper = D("9.060686212996") - GAIN
    assert certified_upper < D("9.03939")
    print(f"Certified upper bound: {certified_upper}")


if __name__ == "__main__":
    with localcontext(NEAREST):
        main()
