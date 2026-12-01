"""Exact canonical residue-class count P(n); standard library only.

This counts the stated sufficient abstract class, not b(n).
The numeric-n dynamic program is polynomial but deliberately unoptimized.
Run: python residue_count.py 25
"""
from bisect import bisect_left
from collections import defaultdict
from math import isqrt
import argparse
import json


def count(n: int) -> int:
    if n < 0:
        raise ValueError('n must be nonnegative')
    sieve = bytearray(b'\x01') * (n + 1)
    for k in range(2, isqrt(n) + 1):
        if sieve[k]:
            for multiple in range(k * k, n + 1, k):
                sieve[multiple] = 0
    primes = [k for k in range(2, n + 1) if sieve[k]]

    def next_prime(q, tail):
        root = isqrt(tail)
        root += root * root < tail
        idx = bisect_left(primes, max(q + 1, root))
        return primes[idx] if idx < len(primes) else None

    def fits(q, cost, remaining):
        idx = bisect_left(primes, q + 1)
        return (idx + remaining <= len(primes)
                and cost + sum(primes[idx:idx + remaining]) <= n)

    total = 1  # Empty rich histogram.
    for maximum in range(3, len(primes) + 1):
        if sum(primes[:maximum]) > n:
            break
        states = defaultdict(int)
        for tail in range(1, n * n + 1):
            q = next_prime(1, tail)
            if q is not None and fits(q, q, maximum - 1):
                states[tail, q, q] = 1
        for rank in range(maximum, 3, -1):
            following = defaultdict(int)
            for (tail, q, cost), ways in states.items():
                for new_tail in range(tail, n * n + 1):
                    new_q = next_prime(q, new_tail)
                    if new_q is None:
                        break
                    new_cost = cost + new_q
                    if fits(new_q, new_cost, rank - 2):
                        following[new_tail, new_q, new_cost] += ways
            states = following
        for (tail, q, cost), ways in states.items():
            q2 = next_prime(q, tail)
            q1 = None if q2 is None else next_prime(q2, tail)
            if q1 is not None and cost + q2 + q1 <= n:
                total += ways
    return total


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    args = parser.parse_args()
    print(json.dumps({'n': args.n, 'P': str(count(args.n)),
                      'scope': 'canonical residue-certified abstract class'}))
