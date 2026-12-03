"""Certify the joint incidence and covariance upper bound for c(n)."""

from decimal import localcontext
from math import isqrt

from verify_c_upper_covariance import (
    C,
    D,
    DOWN,
    DUAL_D,
    NEAREST,
    Q,
    S,
    STAR_HI,
    STAR_LO,
    TAU,
    UP,
    base_weight,
)


BUDGET = Q("1.560942")
HINGE_FLOOR = Q("1.48")
TARGET_GAIN = D(".0225")
CUBICS = ((Q(203, 30), Q(3000, 41209)), (Q(133, 18), Q(1296, 17689)))
LINEAR = ((Q(0), Q(0)), (Q(1), Q(3)), (Q(7, 3), Q(25, 3)),
          (Q(37, 9), Q(155, 9)), (Q(5), Q(203, 9)), (Q(6), Q(266, 9)))
INCIDENCE_ENDPOINTS = tuple(map(Q, (
    "15/4", "4", "9/2", "19/4", "39/8", "79/16", "159/32", "5", "21/4",
    "11/2", "6", "203/30", "133/18", "17/2", "19/2", "21/2",
)))


def square_root_lower(value):
    scale = 10**32
    return Q(isqrt(value.numerator * scale**2 // value.denominator), scale)


def pair_cubic(incidence, coefficient):
    return incidence**2 - incidence + coefficient * incidence**3


def cubic_falling(incidence, coefficient):
    slope = 3 * coefficient * incidence**2 + 2 * incidence - 1
    return Q(S)**2 * slope**2 > 4 * pair_cubic(incidence, coefficient)


def cubic_hinge_upper(lower, upper, coefficient):
    """Bound the maximum by bisecting the derivative of I-s*sqrt(G(I))."""
    assert coefficient * lower**2 * (3 * coefficient * lower**2 + 4 * lower - 6) > 1
    if cubic_falling(lower, coefficient):
        upper = lower
    elif not cubic_falling(upper, coefficient):
        lower = upper
    else:
        for _ in range(60):
            middle = (lower + upper) / 2
            if cubic_falling(middle, coefficient):
                upper = middle
            else:
                lower = middle
    return upper - Q(S) * square_root_lower(pair_cubic(lower, coefficient))


def hinge_upper(lower, upper):
    """Each crossing branch gives a separate upper bound on the hinge."""
    middle = (lower + upper) / 2
    slope, offset = max(LINEAR, key=lambda branch: branch[0] * middle - branch[1])
    bound = max(
        point - Q(S) * square_root_lower(point**2 - point + 2 * (slope * point - offset))
        for point in (lower, upper)
    )
    for threshold, coefficient in CUBICS:
        if lower >= threshold:
            bound = min(bound, cubic_hinge_upper(lower, upper, coefficient))
    return bound


def covariance_weight(x, lower, upper):
    """Minimize the hinge weight on one incidence interval."""
    a, b = x - 1 / Q(S), (HINGE_FLOOR - 1) * x
    if x < 1:
        return D(0)
    lower, upper = lower - HINGE_FLOOR, upper - HINGE_FLOOR
    point = min(upper, max(lower, b / a)) if a > 0 else upper
    penalty = Q(C) * Q(S)**2 * max(0, a * point + b)**2 / (2 * x * point)
    return DOWN.divide(D(penalty.numerator), D(penalty.denominator))


def rectangle_table(a, step):
    """Prepare the weights shared by all incidence intervals."""
    b = a + D(".003")
    rows = []
    for index in range(int(D(6) / step)):
        y = index * step
        right = y + step
        extra = TAU * min(a + y, 14 * y)
        hinge = UP.divide(DUAL_D * right**2, a + right)
        weight = UP.add(base_weight(b + right), hinge)
        exp_lower = NEAREST.next_minus(NEAREST.exp(weight.copy_negate()))
        denominator = UP.subtract(1, exp_lower)
        rows.append((a + y, weight, extra, denominator))
    return rows


def rectangle_gain(rows, penalties, step, start):
    gain = D(0)
    for x, weight, extra, denominator in rows:
        extra = DOWN.add(extra, penalties[x])
        if not extra:
            continue
        total = DOWN.add(weight, extra)
        exp_upper = NEAREST.next_plus(NEAREST.exp(total.copy_negate()))
        numerator = DOWN.subtract(1, exp_upper)
        ratio = DOWN.divide(numerator, denominator)
        lower = max(D(0), NEAREST.next_minus(NEAREST.ln(ratio)))
        gain = DOWN.add(gain, lower)
    return DOWN.add(start, DOWN.multiply(step, gain))


def verify():
    first, last = INCIDENCE_ENDPOINTS[0], INCIDENCE_ENDPOINTS[-1]
    assert hinge_upper(Q(1), Q(3)) < HINGE_FLOOR
    assert hinge_upper(Q(3), first) < HINGE_FLOOR
    assert cubic_falling(last, CUBICS[-1][1])
    assert cubic_hinge_upper(last, last, CUBICS[-1][1]) < HINGE_FLOOR
    low_hinge_gain = Q(C) * (BUDGET - HINGE_FLOOR) + Q(".00518")
    assert low_hinge_gain > Q(TARGET_GAIN)

    assert DUAL_D * (STAR_LO - D(".645"))**2 > TARGET_GAIN
    assert DUAL_D * (D(".906") - STAR_HI)**2 > TARGET_GAIN
    a_values = [D(".645") + index * D(".003") for index in range(87)]
    coarse_step, fine_step = D(".012"), D(".003")
    coarse = [rectangle_table(a, coarse_step) for a in a_values]
    fine = [rectangle_table(a, fine_step) for a in a_values]
    ranks = sorted({row[0] for table in fine for row in table})

    best = D(1)
    for left, right in zip(INCIDENCE_ENDPOINTS, INCIDENCE_ENDPOINTS[1:]):
        limit = hinge_upper(left, right)
        if limit < HINGE_FLOOR:
            continue
        slack = Q(C) * max(0, BUDGET - limit)
        slack_lower = DOWN.divide(D(slack.numerator), D(slack.denominator))
        penalties = {x: covariance_weight(Q(x), left, right) for x in ranks}
        for a, coarse_rows, fine_rows in zip(a_values, coarse, fine):
            drop = DUAL_D * max(0, a - STAR_HI, STAR_LO - a - D(".003"))**2
            start = DOWN.add(DOWN.subtract(slack_lower, 3 * TAU), drop)
            gain = rectangle_gain(coarse_rows, penalties, coarse_step, start)
            if gain <= TARGET_GAIN:
                gain = rectangle_gain(fine_rows, penalties, fine_step, start)
            assert gain > TARGET_GAIN, (left, right, a, gain)
            best = min(best, gain)
    upper = D("9.060686212996") - TARGET_GAIN
    assert upper < D("9.03819")
    print(f"Joint covariance gain >= {best}")
    print(f"Certified upper bound: {upper}")


if __name__ == "__main__":
    with localcontext(NEAREST):
        verify()
