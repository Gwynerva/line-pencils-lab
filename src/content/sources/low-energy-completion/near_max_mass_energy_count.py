"""Full near-max-richmass strip for abstract b.

Returns conditional profile count for D=binom(n,2)-sum(k*t_k)<=budget.
Interpretation requires budget<=C*n for a FIXED C, n>=energy_cutoff(3*C),
and binom(n,2)>=4*budget. More generally it is exact for all sufficiently
large n along ANY budget(n)=o(n**(4/3)), by high-rank reservation;
for odd n the random-alteration theorem extends this to budget=o(n**(3/2)).
Partition/prefix identities are exact ALL n.
No numerical energy/dense cutoff is assumed.
"""
from functools import lru_cache
from math import comb, isqrt
import argparse
import json
import sys


@lru_cache(None)
def F(v, N, k, length, slack, energy):
    if min(N, k, length, slack, energy) < 0:
        return 0
    if N == 0:
        return int(energy == 0)
    if length == 0 or k < v or energy > comb(N, 2):
        return 0
    normalized_k = min(k, N)
    normalized_k -= (normalized_k-v) % 2
    normalized = (v, N, normalized_k, min(length, N), min(slack, N), energy)
    if normalized != (v, N, k, length, slack, energy):
        return F(*normalized)
    child_N = N-k-length+1
    child_slack = slack+length-k-1
    child_energy = energy-child_N-comb(k, 2)
    if v >= 2:
        peeled = (F(v-1, child_N, k-1, length-1, child_slack, child_energy)
                  -F(v-1, child_N, k-1, length-2, child_slack, child_energy))
    else:
        peeled = F(2, child_N, k-1, length-1, child_slack, child_energy)
    return (F(v, N, k-2, length, slack, energy)
            +F(v, N, k, length-1, slack, energy)
            -F(v, N, k-2, length-1, slack, energy)+peeled)


def exact_even(N, largest, length, slack, energy):
    result = 0
    for dk in range(2):
        for dl in range(2):
            for ds in range(2):
                result += (-1)**(dk+dl+ds)*F(4, N, largest-2*dk, length-dl, slack-ds, energy)
    return result


def odd_prefix(budget):
    maxrank = (3+isqrt(9+8*budget))//2
    counts = [[0]*3 for _ in range(budget+1)]
    counts[0][0] = 1
    for k in range(5, maxrank+1, 2):
        cost, energy = k*(k-3)//2, comb(k, 2)
        for w in range(cost, budget+1):
            for rho in range(3):
                counts[w][(rho+energy) % 3] += counts[w-cost][rho]
    pref, moments = [], []
    current = [[0]*3 for _ in range(3)]
    first = [[0]*3 for _ in range(3)]
    for w in range(budget+1):
        for rho in range(3):
            current[rho][w % 3] += counts[w][rho]
            first[rho][w % 3] += w*counts[w][rho]
        pref.append(tuple(tuple(row) for row in current))
        moments.append(tuple(tuple(row) for row in first))
    return pref, moments


def extension_weight(n, budget, even_mass, even_energy, kind, a, prefixes):
    pref, moments = prefixes
    w_even = even_energy-even_mass
    answer = 0
    for rho in range(3):
        free_residue = (comb(n, 2)-even_energy-rho) % 3
        if kind == 'emptyT':
            leave = (0, 4, 5)[free_residue]
        elif kind == 'graphical':
            leave = free_residue
        elif kind == 'nonemptyT':
            leave = a+(free_residue-a) % 3
        else:
            raise ValueError(kind)
        limit = budget-w_even-leave
        if limit < 0:
            continue
        assert limit <= budget
        for tau in range(3):
            count = pref[limit][rho][tau]
            first = moments[limit][rho][tau]
            numerator = count*(3+limit-(limit-tau) % 3)-first
            assert numerator % 3 == 0
            answer += numerator//3
    return answer


def odd_n_count(n, budget):
    maxrank = (3+isqrt(9+8*budget))//2
    prefixes = odd_prefix(budget)
    result = extension_weight(n, budget, 0, 0, 'emptyT', 0, prefixes)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 40*budget+100))
    for even_mass in range(4, 2*budget+1, 2):
        for length in range(1, even_mass//4+1):
            for largest in range(4, min(maxrank, even_mass)+1, 2):
                for slack in range(even_mass+1):
                    if slack == 0:
                        kind, a = 'graphical', 0
                    else:
                        kind, a = 'nonemptyT', max((slack+1)//2, largest-length+1)
                    for energy in range(3*even_mass//2, min(3*budget, even_mass+budget)+1):
                        count = exact_even(even_mass, largest, length, slack, energy)
                        assert count >= 0
                        if count:
                            result += count*extension_weight(n, budget, even_mass, energy, kind, a, prefixes)
    return result


def even_n_count(n, budget):
    maxrank = (3+isqrt(9+8*budget))//2
    counts = [[0]*(3*budget+1) for _ in range(2*budget+1)]
    counts[0][0] = 1
    for k in range(4, maxrank+1, 2):
        energy = comb(k, 2)
        for mass in range(k, 2*budget+1):
            for e in range(energy, 3*budget+1):
                counts[mass][e] += counts[mass-k][e-energy]
    prefixes = odd_prefix(budget)
    result = 0
    for mass, row in enumerate(counts):
        if mass % 2:
            continue
        kind, a = ('nonemptyT', (n-mass)//2) if mass < n else ('graphical', 0)
        for energy, count in enumerate(row):
            if count and energy-mass <= budget:
                result += count*extension_weight(n, budget, mass, energy, kind, a, prefixes)
    return result


def count(n, budget):
    if n < 1 or budget < 0:
        raise ValueError('need n>=1,budget>=0')
    return odd_n_count(n, budget) if n % 2 else even_n_count(n, budget)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    parser.add_argument('budget', type=int)
    args = parser.parse_args()
    result = count(args.n, args.budget)
    print(json.dumps({'n': str(args.n) if args.n > 2**53-1 else args.n, 'budget': str(args.budget) if args.budget > 2**53-1 else args.budget,
                      'conditional_near_max_mass_count': str(result),
                      'pair_upper_bound_condition': comb(args.n, 2) >= 4*args.budget,
                      'scope': 'Full abstract profiles with binom(n,2)-richmass<=budget. Exact for sufficiently large n along budget(n)=o(n^(3/2)) on odd n, or o(n^(4/3)) on even n; includes all fixed-C linear budgets. No numerical cutoff assumed.',
                      'integer_arithmetic_bound': 'O((budget+1)^5)',
                      'direct_school_bit_bound': 'O((budget+1)^6 polylog(n+budget+2))',
                      'F_states': F.cache_info().currsize}, indent=2))


if __name__ == '__main__':
    main()
