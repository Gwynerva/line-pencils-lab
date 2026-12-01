"""Research verification of the polynomial safe-class interval transfer.

This verifies the NEW accepted-interval aggregate, not a new scalar sequence
prefix. Small constant kernel minima reuse the proved complete abstract oracle.
The production polynomial bound is in proofs/polynomial-safe-peeling-resummation.md.
"""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from b_pair_graph_count import full_gain


def minimum(k):
    k = tuple(sorted(k))
    return sum(k) - full_gain(k, True)


def accepted(k, width):
    k = tuple(sorted(k))
    while k:
        r = len(k)
        longs = tuple(x for x in k if x >= r - 1)
        if not longs:
            break
        length = len(longs)
        k = tuple(x - length for x in k if length < x < r - 1)
    return len(k) <= 6 or not k or max(k) <= width


def gaussian(length, bound, degree):
    out = [0] * (degree + 1)
    out[0] = 1
    for j in range(1, length + 1):
        for t in range(j, degree + 1):
            out[t] += out[t-j]
        power = bound + j
        for t in range(degree, power - 1, -1):
            out[t] -= out[t-power]
    assert min(out) >= 0
    return out


def transfer(degree, width):
    @lru_cache(None)
    def rec(r, lower, upper):
        out = [0] * (degree + 1)
        if r == 0:
            out[0] = 1
            return tuple(out)
        if upper < lower:
            return tuple(out)
        last = min(upper, r-2)
        terminal_last = last if r <= 6 else min(last, width)
        if terminal_last >= lower:
            for k in combinations_with_replacement(range(lower, terminal_last+1), r):
                value = minimum(k)
                if value <= degree:
                    out[value] += 1
        first_long = max(lower, r-1)
        if first_long > upper:
            return tuple(out)
        for length in range(1, r+1):
            shift = length * first_long - comb(length, 2)
            if shift > degree:
                continue
            assert shift >= 0
            factor = gaussian(length, upper-first_long, degree-shift)
            dying_values = max(0, min(length, last)-lower+1)
            child_lower = max(1, lower-length)
            child_upper = last-length
            for dying in range(r-length+1):
                ways = (comb(dying+dying_values-1, dying)
                        if dying_values else int(dying == 0))
                if not ways:
                    continue
                child = rec(r-length-dying, child_lower, child_upper)
                for i, x in enumerate(factor):
                    if x:
                        for j in range(degree-shift-i+1):
                            if child[j]:
                                out[shift+i+j] += ways*x*child[j]
        return tuple(out)
    return rec


def check():
    degree = 12
    identities = 0
    profiles = 0
    rejected = 0
    for width in (2, 3):
        rec = transfer(degree, width)
        for r in range(8):
            for lower in range(1, 5):
                for upper in range(9):
                    direct = [0]*(degree+1)
                    for k in combinations_with_replacement(range(lower, upper+1), r):
                        profiles += 1
                        if accepted(k, width):
                            value = minimum(k)
                            if value <= degree:
                                direct[value] += 1
                        else:
                            rejected += 1
                    assert rec(r, lower, upper) == tuple(direct), (width,r,lower,upper)
                    identities += 1
    # A structural rejection/acceptance distinction: the Fano terminal is
    # excluded by geometric safe(2), accepted by the abstract safe(3).
    assert not accepted((3,)*7, 2)
    assert accepted((3,)*7, 3)
    # Old safe(3) mass cutoff really fails, not just asymptotic notation.
    q=31
    triangles=q*(q-1)//6
    assert accepted((3,)*triangles, 3)
    assert 3*triangles > 5*q+24
    return dict(status='PASS', interval_identities=identities,
                enumerated_lists=profiles, rejected_lists=rejected,
                scope='accepted interval transfer and safe(3) mass-cutoff repair; no global prefix benchmark')


if __name__ == '__main__':
    result=check()
    target=Path(__file__).with_name('safe-transducer-polynomial-verification.json')
    target.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))
