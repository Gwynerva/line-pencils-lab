"""Full exact b(n) by perfect-hash Boolean bitsets, no support dictionaries.
The perfect hash enumerates ENERGY CANDIDATES only, not feasible profiles.
Uses the exact graph-isomorphism registry; exponential graph bound remains.
"""
from itertools import combinations
from math import comb
from b_point_graph_support import ExactGraphRegistry
import argparse,json,time,tracemalloc

def candidates(n):
    M=comb(n,2);prices=[comb(k,2) for k in range(3,n+1)]
    def visit(i,left,prefix):
        if i==len(prices):yield prefix;return
        for v in range(left//prices[i]+1):yield from visit(i+1,left-v*prices[i],prefix+(v,))
    return list(visit(0,M,()))

def perfect_weights(rows):
    width=len(rows[0]);bylast=[[] for _ in range(width)]
    for i,a in enumerate(rows):
        for b in rows[:i]:
            delta=tuple(x-y for x,y in zip(a,b));j=max(k for k,d in enumerate(delta) if d)
            bylast[j].append(delta)
    weights=[]
    for j,differences in enumerate(bylast):
        forbidden=set()
        for delta in differences:
            numerator=-sum(weights[i]*delta[i] for i in range(j))
            if numerator%delta[j]==0:forbidden.add(numerator//delta[j])
        w=0
        while w in forbidden:w+=1
        weights.append(w)
    return weights

def count(n):
    if n<0:raise ValueError('n must be nonnegative')
    start=time.perf_counter();tracemalloc.start();M=comb(n,2)
    rows=candidates(n);weights=perfect_weights(rows)
    codes=[sum(w*v for w,v in zip(weights,row)) for row in rows]
    assert len(set(codes))==len(codes)
    K=max(codes,default=0)
    registry=ExactGraphRegistry();memo={};states=0
    def value(edges):
        nonlocal states
        graph=registry.canonical(edges)
        if graph in memo:return memo[graph]
        states+=1
        if not graph:answer=1
        else:
            eset=set(graph);adj={i:set() for i in range(n)}
            for i,j in graph:adj[i].add(j);adj[j].add(i)
            rich=tuple(e for e in graph if adj[e[0]]&adj[e[1]])
            if rich!=graph:answer=value(rich)
            else:
                u,v=graph[0];answer=value(graph[1:]);neighbors=sorted(adj[u]&adj[v])
                for size in range(1,len(neighbors)+1):
                    for extra in combinations(neighbors,size):
                        A=(u,v)+extra;pairs={tuple(sorted(e)) for e in combinations(A,2)}
                        if pairs<=eset:
                            answer |= value(tuple(e for e in graph if e not in pairs)) << weights[len(A)-3]
        memo[graph]=answer;return answer
    X=value(tuple(combinations(range(n),2)))
    result=X.bit_count()
    _,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
    return {'n':n,'b':result,'candidate_count':len(rows),'hash_range':K+1,'packed_root_bits':X.bit_length(),'graph_orbits':states,'registry_aliases':len(registry.aliases),'isomorphism_tests':registry.tests,'wall_seconds':time.perf_counter()-start,'peak_traced_bytes':peak,'scope':'complete Boolean hashed bitset; no witness counts, profile dictionaries, primes, or moments'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('n',type=int);a=p.parse_args();print(json.dumps(count(a.n)))
