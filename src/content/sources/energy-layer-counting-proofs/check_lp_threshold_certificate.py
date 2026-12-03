"""Verify a rational LP upper certificate for the Gibbs point cost."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
import json
from math import floor
from pathlib import Path

from mpmath import iv

from check_typical_threshold import TAIL, energy_integral, f


CERTIFICATE = Path(__file__).with_name('typical-threshold-certificate.json')
GRID_SCALE = 100_000
WEIGHT_SCALE = 100_000_000


def interval(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


def incidence(a, b):
    def primitive(x):
        return -iv.ln(1 - iv.exp(-x*x/2))

    return primitive(a) - (primitive(b) if b is not None else iv.mpf(0))


def mass(a, b, steps=800):
    if b is None:
        finite = mass(a,iv.mpf(8),steps*4)
        return iv.mpf([finite.a,(finite.b+TAIL).b])
    step = (b-a)/steps
    inner = sum((f(a+j*step) for j in range(1, steps)), iv.mpf(0))
    # f is convex on the positive half-line. Midpoint and trapezoid bracket it.
    middle = sum((f(a+(iv.mpf(j)+iv.mpf('.5'))*step) for j in range(steps)), iv.mpf(0))
    lower = step * middle
    upper = step * (inner + (f(a)+f(b))/2)
    return iv.mpf([lower.a, upper.b])


def verify(path):
    fixed_a, fixed_b = interval(Fraction(9,10)), interval(3)
    fixed_bound = incidence(fixed_a,fixed_b)-mass(fixed_a,fixed_b)**2/2
    assert fixed_bound.a > iv.mpf('.7')
    doc = json.loads(path.read_text(encoding='ascii'))
    grid = [Fraction(t, GRID_SCALE) for t in doc['grid']]
    include_tail = doc.get('include_tail',False)
    total = [Fraction(0) for _ in range(len(grid)-1+int(include_tail))]
    used = Counter()
    points = Fraction(0)
    for parts, numerator in doc['weights']:
        assert 2 <= len(parts) <= doc['max_arity']
        assert 0 < numerator and all(0 <= i < len(total) for i in parts)
        weight = Fraction(numerator, WEIGHT_SCALE)
        points += weight
        counts = Counter(parts)
        for i, count in counts.items():
            total[i] += count * weight
        for i, j in combinations_with_replacement(sorted(counts), 2):
            number = counts[i]*(counts[i]-1)//2 if i == j else counts[i]*counts[j]
            used[i,j] += weight*number

    grid_iv = list(map(interval, grid))
    edges = list(zip(grid_iv,grid_iv[1:]))
    if include_tail:
        edges.append((grid_iv[-1],None))
    masses = [mass(a,b) for a,b in edges]
    for (i,j), amount in used.items():
        cap = masses[i]*masses[j]/(2 if i == j else 1)
        assert interval(amount).b <= cap.a, (i,j)

    point_upper = interval(points)
    for i, amount in enumerate(total):
        a,b = edges[i]
        # A lower bound for the average available rank within the bin.
        average = (interval(amount)/masses[i]).a
        if b is not None and average >= b.b:
            continue
        start = a if average <= a.a else iv.mpf(average)
        need = incidence(start,b) - iv.mpf(average)*mass(start,b)
        point_upper += max(iv.mpf(0), need.b)

    cutoff_product = interval(grid[0]*grid[-1])
    far_incidence = incidence(grid_iv[-1],None)
    required_pool = max(cutoff_product.b, interval(grid[0]**2).b)
    if include_tail:
        total_budget = max(point_upper.b,(required_pool+far_incidence).b)
    else:
        total_budget = max(point_upper.b,required_pool)+far_incidence
    energy = energy_integral()
    threshold = energy / (total_budget*iv.sqrt(total_budget))
    print('shared point cost:', interval(points))
    print('upper point cost of bins, including private corrections:', point_upper)
    print('upper total point cost:', total_budget)
    print('lower bound on threshold:', threshold.a)
    assert threshold.a > iv.mpf(doc['claimed_lower_threshold'])


def build(path, bins, max_arity, lower, upper_cutoff, include_tail, pricing_rounds, seed):
    import numpy as np
    from scipy.integrate import quad
    from scipy.optimize import linprog
    from scipy.sparse import coo_array
    from math import expm1, exp, log1p

    integers = [round(x*GRID_SCALE) for x in np.geomspace(lower,upper_cutoff,bins+1)]
    grid = np.array(integers)/GRID_SCALE
    grid_iv = [interval(Fraction(t,GRID_SCALE)) for t in integers]
    edges = list(zip(grid,grid[1:]))
    edges_iv = list(zip(grid_iv,grid_iv[1:]))
    if include_tail:
        edges.append((grid[-1],8.0))
        edges_iv.append((grid_iv[-1],None))
    bins = len(edges)
    beta = np.array([quad(lambda x: 1/expm1(x*x/2), a,b)[0] for a,b in edges])
    # Leave an explicit margin for the rigorous lower Riemann bound in verify.
    low_beta = [float(mass(a,b).a)*(1-2e-6) for a,b in edges_iv]
    pairs = list(combinations_with_replacement(range(bins),2))
    pair_rows = {p:i for i,p in enumerate(pairs)}
    initial_arity = min(3,max_arity) if pricing_rounds else max_arity
    columns = [t for k in range(2,initial_arity+1)
               for t in combinations_with_replacement(range(bins),k)]
    rng = np.random.default_rng(20261203)
    if seed is not None:
        prior = json.loads(seed.read_text(encoding='ascii'))
        prior_grid = np.array(prior['grid'])/GRID_SCALE
        extras = set()
        for parts,_ in prior['weights']:
            if len(parts) > max_arity:
                continue
            for attempt in range(24):
                mapped = []
                for i in parts:
                    a = prior_grid[i]
                    b = prior_grid[i+1] if i+1 < len(prior_grid) else a+.5
                    sample = .5*(a+b) if not attempt else rng.uniform(a,b)
                    value = int(np.searchsorted(grid,sample,side='right')-1)
                    mapped.append(max(0,min(value,bins-1)))
                extras.add(tuple(sorted(mapped)))
        columns.extend(sorted(extras-set(columns)))
    caps = [low_beta[i]*low_beta[j]/(2 if i == j else 1) for i,j in pairs]
    incidence_cuts = []
    for i,(a,b) in enumerate(edges):
        for t in np.linspace(a,b,13)[:-1]:
            tail_mass = quad(lambda x: 1/expm1(x*x/2),t,b)[0]
            tail_incid = -log1p(-exp(-t*t/2))+log1p(-exp(-b*b/2))
            incidence_cuts.append((len(caps),i,tail_mass/beta[i]))
            caps.append(-tail_incid)

    def solve(columns):
        rows=[]; cols=[]; vals=[]
        eq_rows=[]; eq_cols=[]; eq_vals=[]
        count = len(columns)
        for index, parts in enumerate(columns):
            counts = Counter(parts)
            for i,num in counts.items():
                eq_rows.append(i); eq_cols.append(index); eq_vals.append(num)
            for i,j in combinations_with_replacement(counts,2):
                num = counts[i]*(counts[i]-1)//2 if i == j else counts[i]*counts[j]
                if num:
                    rows.append(pair_rows[i,j]); cols.append(index); vals.append(num)
        for i in range(bins):
            eq_rows.append(i); eq_cols.append(count+i); eq_vals.append(-1)
        for row,i,fraction in incidence_cuts:
            rows.extend([row,row]); cols.extend([count+i,count+bins+i]); vals.extend([-fraction,-1])
        dim = count+2*bins
        objective = np.ones(dim)
        objective[count:count+bins] = 0
        upper = coo_array((vals,(rows,cols)),shape=(len(caps),dim)).tocsc()
        equal = coo_array((eq_vals,(eq_rows,eq_cols)),shape=(bins,dim)).tocsc()
        solution = linprog(objective,A_ub=upper,b_ub=caps,A_eq=equal,b_eq=np.zeros(bins),method='highs')
        if not solution.success:
            raise RuntimeError(solution.message)
        return solution

    result = solve(columns)
    known = set(columns)
    for iteration in range(pricing_rounds):
        reward = result.eqlin.marginals
        penalty = np.zeros((bins,bins))
        for (i,j),dual in zip(pairs,result.ineqlin.marginals):
            penalty[i,j] = penalty[j,i] = max(0,-dual)
        proposed = {}
        for variant in range(4):
            effective_reward = reward + (rng.normal(0,.04,bins) if variant else 0)
            for i,j in pairs:
                parts = [i,j]
                score = reward[i]+reward[j]-penalty[i,j]
                marginal = reward-penalty[i]-penalty[j]
                perturb = effective_reward-reward
                for _ in range(2,max_arity):
                    k = int(np.argmax(marginal+perturb))
                    if marginal[k]+perturb[k] <= 0:
                        break
                    parts.append(k)
                    score += marginal[k]
                    marginal = marginal-penalty[k]
                    if score > 1+1e-7:
                        column = tuple(sorted(parts))
                        if column not in known:
                            proposed[column] = score
        if not proposed:
            break
        new = sorted(proposed,key=lambda t: (-proposed[t],t))[:800]
        columns.extend(new)
        known.update(new)
        result = solve(columns)
        if iteration%5 == 0:
            print('pricing round',iteration+1,'columns',len(columns),'objective',result.fun,flush=True)
    output = [[t, floor(x*WEIGHT_SCALE)] for t,x in zip(columns,result.x) if x >= 1/WEIGHT_SCALE]
    assert output
    data = {'grid': integers, 'max_arity': max_arity, 'include_tail': include_tail,
            'claimed_lower_threshold': '2.4174',
            'weights': output}
    path.write_text(json.dumps(data, indent=1)+'\n', encoding='ascii')
    print('floating LP objective:', result.fun, 'nonzero shared point types:', len(output))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true')
    parser.add_argument('--bins', type=int, default=18)
    parser.add_argument('--max-arity', type=int, default=6)
    parser.add_argument('--lower', type=float, default=.25)
    parser.add_argument('--upper-cutoff', type=float, default=3)
    parser.add_argument('--include-tail', action='store_true')
    parser.add_argument('--pricing-rounds', type=int, default=0)
    parser.add_argument('--seed-certificate', type=Path)
    parser.add_argument('--certificate', type=Path, default=CERTIFICATE)
    args = parser.parse_args()
    if args.build:
        build(args.certificate,args.bins,args.max_arity,args.lower,args.upper_cutoff,
              args.include_tail,args.pricing_rounds,args.seed_certificate)
    verify(args.certificate)


if __name__ == '__main__':
    main()
