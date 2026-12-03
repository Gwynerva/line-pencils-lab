from fractions import Fraction
from itertools import combinations


def transpose(matrix):
    return list(zip(*matrix))


def product(left, right):
    return [
        [sum(a * b for a, b in zip(row, column)) for column in transpose(right)]
        for row in left
    ]


def log_bounds(value):
    """Rational bounds from seven terms and a geometric bound on the remainder."""
    def series(argument):
        ratio = (argument - 1) / (argument + 1)
        lower = 2 * sum(ratio**degree / degree for degree in range(1, 14, 2))
        upper = lower + 2 * ratio**15 / (15 * (1 - ratio**2))
        return lower, upper

    exponent = 0
    while value >= 2:
        value /= 2
        exponent += 1
    assert value >= 1
    return tuple(bound + exponent * log2 for bound, log2 in zip(series(value), series(Fraction(2))))


def packet_gain(scales, width, added_density, density_denominator):
    widths = [width(scale) for scale in scales] + [Fraction(0)]
    density = Fraction(0)
    gain = Fraction(0)
    for j, scale in enumerate(scales):
        density += added_density(scale)
        gain += (widths[j] - widths[j + 1]) * log_bounds(1 + density / density_denominator)[0]
    return gain


def verify():
    factor = [
        [24, 0, 0, 0],
        [-10, 15, 0, 0],
        [15, 2, 26, 0],
        [-5, 12, -6, 22],
    ]
    lift = [
        [1, 0, 0, 0],
        [0, 0, 1, 0],
        [0, 1, 1, 0],
        [0, -1, 0, 0],
        [0, 0, -1, 0],
        [0, 0, 0, 1],
    ]
    gram = product(factor, transpose(factor))
    pairs = list(combinations(range(4), 2))
    exterior = [
        [gram[a][c] * gram[b][d] - gram[a][d] * gram[b][c] for c, d in pairs]
        for a, b in pairs
    ]
    metric = product(product(transpose(lift), exterior), lift)
    determinant = 24 * 15 * 26 * 22
    assert all(entry > 0 for row in metric for entry in row)
    assert metric[3][3] > 2 * determinant
    upper_vector = [[1], [2], [1], [5]]
    assert product(product(transpose(upper_vector), metric), upper_vector)[0][0] < 165 * determinant
    lower_vector = [[1], [1], [0], [1]]
    upper_vector = [[5], [Fraction(14, 3)], [Fraction(2, 3)], [5]]
    assert product(product(transpose(lower_vector), metric), lower_vector)[0][0] > 13 * determinant
    assert product(product(transpose(upper_vector), metric), upper_vector)[0][0] < 351 * determinant

    budget = Fraction("1.025338812332634")
    old_numerator = Fraction("6.710972197526098")
    density_denominator = 2 * 10**16 + 2
    assert 165 * budget * 25 < 2 * 46**2
    assert Fraction(1, 8) + Fraction(1, 27) + Fraction(1, 2) + (
        Fraction(1, 2) + Fraction(2, 9) + 7 + Fraction(1, 128)
    ) / 128 < Fraction(3, 4)

    scales = [146 * 2**j for j in range(8)]
    assert scales[0] >= 128 and scales[0] ** 2 > 8000
    gain = packet_gain(scales, lambda p: Fraction(5, 46 * p**2), lambda p: Fraction(p**7, 2),
                       density_denominator)
    assert gain > Fraction("0.00000431856")
    assert old_numerator**2 > Fraction("6.627530591")**2 * budget
    assert old_numerator**2 > (Fraction("6.62753490") - gain) ** 2 * budget

    scale = 90
    bad = sum(
        ((Fraction(1, prime) + Fraction(1, scale)) * (Fraction(1, prime) + Fraction(3, scale)))**2
        for prime in (2, 3, 7)
    )
    bad += (Fraction(1, 5) + Fraction(1, scale))**2 + Fraction(1, 5) + Fraction(14, scale)
    assert bad < Fraction(1, 2)
    assert scale**2 > 8000 and scale % 3 == 0
    assert 351 * budget < 2 * 14**2
    scales = [scale * 2**j for j in range(8)]
    gain = packet_gain(scales, lambda r: Fraction(1, 14 * r**2), lambda r: Fraction(13 * r**8, 36),
                       density_denominator)
    assert gain > Fraction("0.00001125142")
    assert old_numerator**2 > (Fraction("6.62754184") - gain) ** 2 * budget

    upper_vector = [[Fraction(31, 16)], [Fraction(35, 16)], [Fraction(5, 8)], [Fraction(31, 16)]]
    max_density = product(product(transpose(upper_vector), metric), upper_vector)[0][0] / determinant
    assert max_density * budget < 2 * Fraction(61, 10)**2

    scales = []
    scale = 102
    for _ in range(20):
        scales.append(scale)
        scale += scale // 4
        scale += scale % 2

    def added_density(scale):
        width = scale // 4
        assert scale**2 > 8000 and scale % 2 == 0
        assert width**4 > Fraction(31, 16) * scale**2
        bad = sum(
            ((Fraction(1, prime) + Fraction(1, width)) * (Fraction(1, prime) + Fraction(2, scale)))**2
            for prime in (2, 3, 7)
        )
        bad += (Fraction(1, 5) + Fraction(1, width))**2 + Fraction(1, 5)
        bad += (4 * log_bounds(Fraction(width, 10))[1] + 5) / width
        assert bad < 1
        return 13 * (1 - bad) * width**2 * scale**6 / 8

    gain = packet_gain(scales, lambda r: Fraction(10, 61 * r**2), added_density, density_denominator)
    assert gain > Fraction("0.000023655035388")
    target = Fraction("6.6275542")
    assert 0 < target - gain
    assert old_numerator**2 > (target - gain)**2 * budget
    print("log(c(n))/sqrt(n) liminf > 6.6275542")


if __name__ == "__main__":
    verify()
