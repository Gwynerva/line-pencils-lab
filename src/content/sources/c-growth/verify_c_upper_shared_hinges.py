"""Certify the c bound using the overlap of the two hinge thresholds."""

from decimal import localcontext

from verify_c_upper_covariance import C, D, DOWN, DUAL_D, NEAREST, Q, S, STAR_HI, STAR_LO, UP, base_weight, gain_lower
from verify_c_upper_joint_covariance import BUDGET, CUBICS, INCIDENCE_ENDPOINTS, cubic_falling, cubic_hinge_upper, hinge_upper
from verify_c_upper_variance_tail import A_STEP, CUTOFF_TESTS, TAIL_PRICE, decimal_bound, rectangle_gain, rectangle_table, square_factor, tail_weights


HINGE_FLOOR = Q("1.45")
TARGET_GAIN = D(".0293")
MIXES = tuple(map(Q, (1, "4/5", "3/5", "2/5", "1/5", 0)))
MIDDLE_STEP = D(".001")
TESTS = (*CUTOFF_TESTS, (Q("1.55"), Q(".7")), (Q("1.35"), Q(".7")))


def middle_gain(a, mix):
    """Gain of the additional weight on x in (s,a), disjoint from tail rows."""
    lower_coefficient = decimal_bound((1 - mix) * Q(C) * Q(S) / Q(a + A_STEP), DOWN)
    bins = max(0, int((a - S) / MIDDLE_STEP))
    gain = D(0)
    for index in range(1, bins + 1):
        right = S + index * MIDDLE_STEP
        weight = DOWN.multiply(lower_coefficient, a - right)
        gain = DOWN.add(gain, gain_lower(base_weight(right), weight))
    return DOWN.multiply(MIDDLE_STEP, gain)


def verify():
    assert Q(TAIL_PRICE) <= 2 * Q(DUAL_D) / 15**2
    assert Q(C) * (BUDGET - HINGE_FLOOR) + Q(".00518") > Q(TARGET_GAIN)
    ends = (Q(7, 2), *INCIDENCE_ENDPOINTS, Q(11))
    first, last = ends[0], ends[-1]
    assert hinge_upper(Q(1), Q(3)) < HINGE_FLOOR
    assert hinge_upper(Q(3), first) < HINGE_FLOOR
    assert cubic_falling(last, CUBICS[-1][1])
    assert cubic_hinge_upper(last, last, CUBICS[-1][1]) < HINGE_FLOOR

    start_a, end_a = D(".631"), D(".911")
    assert DUAL_D * (STAR_LO - start_a)**2 > TARGET_GAIN
    assert DUAL_D * (end_a - STAR_HI)**2 > TARGET_GAIN
    a_values = [start_a + index * A_STEP for index in range(int((end_a - start_a) / A_STEP))]
    steps = (D(".008"), D(".001"))
    tables = {}
    middle = {(a, mix): middle_gain(a, mix) for a in a_values for mix in MIXES}
    best = D(1)
    mixed_cells = 0
    for lo, hi in zip(ends, ends[1:]):
        cross_cap = hinge_upper(lo, hi)
        if cross_cap < HINGE_FLOOR:
            continue
        tests = []
        for cutoff, anchor in TESTS:
            cost = Q(S)**2 * square_factor(cutoff, lo, HINGE_FLOOR) * anchor**2 / (2 * (lo - HINGE_FLOOR))
            for mix in MIXES:
                tests.append((cutoff, anchor, mix, mix * (cross_cap + cost), {}))
        # Try the pure crossing certificate first, before testing overlap.
        tests.sort(key=lambda item: -item[2])
        for a in a_values:
            rho = min(Q(1), Q(S) / Q(a + A_STEP))
            anchor_cap = rho + (1 - rho) * hi
            if anchor_cap < HINGE_FLOOR:
                continue
            drop = DUAL_D * max(0, a - STAR_HI, STAR_LO - a - A_STEP)**2
            start = DOWN.subtract(drop, 3 * TAIL_PRICE)
            gain = D(0)
            winning_mix = Q(1)
            for step in steps:
                key = (a, step)
                if key not in tables:
                    tables[key] = rectangle_table(a, step)
                rows = tables[key]
                for cutoff, anchor, mix, cross_price, penalties in tests:
                    total_price = cross_price + (1 - mix) * anchor_cap
                    savings = decimal_bound(Q(C) * (BUDGET - total_price), DOWN)
                    base = DOWN.add(DOWN.add(savings, start), middle[a, mix])
                    for x, *_ in rows:
                        if x not in penalties:
                            tail = tail_weights(Q(x), lo, hi, cutoff, anchor, HINGE_FLOOR) if mix else D(0)
                            penalties[x] = DOWN.multiply(decimal_bound(mix, DOWN), tail)
                    gain = max(gain, rectangle_gain(rows, penalties, step, base))
                    if gain > TARGET_GAIN:
                        winning_mix = mix
                        break
                if gain > TARGET_GAIN:
                    break
            assert gain > TARGET_GAIN, (lo, hi, a, gain)
            mixed_cells += winning_mix < 1
            best = min(best, gain)
        print(f"Finished {lo} <= I <= {hi}. Gain >= {best}", flush=True)
    upper = D("9.060686212996") - TARGET_GAIN
    assert mixed_cells
    print(f"Used the hinge overlap in {mixed_cells} cells")
    print(f"Certified upper bound: {upper}")


if __name__ == "__main__":
    with localcontext(NEAREST):
        verify()
