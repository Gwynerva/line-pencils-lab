"""Check Kim's published status tables; optionally rerun the audited exact search.

New verification code: MIT, Line Pencils Lab contributors.
Upstream code and data remain subject to their own terms.
"""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path

COMMIT = "e126faeb3f621ef4c85e3872c320a27a901f229e"
PREFIX = [1, 1, 2, 3, 5, 9, 17, 29, 56, 106, 202, 384, 729, 1357, 2558]
CODE_SHA256 = "705f138b3d4c282613a0e4d45d8ebfa740734810d9457b2532eef42b2aa79645"


def candidates(n):
    result = []

    def visit(parts, remaining, largest):
        result.append(parts)
        for k in range(min(largest, n), 2, -1):
            cost = k * (k - 1) // 2
            if cost <= remaining and (not parts or parts[0] + k <= n + 1):
                visit(parts + (k,), remaining - cost, k)

    visit((), n * (n - 1) // 2, n)
    return sorted(result, key=lambda p: (sum(k * (k - 1) // 2 for k in p), p))


def lower_covers(parts):
    return {tuple(sorted(parts[:i] + (() if k == 3 else (k - 1,)) + parts[i + 1:], reverse=True))
            for i, k in enumerate(parts)}


def load_table(path, n):
    raw = json.loads(path.read_text(encoding="utf-8"))
    table = {tuple(map(int, key.split(","))) if key else (): value
             for key, value in raw.items() if not key.startswith("sub:")}
    assert set(table) == set(candidates(n)), (n, "incomplete candidate coverage")
    assert all(type(value) is bool for value in table.values()), (n, "unresolved status")
    for parts, possible in table.items():
        if possible:
            assert all(table[smaller] for smaller in lower_covers(parts)), (n, parts, "down-set violation")
    assert sum(table.values()) == PREFIX[n - 1]
    impossible_minima = sum(not value and all(table[x] for x in lower_covers(parts))
                            for parts, value in table.items())
    nonmaximal = {x for parts, value in table.items() if value for x in lower_covers(parts)}
    possible_maxima = sum(value and parts not in nonmaximal for parts, value in table.items())
    return table, {"n": n, "candidates": len(table), "possible": sum(table.values()),
                   "minimalImpossible": impossible_minima, "maximalPossible": possible_maxima,
                   "sha256": sha256(path.read_bytes()).hexdigest()}


def block_placement(parts, n):
    """Independent exact labelled-clique search, with only first-block relabelling."""
    if not parts:
        return True
    pair = {p: i for i, p in enumerate(combinations(range(n), 2))}
    masks = {}
    for k in set(parts):
        masks[k] = [sum(1 << pair[p] for p in combinations(vertices, 2))
                    for vertices in combinations(range(n), k)]

    @lru_cache(None)
    def place(i, used, previous):
        if i == len(parts):
            return True
        start = previous + 1 if parts[i] == parts[i - 1] else 0
        for index in range(start, len(masks[parts[i]])):
            mask = masks[parts[i]][index]
            if not used & mask and place(i + 1, used | mask, index):
                return True
        return False

    return place(1, masks[parts[0]][0], 0)


def verify(repository, independent_to=8, rerun_to=0, random_runs=100000):
    rows = []
    tables = {}
    for n in (13, 14, 15):
        tables[n], row = load_table(repository / f"state_{n}.json", n)
        rows.append(row)
    seed7, _ = load_table(repository / "state_15_seed7.json", 15)
    assert seed7 == tables[15], "seed-1 and seed-7 decisions differ"
    assert set(p for p, ok in tables[13].items() if ok) <= set(p for p, ok in tables[14].items() if ok)
    assert set(p for p, ok in tables[14].items() if ok) <= set(p for p, ok in tables[15].items() if ok)
    assert rows[0]["minimalImpossible"] == 73 and rows[0]["maximalPossible"] == 60
    independent = []
    for n in range(1, independent_to + 1):
        count = sum(block_placement(parts, n) for parts in candidates(n))
        assert count == PREFIX[n - 1], (n, count)
        independent.append({"n": n, "exact": str(count)})
    rerun = []
    if rerun_to:
        code = repository / "linear_space_types.py"
        normalized = code.read_bytes().replace(b"\r\n", b"\n")
        assert sha256(normalized).hexdigest() == CODE_SHA256, "Only the reviewed upstream program may be executed"
        spec = importlib.util.spec_from_file_location("reviewed_kim_program", code)
        program = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(program)
        for n in range(1, rerun_to + 1):
            status = {}
            nodes = 0
            constructed=program.random_phase(n,random_runs,1) if n>=10 else []
            for parts in candidates(n):
                if (any(status[x] is False for x in lower_covers(parts))
                        or len(parts) > program.packbound(n) or not program.outside_ok(parts, n)):
                    value = False
                elif program.dominated(parts,constructed):
                    value=True
                else:
                    value, steps = program.feasible_typed(parts, n, cap=None)
                    nodes += steps
                    assert value is not None, "A cutoff is not an impossibility proof"
                status[parts] = value
                if n <= independent_to:
                    assert value == block_placement(parts, n), (n, parts, "independent decision mismatch")
            assert sum(status.values()) == PREFIX[n - 1]
            if n in tables:
                assert status == tables[n], (n, "rerun differs from archived decisions")
            row = {"n": n, "exact": str(sum(status.values())), "nodes": nodes}
            rerun.append(row)
            print(json.dumps({"completedRerun": row}), flush=True)
    return {"status": "PASS", "sourceCommit": COMMIT, "tables": rows,
            "seedDecisionsIdentical": True, "independentBlockPlacement": independent,
            "upstreamExactReruns": rerun,
            "limits": "Boolean status tables are not standalone nonexistence certificates. Orders not listed under exact reruns were checked for coverage and consistency only."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--independent-to", type=int, default=8, choices=range(0, 10))
    parser.add_argument("--rerun-to", type=int, default=0, choices=range(0, 16))
    parser.add_argument("--random-runs", type=int, default=100000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify(args.repository, args.independent_to, args.rerun_to,args.random_runs)
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8", newline="\n")
    print(text)
