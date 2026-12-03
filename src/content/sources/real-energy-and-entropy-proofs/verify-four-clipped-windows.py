"""Verify a four-window obstruction and its ten separate three-window witnesses."""

import json
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path


BRANCHES = ((1, 3), (Q(7, 3), Q(25, 3)), (Q(37, 9), Q(155, 9)), (5, Q(203, 9)), (6, Q(266, 9)))
CUBICS = ((Q(203, 30), Q(3000, 41209)), (Q(133, 18), Q(1296, 17689)))
Y = (Q(1, 4), Q(1, 2), Q(5, 6), Q(1))
PAIR_WEIGHTS = {(0, 1): Q(1, 12), (0, 2): Q(1, 6), (0, 3): Q(1, 4),
                (1, 1): Q(1, 12), (1, 2): Q(1, 3), (1, 3): Q(1, 2),
                (2, 2): Q(1, 3), (2, 3): Q(5, 6), (3, 3): Q(1, 2)}
CROSS_WEIGHTS = ((Q(1, 72), 1, 3), (Q(3, 3344), 6, Q(266, 9)))


def charge(load, slope, offset):
    return max(0, load * (load - 1) + 2 * slope * load - 2 * offset)


def point_dual(load):
    incidence = sum(y * d for y, d in zip(Y, load))
    pair = sum(q * load[i] * (load[j] - int(i == j)) for (i, j), q in PAIR_WEIGHTS.items())
    crossed = sum(weight * charge(load[0], a, b) for weight, a, b in CROSS_WEIGHTS)
    return incidence - pair - crossed


def global_point_bound():
    def univariate(i, degree):
        return point_dual(tuple(degree if coordinate == i else 0 for coordinate in range(4)))

    peaks = []
    maxima = []
    for i in range(4):
        degree = 0
        while univariate(i, degree + 1) > univariate(i, degree):
            degree += 1
        peaks.append(degree)
        maxima.append(univariate(i, degree))

    limits = []
    for i, peak in enumerate(peaks):
        cutoff = peak
        while univariate(i, cutoff) + sum(maxima) - maxima[i] > 1:
            cutoff += 1
        limits.append(cutoff)

    worst = max(point_dual(load) for load in product(*(range(limit) for limit in limits)))
    assert worst == 1
    return limits


def check_law(law, carriers, flags, clipped):
    assert tuple(sum(load[i] * weight for load, weight in law) for i in range(len(carriers))) == tuple(flags)
    for i in range(len(carriers)):
        for j in range(i, len(carriers)):
            pair = sum(weight * load[i] * (load[j] - int(i == j)) for load, weight in law)
            assert pair <= carriers[i] * carriers[j]
    if not clipped:
        return
    for mask in product((0, 1), repeat=len(carriers)):
        budget = sum(m * a for m, a in zip(mask, carriers))**2
        for slope, offset in BRANCHES:
            amount = sum(weight * charge(sum(m * d for m, d in zip(mask, load)), slope, offset)
                         for load, weight in law)
            assert amount <= budget


def hypergeom(b, d, u, k):
    if k > d or not 0 <= u - k <= b - d:
        return Q(0)
    return Q(comb(d, k) * comb(b - d, u - k), comb(b, u))


def thinning_bernstein(law, carriers, degree_floor):
    order = len(carriers)
    degrees = [max(2, degree_floor[i], max(load[i] for load, _ in law)) for i in range(order)]
    minima = []
    maximum = max(sum(load) for load, _ in law)
    charge_lookup = [[charge(n, a, b) for n in range(maximum + 1)] for a, b in BRANCHES]
    for threshold, beta in CUBICS:
        if threshold <= maximum:
            tangent = [max(threshold, Q(k)) for k in range(maximum + 1)]
            charge_lookup.append([max(0, k * (k - 1) + 3 * beta * z**2 * k - 2 * beta * z**3)
                                  for k, z in enumerate(tangent)])
    for index in product(*(range(d + 1) for d in degrees)):
        rhs = sum(carriers[i]**2 * Q(index[i] * (index[i] - 1), degrees[i] * (degrees[i] - 1))
                  for i in range(order))
        rhs += sum(2 * carriers[i] * carriers[j] * Q(index[i] * index[j], degrees[i] * degrees[j])
                   for i in range(order) for j in range(i + 1, order))
        lhs = [Q(0)] * len(charge_lookup)
        for load, weight in law:
            for kept in product(*(range(d + 1) for d in load)):
                probability = weight
                for b, d, u, k in zip(degrees, load, index, kept):
                    probability *= hypergeom(b, d, u, k)
                    if not probability:
                        break
                if probability:
                    for branch, values in enumerate(charge_lookup):
                        lhs[branch] += probability * values[sum(kept)]
        minima.append(min(rhs - value for value in lhs))
    return min(minima)


def verify():
    source = Path(__file__).with_name("four-window-witness.json")
    records = json.loads(source.read_text(encoding="utf-8"))
    total = sum(records["weights"])
    carriers = tuple(Q(w, total) for w in records["weights"])
    flags = tuple(a * Q(k) for a, k in zip(carriers, records["ranks"]))
    budget = Q(records["budget"])
    bound = sum(y * s for y, s in zip(Y, flags))
    bound -= sum(weight * carriers[i] * carriers[j] for (i, j), weight in PAIR_WEIGHTS.items())
    bound -= sum(weight for weight, _, _ in CROSS_WEIGHTS) * carriers[0]**2
    assert bound > budget
    assert sum(flags) < 3 * budget
    print("full lower bound", bound, "budget", budget, "overlap box", global_point_bound(), flush=True)
    for record in records["laws"]:
        groups = record["groups"]
        projected_carriers = [sum(carriers[i] for i in group) for group in groups]
        projected_flags = [sum(flags[i] for i in group) for group in groups]
        law = [(tuple(load), Q(weight)) for load, weight in record["law"]]
        clipped = len(groups) == 3
        check_law(law, projected_carriers, projected_flags, clipped)
        assert sum(w for _, w in law) == Q(record["mass"]) < budget
        if clipped:
            gap = thinning_bernstein(law, projected_carriers, record.get("bernstein_degrees", (2, 2, 2)))
            assert gap >= 0, (groups, gap)
            print(groups, record["mass"], "Bernstein gap", gap, flush=True)
        else:
            print("raw", record["mass"], flush=True)


if __name__ == "__main__":
    verify()
