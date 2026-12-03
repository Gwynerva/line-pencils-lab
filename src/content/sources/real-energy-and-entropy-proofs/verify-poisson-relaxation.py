"""Directed certificate for the Poisson witness in the full carrier relaxation."""

import argparse
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from functools import lru_cache
from math import ceil, isqrt


Q, D = Fraction, Decimal
UP = Context(prec=50, rounding=ROUND_CEILING)
DOWN = Context(prec=50, rounding=ROUND_FLOOR)
NEAREST = Context(prec=50)
DENSITY = Q(59, 5)
BETA = Q(1296, 17689)
AFFINE = ((1, 3), (Q(7, 3), Q(25, 3)), (Q(37, 9), Q(155, 9)),
          (5, Q(203, 9)), (6, Q(266, 9)))
CUBIC = ((Q(203, 30), Q(3000, 41209)), (Q(133, 18), BETA))
HEAD = Q(1, 8)
TAIL = Q(128)


def cast(value, context):
    value = Q(value)
    return context.divide(D(value.numerator), D(value.denominator))


def sqrt_lower(value):
    scale = 10**32
    return Q(isqrt(value.numerator * scale**2 // value.denominator), scale)


def sqrt_upper(value):
    return sqrt_lower(value) + Q(1, 10**32)


def carrier_square_lower(mean):
    argument = 1 + 2 * mean / DENSITY
    carriers = DENSITY / 3 * (argument * sqrt_lower(argument) - 1)
    assert carriers > 0
    return cast(carriers**2, DOWN)


def affine_upper(pairs, flags, mass, slope, offset):
    incidence = UP.multiply(cast(2 * slope, UP), flags)
    intercept = DOWN.multiply(cast(2 * offset, DOWN), mass)
    return UP.subtract(UP.add(pairs, incidence), intercept)


def cubic_upper(pairs, flags, mass, threshold, beta):
    if Q(flags) < threshold * Q(mass):
        return affine_upper(pairs, flags, mass, Q(3, 2) * beta * threshold**2, beta * threshold**3)
    numerator = UP.multiply(UP.multiply(flags, flags), flags)
    denominator = DOWN.multiply(mass, mass)
    assert denominator > 0
    cubic = UP.multiply(cast(beta, UP), UP.divide(numerator, denominator))
    return UP.add(pairs, cubic)


@lru_cache(maxsize=4096)
def poisson_tails(mean, last_pmf):
    mean_low = cast(mean, DOWN)
    mean_high = cast(mean, UP)
    low = [NEAREST.next_minus(NEAREST.exp(mean_high.copy_negate()))]
    high = [NEAREST.next_plus(NEAREST.exp(mean_low.copy_negate()))]
    for k in range(1, last_pmf + 1):
        low.append(DOWN.divide(DOWN.multiply(low[-1], mean_low), D(k)))
        high.append(UP.divide(UP.multiply(high[-1], mean_high), D(k)))

    next_ratio = UP.divide(mean_high, D(last_pmf + 1))
    assert next_ratio < 1
    remainder = UP.divide(UP.multiply(high[-1], next_ratio), DOWN.subtract(1, next_ratio))
    low_tail = [D(0)] * (last_pmf + 2)
    high_tail = [D(0)] * (last_pmf + 1) + [remainder]
    for j in range(last_pmf, -1, -1):
        low_tail[j] = DOWN.add(low_tail[j + 1], low[j])
        high_tail[j] = UP.add(high_tail[j + 1], high[j])
    return mean_high, low_tail, high_tail


@lru_cache(maxsize=4096)
def poisson_upper(mean):
    first_unchecked = ceil(4 * mean) + 24
    mean_high, low_tail, high_tail = poisson_tails(mean, first_unchecked + 10)

    # Above this cutoff use the common tail of the first three factorial moments.
    aff_bound = mean**2 + 12 * mean
    cub_bound = BETA * mean**3 + (1 + 3 * BETA) * mean**2 + BETA * mean
    best = UP.multiply(cast(max(aff_bound, cub_bound), UP), high_tail[first_unchecked - 3])
    square_mean = UP.multiply(mean_high, mean_high)
    for j in range(3, first_unchecked):
        pairs = UP.multiply(square_mean, high_tail[j - 2])
        flags = UP.multiply(mean_high, high_tail[j - 1])
        mass = low_tail[j]
        best = max(best, *(affine_upper(pairs, flags, mass, *branch) for branch in AFFINE))
        best = max(best, *(cubic_upper(pairs, flags, mass, *branch) for branch in CUBIC))
    return best


def verify():
    # Near zero all clipped charges are bounded by 7 (K)_3 and U >= I.
    assert 7 * HEAD < 1
    assert 1 + Q(9, 2) * BETA < 7

    # For all I >= TAIL use U^2 >= I^2 + 8 I^3 / (9 DENSITY).
    coefficient = 8 / (9 * DENSITY)
    assert (coefficient - BETA) * TAIL > 3 * BETA + BETA / TAIL
    assert coefficient * TAIL**2 > 12

    middle = [2**power for power in range(1, ceil(TAIL).bit_length()) if 2**power < TAIL]
    edges = [HEAD, Q(1, 4), Q(1, 2), 1, *middle, TAIL]
    stack = [(Q(lo), Q(hi), 0) for lo, hi in reversed(list(zip(edges, edges[1:])))]
    maximum = D(0)
    count = 0
    while stack:
        lo, hi, depth = stack.pop()
        ratio = UP.divide(poisson_upper(hi), carrier_square_lower(lo))
        if ratio >= 1:
            assert depth < 16, (lo, hi, ratio)
            mid = (lo + hi) / 2
            stack.extend(((mid, hi, depth + 1), (lo, mid, depth + 1)))
            continue
        maximum = max(maximum, ratio)
        count += 1
    log_lower = NEAREST.next_minus(NEAREST.ln(cast(DENSITY, DOWN)))
    entropy_lower = DOWN.add(5, log_lower)
    remainder = sum(Q((-1)**(power+1), power*(power+1)*(4*power+1)) / DENSITY**power
                    for power in range(1, 9))
    entropy_lower = DOWN.add(entropy_lower, cast(remainder, DOWN))
    assert entropy_lower > D("7.46")
    print("Poisson law certified on all means, cells", count, "worst directed ratio", maximum)
    print("entropy lower bound", entropy_lower)
    print("PASS")


def verify_family_limit():
    # This one affine test at a fixed mean excludes every larger density in the family.
    mean, density = Q(117, 20), Q(1509, 125)
    exp_lower = NEAREST.next_minus(NEAREST.exp(cast(mean, UP).copy_negate()))
    exp_upper = NEAREST.next_plus(NEAREST.exp(cast(mean, DOWN).copy_negate()))

    def lower_tail(poly):
        return DOWN.subtract(1, UP.multiply(exp_upper, cast(poly, UP)))

    pairs = DOWN.multiply(cast(mean**2, DOWN), lower_tail(1 + mean))
    flags = DOWN.multiply(cast(mean, DOWN), lower_tail(1 + mean + mean**2/2))
    mass = UP.subtract(1, DOWN.multiply(exp_lower, cast(1 + mean + mean**2/2 + mean**3/6, DOWN)))
    charge = DOWN.subtract(DOWN.add(pairs, DOWN.multiply(10, flags)), UP.multiply(cast(Q(406, 9), UP), mass))
    argument = 1 + 2 * mean / density
    carriers = density / 3 * (argument * sqrt_upper(argument) - 1)
    square = cast(carriers**2, UP)
    assert charge > square
    entropy_upper = UP.add(5, NEAREST.next_plus(NEAREST.ln(cast(density, UP))))
    entropy_upper = UP.add(entropy_upper, cast(1/(10*density), UP))
    print("density upper", density, "charge lower", charge, "pair budget upper", square)
    print("family entropy upper", entropy_upper)
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--density", type=Q, default=DENSITY)
    parser.add_argument("--tail", type=Q, default=TAIL)
    parser.add_argument("--family-limit", action="store_true")
    args = parser.parse_args()
    DENSITY, TAIL = args.density, args.tail
    assert DENSITY > 1 and TAIL >= 64
    if args.family_limit:
        verify_family_limit()
    else:
        verify()
