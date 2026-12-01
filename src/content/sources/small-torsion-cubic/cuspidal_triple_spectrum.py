"""Complete pure-triple spectrum on an irreducible real cuspidal cubic.

Every integer0..maximum(n) is attained; construct rational points(t,t^3).
Upper bound uses the classical Sperner property of the3-subset Gale poset.
This is the cuspidal model, NOT the complete real pure-triple spectrum.
"""
from itertools import combinations
import argparse

def maximum(n):
    if n<3:return 0
    m=n//2
    return (m*m+1)//2 if n%2 else m*(m-1)//2

def canonical(n):
    m=n//2
    return list(range(-m,m+1 if n%2 else m))

def pair_sum_count(a,target):
    seen=set();count=0
    for x in a:
        count+=int(target-x in seen)
        seen.add(x)
    return count

def triples(a):
    a=sorted(a);total=0
    for k in range(len(a)):
        total+=pair_sum_count(a[:k],-a[k])
    return total

def construct(n,t):
    if not 0<=t<=maximum(n):raise ValueError('outside exact cuspidal spectrum')
    if n==0:return []
    if t<=maximum(n-1):
        a=construct(n-1,t)
        forbidden=set(a)
        forbidden.update(-x-y for x,y in combinations(a,2))
        B=next(x for x in range(1,len(forbidden)+2) if x not in forbidden)
        return a+[B]
    a=canonical(n-1);need=t-maximum(n-1);m=n//2
    candidates=range(m,2*m+2) if n%2 else range(m,2*m+2)
    for b in candidates:
        x=b if n%2 else -b
        if x not in a and pair_sum_count(a,-x)==need:return a+[x]
    raise AssertionError(('interval increment missing',n,t,need))

def selftest(limit=22):
    profiles=0
    for n in range(limit+1):
        assert len(canonical(n))==n
        assert triples(canonical(n))==maximum(n)
        # Independently identify the central Gale rank size.
        if n>=3:
            central=3*(n+1)//2
            width=sum(sum(c)==central for c in combinations(range(1,n+1),3))
            assert width==maximum(n),(n,width,maximum(n))
        for t in range(maximum(n)+1):
            a=construct(n,t)
            assert len(a)==len(set(a))==n
            assert triples(a)==t,(n,t,a)
            profiles+=1
    return {'all-model-parameter-tests':profiles,'largest_n':limit}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n',type=int)
    p.add_argument('--t',type=int)
    p.add_argument('--selftest',action='store_true')
    a=p.parse_args()
    if a.selftest:print(selftest())
    if a.n is not None:
        print({'maximum':maximum(a.n),'profile_count':maximum(a.n)+1})
        if a.t is not None:print([(x,x**3) for x in construct(a.n,a.t)])
