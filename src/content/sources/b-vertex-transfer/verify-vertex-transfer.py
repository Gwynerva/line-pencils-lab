"""Full exact b(n) support by complete-vertex or individual-pair deletion."""

import argparse
import json
import time
import tracemalloc
from functools import lru_cache
from math import comb
from pathlib import Path
from zipfile import ZipFile


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask -= low


class Counter:
    def __init__(self, n, peel, quotient=False, strip=False):
        self.n = n
        self.peel = peel
        self.quotient = quotient
        self.strip = strip
        self.shifts = [(comb(n, 2) + 1) ** max(0, k - 3) for k in range(n + 1)]
        self.starts = [comb(k, 2) for k in range(n + 1)]
        self.endpoints = [(i, j) for j in range(n) for i in range(j)]
        self.transitions = 0
        self.support_entries = 0
        self.clique_edges = lru_cache(maxsize=None)(self.clique_edges)
        self.normalize = lru_cache(maxsize=None)(self.normalize)
        self.support = lru_cache(maxsize=None)(self.support)

    def clique_edges(self, vertices):
        result = 0
        previous = 0
        for v in bits(vertices):
            result |= previous << self.starts[v]
            previous |= 1 << v
        return result

    def highest(self, graph):
        return self.endpoints[graph.bit_length() - 1][1]

    def normalize(self, graph):
        if not graph or not (self.quotient or self.strip):
            return graph
        adjacency = [0] * (self.highest(graph) + 1)
        for edge in bits(graph):
            u, v = self.endpoints[edge]
            adjacency[u] |= 1 << v
            adjacency[v] |= 1 << u
        if self.strip:
            for edge in tuple(bits(graph)):
                u, v = self.endpoints[edge]
                if not adjacency[u] & adjacency[v]:
                    adjacency[u] ^= 1 << v
                    adjacency[v] ^= 1 << u
                    graph ^= 1 << edge
        if not self.quotient or not graph:
            return graph
        vertices = [i for i, neighbors in enumerate(adjacency) if neighbors]

        def encode(order):
            relabel = {old: new for new, old in enumerate(order)}
            result = 0
            for new, old in enumerate(order):
                result |= sum(1 << relabel[adjacent] for adjacent in bits(adjacency[old])
                              if relabel[adjacent] < new) << self.starts[new]
            return result

        def refine(colors):
            while True:
                signatures = [
                    (colors[vertex], tuple(sorted(colors[j] for j in bits(adjacency[vertex]))))
                    for vertex in vertices
                ]
                palette = {key: i for i, key in enumerate(sorted(set(signatures)))}
                new_colors = {vertex: palette[signature] for vertex, signature in zip(vertices, signatures)}
                if new_colors == colors:
                    return colors
                colors = new_colors

        def canonical(colors):
            colors = refine(colors)
            classes = {}
            for vertex, color in colors.items():
                classes.setdefault(color, []).append(vertex)
            nonsingletons = [(len(group), color) for color, group in classes.items() if len(group) > 1]
            if not nonsingletons:
                return encode([classes[i][0] for i in range(len(vertices))])
            _, color = min(nonsingletons)
            representatives = []
            for vertex in classes[color]:
                if any((adjacency[vertex] ^ adjacency[other]) & ~((1 << vertex) | (1 << other)) == 0
                       for other in representatives):
                    continue
                representatives.append(vertex)
            return min(canonical({i: 2 * col + (i == vertex) for i, col in colors.items()})
                       for vertex in representatives)

        return canonical({vertex: 0 for vertex in vertices})

    def vertex_branches(self, neighbors, remaining, shift=0):
        if not neighbors:
            yield remaining, shift
            return
        first = neighbors & -neighbors
        rest = neighbors - first
        # If the first edge is ordinary, it contributes no rich block.
        yield from self.vertex_branches(rest, remaining, shift)
        extra = rest
        while extra:
            covered = self.clique_edges(extra | first)
            if covered & remaining == covered:
                delta = self.shifts[2 + extra.bit_count()]
                yield from self.vertex_branches(rest ^ extra, remaining ^ covered, shift + delta)
            extra = (extra - 1) & rest

    def pair_branches(self, graph, vertex):
        highest_edge = 1 << (graph.bit_length() - 1)
        first, _ = self.endpoints[graph.bit_length() - 1]
        yield graph ^ highest_edge, 0
        neighbors = (graph >> self.starts[vertex]) ^ (1 << first)
        extra = neighbors
        while extra:
            covered = self.clique_edges(extra | (1 << first) | (1 << vertex))
            if covered & graph == covered:
                yield graph ^ covered, self.shifts[2 + extra.bit_count()]
            extra = (extra - 1) & neighbors

    def support(self, graph):
        if not graph:
            self.support_entries += 1
            return frozenset((0,))
        vertex = self.highest(graph)
        if self.peel:
            prefix = self.starts[vertex]
            branches = self.vertex_branches(graph >> prefix, graph & ((1 << prefix) - 1))
        else:
            branches = self.pair_branches(graph, vertex)
        result = set()
        # Different chosen families may produce reshifted equal children.
        if self.quotient or self.strip:
            branches = ((self.normalize(child), shift) for child, shift in branches)
        for child, shift in set(branches):
            self.transitions += 1
            result.update(code + shift for code in self.support(child))
        self.support_entries += len(result)
        return frozenset(result)

    def run(self):
        return self.support(self.normalize((1 << comb(self.n, 2)) - 1))


