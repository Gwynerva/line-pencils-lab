# SPDX-License-Identifier: MIT
"""Exact finite checks of prime cubic-secant geometry and partition counts."""
from collections import Counter
from itertools import combinations
from random import Random
from count_templates import count_one, count

m=59
points=[s for s in combinations(range(m),3) if sum(s)%m==0]
assert len(points)==(m-1)*(m-2)//6
inc=Counter(x for s in points for x in s)
assert inc[0]==29 and all(inc[x]==28 for x in range(1,m))


def collinear(a,b,c):
    terms=Counter()
    for sign,x,y in [(1,b,c),(-1,c,b),(-1,a,c),(1,c,a),(1,a,b),(-1,b,a)]:
        for i in x:
            for j in y:terms[(i-j)%m]+=sign
    # For prime m, the only rational dependence is a multiple of Phi_m.
    # The coefficient sum is zero, so that multiple can only be zero.
    return not any(terms.values())

rng=Random(593112)
samples=set()
while len(samples)<100:
    a,b=sorted(rng.sample(range(len(points)),2))
    if set(points[a]).isdisjoint(points[b]):samples.add((a,b))
largest=0
for a,b in samples:
    hits=sum(collinear(points[a],points[b],c) for c in points)
    assert hits<=18,(a,b,hits)
    largest=max(largest,hits)


def brute_partitions(n,low=1):
    if n==0:yield ()
    for k in range(low,n+1):
        for t in brute_partitions(n-k,k):yield(k,)+t

seed=551
for extra in range(13):
    expected=sum(1 for j in range(1,extra+2) for p in brute_partitions(j) if len(p)<=59)
    assert count_one(seed+extra,59)==expected
assert count(550)==0 and count(551)==1
print('PASS m=59 seed551, 100 exactly checked undesignated lines, largest sampled length='+str(largest))
print('PASS 13 independent restricted-partition counts and first union boundary')
