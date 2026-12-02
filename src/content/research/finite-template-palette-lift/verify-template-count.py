"""Compare Gaussian coefficients with direct finite multiset counts.

New verification code: MIT. Run with Python 3; no dependencies.
This checks the counting identity, not geometric completeness.
"""
from collections import Counter
from itertools import combinations_with_replacement
import json


def add(a, b, shift=0):
    out = a.copy()
    for k, v in b.items():
        out[k + shift] += v
    return out


def gaussian(n, k):
    if k < 0 or k > n:
        return Counter()
    if k == 0 or k == n:
        return Counter({0: 1})
    return add(gaussian(n - 1, k), gaussian(n - 1, k - 1), n - k)


def multiply(a, b):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] += x * y
    return out


if __name__ == '__main__':
    cases = 0
    for q in range(1, 7):
        for width in range(1, 7):
            direct = Counter(map(sum, combinations_with_replacement(range(width), q)))
            poly = gaussian(q + width - 1, width - 1)
            assert poly == direct, (q, width)
            for palettes in range(1, 4):
                gp = Counter({0: 1})
                dp = Counter({0: 1})
                for _ in range(palettes):
                    gp = multiply(gp, poly)
                    dp = multiply(dp, direct)
                for budget in range(q * (width - 1) * palettes + 2):
                    assert sum(v for k, v in gp.items() if k <= budget) == sum(
                        v for k, v in dp.items() if k <= budget)
                    cases += 1
    print(json.dumps({'status': 'PASS', 'budget_cases': cases,
                      'scope': 'Gaussian multiset identity and free-point summation'}))
