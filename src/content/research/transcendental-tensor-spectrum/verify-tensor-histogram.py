"""Check the tensor-grid histogram against exact enumeration at small L."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def primitive(vector):
    divisor = gcd(*vector)
    if divisor == 0:
        return vector
    sign = 1 if next(value for value in vector if value) > 0 else -1
    return tuple(sign * value // divisor for value in vector)


def fibre_counts(side, vector):
    extent = side - 1
    largest = max(abs(value) for value in vector)
    maximum = 1 + extent // largest

    def starts(steps):
        count = 1
        for value in vector:
            count *= max(0, side - steps * abs(value))
        return count

    return {
        rank: starts(rank - 1) - 2 * starts(rank) + starts(rank + 1)
        for rank in range(1, maximum + 1)
    }


def formula(side):
    histogram = Counter()
    coordinates = range(1 - side, side)
    for vector in product(coordinates, repeat=2):
        if not any(vector) or primitive(vector) != vector:
            continue
        fibres = fibre_counts(side, vector)
        for u, count_u in fibres.items():
            for v, count_v in fibres.items():
                if u * v >= 2 and count_u and count_v:
                    histogram[u * v] += count_u * count_v

    for vector in product(coordinates, repeat=4):
        a, b, c, d = vector
        if a * d == b * c or primitive(vector) != vector:
            continue
        for rank, count in fibre_counts(side, vector).items():
            if rank >= 2 and count:
                histogram[rank] += count
    return histogram


def direct(side):
    # Determinants of pairs of difference vectors are quadratic in tau.
    # Their coefficients have magnitude at most 4*(side - 1)**2, so this
    # integer evaluation creates no collinearity for the tested side lengths.
    tau = 257
    points = [
        (x1 + tau * x2, y1 + tau * y2)
        for x1, y1, x2, y2 in product(range(1, side + 1), repeat=4)
    ]
    lines = {}
    for p, q in combinations(points, 2):
        x, y = p
        u, v = q
        line = primitive((y - v, u - x, x * v - y * u))
        lines.setdefault(line, set()).update((p, q))
    return Counter(map(len, lines.values()))


if __name__ == "__main__":
    for side in range(1, 5):
        assert formula(side) == direct(side), side
    print("full tensor histograms agree at L=1,2,3,4")
