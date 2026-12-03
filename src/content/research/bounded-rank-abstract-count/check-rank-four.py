"""Check the eventual rank-four formula against its exact arithmetic criterion.

This verifies the counting algebra, not a finite packing-existence threshold.
Original verification code, MIT License.
"""
import argparse
import json
from pathlib import Path


def triangle_sum(a, limit):
    if limit < 0:
        return 0
    j = limit // a
    return (j + 1) * (limit + 1) - a * j * (j + 1) // 2


def formula(n):
    pairs = n * (n - 1) // 2
    m, r = divmod(pairs, 3)
    if n % 2:
        e2 = 5
    else:
        h = n // 2 - r - 1
        e2 = sum(triangle_sum(3, (h - 3 * e) // 2) for e in (0, 1))
    if n % 3 == 0:
        s = m % 2
        j = (n // 3 - 1 - s) // 2
        e3 = (j + 1) * (s + 1 + j)
    elif n % 3 == 1:
        e3 = 4 + m % 2
    else:
        v = (n - 2) // 3
        e3 = 1 + sum(triangle_sum(4, (2 * v - 1 - 4 * e - (m - e) % 2) // 2)
                     for e in (0, 1))
    return (m + 2) ** 2 // 4 - e2 - e3


def passes_residues(n, pairs, triples, quadruples):
    if n % 2 == 0:
        mod2 = 2 * pairs + 4 * quadruples >= n
    elif quadruples == 0:
        mod2 = pairs == 0 or pairs >= 3
    else:
        length = pairs + quadruples
        mod2 = length >= 5 and not (length == 5 and quadruples in (3, 4))
    if not mod2:
        return False
    if n % 3 == 0:
        return pairs + 3 * triples >= n
    if n % 3 == 2:
        return (2 * pairs >= n + (0, 3, 3, 0)[triples] if triples < 4
                else 4 * pairs + 3 * triples >= 2 * n)
    u = pairs // 3
    return not ((u == 0 and 1 <= triples <= 6)
                or (u == 1 and triples in (0, 4, 5)))


def criterion_count(n):
    budget = n * (n - 1) // 2
    total = candidates = 0
    for quadruples in range(budget // 6 + 1):
        for triples in range((budget - 6 * quadruples) // 3 + 1):
            pairs = budget - 6 * quadruples - 3 * triples
            candidates += 1
            total += passes_residues(n, pairs, triples, quadruples)
    return total, candidates


def verify():
    rows = []
    for n in range(30, 101):
        actual, candidates = criterion_count(n)
        assert actual == formula(n), (n, actual, formula(n))
        rows.append({"n": n, "count": str(actual), "arithmeticCandidates": str(candidates)})
    return {"status": "PASS", "range": [30, 100], "values": rows,
            "limits": "Formula versus full residue criteria only. These finite arithmetic checks do not prove packing existence or an onset of thirty."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    text = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8", newline="\n")
    print(text)
