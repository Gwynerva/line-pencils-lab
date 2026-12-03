"""Verify small trades in the projective-geometry BIBD of order 40."""

import argparse
import itertools
import json
import random
from collections import Counter


def norm(v):
    a = next(x for x in v if x)
    return tuple((a * x) % 3 for x in v)


def projective_geometry():
    points = sorted({norm(v) for v in itertools.product(range(3), repeat=4) if any(v)})
    index = {v: i for i, v in enumerate(points)}

    def line(a, b):
        a, b = norm(a), norm(b)
        plus = norm(tuple((x + y) % 3 for x, y in zip(a, b)))
        minus = norm(tuple((x - y) % 3 for x, y in zip(a, b)))
        return frozenset(index[p] for p in (a, b, plus, minus))

    lines = {line(a, b) for a, b in itertools.combinations(points, 2)}
    return points, index, line, lines


def switch_blocks(original, planes, maps):
    remaining = set(original)
    addition = set()
    for plane, mapping in zip(planes, maps):
        internal = {block for block in original if block <= plane}
        remaining -= internal
        addition |= {frozenset(mapping[i] for i in block) for block in internal}
    return remaining | addition


def verify(blocks, deficits):
    expected = Counter({pair: 1 for pair in itertools.combinations(range(40), 2)})
    pair_counts = Counter(pair for block in blocks for pair in itertools.combinations(sorted(block), 2))
    if pair_counts != expected:
        raise ValueError("the blocks do not partition the 780 pairs")
    if Counter(map(len, blocks)) != Counter({4: 130 - deficits, 3: 2 * deficits}):
        raise ValueError("unexpected histogram")


def replace_pentagon(blocks, stars):
    meets = {}
    for i, j in itertools.combinations(range(5), 2):
        common = stars[i] & stars[j]
        if len(common) != 1:
            raise ValueError("disjoint or equal stars")
        meets[i, j] = next(iter(common))
    if len(set(meets.values())) != 10:
        raise ValueError("three stars are concurrent")
    triangles = {frozenset((meets[i, j], meets[i, k], meets[j, k]))
                 for i, j, k in itertools.combinations(range(5), 3)}
    return (blocks - set(stars)) | triangles


def fixed_trade(points, index, line, original, planes):
    q, v, w = (1, 1, 1, 0), (0, 1, 2, 0), (0, 1, 2, 1)
    external = (line(q, v), line(q, w))
    shared = {(i, j): index[tuple(int(k in {0, 1, 2} - {i, j}) for k in range(4))]
              for i, j in itertools.combinations(range(3), 2)}
    maps = []
    chosen_lines = []
    for i in range(3):
        rest = [j for j in range(3) if j != i]
        groups = [planes[i] & planes[j] for j in rest]
        centre = groups[0] & groups[1]
        inside = [block for block in original if block <= planes[i] and not block & centre]
        source = min(inside, key=lambda group: tuple(sorted(group)))
        mapping = {}
        for j, group in zip(rest, groups):
            mapping[next(iter(source & group))] = shared[tuple(sorted((i, j)))]
        external_traces = [next(iter(block & planes[i])) for block in external]
        mapping.update(zip(sorted(source - set.union(set(groups[0]), set(groups[1]))), external_traces))
        classes = [centre, groups[0] - centre, groups[1] - centre, planes[i] - (groups[0] | groups[1])]
        for group in classes:
            mapping.update(zip(sorted(group - mapping.keys()), sorted(group - set(mapping.values()))))
        maps.append(mapping)
        chosen_lines.append(frozenset(mapping[x] for x in source))
    switched = switch_blocks(original, planes, maps)
    stars = tuple(chosen_lines) + external
    verify(switched, 0)
    design = replace_pentagon(switched, stars)
    verify(design, 5)
    return design, stars


def pentagon_scaffolds(original, planes):
    exterior = [line for line in original if all(len(line & plane) == 1 for plane in planes)
                and len(set.union(*(set(line & plane) for plane in planes))) == 3]
    choices = [(planes[i] & planes[j]) - (planes[0] & planes[1] & planes[2])
               for i, j in itertools.combinations(range(3), 2)]
    result = []
    for a, b in itertools.combinations(exterior, 2):
        if len(a & b) != 1 or any(a & b & plane for plane in planes):
            continue
        for p01, p02, p12 in itertools.product(*map(sorted, choices)):
            inside = ((a | b) & planes[0] | {p01, p02},
                      (a | b) & planes[1] | {p01, p12},
                      (a | b) & planes[2] | {p02, p12})
            result.append(tuple(inside) + (a, b))
    return result


