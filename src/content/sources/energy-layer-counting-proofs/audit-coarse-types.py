"""Audit rank-band aggregation against complete small-order abstract catalogs."""

from collections import Counter
from itertools import accumulate
from math import comb, prod
from pathlib import Path


def load_catalog(path):
    header, *rows = path.read_text(encoding="utf-8-sig").splitlines()
    tag, order, count = header.split()
    assert tag == "intersections-b-1"
    order, count = int(order), int(count)
    profiles = {tuple(map(int, row.split())) for row in rows}
    assert len(profiles) == count
    assert all(len(profile) == order - 2 for profile in profiles)
    return order, profiles


def partition(start, order, width):
    intervals = []
    while start <= order:
        end = min(order + 1, start + width(start))
        intervals.append((start, end))
        start = end
    return intervals


def grouped(profile, intervals):
    return tuple(sum(profile[start - 3 : end - 3]) for start, end in intervals)


def hull_energy(counts, intervals, right=False):
    return sum(count * comb(end - 1 if right else start, 2)
               for count, (start, end) in zip(counts, intervals))


def profile_energy(profile):
    return sum(count * comb(rank, 2) for rank, count in enumerate(profile, 3))


def volume(counts, intervals):
    return prod(comb(count + end - start - 1, end - start - 1)
                for count, (start, end) in zip(counts, intervals))


def minimum_profile(order, counts, intervals):
    profile = [0] * (order - 2)
    for count, (start, _) in zip(counts, intervals):
        profile[start - 3] = count
    return tuple(profile)


def check_full(order, profiles):
    checks = 0
    energy_counts = Counter(map(profile_energy, profiles))
    prefix_size = list(accumulate(energy_counts[energy]
                                  for energy in range(comb(order, 2) + 1)))
    for step in (2, 3, 5):
        intervals = partition(3, order, lambda start: max(step, start // 4))
        observed = Counter(grouped(profile, intervals) for profile in profiles)
        volumes = {counts: volume(counts, intervals) for counts in observed}
        for counts, amount in observed.items():
            assert minimum_profile(order, counts, intervals) in profiles
            assert amount <= volumes[counts]
            shifted = counts[1:] + (0,)
            assert observed[shifted] == volumes[shifted]
            checks += 1
        intervals_by_energy = sorted((hull_energy(counts, intervals), counts)
                                     for counts in observed)
        checked_prefixes = set()
        for energy, _ in intervals_by_energy:
            if energy in checked_prefixes:
                continue
            checked_prefixes.add(energy)
            admitted = [candidate for minimum, candidate in intervals_by_energy
                        if minimum <= energy]
            lower = {candidate[1:] + (0,) for candidate in admitted}
            assert sum(volumes[candidate] for candidate in lower) <= prefix_size[energy]
            assert prefix_size[energy] <= sum(volumes[candidate] for candidate in admitted)
    return checks


def check_energy(order, profiles):
    guard = 5
    singleton_count = guard - 2
    intervals = [(rank, rank + 1) for rank in range(3, guard + 1)]
    intervals += partition(guard + 1, order, lambda start: max(2, start // 3))
    observed = Counter(grouped(profile, intervals) for profile in profiles)
    volumes = {counts: volume(counts, intervals) for counts in observed}
    energy_hulls = {counts: (hull_energy(counts, intervals),
                            hull_energy(counts, intervals, right=True))
                    for counts in observed}
    energy_counts = Counter(map(profile_energy, profiles))
    checks = 0
    for energy, amount in energy_counts.items():
        admitted = [counts for counts, (minimum, maximum) in energy_hulls.items()
                    if minimum <= energy <= maximum]
        upper = sum(volumes[counts] for counts in admitted)
        assert upper >= amount
        outputs = set()
        lost_fibers = Counter()
        for counts in admitted:
            right_of_guard = counts[singleton_count:]
            shifted = (counts[:singleton_count - 1]
                       + (counts[singleton_count - 1] + right_of_guard[0],)
                       + right_of_guard[1:] + (0,))
            assert energy_hulls[shifted][1] <= energy
            assert observed[shifted] == volumes[shifted]
            outputs.add(shifted)
            lost_fibers[shifted] += 1
        assert max(lost_fibers.values(), default=0) <= comb(order, 2) + 1
        assert sum(volumes[counts] for counts in outputs) <= sum(
            size for level, size in energy_counts.items() if level <= energy
        )
        checks += 1
    return checks


def main():
    directory = Path(__file__).resolve().parents[1] / "b-catalogs"
    full_checks = energy_checks = 0
    for order in (16, 17, 18):
        given_order, profiles = load_catalog(directory / f"b-catalog-{order}.txt")
        assert given_order == order
        full_checks += check_full(order, profiles)
        energy_checks += check_energy(order, profiles)
    print(f"Full-band type checks: PASS on {full_checks} types")
    print(f"Exact-energy aggregation checks: PASS on {energy_checks} layers")


if __name__ == "__main__":
    main()
