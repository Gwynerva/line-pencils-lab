"""Certify the profile bound using the square of a long-line moment."""

from decimal import localcontext

from verify_c_upper_covariance import C, D, DOWN, DUAL_D, NEAREST, Q, S, STAR_HI, STAR_LO, UP, base_weight
from verify_c_upper_joint_covariance import (
    BUDGET,
    CUBICS,
    INCIDENCE_ENDPOINTS,
    cubic_falling,
    cubic_hinge_upper,
    hinge_upper,
)


CUTOFF_TESTS = ((Q("1.45"), Q(".7")), (Q(1), Q(".7")), (Q(1), Q(0)))
HINGE_FLOOR = Q("1.466")
CUT = 15
TAIL_PRICE = D(".01537")
TARGET_GAIN = D(".0263")
A_STEP = D(".002")


def decimal_bound(value, context):
    return context.divide(D(value.numerator), D(value.denominator))


def rectangle_table(a, step):
    """Use the upper base weight and the lower thinning weight in each rectangle."""
    right_a = a + A_STEP
    rows = []
    for index in range(int(D(6) / step)):
        y = index * step
        right = y + step
        extra = TAIL_PRICE * min(a + y, CUT * y)
        hinge = UP.divide(DUAL_D * right**2, a + right)
        weight = UP.add(base_weight(right_a + right), hinge)
        exp_lower = NEAREST.next_minus(NEAREST.exp(weight.copy_negate()))
        denominator = UP.subtract(1, exp_lower)
        rows.append((a + y, weight, extra, denominator))
    return rows


def square_factor(cutoff, lower, hinge_floor=HINGE_FLOOR):
    threshold = max(cutoff, (lower - hinge_floor) / (Q(S) * (lower - 1)))
    return 1 - 1 / threshold**2


def tail_weights(x, lower, upper, cutoff, anchor, hinge_floor=HINGE_FLOOR):
    """Minimize each nonnegative tail weight over a fixed incidence interval."""
    if x < cutoff:
        return D(0)
    first = x - 1 / Q(S)
    second = (hinge_floor - 1) * x
    lower_y, upper_y = lower - hinge_floor, upper - hinge_floor
    if first:
        point = min(upper_y, max(lower_y, second / abs(first)))
    else:
        point = upper_y
    pair_weight = Q(C) * Q(S)**2 * max(0, first * point + second)**2 / (2 * x * point)
    square_weight = Q(C) * Q(S)**2 * square_factor(cutoff, lower, hinge_floor) * anchor * max(0, first + second / upper_y)
    return decimal_bound(pair_weight + square_weight, DOWN)


def rectangle_gain(rows, penalties, step, start):
    gain = D(0)
    for x, weight, base_extra, denominator in rows:
        extra = DOWN.add(base_extra, penalties[x])
        if not extra:
            continue
        total = DOWN.add(weight, extra)
        exp_upper = NEAREST.next_plus(NEAREST.exp(total.copy_negate()))
        numerator = DOWN.subtract(1, exp_upper)
        ratio = DOWN.divide(numerator, denominator)
        lower = max(D(0), NEAREST.next_minus(NEAREST.ln(ratio)))
        gain = DOWN.add(gain, lower)
    return DOWN.add(start, DOWN.multiply(step, gain))


def best_gain(rows, step, start, tests, lower, upper):
    best = D(-1)
    for cutoff, anchor, cost, penalties in tests:
        for x, *_ in rows:
            if x not in penalties:
                penalties[x] = tail_weights(Q(x), lower, upper, cutoff, anchor)
        gain = rectangle_gain(rows, penalties, step, DOWN.subtract(start, cost))
        best = max(best, gain)
        if best > TARGET_GAIN:
            break
    return best


def verify():
    endpoints = (Q(7, 2), *INCIDENCE_ENDPOINTS, Q(11))
    first, last = endpoints[0], endpoints[-1]
    assert hinge_upper(Q(1), Q(3)) < HINGE_FLOOR
    assert hinge_upper(Q(3), first) < HINGE_FLOOR
    assert cubic_falling(last, CUBICS[-1][1])
    assert cubic_hinge_upper(last, last, CUBICS[-1][1]) < HINGE_FLOOR
    assert Q(TAIL_PRICE) <= 2 * Q(DUAL_D) / CUT**2
    assert Q(C) * (BUDGET - HINGE_FLOOR) + Q(".00518") > Q(TARGET_GAIN)

    start_a, end_a = D(".637"), D(".909")
    assert DUAL_D * (STAR_LO - start_a)**2 > TARGET_GAIN
    assert DUAL_D * (end_a - STAR_HI)**2 > TARGET_GAIN
    a_values = [start_a + index * A_STEP for index in range(int((end_a - start_a) / A_STEP))]
    coarse_step, fine_step = D(".008"), D(".001")
    coarse = [rectangle_table(a, coarse_step) for a in a_values]
    fine = {}
    best = D(1)
    for left, right in zip(endpoints, endpoints[1:]):
        limit = hinge_upper(left, right)
        if limit < HINGE_FLOOR:
            continue
        slack = decimal_bound(Q(C) * max(0, BUDGET - limit), DOWN)
        tests = [
            (
                cutoff,
                anchor,
                decimal_bound(
                    Q(C) * Q(S)**2 * square_factor(cutoff, left) * anchor**2 / (2 * (left - HINGE_FLOOR)),
                    UP,
                ),
                {},
            )
            for cutoff, anchor in CUTOFF_TESTS
        ]
        for a, coarse_rows in zip(a_values, coarse):
            drop = DUAL_D * max(0, a - STAR_HI, STAR_LO - a - A_STEP)**2
            start = DOWN.add(DOWN.subtract(slack, 3 * TAIL_PRICE), drop)
            gain = best_gain(coarse_rows, coarse_step, start, tests, left, right)
            if gain <= TARGET_GAIN:
                if a not in fine:
                    fine[a] = rectangle_table(a, fine_step)
                gain = best_gain(fine[a], fine_step, start, tests, left, right)
            assert gain > TARGET_GAIN, (left, right, a, gain)
            best = min(best, gain)
    upper = D("9.060686212996") - TARGET_GAIN
    assert upper < D("9.03439")
    print(f"Variance-tail gain >= {best}")
    print(f"Certified upper bound: {upper}")


if __name__ == "__main__":
    with localcontext(NEAREST):
        verify()
