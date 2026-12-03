"""Check the exact five-window dual and all fifteen four-window primal laws."""

import argparse
import json
from fractions import Fraction as Q
from importlib import import_module
from itertools import combinations, product
from math import lcm
from pathlib import Path


four = import_module("verify-four-clipped-windows")


def project(values, groups):
    return [sum(values[i] for i in group) for group in groups]


def elementary_maps(dimension):
    deletions = {tuple((i,) for i in range(dimension) if i != omitted) for omitted in range(dimension)}
    merges = {
        tuple((i, right) if i == left else (i,) for i in range(dimension) if i != right)
        for left, right in combinations(range(dimension), 2)
    }
    return deletions | merges


def verify_dual(dual, carriers, flags):
    incidence = tuple(map(Q, dual["Y"]))
    dimension = len(incidence)
    assert dimension == len(carriers) == len(flags)
    pair, clipped = {}, []
    for kind, (first, second), entry in dual["prices"]:
        value = Q(entry)
        assert value > 0
        if kind == "pair":
            assert 0 <= first <= second < dimension
            pair[first, second] = value
        else:
            assert kind == "clip" and 0 <= second < len(four.BRANCHES)
            assert all(bit in (0, 1) for bit in first) and len(first) == dimension and sum(first)
            a, b = map(Q, four.BRANCHES[second])
            clipped.append((tuple(i for i, bit in enumerate(first) if bit), value, a, b))
    unscaled = [*incidence, *pair.values()]
    unscaled.extend(term for _, c, a, b in clipped for term in (c, 2 * a * c, 2 * b * c))
    scale = lcm(*(value.denominator for value in unscaled))
    linear = tuple(int(scale * p) for p in incidence)
    integer_pairs = [(i, j, int(scale * price)) for (i, j), price in pair.items()]
    integer_clips = [(indices, int(scale * c), int(scale * 2 * a * c), int(scale * 2 * b * c))
                     for indices, c, a, b in clipped]

    def point(load):
        result = sum(p * k for p, k in zip(linear, load))
        for i, j, weight in integer_pairs:
            result -= weight * load[i] * (load[j] - (i == j))
        for indices, quadratic, slope, offset in integer_clips:
            total = sum(load[i] for i in indices)
            result -= max(0, quadratic * total * (total - 1) + slope * total - offset)
        return result

    def pure(i, multiplicity):
        return point(tuple(multiplicity if j == i else 0 for j in range(dimension)))

    peaks = []
    for i in range(dimension):
        assert (i, i) in pair or any(i in indices for indices, *_ in clipped)
        k = 0
        while pure(i, k + 1) > pure(i, k):
            k += 1
        peaks.append((k, pure(i, k)))
    total_peak = sum(value for _, value in peaks)
    limits = []
    for i, (k, value) in enumerate(peaks):
        while pure(i, k) + total_peak - value > scale:
            k += 1
        limits.append(k)

    # Concavity in each pure coordinate and superadditivity of positive clipped charges
    # cover everything outside this box.
    maximum = max(point(load) for load in product(*(range(k) for k in limits)))
    assert maximum <= scale
    bound = sum(y * f for y, f in zip(incidence, flags))
    bound -= sum(price * carriers[i] * carriers[j] for (i, j), price in pair.items())
    bound -= sum(c * sum(carriers[i] for i in indices)**2 for indices, c, _, _ in clipped)
    print("full lower bound", bound, "box", limits, flush=True)
    return bound


def verify(filename):
    filename = Path(__file__).with_name(filename)
    data = json.loads(filename.read_text(encoding="utf-8"))
    carriers = tuple(Q(w, sum(data["weights"])) for w in data["weights"])
    flags = tuple(a * Q(k) for a, k in zip(carriers, data["ranks"]))
    dimension = len(carriers)
    budget = Q(data["budget"])
    assert verify_dual(data["dual"], carriers, flags) > budget
    assert sum(flags) < 3 * budget
    observed = set()
    raw = 0
    for record in data["laws"]:
        groups = tuple(map(tuple, record["groups"]))
        law = [(tuple(x), Q(w)) for x, w in record["law"]]
        assert all(w > 0 and all(k >= 0 for k in x) for x, w in law)
        assert 0 < sum(w for _, w in law) == Q(record["mass"]) < budget
        counts, moments = project(carriers, groups), project(flags, groups)
        four.check_law(law, counts, moments, len(groups) == dimension - 1)
        if len(groups) == dimension:
            assert groups == tuple((i,) for i in range(dimension))
            raw += 1
        else:
            assert len(groups) == dimension - 1 and groups not in observed
            observed.add(groups)
            gap = four.thinning_bernstein(law, counts, record.get("degrees", (2,) * len(groups)))
            assert gap >= 0, (groups, gap)
            print(groups, "mass", record["mass"], "minimum Bernstein coefficient", gap, flush=True)
    assert raw == 1 and observed == elementary_maps(dimension)
    print("PASS", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness", default="five-window-witness.json")
    verify(parser.parse_args().witness)
