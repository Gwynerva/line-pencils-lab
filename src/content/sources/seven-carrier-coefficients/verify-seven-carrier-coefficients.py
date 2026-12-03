"""Verify the finite coefficients in the first geometric activity correction."""

import argparse
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb, gcd
from pathlib import Path
from zipfile import ZipFile


SOURCES = Path(__file__).resolve().parents[1]
B_COUNTS = (1, 1, 2, 3, 5, 9, 17, 29, 56, 106, 202, 384, 729, 1357, 2558)
C_COUNTS = (1, 1, 2, 3, 5, 9, 16, 28, 53, 98, 180, 336, 622, 1120, 2012)
EXAMPLES = {
    (4, 5, 5, 5, 5, 5, 5): (
        ((0, 1, 0), (53, -1, 0), (45, -1, 0), (63, -1, -189), (89, -1, -267),
         (21, -1, -126), (113, -1, -678)),
        (), ((9, 0, 1),),
    ),
    (5, 5, 5, 5, 5, 5, 5): (
        ((0, 1, 0), (71, -1, 0), (81, -1, 0), (116, -1, 240), (2, -1, 293),
         (110, -1, 183), (105, -1, 169)),
        ((3, 4), (5, 6)), (),
    ),
}


def catalogues(abstract_archive, real_archive):
    abstract = {1: {()}, 2: {()}}
    real = {1: {()}, 2: {()}}
    with ZipFile(abstract_archive) as b_zip, ZipFile(real_archive) as c_zip:
        for n in range(3, 16):
            b_head, *b_rows = b_zip.read(f"reference/b-catalog-{n}.txt").decode().splitlines()
            c_head, *c_rows = c_zip.read(f"c-prefix/{n}/types-v3.txt").decode().splitlines()
            if b_head.split() != ["intersections-b-1", str(n), str(B_COUNTS[n - 1])]:
                raise ValueError(f"Incorrect abstract catalogue header for n={n}")
            if c_head != "intersections/c-types/2":
                raise ValueError(f"Incorrect real catalogue header for n={n}")
            abstract[n] = {
                tuple(rank for rank, count in enumerate(map(int, row.split()), 3)
                      for _ in range(count))
                for row in b_rows
            }
            positive = []
            for row in c_rows:
                status, *ranks = row.split()
                if status == "Y":
                    positive.append(tuple(sorted(map(int, ranks))))
                elif status != "N":
                    raise ValueError(f"Unresolved real catalogue row for n={n}")
            real[n] = set(positive)
            if (len(abstract[n]) != len(b_rows) or len(abstract[n]) != B_COUNTS[n - 1]
                    or len(real[n]) != len(positive) or len(real[n]) != C_COUNTS[n - 1]):
                raise ValueError(f"Incorrect catalogue size for n={n}")
    return abstract, real


def prepare(catalogue):
    return {
        n: [(ranks, comb(n, 2) - sum(comb(k, 2) for k in ranks)) for ranks in sorted(rows)
            if len(ranks) <= 7]
        for n, rows in catalogue.items()
    }


@cache
def assign(demands, uppers, rich, ordinary):
    required = sum(1 << i for i, d in enumerate(demands) if d >= 3)
    if len(rich) < required.bit_count():
        return False
    pair_slots = sum(1 << i for i, d in enumerate(demands) if d == 2)
    fits = [sum(1 << i for i, (d, u) in enumerate(zip(demands, uppers)) if d <= k <= u)
            for k in rich]
    reachable = {0}
    for positions in sorted(fits, key=int.bit_count):
        reachable = {marked | (1 << i) for marked in reachable for i in range(7)
                     if positions & ~marked & (1 << i)}
        if not reachable:
            return False
    return any(marked & required == required and (pair_slots & ~marked).bit_count() <= ordinary
               for marked in reachable)


def minimum(prepared, demands, uppers):
    for n in range(max(demands), max(prepared) + 1):
        if any(assign(demands, uppers, rich, ordinary) for rich, ordinary in prepared[n]):
            return n
    return None


def projective(vector):
    divisor = gcd(*vector)
    if divisor == 0:
        raise ValueError("Degenerate projective vector")
    if next(value for value in vector if value) < 0:
        divisor = -divisor
    return tuple(value // divisor for value in vector)


def cross(a, b):
    return projective(tuple(a[(i + 1) % 3] * b[(i + 2) % 3] -
                            a[(i + 2) % 3] * b[(i + 1) % 3] for i in range(3)))


def verify_example(demands, lines, omitted, private):
    points = {cross(lines[i], lines[j]) for i, j in combinations(range(7), 2)
              if (i, j) not in omitted}
    points.update(private)
    determined = {cross(a, b) for a, b in combinations(sorted(points), 2)}
    sizes = {line: sum(sum(x * y for x, y in zip(line, point)) == 0 for point in points)
             for line in determined}
    rich = {line: size for line, size in sizes.items() if size >= 3}
    lower = sum(demands) - 21 + (42 - sum(demands) + 2) // 3
    if (len(points) != lower or set(rich) != {projective(line) for line in lines}
            or tuple(sorted(rich.values())) != demands):
        raise RuntimeError(f"Incorrect rational certificate for {demands}")
    return lower


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--abstract-archive", type=Path, default=SOURCES / "b-catalogs/census-through-17.zip")
    parser.add_argument("--real-archive", type=Path, default=SOURCES / "c-exact-archive/census-through-15.zip")
    args = parser.parse_args()
    abstract, real = map(prepare, catalogues(args.abstract_archive, args.real_archive))
    demands = tuple(combinations_with_replacement(range(1, 6), 7))
    abstract_minimum = {row: minimum(abstract, row, row) for row in demands}
    exceptional = {row: verify_example(row, *example) for row, example in EXAMPLES.items()}
    if {row for row, value in abstract_minimum.items() if value is None} != set(exceptional):
        raise RuntimeError("The out-of-catalogue abstract cases disagree with the certificates")
    abstract_minimum.update(exceptional)
    for row, n in sorted(exceptional.items()):
        print(f"Rational certificate {row}: {n} points")
    for L, expected_count in ((1, 120), (2, 330)):
        minima = []
        outside = set()
        for row in demands:
            if row[0] + L < 3:
                continue
            n_real = minimum(real, row, tuple(k + L for k in row))
            if n_real is None:
                outside.add(row)
                n_real = exceptional.get(row)
            if n_real is None or n_real < abstract_minimum[row]:
                raise RuntimeError(f"Inconsistent minima for L={L} and demands {row}")
            minima.append((row, abstract_minimum[row], n_real))
        differences = [(row, b, c) for row, b, c in minima if b != c]
        if (len(minima) != expected_count or outside != set(exceptional)
                or differences != [((3,) * 7, 7, 8)]):
            raise RuntimeError(f"Incorrect kernel result for L={L}")
        print(f"L={L}: {len(minima)} kernels, A_L=1, unique difference (3,3,3,3,3,3,3): 7 -> 8")


if __name__ == "__main__":
    main()
