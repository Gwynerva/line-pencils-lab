"""Check the candidate envelope for abstract multiplicity histograms.

Run with Python 3.10+ and no dependencies. The finite checks compare complete
sets at small orders and check containment in the envelope for larger catalogs.
"""
import argparse
from functools import lru_cache
from itertools import combinations
from math import isqrt
from pathlib import Path


def pair_count(n):
    return n * (n - 1) // 2


def large_cap(n, k, stronger):
    cutoff = isqrt(n) + 1
    cap = n // (k - cutoff)
    if stronger:
        cap = min(cap, n * (k - 1) // (k * k - n))
    return cap


def count_envelope(n, stronger=False):
    """Count the formal vectors using rank, energy and large-block totals."""
    budget = pair_count(n)
    cutoff = isqrt(n) + 1
    large = [{(0, 0): 1}]
    for k in range(n, cutoff, -1):
        cap = large_cap(n, k, stronger)
        cost = pair_count(k)
        next_large = [row.copy() for row in large[:cap + 1]]
        next_large.extend({} for _ in range(cap + 1 - len(next_large)))
        for u in range(cap):
            destination = next_large[u + 1]
            for (energy, mass), count in next_large[u].items():
                new_energy = energy + cost
                new_mass = mass + k if stronger else 0
                if new_energy <= budget and (
                    not stronger or new_mass <= n + pair_count(u + 1)
                ):
                    key = (new_energy, new_mass)
                    destination[key] = destination.get(key, 0) + count
        large = next_large

    by_energy = [0] * (budget + 1)
    for row in large:
        for (energy, _mass), count in row.items():
            by_energy[energy] += count
    for k in range(3, min(n, cutoff) + 1):
        cost = pair_count(k)
        for energy in range(cost, budget + 1):
            by_energy[energy] += by_energy[energy - cost]
    return sum(by_energy)


def profiles(n, prefix=(), stronger=False, pair_only=False, cores_only=False):
    """Stream distinct vectors in descending-rank coordinate order."""
    cutoff = isqrt(n) + 1
    if len(prefix) > max(n - 2, 0) or any(t < 0 for t in prefix):
        raise ValueError("Invalid descending-rank prefix")

    def visit(k, remaining, large_count, mass, row):
        if k < 3:
            yield row
            return
        cost = pair_count(k)
        limit = remaining // cost
        large = k > cutoff and not pair_only
        if large:
            limit = min(limit, large_cap(n, k, stronger) - large_count)
        choices = range(limit + 1)
        if len(row) < len(prefix):
            requested = prefix[len(row)]
            choices = (requested,) if requested <= limit else ()
        if cores_only and k == 3:
            choices = (0,) if 0 in choices else ()
        for t in choices:
            count = large_count
            new_mass = mass
            if large:
                count += t
                new_mass += k * t
                if stronger:
                    # The greatest prefix excess within these equal-size blocks
                    # is reached after this many additional blocks.
                    j = min(t, max(0, k - large_count))
                    if mass + k * j > n + pair_count(large_count + j):
                        continue
            yield from visit(k - 1, remaining - cost * t, count, new_mass, row + (t,))

    yield from visit(n, pair_count(n), 0, 0, ())


def in_envelope(n, row, stronger=False):
    """Independent literal check of pair budget and each large-block prefix."""
    cutoff = isqrt(n) + 1
    if sum(pair_count(k) * t for k, t in zip(range(n, 2, -1), row)) > pair_count(n):
        return False
    count = mass = 0
    for k, t in zip(range(n, cutoff, -1), row):
        for _ in range(t):
            count += 1
            mass += k
            if count * (k - cutoff) > n:
                return False
            if stronger and (
                count * (k * k - n) > n * (k - 1)
                or mass > n + pair_count(count)
            ):
                return False
    return True


@lru_cache(maxsize=None)
def block_masks(n):
    indices = {edge: i for i, edge in enumerate(combinations(range(n), 2))}

    def mask(vertices):
        return sum(1 << indices[e] for e in combinations(vertices, 2))

    return {
        k: tuple(mask(vertices) for vertices in combinations(range(n), k))
        for k in range(3, n + 1)
    }


def has_packing(n, row):
    """Small-order exact fallback by placing edge-disjoint blocks."""
    ranks = tuple(k for k, t in zip(range(n, 2, -1), row) for _ in range(t))
    if not ranks:
        return True
    masks = block_masks(n)

    @lru_cache(maxsize=None)
    def place(i, used, first):
        if i == len(ranks):
            return True
        k = ranks[i]
        last_of_rank = i + 1 == len(ranks) or ranks[i + 1] != k
        for j in range(first, len(masks[k])):
            block = masks[k][j]
            if not (used & block) and place(
                i + 1, used | block, 0 if last_of_rank else j + 1
            ):
                return True
        return False

    # Permute the vertices of the first largest block to a fixed set.
    # Its mask is first in the order, so equal-sized successors can follow it.
    return place(1, masks[ranks[0]][0], int(len(ranks) > 1 and ranks[1] == ranks[0]))


def exact_support(n, mode):
    candidates = profiles(n, stronger=mode == "stronger", pair_only=mode == "pairs")
    return {row for row in candidates if has_packing(n, row)}


def triple_intervals(n, stronger=False):
    """Return each feasible core's triple interval and exact query count."""
    calls = 0
    intervals = {}
    for padded_core in profiles(n, stronger=stronger, cores_only=True):
        core = padded_core[:-1]
        energy = sum(pair_count(k) * t for k, t in zip(range(n, 3, -1), core))
        calls += 1
        if not has_packing(n, padded_core):
            continue
        low = 0
        high = (pair_count(n) - energy) // 3 + 1
        while high - low > 1:
            mid = (low + high) // 2
            calls += 1
            if has_packing(n, core + (mid,)):
                low = mid
            else:
                high = mid
        intervals[core] = low
    return intervals, calls

def read_catalog(path, n):
    header, *lines = path.read_text(encoding="utf-8").splitlines()
    tag, order, number = header.split()
    if tag != "intersections-b-1" or int(order) != n:
        raise ValueError(f"{path}: unexpected catalog header")
    rows = {tuple(reversed(tuple(map(int, line.split())))) for line in lines}
    if int(number) != len(lines) or len(lines) != len(rows):
        raise ValueError(f"{path}: duplicate or missing catalog rows")
    if any(len(row) != n - 2 or any(t < 0 for t in row) for row in rows):
        raise ValueError(f"{path}: malformed histogram")
    return rows


def check(n, expected):
    all_pairs = set(profiles(n, pair_only=True))
    for mode in ("hyperbola", "stronger"):
        stronger = mode == "stronger"
        streamed = list(profiles(n, stronger=stronger))
        scope = set(streamed)
        brute = {row for row in all_pairs if in_envelope(n, row, stronger)}
        assert count_envelope(n, stronger) == len(streamed) == len(scope)
        assert scope == brute

        # Vary shard depth and independently enumerate all prefix combinations.
        for depth in (1, 2, 3):
            prefixes = sorted({row[:depth] for row in all_pairs})
            received = [
                row for prefix in prefixes
                for row in profiles(n, prefix=prefix, stronger=stronger)
            ]
            assert len(received) == len(scope) and set(received) == scope

        assert exact_support(n, mode) == expected
        intervals, calls = triple_intervals(n, stronger)
        expanded = {
            core + (t,) for core, height in intervals.items()
            for t in range(height + 1)
        }
        assert expanded == expected
        assert sum(height + 1 for height in intervals.values()) == len(expected)
        print(f"n={n} {mode}={len(scope)} pairs={len(all_pairs)} support={len(expected)} "
              f"core_queries={calls}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=8, choices=range(3, 10))
    parser.add_argument("--catalog-dir", type=Path, action="append", default=[])
    args = parser.parse_args()
    baseline = (1, 1, 1, 2, 3, 5, 9, 17, 29, 56)
    exact = {}
    for n in range(3, args.max_n + 1):
        exact[n] = exact_support(n, "pairs")
        assert len(exact[n]) == baseline[n]
        check(n, exact[n])
    for directory in args.catalog_dir:
        for path in sorted(directory.glob("b-catalog-*.txt")):
            n = int(path.stem.removeprefix("b-catalog-"))
            if n < 3:
                continue
            rows = read_catalog(path, n)
            assert all(in_envelope(n, row, True) for row in rows)
            relation = "support equality" if n in exact else "envelope containment"
            if n in exact:
                assert rows == exact[n]
            print(f"{path}: {len(rows)} rows, {relation}")


if __name__ == "__main__":
    main()
