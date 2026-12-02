"""Count the profiles of the cyclic three-net construction, a subset of c(n)."""

import argparse
from collections import Counter
from itertools import accumulate, combinations_with_replacement, product
from math import isqrt


def maximum_b_matching(rows, columns):
    """Maximum edges in a complete bipartite graph with degree caps."""
    row_remainder = sum(rows)
    best = row_remainder
    for size, capacity in enumerate(sorted(rows, reverse=True), 1):
        row_remainder -= capacity
        column_bound = sum(min(capacity, size) for capacity in columns)
        best = min(best, row_remainder + column_bound)
    return best


def largest_mask(capacities, role_size):
    """Allocate the capacity multiset between the two constrained roles."""
    frequencies = sorted(Counter(capacities).items())
    choices = [range(count + 1) for _, count in frequencies]
    best = 0
    pair_bound = sum(capacities) // 2
    for left_counts in product(*choices):
        if sum(left_counts) != role_size:
            continue
        rows = []
        columns = []
        for (capacity, count), left_count in zip(frequencies, left_counts):
            rows.extend([capacity] * left_count)
            columns.extend([capacity] * (count - left_count))
        best = max(best, maximum_b_matching(rows, columns))
        if best == pair_bound:
            break
    return best


def cumulative_partition_counts(limit, max_parts):
    """Table of numbers of partitions of size at most N with at most m parts."""
    exact = [1] + [0] * limit
    cumulative = [list(accumulate(exact))]
    for part in range(1, max_parts + 1):
        for size in range(part, limit + 1):
            exact[size] += exact[size - part]
        cumulative.append(list(accumulate(exact)))
    return cumulative


def count_profiles(points):
    largest_role = isqrt(points)
    if largest_role < 3:
        return 0

    partitions = cumulative_partition_counts(points - 9, 3 * largest_role)
    count = 0
    for role_size in range(3, largest_role + 1):
        candidate_caps = combinations_with_replacement(range(3, role_size + 1), 2 * role_size)
        for capacities in candidate_caps:
            savings = 2 * largest_mask(capacities, role_size)
            minimum_points = role_size**2 + sum(capacities) - savings
            if minimum_points <= points:
                high_rows = role_size + capacities.count(role_size)
                count += partitions[high_rows][points - minimum_points]
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("points", type=int)
    args = parser.parse_args()
    if args.points < 0:
        parser.error("points must be nonnegative")
    print(count_profiles(args.points))
