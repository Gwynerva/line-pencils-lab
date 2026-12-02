"""Exact leading-coefficient checks for nested donor-capacity volumes.

Run with Python 3. No external dependencies. New verification code: MIT.
This checks finite identities, not the asymptotic geometric maximization.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, factorial
import json


def determinant(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    answer = Fraction(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            answer *= -1
        v = a[i][i]
        answer *= v
        for j in range(i + 1, len(a)):
            t = a[j][i] / v
            for k in range(i + 1, len(a)):
                a[j][k] -= t * a[i][k]
    return answer


def lattice_count(boundaries, scale):
    # Distinct profiles x satisfy x_1+...+x_i <= scale*B_i.
    counts = {0: 1}
    for boundary in boundaries:
        new = {}
        for total, count in counts.items():
            for end in range(total, scale * boundary + 1):
                new[end] = new.get(end, 0) + count
        counts = new
    return sum(counts.values())


def main():
    checked = 0
    for r in range(1, 5):
        for b in combinations_with_replacement(range(1, 6), r):
            values = [lattice_count(b, m) for m in range(r + 1)]
            leading = Fraction(sum((-1) ** (r-m) * comb(r, m) * values[m]
                                   for m in range(r + 1)), factorial(r))
            matrix = [[Fraction(b[i] ** (j-i+1), factorial(j-i+1))
                       if j-i+1 >= 0 else Fraction(0)
                       for j in range(r)] for i in range(r)]
            assert leading == determinant(matrix), (b, leading)
            checked += 1
    print(json.dumps({"status": "pass", "nested_capacity_cases": checked,
                      "dimensions": [1, 4], "positive_boundaries": [1, 5]}, indent=2))


if __name__ == "__main__":
    main()
