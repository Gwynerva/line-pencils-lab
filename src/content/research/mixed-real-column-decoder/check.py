"""Verify sampled-line probabilities on a nine-point projective configuration."""

from collections import Counter
from itertools import combinations
from math import comb, gcd


def cross(first, second):
    a, b, c = first
    x, y, z = second
    coords = (b*z-c*y, c*x-a*z, a*y-b*x)
    divisor = gcd(*coords)
    if next(value for value in coords if value) < 0:
        divisor = -divisor
    return tuple(value // divisor for value in coords)


def incident(line, point):
    return sum(a*x for a, x in zip(line, point)) == 0


points = {(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0),
          (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)}
lines = {cross(a, b) for a, b in combinations(points, 2)}
groups = {line: {p for p in points if incident(line, p)} for line in lines}
assert Counter(map(len, groups.values())) == {2: 6, 3: 4, 4: 3}
pool = {cross(a, b) for a, b in combinations(lines, 2)}
for x in pool:
    available = sorted(points - {x})
    pencils = [group - {x} for line, group in groups.items() if incident(line, x)]
    counts = Counter()
    for size in range(len(available) + 1):
        for sample in combinations(available, size):
            counts.update(len(group.intersection(sample)) for group in pencils)
    for hits in (2, 3, 4):
        expected = sum(comb(len(group), hits) * 2**(len(available)-len(group))
                       for group in pencils)
        assert counts[hits] == expected
print(f"Verified exact sample counts at {len(pool)} projective intersections.")
