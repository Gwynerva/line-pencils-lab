"""Independent exact-energy,18-prefix and full-band algebraic identities.

Tests check formulas, not a numerical dense-decomposition cutoff.
"""
from math import comb
from random import Random
from near_max_mass_energy_count import F, count, odd_prefix, extension_weight


def partitions(total, low=1):
    yield ()
    for k in range(low, total+1):
        for tail in partitions(total-k, k):
            yield (k,)+tail


def slack(p):
    p = sorted(p, reverse=True)
    d = sum(x >= i+1 for i, x in enumerate(p))
    prefix, answer = 0, 0
    for j in range(1, d+1):
        prefix += sum(x >= j for x in p)-p[j-1]
        answer = max(answer, j-prefix)
    return answer


def core_partitions(budget, low=4):
    yield ()
    k = low
    while k*(k-3)//2 <= budget:
        for tail in core_partitions(budget-k*(k-3)//2, k):
            yield (k,)+tail
        k += 1


rng = Random(30112026)
tests = 0
for N in range(16):
    candidates = [p for p in partitions(N) if sum(p) == N]
    for v in range(1, 5):
        for _ in range(70):
            k, length, s = rng.randrange(N+4), rng.randrange(N+3), rng.randrange(N+3)
            energy = rng.randrange(35)
            expected = sum(len(p) <= length and (not p or max(p) <= k)
                           and all(x >= v and (x-v) % 2 == 0 for x in p)
                           and slack(p) <= s and sum(comb(x, 2) for x in p) == energy
                           for p in candidates)
            assert F(v, N, k, length, s, energy) == expected, (v, N, k, length, s, energy)
            tests += 1

for budget in range(20):
    pref, moments = odd_prefix(budget)
    odd = [p for p in core_partitions(budget) if all(k % 2 for k in p)]
    for limit in range(budget+1):
        for rho in range(3):
            for tau in range(3):
                selected = [p for p in odd if (w:=sum(k*(k-3)//2 for k in p)) <= limit
                            and w % 3 == tau and sum(comb(k, 2) for k in p) % 3 == rho]
                assert pref[limit][rho][tau] == len(selected)
                assert moments[limit][rho][tau] == sum(sum(k*(k-3)//2 for k in p) for p in selected)
                tests += 1

for n in range(9, 34):
    for budget in range(12):
        explicit = 0
        for p in core_partitions(budget):
            energy = sum(comb(k, 2) for k in p)
            w = energy-sum(p)
            even = [k for k in p if k % 2 == 0]
            residue = (comb(n, 2)-energy) % 3
            if n % 2:
                if not even:
                    leave = (0, 4, 5)[residue]
                elif not (delta:=slack(even)):
                    leave = residue
                else:
                    a = max((delta+1)//2, max(even)-len(even)+1)
                    leave = a+(residue-a) % 3
            elif sum(even) >= n:
                leave = residue
            else:
                a = (n-sum(even))//2
                leave = a+(residue-a) % 3
            explicit += max(0, (budget-w-leave)//3+1)
        assert count(n, budget) == explicit, (n, budget, count(n, budget), explicit)
        tests += 1

print(f'PASS {tests} energy-Barnes,18-prefix and full near-maxmass identities; Fstates={F.cache_info().currsize}')
