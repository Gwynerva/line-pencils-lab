"""Verify the explicit low-rank and four exceptional saturated order-40 profiles."""

import itertools
import json
from collections import Counter
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parent
PAIRS = set(itertools.combinations(range(40), 2))


def type_6_6_6_2():
    blocks = {tuple(sorted((i, 6 + (i + x) % 6, 12 + (i + y) % 6)))
              for i in range(6) for x, y in enumerate((0, 2, 4, 1, 3))}
    cross = {(a, b) for a, b in itertools.combinations(range(18), 2) if a // 6 != b // 6}
    remaining = cross - {e for block in blocks for e in itertools.combinations(block, 2)}
    for seed in range(18):
        if not any(seed in edge for edge in remaining):
            continue
        current = seed
        color = 0
        cycle_length = 0
        while True:
            edge = min(edge for edge in remaining if current in edge)
            remaining.remove(edge)
            blocks.add(edge + (18 + color,))
            current = edge[1] if edge[0] == current else edge[0]
            color ^= 1
            cycle_length += 1
            if current == seed:
                break
        if cycle_length != 6:
            raise ValueError("unexpected leftover cycle")
    return blocks


def type_12_12_12_4():
    return {tuple((2 * a + x, 2 * b + y, 2 * c + (x ^ y)))
            for a, b, c in type_6_6_6_2() for x, y in itertools.product(range(2), repeat=2)}


def group_12(quartets):
    if quartets == 0:
        blocks = {tuple(sorted((x + offset) % 13 for x in seed))
                  for seed in ((0, 1, 4), (0, 2, 7)) for offset in range(13)}
        return {block for block in blocks if 12 not in block}
    blocks = {(a, 4 + b, 8 + (a + b) % 4) for a, b in itertools.product(range(4), repeat=2)}
    for i in range(3):
        blocks.add(tuple(range(4 * i, 4 * i + (4 if i < quartets else 3))))
    return blocks


def low_quartet_witness(quartets):
    q, remainder = divmod(quartets, 3)
    demand = [3] * q + ([2] if remainder == 2 else [])
    demand += [0] * (3 - len(demand))
    blocks = type_12_12_12_4()
    for i, size in enumerate(demand):
        blocks |= {tuple(12 * i + v for v in group) for group in group_12(size)}
    blocks.add((36, 37, 38, 39) if remainder == 1 else (36, 37, 38))
    return blocks


def verify(blocks, counts, complete):
    bits = Counter(e for block in blocks for e in itertools.combinations(sorted(block), 2))
    if any(n != 1 for n in bits.values()) or set(bits) - PAIRS:
        raise ValueError("bad pair multiplicities")
    if complete and set(bits) != PAIRS:
        raise ValueError("the packing is not a decomposition")
    if Counter(map(len, blocks)) != Counter(counts):
        raise ValueError("unexpected profile")


def verify_top_hole_fragments():
    hole = {e for e in itertools.combinations(range(8), 2) if e[0] // 2 != e[1] // 2}
    triangle_core = {(1, 2, 5), (1, 3, 6), (1, 4, 7)}
    one_quad = triangle_core | {(0, 2, 4, 6), (3, 5, 7)}
    two_quads = triangle_core | {(0, 2, 4, 6), (0, 3, 5, 7)}
    for blocks, needed in ((one_quad, 6), (two_quads, 3)):
        pairs = Counter(e for block in blocks for e in itertools.combinations(block, 2))
        if not set(pairs) <= hole or any(n != 1 for n in pairs.values()) or len(hole - set(pairs)) != needed:
            raise ValueError("bad local group transversal")


def maximum_triangles(quartets):
    if 0 <= quartets <= 9:
        return (760 - 4 * quartets) // 3
    if 10 <= quartets <= 126:
        return 260 - 2 * quartets
    return {127: 4, 128: 3, 129: 1, 130: 0}[quartets]


def main():
    low = {}
    for t4 in range(10):
        blocks = low_quartet_witness(t4)
        t3 = maximum_triangles(t4)
        verify(blocks, {4: t4, 3: t3}, complete=False)
        low[t4] = t3
    verify_top_hole_fragments()

    switch = runpy.run_path(str(ROOT / "abstract-switch-40.py"))
    points, index, line, original = switch["projective_geometry"]()
    planes = [frozenset(i for i, p in enumerate(points) if p[j] == 0) for j in range(3)]
    d5, _ = switch["fixed_trade"](points, index, line, original, planes)
    d8, _ = switch["double_hole_trade"](points, original)
    d9 = json.loads((ROOT / "abstract-d9-certificate.json").read_text(encoding="utf-8"))
    d15 = json.loads((ROOT / "abstract-switch-certificates.json").read_text(encoding="utf-8-sig"))["d15"]
    for d, blocks in ((5, d5), (8, d8), (9, d9["blocks"]), (15, d15["blocks"])):
        verify(blocks, {4: 130 - d, 3: 2 * d}, complete=True)
    verify(d9["source_host"], {4: 130}, complete=True)
    host = {tuple(block) for block in d9["source_host"]}
    removed = {tuple(block) for block in d9["removed"]}
    added = {tuple(block) for block in d9["added"]}
    if not removed <= host or (host - removed) | added != {tuple(block) for block in d9["blocks"]}:
        raise ValueError("nine-quartet trade does not reproduce the certified packing")
    # Check that the added triangles in the local nine-quartet trade use its edges exactly.
    before = Counter(e for block in d9["removed"] for e in itertools.combinations(block, 2))
    after = Counter(e for block in d9["added"] for e in itertools.combinations(block, 2))
    if before != after:
        raise ValueError("nine-quartet trade does not preserve its edges")
    print(json.dumps({"low_quartets": low, "verified_saturated_deficits": [5, 8, 9, 15],
                      "max_rank_at_most_four": sum(maximum_triangles(t4) + 1 for t4 in range(131))},
                     sort_keys=True))


if __name__ == "__main__":
    main()
