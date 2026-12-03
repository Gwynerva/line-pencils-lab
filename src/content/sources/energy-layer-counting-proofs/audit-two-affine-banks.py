from itertools import combinations, product


def audit_banks(prime, ordinary_lengths, high_groups):
    ordinary = [(x, t) for x, length in enumerate(ordinary_lengths) for t in range(length)]
    ordinary_count = len(ordinary)
    nonsquare = next(
        value for value in range(1, prime)
        if all(x * x % prime != value for x in range(prime))
    )
    fields = list(product(range(prime), repeat=2))

    def point(row, y, z, alphabet):
        return row, y * alphabet + z

    high_rows = []
    first = []
    for a, b, c in product(range(prime), repeat=3):
        points = {
            point(row, (a * x + b) % prime, (a * t + c) % prime, prime)
            for row, (x, t) in enumerate(ordinary)
        }
        row = ordinary_count
        for coordinate, inner, length in high_groups:
            external = a if coordinate is None else (a * coordinate + b) % prime
            slope = b if coordinate is None else a
            for t in range(length):
                points.add(point(row, external, (slope * t + c) % inner, inner))
                row += 1
        first.append(points)

    row = ordinary_count
    for _, inner, length in high_groups:
        for t in range(length):
            high_rows.append({(row, symbol) for symbol in range(prime * inner + t % 2)})
            row += 1

    second = []
    for (a, v), (b, c) in product(fields, repeat=2):
        if not v:
            continue
        second.append({
            point(
                row,
                (a * x + nonsquare * v * t + b) % prime,
                (a * t + v * x + c) % prime,
                prime,
            )
            for row, (x, t) in enumerate(ordinary)
        })

    assert len(first) == prime**3
    assert len(second) == (prime**2 - prime) * prime**2
    assert all(len(word) == ordinary_count + len(high_rows) for word in first)
    assert all(len(word) == ordinary_count for word in second)
    assert all(len(word & row) == 1 for word in first for row in high_rows)
    assert all(not word & row for word in second for row in high_rows)
    pair_checks = 0
    for one, two in combinations(first + second, 2):
        assert len(one & two) <= 1
        pair_checks += 1
    return pair_checks


if __name__ == "__main__":
    pairs = sum([
        audit_banks(3, [3, 2], [(2, 5, 5), (None, 5, 4)]),
        audit_banks(5, [5, 5, 3], [(3, 7, 7), (4, 7, 6), (None, 11, 10)]),
        audit_banks(7, [7, 7, 7, 5], [(4, 11, 10), (5, 11, 11), (6, 13, 12)]),
    ])
    print(f"PASS: {pairs} pairs in two mixed banks")
