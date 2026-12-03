#!/usr/bin/env python3
"""Independent finite checks of suffix-boundary histogram counts (MIT)."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import json
import sys


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def determinant(boundary):
    """Ordinary rational Gaussian elimination of the full path matrix."""
    d = len(boundary)
    matrix = [[Fraction(choose(boundary[i] + 1, j - i + 1))
               for j in range(d)] for i in range(d)]
    answer = Fraction(1)
    for i in range(d):
        pivot = next((j for j in range(i, d) if matrix[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            answer = -answer
        value = matrix[i][i]
        answer *= value
        for j in range(i + 1, d):
            multiplier = matrix[j][i] / value
            for k in range(i + 1, d):
                matrix[j][k] -= multiplier * matrix[i][k]
    assert answer.denominator == 1
    return answer.numerator


def recurrence(boundary):
    values = [1]
    for i in range(1, len(boundary) + 1):
        values.append(sum((-1) ** (i - j)
                          * choose(boundary[j - 1] + 1, i - j + 1)
                          * values[j - 1] for j in range(1, i + 1)))
    return values[-1]


def direct_count(boundary):
    """Count sorted integer vectors by their final coordinate."""
    if not boundary:
        return 1
    counts = [1] * (boundary[0] + 1)
    for cap in boundary[1:]:
        running = 0
        following = []
        for last in range(cap + 1):
            if last < len(counts):
                running += counts[last]
            following.append(running)
        counts = following
    return sum(counts)


def main():
    cases = 0
    largest = 0
    for dimension in range(7):
        for boundary in combinations_with_replacement(range(9), dimension):
            expected = direct_count(boundary)
            assert determinant(boundary) == expected, boundary
            assert recurrence(boundary) == expected, boundary
            cases += 1
            largest = max(largest, expected)
    for q in range(2, 17):
        boundary = tuple(2 * q * i for i in range(1, q - 1))
        fuss = comb((2 * q + 1) * (q - 1), q - 1) // (2 * q * (q - 1) + 1)
        assert direct_count(boundary) == fuss, q
        assert determinant(boundary) == fuss, q
        assert recurrence(boundary) == fuss, q
    result = {"status": "PASS", "boundary_cases": cases,
              "maximum_dimension": 6, "maximum_boundary": 8,
              "constant_capacity_parameter_range": [2, 16],
              "largest_count": str(largest),
              "scope": "Exact determinant and recurrence versus independent vector-count DP; no asymptotic or donor-existence verification."}
    output = json.dumps(result, indent=2) + "\n"
    if "--write" in sys.argv:
        Path(__file__).with_name("check-results.json").write_text(output, encoding="utf-8", newline="\n")
    print(output, end="")


if __name__ == "__main__":
    main()
