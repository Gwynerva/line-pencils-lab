from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb


def binomial(top, bottom):
    if 0 <= bottom <= top:
        return comb(top, bottom)
    return 0


def exact_count(rank, minimum, overlap, donors):
    capacity = rank + overlap
    unpaired = minimum - overlap
    mirrored = (capacity - 1) // 2 - minimum + 1
    total = 0
    for leading_count in range(donors + 1):
        ways = binomial(leading_count + unpaired - 1, unpaired - 1)
        free = donors - leading_count
        for high_count in range(free + 1):
            bottom_budget = 2 * free - high_count
            if capacity % 2:
                count = (
                    binomial(high_count + mirrored - 1, mirrored - 1)
                    * binomial(bottom_budget + mirrored, mirrored)
                    - binomial(high_count + mirrored, mirrored + 1)
                    * binomial(bottom_budget + mirrored - 1, mirrored - 2)
                )
            else:
                count = (
                    binomial(high_count + mirrored - 1, mirrored - 1)
                    * binomial(bottom_budget + mirrored + 1, mirrored + 1)
                    - binomial(high_count + mirrored, mirrored + 1)
                    * binomial(bottom_budget + mirrored, mirrored - 1)
                )
            total += ways * count
    return total


@lru_cache(maxsize=None)
def feasible(items, capacity, donors):
    if not items:
        return True
    if len(items) > 2 * donors:
        return False
    rest = items[:-1]
    largest = items[-1]
    if feasible(rest, capacity, donors - 1):
        return True
    for index, rank in enumerate(rest):
        if largest + rank > capacity:
            break
        if feasible(rest[:index] + rest[index + 1 :], capacity, donors - 1):
            return True
    return False


def check_counts():
    profiles_tested = 0
    for minimum in range(2, 5):
        for rank in range(2 * minimum + 1, 2 * minimum + 6):
            for overlap in range(2):
                for donors in range(5):
                    found = 0
                    for count in range(2 * donors + 1):
                        for items in combinations_with_replacement(
                            range(minimum, rank + 1), count
                        ):
                            profiles_tested += 1
                            found += feasible(items, rank + overlap, donors)
                    expected = exact_count(rank, minimum, overlap, donors)
                    assert found == expected, (minimum, rank, overlap, donors, found, expected)
    print(f"Confirmed binomial count against {profiles_tested} small profiles.")


if __name__ == "__main__":
    check_counts()
