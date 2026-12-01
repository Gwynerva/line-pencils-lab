"""Exact small-order audit; Python 3 standard library only.

Derived from the archived pair-deletion and d-spectrum formulas.
This verifies implementations and finite identities, not the spectral theorem.
"""
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt
import json

def b_count(n):
    edges=list(combinations(range(n),2)); index={e:i for i,e in enumerate(edges)}
    cliques=[]
    for k in range(3,n+1):
        for a in combinations(range(n),k):
            mask=sum(1<<index[e] for e in combinations(a,2))
            cliques.append((mask,k-3))
    @lru_cache(None)
    def support(mask):
        if not mask:return frozenset({(0,)*max(0,n-2)})
        first=mask&-mask; result=set(support(mask^first))
        for clique,j in cliques:
            if clique&first and clique&mask==clique:
                for h in support(mask^clique):
                    a=list(h);a[j]+=1;result.add(tuple(a))
        return frozenset(result)
    return len(support((1<<len(edges))-1))

def d_closed(n):
    assert n>=39
    r=isqrt(n-1);s=isqrt(n+2)
    return comb(n,2)-r*(n-1)+r*(r+1)*(2*r+1)//6-2*s+3+(s*s>n)

def d_gaps(n):
    s=isqrt(n+2)
    return comb(n,2)-sum(max(0,n-1-k*k) for k in range(1,isqrt(n-1)+1))-(2*s-3-(s*s>n))

if __name__=='__main__':
    expected=[1,1,1,2,3,5,9,17]
    actual=[b_count(n) for n in range(8)]
    assert actual==expected,(actual,expected)
    for n in range(39,10001):
        assert d_closed(n)==d_gaps(n),n
        delta=n-isqrt(n-1)-(isqrt(n+1)**2==n+1)-(isqrt(n+3)**2==n+3)
        assert d_closed(n+1)-d_closed(n)==delta,n
    print(json.dumps({'status':'PASS','b_n0_to_7':actual,'d_gap_and_first_difference_range':[39,10000],'limitations':'Finite algebra and implementation checks; no reproduction of the geometric spectrum proof.'},indent=2))
