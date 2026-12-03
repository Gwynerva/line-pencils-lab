"""Rational certificates for the selected binary law and its model upper bound."""

from fractions import Fraction as F
from math import comb


NESTED = F(57, 1024)
LAWS = (
    (114863, 113400, 108952, 107634, 91111, 90187, 87351, 86502),
    (118685, 116790, 110817, 109095, 89597, 88296, 83961, 82759),
    (119222, 117108, 110766, 108879, 89533, 88149, 83803, 82540),
    (121143, 118811, 111746, 109674, 88545, 87039, 82205, 80837),
    (121693, 119306, 112044, 109926, 88244, 86708, 81737, 80342),
    (121818, 119419, 112114, 109986, 88173, 86632, 81629, 80229),
    (121840, 119439, 112128, 109999, 88160, 86617, 81609, 80208),
)
DUAL_FACTORS = (122623, 128142, 106676, 101486, 100278, 100036, 100000, 99998)
SCALE = 10**18


def log_unit_bounds(x, terms=18):
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    total = sum(2 * u ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * u ** (2 * terms + 1) / ((2 * terms + 1) * (1 - u**2))
    return total, total + tail


LOG2_LOW, LOG2_HIGH = log_unit_bounds(F(2))


def log_bounds(x):
    assert x > 0
    exponent = 0
    while x < 1:
        x *= 2
        exponent -= 1
    while x > 2:
        x /= 2
        exponent += 1
    low, high = log_unit_bounds(x)
    offset = sorted((exponent * LOG2_LOW, exponent * LOG2_HIGH))
    return low + offset[0], high + offset[1]


def floor_scaled(x):
    return (x.numerator * SCALE) // x.denominator


def support_density(level, band):
    windows = len(LAWS[0])
    total = F(0)
    for donor in range(level + 1):
        gap = level - donor
        if not gap:
            coordinate = band
        else:
            divisor = 2 ** (gap + 1)
            coordinate = (windows * divisor - 2 * windows - 2 * band - 1) // divisor
        intensity = (1 + 2 * NESTED, 4 - 16 * NESTED)[donor] if donor < 2 else 4**donor
        total += intensity * F(LAWS[min(donor, len(LAWS) - 1)][coordinate], 100000 * 4**level)
    return total


def certify_lower():
    windows = len(LAWS[0])
    assert all(len(row) == windows and sum(row) == 100000 * windows for row in LAWS)
    assert min(min(row) for row in LAWS) >= 80000
    depth = 24
    total_scaled = 0
    for level in range(depth):
        for band in range(windows):
            term = log_bounds(support_density(level, band))[0] / (windows * 2 ** (level + 1))
            total_scaled += floor_scaled(term)
    tail_lower = log_bounds(F(4, 5))[0] / (2**depth)
    lower = F(1) + 2 * LOG2_LOW + F(total_scaled, SCALE) + tail_lower
    assert lower > F(25227769, 10**7)
    return lower


def cantor_moments(order):
    moments = [F(1)]
    for r in range(1, order + 1):
        value = sum(comb(2 * r, 2 * k) * 3 ** (2 * r - 2 * k) * moments[k] for k in range(r))
        moments.append(value / (4 ** (2 * r) - 1))
    return moments


def centred_log_lower(centre, ratio, moments):
    squared_ratio = ratio**2
    expansion = sum(moment * squared_ratio**r / (2 * r) for r, moment in enumerate(moments[1:], 1))
    tail = squared_ratio ** len(moments) / (2 * len(moments) * (1 - squared_ratio))
    return log_bounds(centre)[0] - expansion - tail


def certify_upper():
    prefix_len = len(DUAL_FACTORS)
    coefficients = [F(3 * factor, 100000 * 4**j) for j, factor in enumerate(DUAL_FACTORS, 1)]
    assert all(a >= 2 * b for a, b in zip(coefficients, coefficients[1:]))
    assert coefficients[-1] >= 2 * F(3, 4 ** (prefix_len + 1))
    tau = F(1, 4**prefix_len)
    carrier = [F(1, 2) + NESTED] + [F(2**j) - F(1, 2) - 3 * NESTED for j in range(1, prefix_len)]
    resource = sum(a * b for a, b in zip(carrier, coefficients))
    resource += F(3, 2 ** (prefix_len + 1)) - (F(1, 2) + 3 * NESTED) * tau
    moments = cantor_moments(12)
    log_average_zero = log_bounds(tau)[0] + centred_log_lower(F(7, 2), F(1, 7), moments) - 4 * LOG2_HIGH
    sum_scaled = floor_scaled(log_average_zero)
    for code in range(1, 2**prefix_len):
        centre = tau / 2 + sum(weight for j, weight in enumerate(coefficients) if (code >> (prefix_len - j - 1)) & 1)
        term = centred_log_lower(centre, tau / (2 * centre), moments)
        sum_scaled += floor_scaled(term)
    upper = 1 + log_bounds(resource)[1] - F(sum_scaled, SCALE * 2**prefix_len)
    assert upper < F(25227782, 10**7)
    return upper


def certify_gibbs_threshold():
    depth = 15
    total_low = F(0)
    total_high = F(0)
    for level in range(1, depth + 1):
        lo = 2 ** (level - 1)
        hi = 2**level
        sum_low = sum(SCALE // k for k in range(lo + 1, hi + 1))
        total_low += F(3 * sum_low, SCALE * 2**level)
        total_high += F(3 * (sum_low + hi - lo), SCALE * 2**level)
    total_low += 3 * LOG2_LOW / 2**depth - F(2, 4**depth)
    total_high += 3 * LOG2_HIGH / 2**depth
    lower, upper = 1 / total_high, 1 / total_low
    assert F(59602817, 10**8) < lower < upper < F(59602820, 10**8)
    return lower, upper


if __name__ == "__main__":
    low = certify_lower()
    high = certify_upper()
    rho_low, rho_high = certify_gibbs_threshold()
    print(f"Entropy coefficient in ({float(low):.12f}, {float(high):.12f})")
    print(f"Dyadic Gibbs cap in ({float(rho_low):.12f}, {float(rho_high):.12f})")
