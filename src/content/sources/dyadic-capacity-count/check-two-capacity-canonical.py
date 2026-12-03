"""Small exhaustive check of the two-capacity recognition criterion."""

from itertools import combinations_with_replacement


def local_profiles(capacity, pair_cap, rank_count):
    visible = list(range(4, capacity + 1))
    for objects in ((), *((k,) for k in visible), *combinations_with_replacement(visible, 2)):
        if len(objects) == 2 and sum(objects) > pair_cap:
            continue
        h = [0] * rank_count
        for k in objects:
            h[k - 4] += 1
        yield tuple(h)


def exact_profiles(long_count, short_count, short_size, slack):
    long_size = 2 * short_size - 1
    width = long_size - 3
    profiles = {tuple([0] * width)}
    for count, size in ((long_count, long_size), (short_count, short_size)):
        templates = list(local_profiles(size, size + slack, width))
        for _ in range(count):
            profiles = {
                tuple(a + b for a, b in zip(profile, local))
                for profile in profiles
                for local in templates
            }
    return profiles


def recognized(profile, long_count, short_count, short_size, slack):
    long_size = 2 * short_size - 1
    t = (0,) * 4 + profile
    long_used = sum(t[short_size + 1 :])
    if long_used > long_count:
        return False
    long_left = long_count - long_used

    backlog = 0
    remaining = [0] * (short_size + 1)
    for k in range(short_size, 3, -1):
        high_rank = long_size + slack - k
        backlog += t[high_rank] if high_rank > short_size else 0
        matched = min(t[k], backlog)
        backlog -= matched
        remaining[k] = t[k] - matched

    highest = remaining[short_size]
    remaining[short_size] = 0
    others = sum(remaining)
    short_pair_cap = short_size + slack
    deficiency = max(
        [0]
        + [
            sum(remaining[k:]) - sum(remaining[: short_pair_cap - k + 1])
            for k in range(short_pair_cap // 2 + 1, short_size)
        ]
    )
    pairs = (others - deficiency) // 2

    if slack:
        return highest + others <= 2 * long_left + short_count + min(short_count, pairs)

    long_highest = min(highest, long_left)
    short_left = short_count - highest + long_highest
    return short_left >= 0 and others <= (
        2 * long_left - long_highest + short_left + min(short_left, pairs)
    )


def compositions(width, budget):
    if width == 0:
        yield ()
        return
    for first in range(budget + 1):
        for rest in compositions(width - 1, budget - first):
            yield (first,) + rest


if __name__ == "__main__":
    checked = 0
    for short_size in range(5, 11):
        max_count = 2 if short_size <= 7 else 1
        for long_count in range(max_count + 1):
            for short_count in range(max_count + 1):
                budget = 2 * (long_count + short_count)
                for slack in (0, 1):
                    expected = exact_profiles(long_count, short_count, short_size, slack)
                    for h in compositions(2 * short_size - 4, budget):
                        assert recognized(h, long_count, short_count, short_size, slack) == (h in expected), (
                            h,
                            long_count,
                            short_count,
                            short_size,
                            slack,
                        )
                        checked += 1
    print(f"Checked {checked} small profiles with disjoint or one-point-intersecting pairs.")