def disjoint_pentagons(original, planes, tries):
    generator = random.Random(14465)
    classes = []
    for i in range(3):
        a, b = [planes[i] & planes[j] for j in range(3) if j != i]
        classes.append(tuple(map(sorted, (a & b, a - b, b - a, planes[i] - (a | b)))))
    scaffolds = pentagon_scaffolds(original, planes)
    for _ in range(tries):
        maps = []
        for plane_classes in classes:
            mapping = {}
            for vertices in plane_classes:
                shuffled = generator.sample(vertices, len(vertices))
                mapping.update(zip(vertices, shuffled))
            maps.append(mapping)
        host = switch_blocks(original, planes, maps)
        pentagons = [blocks for blocks in scaffolds if all(block in host for block in blocks)]
        for chosen in itertools.combinations(pentagons, 3):
            if len(set(itertools.chain.from_iterable(chosen))) == 15:
                verify(host, 0)
                design = host
                for stars in chosen:
                    design = replace_pentagon(design, stars)
                verify(design, 15)
                return design, chosen, maps
    return None


def output(blocks, trade):
    return {"size_counts": dict(Counter(map(len, blocks))),
            "trade": [sorted(block) for block in trade],
            "blocks": sorted(map(sorted, blocks))}


def double_hole_trade(points, original):
    shared = frozenset(i for i, point in enumerate(points) if point[:2] == (0, 0))
    planes = [frozenset(i for i, point in enumerate(points) if point[0] == 0)]
    planes += [frozenset(i for i, point in enumerate(points) if point[1] == slope * point[0] % 3)
               for slope in range(3)]
    groups = [sorted(plane - shared) for plane in planes]
    reps = ((0, 2, 4, 5), (0, 3, 6, 6), (0, 4, 7, 2), (0, 5, 8, 7),
            (0, 6, 2, 8), (0, 7, 5, 3), (0, 8, 3, 4), (2, 6, 8, 5),
            (4, 4, 4, 4), (4, 6, 5, 7), (6, 7, 6, 7), (8, 8, 8, 8))
    tau = (1, 0, 3, 2, 5, 4, 7, 6, 8)
    rows = {r[i:] + r[:i] for seed in reps for r in (seed, tuple(tau[x] for x in seed))
            for i in range(4)}
    if len(rows) != 73:
        raise ValueError("the double-hole array has the wrong number of rows")
    inside = {block for block in original if any(block <= plane for plane in planes)}
    blocks = inside | {frozenset(group[x] for group, x in zip(groups, row)) for row in rows}

    grid_points = tuple(p for p in itertools.product(range(3), repeat=2) if any(p))
    opposites = sorted({frozenset((p, tuple((-x) % 3 for x in p))) for p in grid_points},
                       key=lambda pair: tuple(sorted(pair)))
    gdd = set()
    for a, b in itertools.combinations(grid_points, 2):
        c = tuple((-x - y) % 3 for x, y in zip(a, b))
        if any(c):
            gdd.add(frozenset((a, b, c)))
    for hole in range(2):
        point_map = {}
        for i, pair in enumerate(opposites):
            point_map.update(zip(sorted(pair), groups[i][2 * hole:2 * hole + 2]))
        blocks |= {frozenset(point_map[p] for p in block) for block in gdd}
    verify(blocks, 8)
    return blocks, reps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=0, help="search for three disjoint pentagons")
    args = parser.parse_args()
    points, index, line, original = projective_geometry()
    planes = [frozenset(i for i, point in enumerate(points) if point[j] == 0) for j in range(3)]
    blocks, trade = fixed_trade(points, index, line, original, planes)
    result = {"d5": output(blocks, trade)}
    blocks, reps = double_hole_trade(points, original)
    result["d8"] = output(blocks, ())
    result["d8"]["orbit_representatives"] = reps
    if args.trials:
        found = disjoint_pentagons(original, planes, args.trials)
        if found is not None:
            blocks, choices, maps = found
            result["d15"] = output(blocks, itertools.chain.from_iterable(choices))
            result["d15"]["maps"] = maps
        else:
            result["d15"] = None
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
