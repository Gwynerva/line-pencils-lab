"""Check the shared-budget formula against direct single-host enumeration."""

from collections import Counter
from itertools import product
from math import comb


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def formula(capacity, hosts, max_tier):
    widths = Counter(
        capacity // rank
        for rank in range(3, capacity + 1)
        if capacity // rank <= max_tier
    )
    numerator = [1]
    for tier, width in widths.items():
        factor = [
            sum(
                (-1) ** i * comb(width + 1, i) * comb(tier * (r - i) + width, width)
                for i in range(r + 1)
            )
            for r in range(width + 1)
        ]
        numerator = multiply(numerator, factor)

    width = sum(widths.values())
    return sum(
        coefficient * comb(hosts - r + width, width)
        for r, coefficient in enumerate(numerator)
        if r <= hosts
    )


def by_single_host(capacity, hosts, max_tier):
    ranks = range(3, capacity + 1)
    increments = {
        histogram
        for histogram in product(*(range(capacity // rank + 1) for rank in ranks))
        if sum(rank * count for rank, count in zip(ranks, histogram)) <= capacity
        and len({capacity // rank for rank, count in zip(ranks, histogram) if count}) <= 1
        and all(capacity // rank <= max_tier for rank, count in zip(ranks, histogram) if count)
    }
    reachable = {(0,) * len(ranks)}
    for _ in range(hosts):
        reachable = {
            tuple(a + b for a, b in zip(histogram, increment))
            for histogram in reachable
            for increment in increments
        }
    return len(reachable)


def main():
    cases = 0
    for capacity in range(3, 10):
        for hosts in range(5):
            for max_tier in range(1, capacity // 3 + 1):
                expected = by_single_host(capacity, hosts, max_tier)
                actual = formula(capacity, hosts, max_tier)
                assert actual == expected, (capacity, hosts, max_tier, actual, expected)
                cases += 1
    print(f"Shared tier counts agree with direct enumeration in {cases} cases.")


if __name__ == "__main__":
    main()
