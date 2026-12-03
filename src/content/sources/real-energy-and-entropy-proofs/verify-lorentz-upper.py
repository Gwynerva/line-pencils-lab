"""Certify an improved entropy bound by retaining the Lorentz tail factor."""

import argparse
import sys
from decimal import localcontext
from math import ceil, isqrt
from pathlib import Path

import numpy as np


from verify_c_upper_covariance import C, D, DOWN, DUAL_D, NEAREST, Q, S, STAR_HI, STAR_LO, UP, base_weight, gain_lower
from verify_c_upper_joint_covariance import BUDGET, CUBICS, INCIDENCE_ENDPOINTS, LINEAR, cubic_falling, cubic_hinge_upper
from verify_c_upper_shared_hinges import HINGE_FLOOR, MIXES, TESTS, middle_gain
from verify_c_upper_variance_tail import A_STEP, TAIL_PRICE, decimal_bound, rectangle_gain, rectangle_table, square_factor


def square_root_lower(value):
    scale = 10**23
    return Q(isqrt(value.numerator * scale**2 // value.denominator), scale)


def lorentz_tail(x, lower, upper, anchor_squared):
    if x < 1:
        return D(0)
    first = x - 1 / Q(S)
    anchor_term = square_root_lower(anchor_squared * (1 - 1 / x**2))
    second = (HINGE_FLOOR - 1 + anchor_term) * x
    lower_y, upper_y = lower - HINGE_FLOOR, upper - HINGE_FLOOR
    point = min(upper_y, max(lower_y, second / abs(first))) if first else upper_y
    pair = Q(C) * Q(S)**2 * max(0, first * point + second)**2 / (2 * x * point)
    return decimal_bound(pair, DOWN)


def hinge_cap(lower, upper, details=False):
    estimates = []
    for slope, offset in LINEAR:
        left, right = (point**2 - point + 2 * (slope * point - offset) for point in (lower, upper))
        if left < 0 or right < 0:
            continue
        estimates.append((max(lower - Q(S) * square_root_lower(left),
                              upper - Q(S) * square_root_lower(right)),
                          ("linear", slope, offset)))
    for threshold, coefficient in CUBICS:
        if lower >= threshold:
            estimates.append((cubic_hinge_upper(lower, upper, coefficient),
                              ("cubic", coefficient)))
    best = min(estimates)
    return best if details else best[0]


def clip_weight(x, upper, clip):
    if clip is None:
        return Q(0)
    method, shape, coefficient, cutoff = clip
    if x < cutoff:
        return Q(0)
    y = upper - HINGE_FLOOR
    if method == "curve":
        z = 1 + y / (Q(S) * x)
        left = int(z)
        if left >= len(shape) - 1:
            return Q(0)
        phase = z - left
        gain = x * ((1 - phase) * shape[left] + phase * shape[left + 1])
    else:
        charge = max(0, (shape - 1) * x - y / Q(S))
        gain = charge**2 / x
    return Q(C) * Q(S)**2 * coefficient * gain / (2 * y)


def choose_clip(lower, upper, crossing):
    if crossing[0] == "linear":
        _, slope, offset = crossing
        def loss(degree):
            return 2 * offset - degree * (degree - 1) - 2 * slope * degree
    else:
        _, coefficient = crossing
        def loss(degree):
            return 2 * coefficient * lower**3 - degree * (degree - 1) - 3 * coefficient * lower**2 * degree

    curve = (Q(0), *(max(0, loss(j)) / Q(j) for j in range(1, ceil(lower) + 2)))
    assert curve[-1] == 0
    candidates = [("curve", curve, Q(1), Q(S))]
    for level in range(8, int(4 * lower) + 1):
        m = Q(level, 4)
        cauchy = min(loss(j) / (m - j)**2 for j in range(ceil(m)))
        if cauchy > 0:
            first_cutoff = max(Q("1.05"), (lower - HINGE_FLOOR) / (Q(S) * (m - 1)))
            for step in range(5):
                cutoff = first_cutoff + Q(step, 20)
                candidates.append(("cauchy", m, cauchy * (1 - 1 / cutoff**2), cutoff))
    sample = [Q(i, 20) for i in range(20, 121)]
    weights = np.exp(-2 * np.array(list(map(float, sample))))
    return max(candidates, key=lambda clip: np.dot(weights, [float(clip_weight(x, upper, clip)) for x in sample]))


def rank_tests(tests, rows, step, start, anchor_cap, middle_values, lower, upper, clipped_values):
    """Use float only to try the most promising exact certificate first."""
    x = np.array([float(row[0]) for row in rows])
    weight = np.array([float(row[1] + row[2]) for row in rows])
    base = np.array([float(row[3]) for row in rows])
    mask = x >= 1
    kappa = np.sqrt(np.maximum(0, 1 - 1 / x**2))
    floor = float(HINGE_FLOOR)
    s = float(S)
    low, high = float(lower) - floor, float(upper) - floor
    first = x - 1 / s
    clipped = np.array([float(clipped_values[row[0]]) for row in rows])
    tails = {}
    scores = []
    for anchor_squared, mix, cross_price, _ in tests:
        if anchor_squared not in tails:
            second = (floor - 1 + np.sqrt(float(anchor_squared)) * kappa) * x
            y = np.clip(np.divide(second, np.abs(first), out=np.full_like(first, np.inf), where=first != 0), low, high)
            tails[anchor_squared] = (mask * float(C) * s**2 * np.maximum(0, first * y + second)**2 / (2 * x * y)
                                     + clipped)
        penalty = weight + float(mix) * tails[anchor_squared]
        save = float(start + middle_values[mix]) + float(C * D(BUDGET.numerator) / D(BUDGET.denominator))
        save -= float(C) * float(cross_price + (1 - mix) * anchor_cap)
        score = save + float(step) * np.maximum(0, np.log(-np.expm1(-penalty) / base)).sum()
        scores.append(score)
    order = np.argsort(scores)[::-1]
    return [tests[index] for index in order], scores[order[0]]


def adaptive_rectangle_table(a, b, step):
    rows = []
    for index in range(int(D(6) / step)):
        y = index * step
        right = y + step
        extra = TAIL_PRICE * min(a + y, 15 * y)
        hinge = UP.divide(DUAL_D * right**2, a + right)
        weight = UP.add(base_weight(b + right), hinge)
        exp_lower = NEAREST.next_minus(NEAREST.exp(weight.copy_negate()))
        rows.append((a + y, weight, extra, UP.subtract(1, exp_lower)))
    return rows


def adaptive_middle_gain(a, b, mix):
    step = D(".001")
    coefficient = decimal_bound((1 - mix) * Q(C) * Q(S) / Q(b), DOWN)
    gain = D(0)
    for index in range(1, max(0, int((a - S) / step)) + 1):
        right = S + index * step
        weight = DOWN.multiply(coefficient, a - right)
        gain = DOWN.add(gain, gain_lower(base_weight(right), weight))
    return DOWN.multiply(step, gain)


def verify(target, extra_anchors, use_clipped, max_depth, adaptive_a):
    assert Q(TAIL_PRICE) <= 2 * Q(DUAL_D) / 15**2
    assert Q(C) * (BUDGET - HINGE_FLOOR) + Q(".00518") > Q(target)
    ends = (Q(13, 4), Q(27, 8), Q(7, 2), *INCIDENCE_ENDPOINTS, Q(11))
    assert hinge_cap(Q(1), Q(3)) < HINGE_FLOOR
    assert hinge_cap(Q(3), ends[0]) < HINGE_FLOOR
    assert cubic_falling(ends[-1], CUBICS[-1][1])
    assert cubic_hinge_upper(ends[-1], ends[-1], CUBICS[-1][1]) < HINGE_FLOOR

    start_a, end_a = D(".610"), D(".935")
    assert DUAL_D * (STAR_LO - start_a)**2 > target
    assert DUAL_D * (end_a - STAR_HI)**2 > target
    first_a_step = D(".01") if adaptive_a else A_STEP
    a_values = [start_a + index * first_a_step
                for index in range(ceil((end_a - start_a) / first_a_step))]
    a_boxes = [(a, min(a + first_a_step, end_a)) for a in a_values]
    steps = (D(".008"), D(".001"))
    tables = {}
    middle = {}
    def certify_interval(lo, hi):
        cross_cap, branch = hinge_cap(lo, hi, details=True)
        if cross_cap < HINGE_FLOOR:
            return D(1), None
        clip = choose_clip(lo, hi, branch) if use_clipped else None
        clipped_values = {}
        interval_minimum = D(1)
        tests = []
        anchors = [square_factor(cutoff, lo, HINGE_FLOOR) * anchor**2 for cutoff, anchor in TESTS]
        anchors.extend(anchor**2 for anchor in extra_anchors)
        for anchor_squared in dict.fromkeys(anchors):
            cost = Q(S)**2 * anchor_squared / (2 * (lo - HINGE_FLOOR))
            for mix in MIXES:
                tests.append((anchor_squared, mix, mix * (cross_cap + cost), {}))
        tests.sort(key=lambda item: -item[1])
        pending_a = list(reversed(a_boxes))
        while pending_a:
            a, b = pending_a.pop()
            rho = min(Q(1), Q(S) / Q(b))
            anchor_cap = rho + (1 - rho) * hi
            if anchor_cap < HINGE_FLOOR:
                continue
            drop = DUAL_D * max(0, a - STAR_HI, STAR_LO - b)**2
            if drop > target:
                interval_minimum = min(interval_minimum, drop)
                continue
            start = DOWN.subtract(drop, 3 * TAIL_PRICE)
            gain = D(0)
            key_middle = (a, b)
            if key_middle not in middle:
                middle[key_middle] = {mix: (adaptive_middle_gain(a, b, mix) if adaptive_a else middle_gain(a, mix))
                                      for mix in MIXES}
            middle_values = middle[key_middle]
            for step in steps:
                key = (a, b, step)
                if key not in tables:
                    tables[key] = adaptive_rectangle_table(a, b, step) if adaptive_a else rectangle_table(a, step)
                rows = tables[key]
                for x, *_ in rows:
                    if x not in clipped_values:
                        clipped_values[x] = clip_weight(Q(x), hi, clip)
                ranked, forecast = rank_tests(tests, rows, step, start, anchor_cap,
                                              middle_values, lo, hi, clipped_values)
                # Skipped attempts force subdivision, never acceptance of a cell.
                if forecast < float(target) - 1e-10:
                    continue
                for anchor_squared, mix, cross_price, penalties in ranked[:5]:
                    total_price = cross_price + (1 - mix) * anchor_cap
                    savings = decimal_bound(Q(C) * (BUDGET - total_price), DOWN)
                    base = DOWN.add(DOWN.add(savings, start), middle_values[mix])
                    for x, *_ in rows:
                        if x not in penalties:
                            correction = clipped_values[x]
                            tail = (DOWN.add(lorentz_tail(Q(x), lo, hi, anchor_squared),
                                             decimal_bound(correction, DOWN)) if mix else D(0))
                            penalties[x] = DOWN.multiply(decimal_bound(mix, DOWN), tail)
                    gain = max(gain, rectangle_gain(rows, penalties, step, base))
                    if gain > target:
                        break
                if gain > target:
                    break
            if gain <= target:
                if adaptive_a and b - a > D(".001"):
                    midpoint = (a + b) / 2
                    pending_a.extend(((midpoint, b), (a, midpoint)))
                    continue
                return gain, a
            interval_minimum = min(interval_minimum, gain)
        return interval_minimum, None

    minimum = D(1)
    pending = [(lo, hi, 0) for lo, hi in reversed(list(zip(ends, ends[1:])))]
    while pending:
        lo, hi, depth = pending.pop()
        gain, failed_a = certify_interval(lo, hi)
        if failed_a is not None:
            assert depth < max_depth, (lo, hi, failed_a, gain)
            midpoint = (lo + hi) / 2
            pending.extend(((midpoint, hi, depth + 1), (lo, midpoint, depth + 1)))
            print(f"Refining {lo} <= I <= {hi} at a={failed_a}, gain {gain}", flush=True)
            continue
        minimum = min(minimum, gain)
        print(f"Finished {lo} <= I <= {hi}. Gain >= {minimum}", flush=True)
    print(f"Certified upper bound: {D('9.060686212996') - target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gain", type=D, default=D(".035"))
    parser.add_argument("--hinge", type=Q, default=Q("1.4345"))
    parser.add_argument("--extra-anchors", type=Q, nargs="*",
                        default=tuple(map(Q, (".2", ".35", ".5", ".6", ".8", "1.0", "1.2"))))
    parser.add_argument("--clipped", action="store_true", help="include clipped load distribution certificates")
    parser.add_argument("--max-depth", type=int, default=2, help="maximum adaptive incidence bisections")
    parser.add_argument("--adaptive-a", action="store_true", help="certify broad anchor cells before bisecting")
    args = parser.parse_args()
    HINGE_FLOOR = args.hinge
    with localcontext(NEAREST):
        verify(args.gain, args.extra_anchors, args.clipped, args.max_depth, args.adaptive_a)
