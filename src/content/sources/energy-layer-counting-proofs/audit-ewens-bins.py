"""Verify finite Ewens cycle expectations and evaluate the affine-layer coefficient."""

from fractions import Fraction
from itertools import permutations
from math import comb, expm1, log


def cycle_lengths(permutation):
    unseen = set(range(len(permutation)))
    sizes = []
    while unseen:
        first = next(iter(unseen))
        point = first
        size = 0
        while point in unseen:
            unseen.remove(point)
            size += 1
            point = permutation[point]
        assert point == first
        sizes.append(size)
    return sizes


def check_expectations():
    checked = 0
    for order in range(2, 8):
        cycles = [cycle_lengths(p) for p in permutations(range(order))]
        for theta in range(1, 6):
            normalizer = 0
            energy = 0
            counts = [0] * (order + 1)
            for lengths in cycles:
                weight = theta ** len(lengths)
                normalizer += weight
                for length in lengths:
                    counts[length] += weight
                    energy += weight * comb(length, 2)
            assert Fraction(energy, normalizer) == Fraction(comb(order, 2), theta + 1)
            for length in range(1, order + 1):
                predicted = Fraction(theta, length)
                for i in range(1, theta):
                    predicted *= Fraction(order - length + i, order + i)
                assert Fraction(counts[length], normalizer) == predicted
                checked += 1
    return checked


def coefficient(rho):
    if rho == 0.5:
        return 2.0
    low, high = 1e-4, 1 / rho
    for _ in range(90):
        b = (low + high) / 2
        found = 1 / b - 1 / expm1(b)
        if found > rho:
            low = b
        else:
            high = b
    a = high / expm1(high)
    return 3 - a - log(a + high)


if __name__ == "__main__":
    print(f"Finite Ewens conditional cycle expectations: PASS on {check_expectations()} cases")
    print("rho affine_coefficient Euler_gap")
    for rho in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
        value = coefficient(rho)
        print(f"{rho:.2f} {value:.10f} {3 + log(rho) - value:.10g}")
