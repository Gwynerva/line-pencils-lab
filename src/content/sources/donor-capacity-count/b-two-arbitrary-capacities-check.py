from functools import lru_cache
from itertools import combinations_with_replacement, product


def fits(first, second, size, overlap):
    return first <= size and second <= size and first + second <= size + overlap


@lru_cache(maxsize=None)
def matching_cost(items, large, small, large_overlap, small_overlap):
    if not items:
        return 0
    high = items[-1]
    costs = []
    for index, low in enumerate(items[:-1]):
        if not fits(high, low, large, large_overlap):
            break
        rest = items[:index] + items[index + 1 : -1]
        child = matching_cost(rest, large, small, large_overlap, small_overlap)
        if child is not None:
            costs.append(child + (not fits(high, low, small, small_overlap)))
    return min(costs) if costs else None


def greedy_cost(items, large, small, large_overlap, small_overlap):
    ranks = list(items)
    expensive = 0
    while ranks:
        high = ranks.pop()
        for size, overlap in [(small, small_overlap), (large, large_overlap)]:
            partners = [
                index for index, low in enumerate(ranks) if fits(high, low, size, overlap)
            ]
            if partners:
                ranks.pop(partners[-1])
                if (size, overlap) != (small, small_overlap):
                    expensive += 1
                break
        else:
            return None
    return expensive


def phase_cost(items, large, small, large_overlap, small_overlap):
    upper = large + large_overlap
    lower = small + small_overlap
    delay = upper - lower
    assert delay > 0
    counts = [0] * (upper + 1)
    for rank in items:
        counts[rank] += 1
    terminal = (upper - 1) // 2
    cheap_stock = 0
    expensive_stock = 0
    expense = 0
    walk = [0]
    expired = set()

    def remaining(rank, step):
        if rank > step:
            return counts[rank]
        return max(0, min(walk[rank + 1 : step + 2]) - walk[rank])

    for step in range(terminal + 1):
        candidate = step - delay
        releases = []
        if candidate > 0:
            releases.append(candidate)
        if step == delay + small_overlap:
            releases.append(0)
        for rank in releases:
            transfer = remaining(rank, step - 1)
            expired.add(rank)
            cheap_stock += transfer
            expensive_stock -= transfer

        high = upper - step
        cheap_pairs = min(cheap_stock, counts[high])
        expensive_pairs = counts[high] - cheap_pairs
        cheap_stock -= cheap_pairs
        expensive_stock += counts[step] - expensive_pairs
        if expensive_stock < 0:
            return None
        expense += expensive_pairs
        walk.append(walk[-1] + counts[step] - expensive_pairs)

    carry = 0
    for high in range(upper // 2, lower // 2, -1):
        if high <= small:
            candidate = lower - high
            releases = [candidate] if candidate not in expired else []
            if high == small and 0 not in expired and candidate != 0:
                releases.append(0)
            for rank in releases:
                cheap_stock += remaining(rank, terminal)
                expired.add(rank)

        count = remaining(high, terminal)
        if carry and count:
            count -= 1
            carry = 0
        cheap_pairs = min(count, cheap_stock)
        cheap_stock -= cheap_pairs
        count -= cheap_pairs
        expense += (count + 1) // 2
        if count % 2:
            carry = 1

    return expense


def check_all():
    checked = 0
    for large in range(3, 11):
        for small in range(2, large + 1):
            for large_overlap, small_overlap in product(range(2), repeat=2):
                if large + large_overlap <= small + small_overlap:
                    continue
                for donors in range(4):
                    for length in range(2 * donors + 1):
                        for positive in combinations_with_replacement(range(2, large + 1), length):
                            items = (0,) * (2 * donors - length) + positive
                            case = (items, large, small, large_overlap, small_overlap)
                            expected = matching_cost(*case)
                            assert greedy_cost(*case) == expected, (case, expected)
                            assert phase_cost(*case) == expected, (case, expected, phase_cost(*case))
                            checked += 1
    print(f"Confirmed both phases and greedy matching on {checked} instances.")


if __name__ == "__main__":
    check_all()