def archived_support(archive, n):
    if n < 3:
        return {0}
    with ZipFile(archive) as source:
        header, *rows = source.read(f"reference/b-catalog-{n}.txt").decode().splitlines()
    if header.split() != ["intersections-b-1", str(n), str(len(rows))]:
        raise ValueError(f"Incorrect catalogue header for n={n}")
    base = comb(n, 2) + 1
    result = {
        sum(int(count) * base**i for i, count in enumerate(row.split()))
        for row in rows
    }
    if len(result) != len(rows):
        raise ValueError(f"Repeated catalogue rows for n={n}")
    return result


def partition_edge_masks(counter, n):
    """Generate the edges of disjoint cliques by assigning points to parts."""
    parts = []

    def visit(v):
        if v == n:
            yield sum(counter.clique_edges(part) for part in parts)
            return
        bit = 1 << v
        for i in range(len(parts)):
            parts[i] |= bit
            yield from visit(v + 1)
            parts[i] ^= bit
        parts.append(bit)
        yield from visit(v + 1)
        parts.pop()

    return set(visit(0))


def check_layers(m, max_deleted):
    counter = Counter(m + max_deleted, peel=True)
    colors = partition_edge_masks(counter, m)
    complete = (1 << comb(m, 2)) - 1
    missing = {0}
    sizes = []
    for deleted in range(max_deleted + 1):
        actual = {(1 << comb(m + deleted, 2)) - 1}
        for vertex in range(m + deleted - 1, m - 1, -1):
            prefix = counter.starts[vertex]
            actual = {child for graph in actual for child, _ in counter.vertex_branches(
                graph >> prefix, graph & ((1 << prefix) - 1))}
        if actual != {complete ^ graph for graph in missing}:
            raise RuntimeError(f"Incorrect residual graph family for m={m}, s={deleted}")
        sizes.append(len(actual))
        missing = {graph | layer for graph in missing for layer in colors if not graph & layer}
    return sizes


def measure(n, strategy, trace, quotient, strip):
    counter = Counter(n, strategy == "vertex", quotient, strip)
    if trace:
        tracemalloc.start()
    start = time.perf_counter()
    support = counter.run()
    seconds = time.perf_counter() - start
    result = {"n": n, "strategy": strategy, "quotient": quotient, "strip": strip, "b": len(support),
              "states": counter.support.cache_info().currsize, "unique_edges": counter.transitions,
              "support_entries": counter.support_entries, "clique_masks": counter.clique_edges.cache_info().currsize,
              "seconds": round(seconds, 6)}
    if trace:
        result["python_peak_bytes"] = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
    counter.support.cache_clear()
    counter.clique_edges.cache_clear()
    counter.normalize.cache_clear()
    return result, support


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("--strategy", choices=["vertex", "pair", "both"], default="both")
    parser.add_argument("--memory", action="store_true")
    parser.add_argument("--quotient", action="store_true", help="merge isomorphic graphs")
    parser.add_argument("--strip", action="store_true", help="discard edges on no triangle")
    parser.add_argument("--catalog-archive", type=Path, help="compare with the exact archived support")
    parser.add_argument("--check-layers", action="store_true", help="verify small residual graph layers")
    args = parser.parse_args()
    if args.n < 0:
        parser.error("n must be nonnegative")
    strategies = ("vertex", "pair") if args.strategy == "both" else (args.strategy,)
    previous = None
    for strategy in strategies:
        result, support = measure(args.n, strategy, args.memory, args.quotient, args.strip)
        if previous is not None:
            if previous != support:
                raise RuntimeError("deletion modes disagree on support")
            result["support_equal"] = True
        if args.catalog_archive is not None:
            if support != archived_support(args.catalog_archive, args.n):
                raise RuntimeError("support differs from the exact archived catalogue")
            result["archive_equal"] = True
        previous = support
        print(json.dumps(result), flush=True)
    if args.check_layers:
        for m in (3, 4, 5):
            print(json.dumps({"surviving_vertices": m, "layers": check_layers(m, 3)}))


if __name__ == "__main__":
    main()
